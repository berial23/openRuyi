# kronosnet — riscv64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 79 | 79 | 0 |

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/kronosnet-1.33-3.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.1 MiB/s |  23.4 MiB |  00m02s
Repositories loaded.
Package             Arch    Version                      Repository        Size
Installing:
 kronosnet          riscv64 0:1.33-3.1.nor.it20261201off @commandline 279.5 KiB
Installing dependencies:
 libpkgconf8        riscv64 0:3.0.11-9.1.or              Base         102.4 KiB
 lzo                riscv64 0:2.10-4.3.or                Base         184.5 KiB
 nspr               riscv64 0:4.39.0-6.10.or             Base         280.3 KiB
 nspr-devel         riscv64 0:4.39.0-6.10.or             Base         547.8 KiB
 nss                riscv64 0:3.131.1-17.6.or            Base          30.1 MiB
 pkgconf            riscv64 0:3.0.11-9.1.or              Base         203.0 KiB
 pkgconf-m4         noarch  0:3.0.11-9.1.or              Base          14.3 KiB
 pkgconf-pkg-config riscv64 0:3.0.11-9.1.or              Base           1.3 KiB

Transaction Summary:
 Installing:         9 packages

Total size of inbound packages is 12 MiB. Need to download 12 MiB.
After this operation, 32 MiB extra will be used (install 32 MiB, remove 0 B).
[1/8] lzo-0:2.10-4.3.or.riscv64         100% |   3.2 MiB/s |  85.2 KiB |  00m00s
[2/8] nspr-0:4.39.0-6.10.or.riscv64     100% |   2.8 MiB/s | 147.9 KiB |  00m00s
[3/8] nspr-devel-0:4.39.0-6.10.or.riscv 100% |   3.0 MiB/s | 121.5 KiB |  00m00s
[4/8] pkgconf-pkg-config-0:3.0.11-9.1.o 100% | 380.2 KiB/s |   9.1 KiB |  00m00s
[5/8] pkgconf-0:3.0.11-9.1.or.riscv64   100% |   2.7 MiB/s | 105.0 KiB |  00m00s
[6/8] pkgconf-m4-0:3.0.11-9.1.or.noarch 100% | 491.0 KiB/s |  14.2 KiB |  00m00s
[7/8] libpkgconf8-0:3.0.11-9.1.or.riscv 100% |   1.9 MiB/s |  58.7 KiB |  00m00s
[8/8] nss-0:3.131.1-17.6.or.riscv64     100% |  14.0 MiB/s |  11.8 MiB |  00m01s
--------------------------------------------------------------------------------
[8/8] Total                             100% |  13.9 MiB/s |  12.3 MiB |  00m01s
Running transaction
[ 1/11] Verify package files            100% | 145.0   B/s |   9.0   B |  00m00s
[ 2/11] Prepare transaction             100% | 173.0   B/s |   9.0   B |  00m00s
[ 3/11] Installing nspr-0:4.39.0-6.10.o 100% |  16.2 MiB/s | 282.1 KiB |  00m00s
[ 4/11] Installing libpkgconf8-0:3.0.11 100% |   7.2 MiB/s | 103.5 KiB |  00m00s
[ 5/11] Installing pkgconf-0:3.0.11-9.1 100% |  10.1 MiB/s | 207.5 KiB |  00m00s
[ 6/11] Installing pkgconf-m4-0:3.0.11- 100% |   1.5 MiB/s |  15.1 KiB |  00m00s
[ 7/11] Installing pkgconf-pkg-config-0 100% | 199.9 KiB/s |   2.2 KiB |  00m00s
[ 8/11] Installing nspr-devel-0:4.39.0- 100% |  19.5 MiB/s | 558.1 KiB |  00m00s
[ 9/11] Installing nss-0:3.131.1-17.6.o 100% | 119.4 MiB/s |  30.2 MiB |  00m00s
[10/11] Installing lzo-0:2.10-4.3.or.ri 100% |  15.2 MiB/s | 186.7 KiB |  00m00s
[11/11] Installing kronosnet-0:1.33-3.1 100% | 515.4 KiB/s | 285.5 KiB |  00m01s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' kronosnet
```

Exit: 0.

```text
kronosnet-1.33-3.1.nor.it20261201off.riscv64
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
pkgconf 0:3.0.11-9.1.or.riscv64
nspr-devel 0:4.39.0-6.10.or.riscv64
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
… 21 output lines omitted here; the complete original log is linked below …
lzo 0:2.10-4.3.or.riscv64
kronosnet 0:1.33-3.1.nor.it20261201off.riscv64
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
nss 0:3.131.1-17.6.or.riscv64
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
python3 -c 'import ctypes; ctypes.CDLL("libknet.so.1"); print("libknet load OK")'
```

Exit: 0.

```text
libknet load OK
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/kronosnet/riscv64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/kronosnet-1.33-3.1.nor.it20261201on.riscv64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.3 MiB/s |  23.1 MiB |  00m01s
Repositories loaded.
Package             Arch    Version                     Repository        Size
Installing:
 kronosnet          riscv64 0:1.33-3.1.nor.it20261201on @commandline   1.5 MiB
Installing dependencies:
 libpkgconf8        riscv64 0:3.0.11-9.1.or             Base         102.4 KiB
 lzo                riscv64 0:2.10-4.3.or               Base         184.5 KiB
 nspr               riscv64 0:4.39.0-6.10.or            Base         280.3 KiB
 nspr-devel         riscv64 0:4.39.0-6.10.or            Base         547.8 KiB
 nss                riscv64 0:3.131.1-17.6.or           Base          30.1 MiB
 pkgconf            riscv64 0:3.0.11-9.1.or             Base         203.0 KiB
 pkgconf-m4         noarch  0:3.0.11-9.1.or             Base          14.3 KiB
 pkgconf-pkg-config riscv64 0:3.0.11-9.1.or             Base           1.3 KiB

Transaction Summary:
 Installing:         9 packages

Total size of inbound packages is 13 MiB. Need to download 12 MiB.
After this operation, 33 MiB extra will be used (install 33 MiB, remove 0 B).
[1/8] nspr-0:4.39.0-6.10.or.riscv64     100% |   3.8 MiB/s | 147.9 KiB |  00m00s
[2/8] nspr-devel-0:4.39.0-6.10.or.riscv 100% |   4.2 MiB/s | 121.5 KiB |  00m00s
[3/8] pkgconf-pkg-config-0:3.0.11-9.1.o 100% | 536.7 KiB/s |   9.1 KiB |  00m00s
[4/8] pkgconf-0:3.0.11-9.1.or.riscv64   100% |   5.1 MiB/s | 105.0 KiB |  00m00s
[5/8] pkgconf-m4-0:3.0.11-9.1.or.noarch 100% | 678.1 KiB/s |  14.2 KiB |  00m00s
[6/8] libpkgconf8-0:3.0.11-9.1.or.riscv 100% | 947.1 KiB/s |  58.7 KiB |  00m00s
[7/8] lzo-0:2.10-4.3.or.riscv64         100% | 332.9 KiB/s |  85.2 KiB |  00m00s
[8/8] nss-0:3.131.1-17.6.or.riscv64     100% |  15.2 MiB/s |  11.8 MiB |  00m01s
--------------------------------------------------------------------------------
[8/8] Total                             100% |  15.3 MiB/s |  12.3 MiB |  00m01s
Running transaction
[ 1/11] Verify package files            100% | 142.0   B/s |   9.0   B |  00m00s
[ 2/11] Prepare transaction             100% | 163.0   B/s |   9.0   B |  00m00s
[ 3/11] Installing nspr-0:4.39.0-6.10.o 100% |  17.2 MiB/s | 282.1 KiB |  00m00s
[ 4/11] Installing libpkgconf8-0:3.0.11 100% |   7.8 MiB/s | 103.5 KiB |  00m00s
[ 5/11] Installing pkgconf-0:3.0.11-9.1 100% |  11.3 MiB/s | 207.5 KiB |  00m00s
[ 6/11] Installing pkgconf-m4-0:3.0.11- 100% |   1.5 MiB/s |  15.1 KiB |  00m00s
[ 7/11] Installing pkgconf-pkg-config-0 100% | 199.9 KiB/s |   2.2 KiB |  00m00s
[ 8/11] Installing nspr-devel-0:4.39.0- 100% |  18.8 MiB/s | 558.1 KiB |  00m00s
[ 9/11] Installing nss-0:3.131.1-17.6.o 100% | 118.9 MiB/s |  30.2 MiB |  00m00s
[10/11] Installing lzo-0:2.10-4.3.or.ri 100% |  14.0 MiB/s | 186.7 KiB |  00m00s
[11/11] Installing kronosnet-0:1.33-3.1 100% |   2.4 MiB/s |   1.6 MiB |  00m01s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' kronosnet
```

Exit: 0.

```text
kronosnet-1.33-3.1.nor.it20261201on.riscv64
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
pkgconf 0:3.0.11-9.1.or.riscv64
nspr-devel 0:4.39.0-6.10.or.riscv64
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
… 21 output lines omitted here; the complete original log is linked below …
lzo 0:2.10-4.3.or.riscv64
libassuan 0:3.0.2-6.2.or.riscv64
fmt 0:12.1.0-7.10.or.riscv64
gmp 0:6.3.0-3.36.or.riscv64
bash 0:5.3.3-9.3.or.riscv64
bzip2 0:1.0.8-3.28.or.riscv64
zstd 0:1.5.7-5.5.or.riscv64
mpdecimal 0:4.0.1-5.2.or.riscv64
libsolv 0:0.7.37-10.19.or.riscv64
rpm-config-openruyi 0:20251216-41.1.or.noarch
kronosnet 0:1.33-3.1.nor.it20261201on.riscv64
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
nss 0:3.131.1-17.6.or.riscv64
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

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib64/kronosnet/tests/api_knet_addrtostr_test /usr/lib64/kronosnet/tests/api_knet_get_compress_list_test /usr/lib64/kronosnet/tests/api_knet_get_crypto_list_test /usr/lib64/kronosnet/tests/api_knet_get_transport_id_by_name_test /usr/lib64/kronosnet/tests/api_knet_get_transport_list_test /usr/lib64/kronosnet/tests/api_knet_get_transport_name_by_id_test /usr/lib64/kronosnet/tests/api_knet_handle_add_datafd_test /usr/lib64/kronosnet/tests/api_knet_handle_clear_stats_test /usr/lib64/kronosnet/tests/api_knet_handle_compress_test /usr/lib64/kronosnet/tests/api_knet_handle_crypto_rx_clear_traffic_test /usr/lib64/kronosnet/tests/api_knet_handle_crypto_set_config_test /usr/lib64/kronosnet/tests/api_knet_handle_crypto_test /usr/lib64/kronosnet/tests/api_knet_handle_crypto_use_config_test /usr/lib64/kronosnet/tests/api_knet_handle_enable_access_lists_test /usr/lib64/kronosnet/tests/api_knet_handle_enable_filter_test /usr/lib64/kronosnet/tests/api_knet_handle_enable_pmtud_notify_test /usr/lib64/kronosnet/tests/api_knet_handle_enable_sock_notify_test /usr/lib64/kronosnet/tests/api_knet_handle_free_test /usr/lib64/kronosnet/tests/api_knet_handle_get_channel_test /usr/lib64/kronosnet/tests/api_knet_handle_get_datafd_test /usr/lib64/kronosnet/tests/api_knet_handle_get_stats_test /usr/lib64/kronosnet/tests/api_knet_handle_get_transport_reconnect_interval_test /usr/lib64/kronosnet/tests/api_knet_handle_new_limit_test /usr/lib64/kronosnet/tests/api_knet_handle_new_test /usr/lib64/kronosnet/tests/api_knet_handle_pmtud_get_test /usr/lib64/kronosnet/tests/api_knet_handle_pmtud_getfreq_test /usr/lib64/kronosnet/tests/api_knet_handle_pmtud_set_test /usr/lib64/kronosnet/tests/api_knet_handle_pmtud_setfreq_test /usr/lib64/kronosnet/tests/api_knet_handle_remove_datafd_test /usr/lib64/kronosnet/tests/api_knet_handle_set_transport_reconnect_interval_test /usr/lib64/kronosnet/tests/api_knet_handle_setfwd_test /usr/lib64/kronosnet/tests/api_knet_handle_setprio_dscp_test /usr/lib64/kronosnet/tests/api_knet_host_add_test /usr/lib64/kronosnet/tests/api_knet_host_enable_status_change_notify_test /usr/lib64/kronosnet/tests/api_knet_host_get_host_list_test /usr/lib64/kronosnet/tests/api_knet_host_get_id_by_host_name_test /usr/lib64/kronosnet/tests/api_knet_host_get_name_by_host_id_test /usr/lib64/kronosnet/tests/api_knet_host_get_policy_test /usr/lib64/kronosnet/tests/api_knet_host_get_status_test /usr/lib64/kronosnet/tests/api_knet_host_remove_test /usr/lib64/kronosnet/tests/api_knet_host_set_name_test /usr/lib64/kronosnet/tests/api_knet_host_set_policy_test /usr/lib64/kronosnet/tests/api_knet_link_add_acl_test /usr/lib64/kronosnet/tests/api_knet_link_clear_acl_test /usr/lib64/kronosnet/tests/api_knet_link_clear_config_test /usr/lib64/kronosnet/tests/api_knet_link_get_config_test /usr/lib64/kronosnet/tests/api_knet_link_get_enable_test /usr/lib64/kronosnet/tests/api_knet_link_get_link_list_test /usr/lib64/kronosnet/tests/api_knet_link_get_ping_timers_test /usr/lib64/kronosnet/tests/api_knet_link_get_pong_count_test /usr/lib64/kronosnet/tests/api_knet_link_get_priority_test /usr/lib64/kronosnet/tests/api_knet_link_get_status_test /usr/lib64/kronosnet/tests/api_knet_link_insert_acl_test /usr/lib64/kronosnet/tests/api_knet_link_rm_acl_test /usr/lib64/kronosnet/tests/api_knet_link_set_config_test /usr/lib64/kronosnet/tests/api_knet_link_set_enable_test /usr/lib64/kronosnet/tests/api_knet_link_set_ping_timers_test /usr/lib64/kronosnet/tests/api_knet_link_set_pong_count_test /usr/lib64/kronosnet/tests/api_knet_link_set_priority_test /usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_id_test /usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_name_test /usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_test /usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_id_test /usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_name_test /usr/lib64/kronosnet/tests/api_knet_log_set_loglevel_test /usr/lib64/kronosnet/tests/api_knet_recv_test /usr/lib64/kronosnet/tests/api_knet_send_compress_test /usr/lib64/kronosnet/tests/api_knet_send_crypto_test /usr/lib64/kronosnet/tests/api_knet_send_loopback_test /usr/lib64/kronosnet/tests/api_knet_send_sync_test /usr/lib64/kronosnet/tests/api_knet_send_test /usr/lib64/kronosnet/tests/api_knet_strtoaddr_test /usr/lib64/kronosnet/tests/fun_acl_check_test /usr/lib64/kronosnet/tests/fun_config_crypto_test /usr/lib64/kronosnet/tests/fun_pmtud_crypto_test /usr/lib64/kronosnet/tests/int_links_acl_ip_test /usr/lib64/kronosnet/tests/int_timediff_test /usr/lib64/kronosnet/tests/knet_bench_test /usr/lib64/kronosnet/tests/pckt_test
```

Exit: 0.

```text
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
… 7 output lines omitted here; the complete original log is linked below …
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
```

#### rpm-verify

```sh
rpm -V kronosnet
```

Exit: 0.

```text

```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libknet.so.1"); print("libknet load OK")'
```

Exit: 0.

```text
libknet load OK
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib64/kronosnet/tests/api_knet_addrtostr_test /usr/lib64/kronosnet/tests/api_knet_get_compress_list_test /usr/lib64/kronosnet/tests/api_knet_get_crypto_list_test /usr/lib64/kronosnet/tests/api_knet_get_transport_id_by_name_test /usr/lib64/kronosnet/tests/api_knet_get_transport_list_test /usr/lib64/kronosnet/tests/api_knet_get_transport_name_by_id_test /usr/lib64/kronosnet/tests/api_knet_handle_add_datafd_test /usr/lib64/kronosnet/tests/api_knet_handle_clear_stats_test /usr/lib64/kronosnet/tests/api_knet_handle_compress_test /usr/lib64/kronosnet/tests/api_knet_handle_crypto_rx_clear_traffic_test /usr/lib64/kronosnet/tests/api_knet_handle_crypto_set_config_test /usr/lib64/kronosnet/tests/api_knet_handle_crypto_test /usr/lib64/kronosnet/tests/api_knet_handle_crypto_use_config_test /usr/lib64/kronosnet/tests/api_knet_handle_enable_access_lists_test /usr/lib64/kronosnet/tests/api_knet_handle_enable_filter_test /usr/lib64/kronosnet/tests/api_knet_handle_enable_pmtud_notify_test /usr/lib64/kronosnet/tests/api_knet_handle_enable_sock_notify_test /usr/lib64/kronosnet/tests/api_knet_handle_free_test /usr/lib64/kronosnet/tests/api_knet_handle_get_channel_test /usr/lib64/kronosnet/tests/api_knet_handle_get_datafd_test /usr/lib64/kronosnet/tests/api_knet_handle_get_stats_test /usr/lib64/kronosnet/tests/api_knet_handle_get_transport_reconnect_interval_test /usr/lib64/kronosnet/tests/api_knet_handle_new_limit_test /usr/lib64/kronosnet/tests/api_knet_handle_new_test /usr/lib64/kronosnet/tests/api_knet_handle_pmtud_get_test /usr/lib64/kronosnet/tests/api_knet_handle_pmtud_getfreq_test /usr/lib64/kronosnet/tests/api_knet_handle_pmtud_set_test /usr/lib64/kronosnet/tests/api_knet_handle_pmtud_setfreq_test /usr/lib64/kronosnet/tests/api_knet_handle_remove_datafd_test /usr/lib64/kronosnet/tests/api_knet_handle_set_transport_reconnect_interval_test /usr/lib64/kronosnet/tests/api_knet_handle_setfwd_test /usr/lib64/kronosnet/tests/api_knet_handle_setprio_dscp_test /usr/lib64/kronosnet/tests/api_knet_host_add_test /usr/lib64/kronosnet/tests/api_knet_host_enable_status_change_notify_test /usr/lib64/kronosnet/tests/api_knet_host_get_host_list_test /usr/lib64/kronosnet/tests/api_knet_host_get_id_by_host_name_test /usr/lib64/kronosnet/tests/api_knet_host_get_name_by_host_id_test /usr/lib64/kronosnet/tests/api_knet_host_get_policy_test /usr/lib64/kronosnet/tests/api_knet_host_get_status_test /usr/lib64/kronosnet/tests/api_knet_host_remove_test /usr/lib64/kronosnet/tests/api_knet_host_set_name_test /usr/lib64/kronosnet/tests/api_knet_host_set_policy_test /usr/lib64/kronosnet/tests/api_knet_link_add_acl_test /usr/lib64/kronosnet/tests/api_knet_link_clear_acl_test /usr/lib64/kronosnet/tests/api_knet_link_clear_config_test /usr/lib64/kronosnet/tests/api_knet_link_get_config_test /usr/lib64/kronosnet/tests/api_knet_link_get_enable_test /usr/lib64/kronosnet/tests/api_knet_link_get_link_list_test /usr/lib64/kronosnet/tests/api_knet_link_get_ping_timers_test /usr/lib64/kronosnet/tests/api_knet_link_get_pong_count_test /usr/lib64/kronosnet/tests/api_knet_link_get_priority_test /usr/lib64/kronosnet/tests/api_knet_link_get_status_test /usr/lib64/kronosnet/tests/api_knet_link_insert_acl_test /usr/lib64/kronosnet/tests/api_knet_link_rm_acl_test /usr/lib64/kronosnet/tests/api_knet_link_set_config_test /usr/lib64/kronosnet/tests/api_knet_link_set_enable_test /usr/lib64/kronosnet/tests/api_knet_link_set_ping_timers_test /usr/lib64/kronosnet/tests/api_knet_link_set_pong_count_test /usr/lib64/kronosnet/tests/api_knet_link_set_priority_test /usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_id_test /usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_name_test /usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_test /usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_id_test /usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_name_test /usr/lib64/kronosnet/tests/api_knet_log_set_loglevel_test /usr/lib64/kronosnet/tests/api_knet_recv_test /usr/lib64/kronosnet/tests/api_knet_send_compress_test /usr/lib64/kronosnet/tests/api_knet_send_crypto_test /usr/lib64/kronosnet/tests/api_knet_send_loopback_test /usr/lib64/kronosnet/tests/api_knet_send_sync_test /usr/lib64/kronosnet/tests/api_knet_send_test /usr/lib64/kronosnet/tests/api_knet_strtoaddr_test /usr/lib64/kronosnet/tests/fun_acl_check_test /usr/lib64/kronosnet/tests/fun_config_crypto_test /usr/lib64/kronosnet/tests/fun_pmtud_crypto_test /usr/lib64/kronosnet/tests/int_links_acl_ip_test /usr/lib64/kronosnet/tests/int_timediff_test /usr/lib64/kronosnet/tests/knet_bench_test /usr/lib64/kronosnet/tests/pckt_test
```

Exit: 0.

```text
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
… 7 output lines omitted here; the complete original log is linked below …
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
kronosnet
```

#### inventory-rpm-integrity

```sh
rpm -V kronosnet
```

Exit: 0.

```text

```

#### entry-00000

```sh
/usr/lib64/kronosnet/tests/api_knet_addrtostr_test
```

Exit: 0.

```text
Checking knet_addrtostr with invalid ss
Checking knet_addrtostr with invalid sslen
Checking knet_addrtostr with invalid addr_str
Checking knet_addrtostr with invalid port_str
Checking knet_addrtostr with valid data (192.168.0.1:50000)
Checking knet_addrtostr with valid data ([fd00::1]:50000)
```

#### entry-00001

```sh
/usr/lib64/kronosnet/tests/api_knet_get_compress_list_test
```

Exit: 0.

```text
Test knet_get_compress_list with no entries_list
Test knet_get_compress_list with no compress_list (get number of entries)
Test knet_get_compress_list with valid data
Detected compress: zlib
Detected compress: lz4
Detected compress: lz4hc
Detected compress: lzo2
Detected compress: lzma
Detected compress: bzip2
Detected compress: zstd
```

#### entry-00002

```sh
/usr/lib64/kronosnet/tests/api_knet_get_crypto_list_test
```

Exit: 0.

```text
Test knet_handle_get_crypto_list with no entries_list
Test knet_get_crypto_list with no crypto_list (get number of entries)
Test knet_get_crypto_list with valid data
Detected crypto: nss
Detected crypto: openssl
```

#### entry-00003

```sh
/usr/lib64/kronosnet/tests/api_knet_get_transport_id_by_name_test
```

Exit: 0.

```text
Test knet_get_transport_id_by_name with no name
Test knet_get_transport_id_by_name with incorrect name
Test knet_get_transport_id_by_name with correct values
```

#### entry-00004

```sh
/usr/lib64/kronosnet/tests/api_knet_get_transport_list_test
```

Exit: 0.

```text
Test knet_get_transport_list with no entries_list
Test knet_get_transport_list with no transport_list (get number of entries)
Test knet_get_transport_list with valid data
Detected transport: LOOPBACK id: 0 properties: 0
Detected transport: UDP id: 1 properties: 0
Detected transport: SCTP id: 2 properties: 0
```

#### entry-00005

```sh
/usr/lib64/kronosnet/tests/api_knet_get_transport_name_by_id_test
```

Exit: 0.

```text
Test knet_get_transport_name_by_id with incorrect transport
Test knet_get_transport_name_by_id with correct values
```

#### entry-00006

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_add_datafd_test
```

Exit: 0.

```text
Test knet_handle_add_datafd incorrect knet_h
knet_handle_new at 0x3f93f76010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 57 output lines omitted here; the complete original log is linked below …
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00007

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_clear_stats_test
```

Exit: 0.

```text
Test knet_handle_clear_stats incorrect knet_h
knet_handle_new at 0x3f92da2010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 19 output lines omitted here; the complete original log is linked below …
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(link_status))
Test knet_clear_stats (link)
FOE: knet_handle_clear_stats(knet_h1, KNET_CLEARSTATS_HANDLE_AND_LINK)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(link_status))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00008

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_compress_test
```

Exit: 0.

```text
Test knet_handle_compress incorrect knet_h
knet_handle_new at 0x3f96c23010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 12 output lines omitted here; the complete original log is linked below …
[knet]: [info] common: compress_bzip2.so has been loaded from /usr/lib64/kronosnet/compress_bzip2.so
[knet]: [ERROR] bzip2comp: bzip2 compress unknown error -2
[knet]: [ERROR] compress: Unable to compress test buffer. Please check your compression settings: Invalid argument
Test knet_handle_compress with zlib compress and not effective compression level (0)
FOE: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/0/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [info] common: compress_zlib.so has been loaded from /usr/lib64/kronosnet/compress_zlib.so
[knet]: [WARNING] compress: Requested compression level (0) did not generate any compressed data (source: 65562 destination: 65578)
[knet]: [WARNING] compress: Requested compression level (0) did not work, switching to default (-1)
Test knet_handle_compress with zlib compress and negative level (-2)
FOS: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/-2/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [ERROR] zlibcomp: zlib compress stream error
[knet]: [ERROR] compress: Unable to compress test buffer. Please check your compression settings: Invalid argument
Test knet_handle_compress with zlib compress and excessive compress level
FOS: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/10/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [ERROR] zlibcomp: zlib compress stream error
[knet]: [ERROR] compress: Unable to compress test buffer. Please check your compression settings: Invalid argument
Test knet_handle_compress with zlib compress and excessive compress threshold
FOS: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/1/65537]
[knet]: [ERROR] compress: compress threshold cannot be higher than KNET_MAX_PACKET_SIZE (65536).
Test knet_handle_compress with zlib compress model normal compress level and threshold
FOE: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/1/64]
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00009

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_rx_clear_traffic_test
```

Exit: 0.

```text
Test knet_handle_crypto_rx_clear_traffic incorrect knet_h
knet_handle_new at 0x3f983b6010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_crypto_rx_clear_traffic with invalid value
FOS: knet_handle_crypto_rx_clear_traffic(knet_h1, 2)
Test knet_handle_crypto_rx_clear_traffic with valid value KNET_CRYPTO_RX_ALLOW_CLEAR_TRAFFIC
FOE: knet_handle_crypto_rx_clear_traffic(knet_h1, KNET_CRYPTO_RX_ALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
Test knet_handle_crypto_rx_clear_traffic with valid value KNET_CRYPTO_RX_DISALLOW_CLEAR_TRAFFIC
FOE: knet_handle_crypto_rx_clear_traffic(knet_h1, KNET_CRYPTO_RX_DISALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00010

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_set_config_test
```

Exit: 0.

```text
Test knet_handle_crypto_set_config incorrect knet_h
knet_handle_new at 0x3facc53010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 150 output lines omitted here; the complete original log is linked below …
[knet]: [ERROR] opensslcrypto: unknown crypto cipher type requested
Test knet_handle_crypto_set_config with openssl/aes128/none and normal key
FOS: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/none]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/none]
[knet]: [ERROR] opensslcrypto: crypto communication requires hash specified
Test knet_handle_crypto_set_config with openssl/aes128/sha1 and key where (key_len % wrap_key_block_size != 0)
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_set_config second with openssl/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_set_config second config BUSY test
FOE: knet_handle_crypto_use_config(knet_h1, 2)
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
FOS: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
FOE: knet_handle_crypto_use_config(knet_h1, 0)
[knet]: [debug] crypto: PMTUd has been reset to default
Shutdown crypto
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: crypto config 2 is not enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00011

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_test
```

Exit: 0.

```text
Test knet_handle_crypto incorrect knet_h
knet_handle_new at 0x3f856fd010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 154 output lines omitted here; the complete original log is linked below …
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
Test knet_handle_crypto reconfig with openssl/aes129/sha1 and normal key
FOS: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes129/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes129/sha1]
[knet]: [ERROR] opensslcrypto: unknown crypto cipher type requested
Test knet_handle_crypto with openssl/aes128/none and normal key
FOS: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/none]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/none]
[knet]: [ERROR] opensslcrypto: crypto communication requires hash specified
Test knet_handle_crypto with openssl/aes128/sha1 and key where (key_len % wrap_key_block_size != 0)
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
Shutdown crypto
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: crypto config 1 is not enabled
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00012

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_use_config_test
```

Exit: 0.

```text
Test knet_handle_crypto_use_config incorrect knet_h
knet_handle_new at 0x3f95ac6010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 80 output lines omitted here; the complete original log is linked below …
FOS: knet_handle_crypto_use_config(knet_h1, 2)
Test knet_handle_crypto_set_config with openssl/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [info] common: crypto_openssl.so has been loaded from /usr/lib64/kronosnet/crypto_openssl.so
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_use_config with un-initialized cfg (part 2)
FOS: knet_handle_crypto_use_config(knet_h1, 2)
FOE: knet_handle_crypto_use_config(knet_h1, 1)
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
Test knet_handle_crypto_set_config for second config with openssl/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_use_config with valid data
FOE: knet_handle_crypto_use_config(knet_h1, 2)
[knet]: [debug] crypto: PMTUd has been reset to default
Shutdown crypto
Test knet_handle_crypto_use_config with valid data
FOE: knet_handle_crypto_use_config(knet_h1, 0)
[knet]: [debug] crypto: PMTUd has been reset to default
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: crypto config 2 is not enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00013

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_access_lists_test
```

Exit: 0.

```text
Test knet_handle_enable_access_lists with invalid knet_h
Test knet_handle_enable_access_lists with invalid param (2) 
knet_handle_new at 0x3f7c8f0010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
FOS: knet_handle_enable_access_lists(knet_h1, 2)
Test knet_handle_enable_access_lists with valid param (1) 
FOE: knet_handle_enable_access_lists(knet_h1, 1)
[knet]: [debug] handle: Links access lists are enabled
Test knet_handle_enable_access_lists with valid param (0) 
FOE: knet_handle_enable_access_lists(knet_h1, 0)
[knet]: [debug] handle: Links access lists are disabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00014

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_filter_test
```

Exit: 0.

```text
Test knet_handle_enable_filter incorrect knet_h
knet_handle_new at 0x3fb8c91010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_enable_filter with no private_data
FOE: knet_handle_enable_filter(knet_h1, NULL, dhost_filter)
[knet]: [debug] handle: dst_host_filter_fn enabled
Test knet_handle_enable_filter with private_data
FOE: knet_handle_enable_filter(knet_h1, &private_data, NULL)
[knet]: [debug] handle: dst_host_filter_fn disabled
Test knet_handle_enable_filter with no dhost_filter fn
FOE: knet_handle_enable_filter(knet_h1, NULL, NULL)
[knet]: [debug] handle: dst_host_filter_fn disabled
Test knet_handle_enable_filter with dhost_filter fn
FOE: knet_handle_enable_filter(knet_h1, NULL, dhost_filter)
[knet]: [debug] handle: dst_host_filter_fn enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00015

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_pmtud_notify_test
```

Exit: 0.

```text
Test knet_handle_enable_pmtud_notify incorrect knet_h
knet_handle_new at 0x3fac8ae010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_enable_pmtud_notify with no private_data
FOE: knet_handle_enable_pmtud_notify(knet_h1, NULL, pmtud_notify)
[knet]: [debug] handle: pmtud_notify_fn enabled
Test knet_handle_enable_pmtud_notify with private_data
FOE: knet_handle_enable_pmtud_notify(knet_h1, &private_data, NULL)
[knet]: [debug] handle: pmtud_notify_fn disabled
Test knet_handle_enable_pmtud_notify with no pmtud_notify fn
FOE: knet_handle_enable_pmtud_notify(knet_h1, NULL, NULL)
[knet]: [debug] handle: pmtud_notify_fn disabled
Test knet_handle_enable_pmtud_notify with pmtud_notify fn
FOE: knet_handle_enable_pmtud_notify(knet_h1, NULL, pmtud_notify)
[knet]: [debug] handle: pmtud_notify_fn enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00016

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_sock_notify_test
```

Exit: 0.

```text
Test knet_handle_enable_sock_notify incorrect knet_h
knet_handle_new at 0x3fa98b5010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_enable_sock_notify with no private_data
FOE: knet_handle_enable_sock_notify(knet_h1, NULL, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
Test knet_handle_enable_sock_notify with private_data
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
Test knet_handle_enable_sock_notify with no sock_notify fn
FOS: knet_handle_enable_sock_notify(knet_h1, NULL, NULL)
Test knet_handle_enable_sock_notify with sock_notify fn
FOE: knet_handle_enable_sock_notify(knet_h1, NULL, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00017

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_free_test
```

Exit: 0.

```text
knet_handle_setfwd failed: Invalid argument
Cannot get knet node list for shutdown: Invalid argument
Test knet_handle_free with invalid knet_h (part 1)
knet_handle_new at 0x3f989c6010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_free with one host configured
FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_remove(knet_h1, 1)
[knet]: [ERROR] handle: Unable to free handle: host(s) or listener(s) are still active: Device or resource busy
Test knet_handle_free with invalid knet_h (part 2)
FOS: knet_handle_free(knet_h1 + 1)
FOE: knet_handle_free(knet_h1)
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00018

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_channel_test
```

Exit: 0.

```text
Test knet_handle_get_channel incorrect knet_h
knet_handle_new at 0x3f89d84010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_get_channel with invalid datafd
FOS: knet_handle_get_channel(knet_h1, datafd, &channel)
Test knet_handle_get_channel with invalid channel
FOS: knet_handle_get_channel(knet_h1, datafd, NULL)
Test knet_handle_get_channel with unconfigured datafd/channel
FOS: knet_handle_get_channel(knet_h1, datafd, &channel)
Test knet_handle_get_channel with valid datafd
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &old_channel)
FOE: knet_handle_get_channel(knet_h1, datafd, &channel)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00019

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_datafd_test
```

Exit: 0.

```text
Test knet_handle_get_datafd incorrect knet_h
knet_handle_new at 0x3fb8d3f010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_get_datafd with invalid channel (< 0)
FOS: knet_handle_get_datafd(knet_h1, channel, &datafd)
Test knet_handle_get_datafd with invalid channel (KNET_DATAFD_MAX)
FOS: knet_handle_get_datafd(knet_h1, channel, &datafd)
Test knet_handle_get_datafd with unconfigured datafd/channel
FOS: knet_handle_get_datafd(knet_h1, channel, &datafd)
Test knet_handle_get_datafd with valid datafd
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &old_datafd, &channel)
FOE: knet_handle_get_datafd(knet_h1, channel, &datafd)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00020

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_stats_test
```

Exit: 0.

```text
Test knet_handle_get_stats incorrect knet_h
knet_handle_new at 0x3f9a21d010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_get_stats with NULL structure pointer
FOS: knet_handle_get_stats(knet_h1, NULL, 0)
Test knet_handle_get_stats with small structure size
FOE: knet_handle_get_stats(knet_h1, (struct knet_handle_stats *)test_byte_array, sizeof(size_t))
Test knet_handle_get_stats with valid input
FOE: knet_handle_get_stats(knet_h1, &stats, sizeof(struct knet_handle_stats))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00021

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_transport_reconnect_interval_test
```

Exit: 0.

```text
Test knet_handle_get_transport_reconnect_interval with incorrect knet_h
knet_handle_new at 0x3f80ac8010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_get_transport_reconnect_interval with incorrect msecs
FOS: knet_handle_get_transport_reconnect_interval(knet_h1, NULL)
Test knet_handle_get_transport_reconnect_interval with correct values
FOE: knet_handle_get_transport_reconnect_interval(knet_h1, &msecs)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00022

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_new_limit_test
```

Exit: 0.

```text
Allocating 0
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Allocating 1
… 9670 output lines omitted here; the complete original log is linked below …
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
Freeing 252
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
Freeing 253
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
Freeing 254
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00023

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_new_test
```

Exit: 0.

```text
Test knet_handle_new hostid 1, no logging
Test knet_handle_new hostid -1, no logging
Test knet_handle_new hostid 1, incorrect log_fd (-1)
Test knet_handle_new hostid 1, incorrect log_fd (max_fd + 1)
Test knet_handle_new hostid 1, proper log_fd, invalid log level (DEBUG + 1)
Test knet_handle_new hostid 1, proper log_fd, proper log level (DEBUG)
knet_handle_new at 0x3fb7d2a010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00024

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_get_test
```

Exit: 0.

```text
Test knet_handle_pmtud_get incorrect knet_h
knet_handle_new at 0x3f7f11b010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_pmtud_get with no data_mtu
FOS: knet_handle_pmtud_get(knet_h1, NULL)
FOE: knet_handle_pmtud_get(knet_h1, &data_mtu)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00025

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_getfreq_test
```

Exit: 0.

```text
Test knet_handle_pmtud_getfreq incorrect knet_h
knet_handle_new at 0x3f92c1f010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_pmtud_getfreq with no interval
FOS: knet_handle_pmtud_getfreq(knet_h1, NULL)
FOE: knet_handle_pmtud_getfreq(knet_h1, &interval)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00026

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_set_test
```

Exit: 0.

```text
Test knet_handle_pmtud_set incorrect knet_h
knet_handle_new at 0x3fb6bfc010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 27 output lines omitted here; the complete original log is linked below …
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: knet_handle_pmtud_get(knet_h1, &data_mtu)
Test knet_handle_pmtud_set with iface_mtu 65471
FOE: knet_handle_pmtud_set(knet_h1, iface_mtu)
[knet]: [info] pmtud: MTU manually set to: 65471
[knet]: [debug] pmtud: Notifying PMTUd to rerun
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [info] pmtud: Global data MTU changed to: 65417
Test knet_handle_pmtud_set with iface_mtu 0
FOE: knet_handle_pmtud_set(knet_h1, 0)
[knet]: [info] pmtud: MTU manually set to: 0
[knet]: [debug] pmtud: Notifying PMTUd to rerun
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 65417 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00027

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_setfreq_test
```

Exit: 0.

```text
Test knet_handle_pmtud_setfreq incorrect knet_h
knet_handle_new at 0x3fb62df010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_pmtud_setfreq with 0 (incorrect)
FOS: knet_handle_pmtud_setfreq(knet_h1, 0)
Test knet_handle_pmtud_setfreq with 86401 (incorrect)
FOS: knet_handle_pmtud_setfreq(knet_h1, 86401)
Test knet_handle_pmtud_setfreq with 1 (correct)
FOE: knet_handle_pmtud_setfreq(knet_h1, 1)
[knet]: [debug] handle: PMTUd interval set to: 1 seconds
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00028

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_remove_datafd_test
```

Exit: 0.

```text
Test knet_handle_remove_datafd incorrect knet_h
knet_handle_new at 0x3fbbd6f010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_remove_datafd with no datafd
FOS: knet_handle_remove_datafd(knet_h1, datafd)
Test knet_handle_remove_datafd with invalid datafd
FOS: knet_handle_remove_datafd(knet_h1, datafd)
Test knet_handle_remove_datafd with valid datafd
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_handle_remove_datafd(knet_h1, datafd)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00029

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_set_transport_reconnect_interval_test
```

Exit: 0.

```text
Test knet_handle_set_transport_reconnect_interval with incorrect knet_h
knet_handle_new at 0x3fb7a23010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_set_transport_reconnect_interval with incorrect msecs
FOS: knet_handle_set_transport_reconnect_interval(knet_h1, 0)
Test knet_handle_set_transport_reconnect_interval with correct values
FOE: knet_handle_set_transport_reconnect_interval(knet_h1, 2000)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00030

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_setfwd_test
```

Exit: 0.

```text
Test knet_handle_setfwd with invalid knet_h
Test knet_handle_setfwd with invalid param (2) 
knet_handle_new at 0x3f7e792010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
FOS: knet_handle_setfwd(knet_h1, 2)
Test knet_handle_setfwd with valid param (1) 
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
Test knet_handle_setfwd with valid param (0) 
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00031

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_setprio_dscp_test
```

Exit: 0.

```text
Test knet_handle_setprio_dscp incorrect knet_h
knet_handle_new at 0x3f94a70010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_setprio_dscp with 100 (incorrect)
FOS: knet_handle_setprio_dscp(knet_h1, 100)
Test knet_handle_setprio_dscp with 40 (correct)
FOE: knet_handle_setprio_dscp(knet_h1, 40)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00032

```sh
/usr/lib64/kronosnet/tests/api_knet_host_add_test
```

Exit: 0.

```text
Test knet_host_add incorrect knet_h
knet_handle_new at 0x3f8d90c010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_add with hostid 1
FOE: knet_host_add(knet_h1, 1)
Test verify host_id 1 is in the host list
FOE: knet_host_get_host_list(knet_h1, host_ids, &host_ids_entries)
Test knet_host_add adding host 1 again
FOS: knet_host_add(knet_h1, 1)
[knet]: [ERROR] host: Unable to add host 1: File exists
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00033

```sh
/usr/lib64/kronosnet/tests/api_knet_host_enable_status_change_notify_test
```

Exit: 0.

```text
Test knet_host_enable_status_change_notify incorrect knet_h
knet_handle_new at 0x3f8daf8010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_enable_status_change_notify with no private_data
FOE: knet_host_enable_status_change_notify(knet_h1, NULL, host_notify)
[knet]: [debug] host: host_status_change_notify_fn enabled
Test knet_host_enable_status_change_notify with private_data
FOE: knet_host_enable_status_change_notify(knet_h1, &private_data, NULL)
[knet]: [debug] host: host_status_change_notify_fn disabled
Test knet_host_enable_status_change_notify with no host_notify fn
FOE: knet_host_enable_status_change_notify(knet_h1, NULL, NULL)
[knet]: [debug] host: host_status_change_notify_fn disabled
Test knet_host_enable_status_change_notify with host_notify fn
FOE: knet_host_enable_status_change_notify(knet_h1, NULL, host_notify)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00034

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_host_list_test
```

Exit: 0.

```text
Test knet_host_get_host_list incorrect knet_h
knet_handle_new at 0x3f81859010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_get_host_list incorrect host_ids
FOS: knet_host_get_host_list(knet_h1, NULL, &host_ids_entries)
Test knet_host_get_host_list incorrect host_ids_entries
FOS: knet_host_get_host_list(knet_h1, host_ids, NULL)
Test knet_host_get_host_list with one host
FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_get_host_list(knet_h1, host_ids, &host_ids_entries)
Test knet_host_get_host_list with zero hosts
FOE: knet_host_remove(knet_h1, 1)
FOE: knet_host_get_host_list(knet_h1, host_ids, &host_ids_entries)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00035

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_id_by_host_name_test
```

Exit: 0.

```text
Test knet_host_get_id_by_host_name incorrect knet_h
knet_handle_new at 0x3f9c8ae010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_get_id_by_host_name with incorrect name 1
FOS: knet_host_get_id_by_host_name(knet_h1, NULL, &host_id)
Test knet_host_get_id_by_host_name with incorrect host_id
FOS: knet_host_get_id_by_host_name(knet_h1, "1", NULL)
Test knet_host_get_id_by_host_name with incorrect values for name
FOE: knet_host_add(knet_h1, 1)
FOS: knet_host_get_id_by_host_name(knet_h1, "test", &host_id)
Test knet_host_get_id_by_host_name with correct values
FOE: knet_host_get_id_by_host_name(knet_h1, "1", &host_id)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00036

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_name_by_host_id_test
```

Exit: 0.

```text
Test knet_host_get_name_by_host_id incorrect knet_h
knet_handle_new at 0x3fb40cf010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_get_name_by_host_id with incorrect hostid 1
FOS: knet_host_get_name_by_host_id(knet_h1, 1, name)
[knet]: [debug] host: Host 1 not found
Test knet_host_get_name_by_host_id with incorrect name
FOS: knet_host_get_name_by_host_id(knet_h1, 1, NULL)
Test knet_host_get_name_by_host_id with correct values for hostid 1: FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_get_name_by_host_id(knet_h1, 1, name)
1
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00037

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_policy_test
```

Exit: 0.

```text
Test knet_host_get_policy incorrect knet_h
knet_handle_new at 0x3f7f86f010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_get_policy incorrect host_id
FOS: knet_host_get_policy(knet_h1, 1, &policy)
[knet]: [ERROR] host: Unable to get name for host 1: Invalid argument
Test knet_host_get_policy incorrect policy
FOS: knet_host_get_policy(knet_h1, 1, NULL)
Test knet_host_get_policy correct policy
FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_set_policy(knet_h1, 1, KNET_LINK_POLICY_RR)
[knet]: [debug] host: Host 1 has new switching policy: 2
FOE: knet_host_get_policy(knet_h1, 1, &policy)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [info] host: host: 1 has 0 active links
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00038

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_status_test
```

Exit: 0.

```text
Test knet_host_get_status incorrect knet_h
knet_handle_new at 0x3f88e83010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_get_status with unconfigured host_id
FOS: knet_host_get_status(knet_h1, 1, &status)
[knet]: [ERROR] host: Unable to find host 1: Invalid argument
Test knet_host_get_status with incorrect status
FOE: knet_host_add(knet_h1, 1)
FOS: knet_host_get_status(knet_h1, 1, NULL)
Test knet_host_get_status with correct values
FOE: knet_host_get_status(knet_h1, 1, &status)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00039

```sh
/usr/lib64/kronosnet/tests/api_knet_host_remove_test
```

Exit: 0.

```text
Test knet_host_add incorrect knet_h
knet_handle_new at 0x3f9042f010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 1 output lines omitted here; the complete original log is linked below …
FOS: knet_host_remove(knet_h1, 1)
[knet]: [ERROR] host: Unable to remove host 1: Invalid argument
FOE: knet_host_add(knet_h1, 1)
Test knet_host_remove with configured host_id and links
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_link_set_enable(knet_h1, 1, 0, 0)
[knet]: [ERROR] host: Unable to remove host 1, links are still configured: Device or resource busy
[knet]: [debug] link: host: 1 link: 0 is disabled
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_host_remove with configured host_id (no links)
FOE: knet_host_remove(knet_h1, 1)
FOE: knet_host_get_host_list(knet_h1, host_ids, &host_ids_entries)
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00040

```sh
/usr/lib64/kronosnet/tests/api_knet_host_set_name_test
```

Exit: 0.

```text
Test knet_host_set_name incorrect knet_h
knet_handle_new at 0x3f9a9d3010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_set_name with incorrect hostid 1
FOS: knet_host_set_name(knet_h1, 2, "test")
[knet]: [ERROR] host: Unable to find host 2 to set name: Invalid argument
Test knet_host_set_name with correct values
FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_set_name(knet_h1, 1, "test")
Test knet_host_set_name with correct values (name change)
FOE: knet_host_set_name(knet_h1, 1, "tes")
Test knet_host_set_name with NULL name
FOS: knet_host_set_name(knet_h1, 1, NULL)
[knet]: [ERROR] host: Unable to set name for host 1: Invalid argument
Test knet_host_set_name with duplicate name
FOE: knet_host_add(knet_h1, 2)
[knet]: [ERROR] host: Duplicated name found on host_id 1
Test knet_host_set_name with (too) long name
[knet]: [ERROR] host: Requested name for host 1 is too long: Invalid argument
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00041

```sh
/usr/lib64/kronosnet/tests/api_knet_host_set_policy_test
```

Exit: 0.

```text
Test knet_host_set_policy incorrect knet_h
knet_handle_new at 0x3fac3b7010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_set_policy incorrect host_id
FOS: knet_host_set_policy(knet_h1, 1, KNET_LINK_POLICY_PASSIVE)
[knet]: [ERROR] host: Unable to set name for host 1: Invalid argument
Test knet_host_set_policy incorrect policy
FOS: knet_host_set_policy(knet_h1, 1, KNET_LINK_POLICY_RR + 1)
Test knet_host_set_policy correct policy
FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_set_policy(knet_h1, 1, KNET_LINK_POLICY_RR)
[knet]: [debug] host: Host 1 has new switching policy: 2
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [info] host: host: 1 has 0 active links
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00042

```sh
/usr/lib64/kronosnet/tests/api_knet_link_add_acl_test
```

Exit: 0.

```text
Using port 3167
Using port 3167
Test knet_link_add_acl incorrect knet_h
knet_handle_new at 0x3f91a1c010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
… 22 output lines omitted here; the complete original log is linked below …
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOS: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [ERROR] link: host 1 link 0 is a point to point connection: Invalid argument
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_link_add_acl with dynamic link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00043

```sh
/usr/lib64/kronosnet/tests/api_knet_link_clear_acl_test
```

Exit: 0.

```text
Test knet_link_clear_acl incorrect knet_h
knet_handle_new at 0x3f83c4e010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 11 output lines omitted here; the complete original log is linked below …
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOS: knet_link_clear_acl(knet_h1, 1, 0)
[knet]: [ERROR] link: host 1 link 0 is a point to point connection: Invalid argument
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_link_clear_acl with dynamic link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
FOE: knet_link_clear_acl(knet_h1, 1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00044

```sh
/usr/lib64/kronosnet/tests/api_knet_link_clear_config_test
```

Exit: 0.

```text
Test knet_link_clear_config incorrect knet_h
knet_handle_new at 0x3f9ee58010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 1 output lines omitted here; the complete original log is linked below …
FOS: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_clear_config with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_clear_config(knet_h1, 1, KNET_MAX_LINK)
Test knet_link_clear_config with unconfigured linkid
FOS: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [ERROR] link: Host 1 link 0 is not configured: Invalid argument
Test knet_link_clear_config with enabled linkid
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOS: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [ERROR] link: Host 1 link 0 is currently in use: Device or resource busy
Test knet_link_clear_config with correct data
FOE: knet_link_set_enable(knet_h1, 1, 0, 0)
[knet]: [debug] link: host: 1 link: 0 is disabled
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00045

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_config_test
```

Exit: 0.

```text
Test knet_link_get_config incorrect knet_h
knet_handle_new at 0x3fb0413010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 23 output lines omitted here; the complete original log is linked below …
Test knet_link_get_config with correct parameters for static link
FOE: knet_link_get_config(knet_h1, 1, 0, &transport, &get_src, &get_dst, &dynamic, &flags)
Test knet_link_get_config with correct parameters for dynamic link
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_config(knet_h1, 1, 0, &transport, &get_src, &get_dst, &dynamic, &flags)
Test knet_link_get_config NULL transport ptr
FOS: knet_link_get_config(knet_h1, 1, 0, NULL, &get_src, &get_dst, &dynamic, &flags)
Test knet_link_get_config with flags
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, KNET_LINK_FLAG_TRAFFICHIPRIO, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: TC_PRIO_INTERACTIVE enabled on socket: 16
[knet]: [debug] transport: IPTOS_LOWDELAY enabled on socket: 16
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_config(knet_h1, 1, 0, &transport, &get_src, &get_dst, &dynamic, &flags)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00046

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_enable_test
```

Exit: 0.

```text
Test knet_link_get_enable incorrect knet_h
knet_handle_new at 0x3fab035010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 1 output lines omitted here; the complete original log is linked below …
FOS: knet_link_get_enable(knet_h1, 1, 0, &enabled)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_enable with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_enable(knet_h1, 1, KNET_MAX_LINK, &enabled)
Test knet_link_get_enable with unconfigured link
FOS: knet_link_get_enable(knet_h1, 1, 0, &enabled)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_enable without enabled
FOS: knet_link_get_enable(knet_h1, 1, 0, NULL)
Test knet_link_get_enable with disabled link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_enable(knet_h1, 1, 0, &enabled)
Test knet_link_get_enable with enabled link
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_link_get_enable(knet_h1, 1, 0, &enabled)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00047

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_link_list_test
```

Exit: 0.

```text
Test knet_link_get_link_list incorrect knet_h
knet_handle_new at 0x3f7d903010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_get_link_list with unconfigured host_id
FOS: knet_link_get_link_list(knet_h1, 1, link_ids, &link_ids_entries)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_link_list with incorrect link_id
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_link_list(knet_h1, 1, NULL, &link_ids_entries)
Test knet_link_get_link_list with incorrect link_ids_entries
FOS: knet_link_get_link_list(knet_h1, 1, link_ids, NULL)
Test knet_link_get_link_list with no links
FOE: knet_link_get_link_list(knet_h1, 1, link_ids, &link_ids_entries)
Test knet_link_get_link_list with 1 link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_link_list(knet_h1, 1, link_ids, &link_ids_entries)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00048

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_ping_timers_test
```

Exit: 0.

```text
Test knet_link_get_ping_timers incorrect knet_h
knet_handle_new at 0x3f9b7e4010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_get_ping_timers with unconfigured host_id
FOS: knet_link_get_ping_timers(knet_h1, 1, 0, &interval, &timeout, &precision)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_ping_timers with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_ping_timers(knet_h1, 1, KNET_MAX_LINK, &interval, &timeout, &precision)
Test knet_link_get_ping_timers with incorrect interval
FOS: knet_link_get_ping_timers(knet_h1, 1, 0, NULL, &timeout, &precision)
Test knet_link_get_ping_timers with incorrect timeout
FOS: knet_link_get_ping_timers(knet_h1, 1, 0, &interval, NULL, &precision)
Test knet_link_get_ping_timers with incorrect interval
FOS: knet_link_get_ping_timers(knet_h1, 1, 0, &interval, &timeout, NULL)
Test knet_link_get_ping_timers with unconfigured link
FOS: knet_link_get_ping_timers(knet_h1, 1, 0, &interval, &timeout, &precision)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_ping_timers with correct values
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_ping_timers(knet_h1, 1, 0, &interval, &timeout, &precision)
DEFAULT: int: 1000 timeout: 2000 prec: 2048
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00049

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_pong_count_test
```

Exit: 0.

```text
Test knet_link_get_pong_count incorrect knet_h
knet_handle_new at 0x3faa1aa010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 2 output lines omitted here; the complete original log is linked below …
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_pong_count with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_pong_count(knet_h1, 1, KNET_MAX_LINK, &pong_count)
Test knet_link_get_pong_count with incorrect pong count
FOS: knet_link_get_pong_count(knet_h1, 1, 0, NULL)
Test knet_link_get_pong_count with unconfigured link
FOS: knet_link_get_pong_count(knet_h1, 1, 0, &pong_count)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_pong_count with correct values
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_pong_count(knet_h1, 1, 0, 3)
[knet]: [debug] link: host: 1 link: 0 pong count update: 3
FOE: knet_link_get_pong_count(knet_h1, 1, 0, &pong_count)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00050

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_priority_test
```

Exit: 0.

```text
Test knet_link_get_priority incorrect knet_h
knet_handle_new at 0x3fb9214010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 4 output lines omitted here; the complete original log is linked below …
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_priority(knet_h1, 1, KNET_MAX_LINK, &priority)
Test knet_link_get_priority with unconfigured link
FOS: knet_link_get_priority(knet_h1, 1, 0, &priority)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_priority with incorrect priority
FOS: knet_link_get_priority(knet_h1, 1, 0, NULL)
Test knet_link_get_priority with correct values
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_priority(knet_h1, 1, 0, 1)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 1)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] link: host: 1 link: 0 priority set to: 1
FOE: knet_link_get_priority(knet_h1, 1, 0, &priority)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00051

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_status_test
```

Exit: 0.

```text
Test knet_link_get_status incorrect knet_h
knet_handle_new at 0x3fae1e9010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_get_status with unconfigured host_id
FOS: knet_link_get_status(knet_h1, 1, 0, &status, sizeof(struct knet_link_status))
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_status with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_status(knet_h1, 1, KNET_MAX_LINK, &status, sizeof(struct knet_link_status))
Test knet_link_get_status with incorrect status
FOS: knet_link_get_status(knet_h1, 1, 0, NULL, 0)
Test knet_link_get_status with unconfigured link
FOS: knet_link_get_status(knet_h1, 1, 0, &status, sizeof(struct knet_link_status))
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_status with correct values
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_status(knet_h1, 1, 0, &status, sizeof(struct knet_link_status))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00052

```sh
/usr/lib64/kronosnet/tests/api_knet_link_insert_acl_test
```

Exit: 0.

```text
Using port 3247
Using port 3247
Test knet_link_insert_acl incorrect knet_h
knet_handle_new at 0x3fa0c83010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
… 15 output lines omitted here; the complete original log is linked below …
Test knet_link_insert_acl with non matching families
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo6, CHECK_TYPE_RANGE, CHECK_ACCEPT)
Test knet_link_insert_acl with wrong check_type
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo, CHECK_TYPE_RANGE + CHECK_TYPE_MASK + CHECK_TYPE_ADDRESS + 1, CHECK_ACCEPT)
Test knet_link_insert_acl with wrong acceptreject
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT + CHECK_REJECT + 1)
Test knet_link_insert_acl with point to point link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [ERROR] link: host 1 link 0 is a point to point connection: Invalid argument
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_link_insert_acl with dynamic link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00053

```sh
/usr/lib64/kronosnet/tests/api_knet_link_rm_acl_test
```

Exit: 0.

```text
Using port 3255
Using port 3255
Test knet_link_rm_acl incorrect knet_h
knet_handle_new at 0x3f8b260010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
… 16 output lines omitted here; the complete original log is linked below …
FOS: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo6, CHECK_TYPE_RANGE, CHECK_ACCEPT)
Test knet_link_rm_acl with wrong check_type
FOS: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_RANGE + CHECK_TYPE_MASK + CHECK_TYPE_ADDRESS + 1, CHECK_ACCEPT)
Test knet_link_rm_acl with wrong acceptreject
FOS: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT + CHECK_REJECT + 1)
Test knet_link_rm_acl with point to point link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOS: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [ERROR] link: host 1 link 0 is a point to point connection: Invalid argument
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_link_rm_acl with dynamic link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
FOE: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00054

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_config_test
```

Exit: 0.

```text
Using port 0
Test knet_link_set_config incorrect knet_h
knet_handle_new at 0x3fadf4c010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
… 31 output lines omitted here; the complete original log is linked below …
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(struct knet_link_status))
FOS: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &lo, NULL, 0)
[knet]: [ERROR] link: Host 1 link 0 is currently configured: Device or resource busy
FOE: knet_link_set_enable(knet_h1, 1, 0, 0)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] link: host: 1 link: 0 is disabled
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_link_set_config with static dst_addr
FOE: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &lo, &lo, 0)
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(struct knet_link_status))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00055

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_enable_test
```

Exit: 0.

```text
Testing with UDP
Using port 3271
Using port 3272
Test knet_link_set_enable incorrect knet_h
knet_handle_new at 0x3fba8e1010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
… 129 output lines omitted here; the complete original log is linked below …
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] sctp: Received notification from rx_error for connected socket
[knet]: [debug] sctp: Processing connected error on socket: 17
[knet]: [debug] transport: FREEBIND enabled on socket: 17
[knet]: [debug] transport: PMTUDISC enabled on socket: 17
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] sctp: SCTP socket 17 received error: Operation now in progress
[knet]: [debug] sctp: SCTP socket 17 received error: Operation now in progress
[knet]: [info] sctp: SCTP connect on 17 to 127.0.0.1 port 3272 failed: Connection refused
[knet]: [debug] sctp: [event] sctp assoc change socket 17: cant str assoc
[knet]: [debug] sctp: Notifying connect thread that sockfd 17 received an error
[knet]: [debug] rx: Transport is processing sock OOB data, continue
[knet]: [debug] sctp: [event] sctp assoc change socket 17: cant str assoc
[knet]: [debug] sctp: Notifying connect thread that sockfd 17 received an error
[knet]: [debug] rx: Transport is processing sock OOB data, continue
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00056

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_ping_timers_test
```

Exit: 0.

```text
Using port 3286
Using port 3287
Test knet_link_set_ping_timers incorrect knet_h
knet_handle_new at 0x3f8ed22010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
… 2 output lines omitted here; the complete original log is linked below …
Test knet_link_set_ping_timers with unconfigured host_id
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, 2000, 2048)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_set_ping_timers with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_set_ping_timers(knet_h1, 1, KNET_MAX_LINK, 1000, 2000, 2048)
Test knet_link_set_ping_timers with incorrect interval
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 0, 2000, 2048)
Test knet_link_set_ping_timers with 0 timeout
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, 0, 2048)
Test knet_link_set_ping_timers with incorrect interval
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, 2000, 0)
Test knet_link_set_ping_timers with unconfigured link
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, 2000, 2048)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Configure linkFOE: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &src, &dst, 0)
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
Test knet_link_set_ping_timers with too small timeout
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, (KNET_THREADS_TIMERES / 2000), 2048)
[knet]: [ERROR] link: host: 1 link: 0 pong timeout: 100 too small (Invalid argument). timeout cannot be less than thread_timer_res (200 ms)
Test knet_link_set_ping_timers with correct values
FOE: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, 2000, 2048)
[knet]: [debug] link: host: 1 link: 0 timeout update - interval: 1000000 timeout: 2000000 precision: 2048
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00057

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_pong_count_test
```

Exit: 0.

```text
Using port 3294
Using port 3295
Test knet_link_set_pong_count incorrect knet_h
knet_handle_new at 0x3fa2873010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
… 2 output lines omitted here; the complete original log is linked below …
Test knet_link_set_pong_count with unconfigured host_id
FOS: knet_link_set_pong_count(knet_h1, 1, 0, 2)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_set_pong_count with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_set_pong_count(knet_h1, 1, KNET_MAX_LINK, 2)
Test knet_link_set_pong_count with incorrect pong count
FOS: knet_link_set_pong_count(knet_h1, 1, 0, 0)
Test knet_link_set_pong_count with unconfigured link
FOS: knet_link_set_pong_count(knet_h1, 1, 0, 2)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_set_pong_count with correct values
FOE: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &src, &dst, 0)
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_pong_count(knet_h1, 1, 0, 3)
[knet]: [debug] link: host: 1 link: 0 pong count update: 3
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00058

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_priority_test
```

Exit: 0.

```text
Using port 3302
Using port 3303
Test knet_link_set_priority incorrect knet_h
knet_handle_new at 0x3f9554b010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
… 2 output lines omitted here; the complete original log is linked below …
Test knet_link_set_priority with unconfigured host_id
FOS: knet_link_set_priority(knet_h1, 1, 0, 1)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_set_priority with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_set_priority(knet_h1, 1, KNET_MAX_LINK, 2)
Test knet_link_set_priority with unconfigured link
FOS: knet_link_set_priority(knet_h1, 1, 0, 1)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_set_priority with correct values
FOE: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &src, &dst, 0)
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_priority(knet_h1, 1, 0, 3)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 3)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] link: host: 1 link: 0 priority set to: 3
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00059

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_id_test
```

Exit: 0.

```text
Testing knet_log_get_loglevel_id normal lookup
Testing knet_log_get_loglevel_id bad lookup
```

#### entry-00060

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_name_test
```

Exit: 0.

```text
Testing knet_log_get_loglevel_name normal lookup
Testing knet_log_get_loglevel_name bad lookup
```

#### entry-00061

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_test
```

Exit: 0.

```text
Test knet_log_get_loglevel incorrect knet_h
knet_handle_new at 0x3fb0b7b010
Test knet_log_get_loglevel incorrect subsystem
FOS: knet_log_get_loglevel(knet_h1, KNET_SUB_UNKNOWN - 1, &level)
Test knet_log_get_loglevel incorrect log level
FOS: knet_log_get_loglevel(knet_h1, KNET_SUB_UNKNOWN, NULL)
Test knet_log_get_loglevel with valid parameters
FOE: knet_log_get_loglevel(knet_h1, KNET_SUB_UNKNOWN, &level)
```

#### entry-00062

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_id_test
```

Exit: 0.

```text
Testing knet_log_get_subsystem_id normal lookup
Testing knet_log_get_subsystem_id bad lookup
```

#### entry-00063

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_name_test
```

Exit: 0.

```text
Testing knet_log_get_subsystem_name normal lookup
Testing knet_log_get_subsystem_name bad lookup (within boundaries)
Testing knet_log_get_subsystem_name bad lookup (outside boundaries)
```

#### entry-00064

```sh
/usr/lib64/kronosnet/tests/api_knet_log_set_loglevel_test
```

Exit: 0.

```text
Test knet_log_set_loglevel incorrect knet_h
knet_handle_new at 0x3f82dbc010
Test knet_log_set_loglevel incorrect subsystem
FOS: knet_log_set_loglevel(knet_h1, KNET_SUB_UNKNOWN - 1, KNET_LOG_DEBUG)
Test knet_log_set_loglevel incorrect log level
FOS: knet_log_set_loglevel(knet_h1, KNET_SUB_UNKNOWN, KNET_LOG_TRACE + 1)
Test knet_log_set_loglevel with valid parameters
FOE: knet_log_set_loglevel(knet_h1, KNET_SUB_UNKNOWN, KNET_LOG_DEBUG)
FOE: knet_log_set_loglevel(knet_h1, KNET_SUB_UNKNOWN, KNET_LOG_TRACE)
```

#### entry-00065

```sh
/usr/lib64/kronosnet/tests/api_knet_recv_test
```

Exit: 0.

```text
Test knet_recv incorrect knet_h
knet_handle_new at 0x3f907c7010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_recv with no recv_buff
FOS: knet_recv(knet_h1, NULL, KNET_MAX_PACKET_SIZE, channel)
Test knet_recv with invalid recv_buff len (0)
FOS: knet_recv(knet_h1, recv_buff, 0, channel)
Test knet_recv with invalid recv_buff len (> KNET_MAX_PACKET_SIZE)
FOS: knet_recv(knet_h1, recv_buff, KNET_MAX_PACKET_SIZE + 1, channel)
Test knet_recv with invalid channel (-1)
FOS: knet_recv(knet_h1, recv_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_recv with invalid channel (KNET_DATAFD_MAX)
FOS: knet_recv(knet_h1, recv_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_recv with unconfigured channel
FOS: knet_recv(knet_h1, recv_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_recv with valid data
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00066

```sh
/usr/lib64/kronosnet/tests/api_knet_send_compress_test
```

Exit: 0.

```text
knet_handle_new at 0x3f947cb010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with none and valid data
… 731 output lines omitted here; the complete original log is linked below …
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_handle_get_stats(knet_h1, &stats, sizeof(stats))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00067

```sh
/usr/lib64/kronosnet/tests/api_knet_send_crypto_test
```

Exit: 0.

```text
knet_handle_new at 0x3f96412010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with nss and valid data
… 139 output lines omitted here; the complete original log is linked below …
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 469 to 65429
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65429
[knet]: [info] pmtud: Global data MTU changed to: 65429
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
stats look wrong: tx_packets: 18, rx_packets: 2
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00068

```sh
/usr/lib64/kronosnet/tests/api_knet_send_loopback_test
```

Exit: 0.

```text
knet_handle_new at 0x3fab3c5010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test configuring multiple links with loopback
… 48 output lines omitted here; the complete original log is linked below …
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(link_status))
Test knet_send with only localhost
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: knet_handle_enable_filter(knet_h1, NULL, dhost_filter)
[knet]: [debug] handle: dst_host_filter_fn enabled
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00069

```sh
/usr/lib64/kronosnet/tests/api_knet_send_sync_test
```

Exit: 0.

```text
Test knet_send_sync incorrect knet_h
knet_handle_new at 0x3f922cd010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 48 output lines omitted here; the complete original log is linked below …
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
Test knet_send_sync with dst_host_filter returning mcast packets
Test knet_send_sync with valid data
FOE: knet_send_sync(knet_h1, send_buff, KNET_MAX_PACKET_SIZE, channel)
[knet]: [debug] tx: knet_send_sync is only supported with unicast packets for one destination
[knet]: [debug] tx: knet_send_sync is only supported with unicast packets for one destination
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00070

```sh
/usr/lib64/kronosnet/tests/api_knet_send_test
```

Exit: 0.

```text
Testing with UDP
Test knet_send incorrect knet_h
knet_handle_new at 0x3f976a2010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
… 188 output lines omitted here; the complete original log is linked below …
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 502 to 65461
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65461
[knet]: [info] pmtud: Global data MTU changed to: 65461
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(link_status))
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00071

```sh
/usr/lib64/kronosnet/tests/api_knet_strtoaddr_test
```

Exit: 0.

```text
Checking knet_strtoaddr with invalid host
Checking knet_strtoaddr with invalid port
Checking knet_strtoaddr with invalid addr
Checking knet_strtoaddr with invalid size
Checking knet_strtoaddr with valid data (192.168.0.1:50000)
Checking knet_strtoaddr with valid data ([fd00::1]:50000)
```

#### entry-00072

```sh
/usr/lib64/kronosnet/tests/fun_acl_check_test
```

Exit: 0.

```text
Testing with UDP
FOE: pipe(reply_pipe)
knet_h[1] at 0x3fba989010
knet_h[2] at 0x3fb63de010
FOE: knet_host_add(knet_h[2], 1)
FOE: knet_host_add(knet_h[1], 2)
FOE: knet_handle_enable_filter(knet_h[2], NULL, dhost_filter)
FOE: dyn_knet_link_set_config(knet_h[1], 2, 0, transport, 0, AF_INET, 1, &lo0, NULL)
Using port 1025
FOE: dyn_knet_link_set_config(knet_h[2], 1, 0, transport, 0, AF_INET, 0, &lo1, &lo0)
Using port 1026
FOE: knet_handle_enable_sock_notify(knet_h[1], 0, &notify_fn)
FOE: knet_handle_enable_sock_notify(knet_h[2], 0, &notify_fn)
FOE: knet_handle_add_datafd(knet_h[1], &datafd, &channel)
FOE: knet_handle_add_datafd(knet_h[2], &datafd, &channel)
FOE: knet_link_set_enable(knet_h[1], 2, 0, 1)
FOE: knet_link_set_enable(knet_h[2], 1, 0, 1)
FOE: knet_handle_setfwd(knet_h[1], 1)
FOE: knet_handle_setfwd(knet_h[2], 1)
FOE: pthread_create(&recv_thread, NULL, recv_messages, (void *)knet_h[1])
FOE: wait_for_nodes_state(knet_h[1], TESTNODES, 1, seconds, logfds[0], stdout)
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
… 320 output lines omitted here; the complete original log is linked below …
[knet]: [info] link: Resetting MTU for link 0 because host 2 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 2 link: 0 is disabled
[knet]: [debug] link: host: 2 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 2
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] udp: Received ICMP error from 127.0.0.1: Connection refused 127.0.0.1
[knet]: [debug] udp: Setting down host 1 link 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [info] link: host: 1 link: 0 is down
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

#### entry-00073

```sh
/usr/lib64/kronosnet/tests/fun_config_crypto_test
```

Exit: 0.

```text
knet_h[1] at 0x3f9b3f3010
knet_h[2] at 0x3f96e48010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 300 output lines omitted here; the complete original log is linked below …
Testing crypto config switch from 2 to 1
FOE: knet_handle_crypto_use_config(knet_h[i], 1)
[knet]: [debug] crypto: PMTUd has been reset to default
FOE: knet_handle_crypto_use_config(knet_h[i], 1)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] crypto: PMTUd has been reset to default
Testing disable crypto config and allow clear traffic
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 2)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] crypto: crypto config 2 is not enabled
FOE: knet_handle_crypto_rx_clear_traffic(knet_h[i], KNET_CRYPTO_RX_ALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: crypto config 2 is not enabled
FOE: knet_handle_crypto_rx_clear_traffic(knet_h[i], KNET_CRYPTO_RX_ALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
FOE: knet_handle_crypto_use_config(knet_h[i], 0)
[knet]: [debug] crypto: PMTUd has been reset to default
FOE: knet_handle_crypto_use_config(knet_h[i], 0)
[knet]: [debug] crypto: PMTUd has been restarget already reached
target already reached
target already reached
target already reached
et to default
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 2 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 2 link: 0 from 469 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 2 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 469 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/kronosnet/riscv64-tests-on/manifest.json).

## tests ON — passed entries

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_addrtostr_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_addrtostr_test
```

Exit: 0.

**Output:**

```text
Checking knet_addrtostr with invalid ss
Checking knet_addrtostr with invalid sslen
Checking knet_addrtostr with invalid addr_str
Checking knet_addrtostr with invalid port_str
Checking knet_addrtostr with valid data (192.168.0.1:50000)
Checking knet_addrtostr with valid data ([fd00::1]:50000)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_get_compress_list_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_get_compress_list_test
```

Exit: 0.

**Output:**

```text
Test knet_get_compress_list with no entries_list
Test knet_get_compress_list with no compress_list (get number of entries)
Test knet_get_compress_list with valid data
Detected compress: zlib
Detected compress: lz4
Detected compress: lz4hc
Detected compress: lzo2
Detected compress: lzma
Detected compress: bzip2
Detected compress: zstd
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_get_crypto_list_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_get_crypto_list_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_get_crypto_list with no entries_list
Test knet_get_crypto_list with no crypto_list (get number of entries)
Test knet_get_crypto_list with valid data
Detected crypto: nss
Detected crypto: openssl
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_get_transport_id_by_name_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_get_transport_id_by_name_test
```

Exit: 0.

**Output:**

```text
Test knet_get_transport_id_by_name with no name
Test knet_get_transport_id_by_name with incorrect name
Test knet_get_transport_id_by_name with correct values
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_get_transport_list_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_get_transport_list_test
```

Exit: 0.

**Output:**

```text
Test knet_get_transport_list with no entries_list
Test knet_get_transport_list with no transport_list (get number of entries)
Test knet_get_transport_list with valid data
Detected transport: LOOPBACK id: 0 properties: 0
Detected transport: UDP id: 1 properties: 0
Detected transport: SCTP id: 2 properties: 0
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_get_transport_name_by_id_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_get_transport_name_by_id_test
```

Exit: 0.

**Output:**

```text
Test knet_get_transport_name_by_id with incorrect transport
Test knet_get_transport_name_by_id with correct values
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_add_datafd_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_add_datafd_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_add_datafd incorrect knet_h
knet_handle_new at 0x3f93f76010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 57 output lines omitted here; the complete original log is linked below …
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
FOE: knet_handle_remove_datafd(knet_h1, datafdmax[i])
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_clear_stats_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_clear_stats_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_clear_stats incorrect knet_h
knet_handle_new at 0x3f92da2010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 19 output lines omitted here; the complete original log is linked below …
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] rx: host: 1 link: 0 received pong: 2
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(link_status))
Test knet_clear_stats (link)
FOE: knet_handle_clear_stats(knet_h1, KNET_CLEARSTATS_HANDLE_AND_LINK)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(link_status))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_compress_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_compress_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_compress incorrect knet_h
knet_handle_new at 0x3f96c23010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 12 output lines omitted here; the complete original log is linked below …
[knet]: [info] common: compress_bzip2.so has been loaded from /usr/lib64/kronosnet/compress_bzip2.so
[knet]: [ERROR] bzip2comp: bzip2 compress unknown error -2
[knet]: [ERROR] compress: Unable to compress test buffer. Please check your compression settings: Invalid argument
Test knet_handle_compress with zlib compress and not effective compression level (0)
FOE: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/0/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [info] common: compress_zlib.so has been loaded from /usr/lib64/kronosnet/compress_zlib.so
[knet]: [WARNING] compress: Requested compression level (0) did not generate any compressed data (source: 65562 destination: 65578)
[knet]: [WARNING] compress: Requested compression level (0) did not work, switching to default (-1)
Test knet_handle_compress with zlib compress and negative level (-2)
FOS: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/-2/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [ERROR] zlibcomp: zlib compress stream error
[knet]: [ERROR] compress: Unable to compress test buffer. Please check your compression settings: Invalid argument
Test knet_handle_compress with zlib compress and excessive compress level
FOS: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/10/0]
[knet]: [debug] compress: resetting compression threshold to default (100)
[knet]: [ERROR] zlibcomp: zlib compress stream error
[knet]: [ERROR] compress: Unable to compress test buffer. Please check your compression settings: Invalid argument
Test knet_handle_compress with zlib compress and excessive compress threshold
FOS: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/1/65537]
[knet]: [ERROR] compress: compress threshold cannot be higher than KNET_MAX_PACKET_SIZE (65536).
Test knet_handle_compress with zlib compress model normal compress level and threshold
FOE: knet_handle_compress(knet_h1, &knet_handle_compress_cfg)
[knet]: [debug] compress: Initializing compress module [zlib/1/64]
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_crypto_rx_clear_traffic_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_rx_clear_traffic_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_crypto_rx_clear_traffic incorrect knet_h
knet_handle_new at 0x3f983b6010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_crypto_rx_clear_traffic with invalid value
FOS: knet_handle_crypto_rx_clear_traffic(knet_h1, 2)
Test knet_handle_crypto_rx_clear_traffic with valid value KNET_CRYPTO_RX_ALLOW_CLEAR_TRAFFIC
FOE: knet_handle_crypto_rx_clear_traffic(knet_h1, KNET_CRYPTO_RX_ALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
Test knet_handle_crypto_rx_clear_traffic with valid value KNET_CRYPTO_RX_DISALLOW_CLEAR_TRAFFIC
FOE: knet_handle_crypto_rx_clear_traffic(knet_h1, KNET_CRYPTO_RX_DISALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_crypto_set_config_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_set_config_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_crypto_set_config incorrect knet_h
knet_handle_new at 0x3facc53010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 150 output lines omitted here; the complete original log is linked below …
[knet]: [ERROR] opensslcrypto: unknown crypto cipher type requested
Test knet_handle_crypto_set_config with openssl/aes128/none and normal key
FOS: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/none]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/none]
[knet]: [ERROR] opensslcrypto: crypto communication requires hash specified
Test knet_handle_crypto_set_config with openssl/aes128/sha1 and key where (key_len % wrap_key_block_size != 0)
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_set_config second with openssl/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_set_config second config BUSY test
FOE: knet_handle_crypto_use_config(knet_h1, 2)
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
FOS: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
FOE: knet_handle_crypto_use_config(knet_h1, 0)
[knet]: [debug] crypto: PMTUd has been reset to default
Shutdown crypto
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: crypto config 2 is not enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_crypto_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_crypto incorrect knet_h
knet_handle_new at 0x3f856fd010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 154 output lines omitted here; the complete original log is linked below …
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
Test knet_handle_crypto reconfig with openssl/aes129/sha1 and normal key
FOS: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes129/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes129/sha1]
[knet]: [ERROR] opensslcrypto: unknown crypto cipher type requested
Test knet_handle_crypto with openssl/aes128/none and normal key
FOS: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/none]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/none]
[knet]: [ERROR] opensslcrypto: crypto communication requires hash specified
Test knet_handle_crypto with openssl/aes128/sha1 and key where (key_len % wrap_key_block_size != 0)
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
Shutdown crypto
FOE: knet_handle_crypto(knet_h1, &knet_handle_crypto_cfg)
[knet]: [debug] crypto: crypto config 1 is not enabled
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_crypto_use_config_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_crypto_use_config_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_crypto_use_config incorrect knet_h
knet_handle_new at 0x3f95ac6010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 80 output lines omitted here; the complete original log is linked below …
FOS: knet_handle_crypto_use_config(knet_h1, 2)
Test knet_handle_crypto_set_config with openssl/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [info] common: crypto_openssl.so has been loaded from /usr/lib64/kronosnet/crypto_openssl.so
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_use_config with un-initialized cfg (part 2)
FOS: knet_handle_crypto_use_config(knet_h1, 2)
FOE: knet_handle_crypto_use_config(knet_h1, 1)
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
Test knet_handle_crypto_set_config for second config with openssl/aes128/sha1 and normal key
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: Initializing crypto module [openssl/aes128/sha1]
[knet]: [debug] opensslcrypto: Initializing openssl crypto module [aes128/sha1]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
Test knet_handle_crypto_use_config with valid data
FOE: knet_handle_crypto_use_config(knet_h1, 2)
[knet]: [debug] crypto: PMTUd has been reset to default
Shutdown crypto
Test knet_handle_crypto_use_config with valid data
FOE: knet_handle_crypto_use_config(knet_h1, 0)
[knet]: [debug] crypto: PMTUd has been reset to default
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
FOE: knet_handle_crypto_set_config(knet_h1, &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: crypto config 2 is not enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_enable_access_lists_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_access_lists_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_enable_access_lists with invalid knet_h
Test knet_handle_enable_access_lists with invalid param (2) 
knet_handle_new at 0x3f7c8f0010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
FOS: knet_handle_enable_access_lists(knet_h1, 2)
Test knet_handle_enable_access_lists with valid param (1) 
FOE: knet_handle_enable_access_lists(knet_h1, 1)
[knet]: [debug] handle: Links access lists are enabled
Test knet_handle_enable_access_lists with valid param (0) 
FOE: knet_handle_enable_access_lists(knet_h1, 0)
[knet]: [debug] handle: Links access lists are disabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_enable_filter_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_filter_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_enable_filter incorrect knet_h
knet_handle_new at 0x3fb8c91010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_enable_filter with no private_data
FOE: knet_handle_enable_filter(knet_h1, NULL, dhost_filter)
[knet]: [debug] handle: dst_host_filter_fn enabled
Test knet_handle_enable_filter with private_data
FOE: knet_handle_enable_filter(knet_h1, &private_data, NULL)
[knet]: [debug] handle: dst_host_filter_fn disabled
Test knet_handle_enable_filter with no dhost_filter fn
FOE: knet_handle_enable_filter(knet_h1, NULL, NULL)
[knet]: [debug] handle: dst_host_filter_fn disabled
Test knet_handle_enable_filter with dhost_filter fn
FOE: knet_handle_enable_filter(knet_h1, NULL, dhost_filter)
[knet]: [debug] handle: dst_host_filter_fn enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_enable_pmtud_notify_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_pmtud_notify_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_enable_pmtud_notify incorrect knet_h
knet_handle_new at 0x3fac8ae010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_enable_pmtud_notify with no private_data
FOE: knet_handle_enable_pmtud_notify(knet_h1, NULL, pmtud_notify)
[knet]: [debug] handle: pmtud_notify_fn enabled
Test knet_handle_enable_pmtud_notify with private_data
FOE: knet_handle_enable_pmtud_notify(knet_h1, &private_data, NULL)
[knet]: [debug] handle: pmtud_notify_fn disabled
Test knet_handle_enable_pmtud_notify with no pmtud_notify fn
FOE: knet_handle_enable_pmtud_notify(knet_h1, NULL, NULL)
[knet]: [debug] handle: pmtud_notify_fn disabled
Test knet_handle_enable_pmtud_notify with pmtud_notify fn
FOE: knet_handle_enable_pmtud_notify(knet_h1, NULL, pmtud_notify)
[knet]: [debug] handle: pmtud_notify_fn enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_enable_sock_notify_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_enable_sock_notify_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_enable_sock_notify incorrect knet_h
knet_handle_new at 0x3fa98b5010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_enable_sock_notify with no private_data
FOE: knet_handle_enable_sock_notify(knet_h1, NULL, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
Test knet_handle_enable_sock_notify with private_data
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
Test knet_handle_enable_sock_notify with no sock_notify fn
FOS: knet_handle_enable_sock_notify(knet_h1, NULL, NULL)
Test knet_handle_enable_sock_notify with sock_notify fn
FOE: knet_handle_enable_sock_notify(knet_h1, NULL, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_free_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_free_test
```

Exit: 0.

**Output:**

```text
knet_handle_setfwd failed: Invalid argument
Cannot get knet node list for shutdown: Invalid argument
Test knet_handle_free with invalid knet_h (part 1)
knet_handle_new at 0x3f989c6010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_free with one host configured
FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_remove(knet_h1, 1)
[knet]: [ERROR] handle: Unable to free handle: host(s) or listener(s) are still active: Device or resource busy
Test knet_handle_free with invalid knet_h (part 2)
FOS: knet_handle_free(knet_h1 + 1)
FOE: knet_handle_free(knet_h1)
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_get_channel_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_channel_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_get_channel incorrect knet_h
knet_handle_new at 0x3f89d84010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_get_channel with invalid datafd
FOS: knet_handle_get_channel(knet_h1, datafd, &channel)
Test knet_handle_get_channel with invalid channel
FOS: knet_handle_get_channel(knet_h1, datafd, NULL)
Test knet_handle_get_channel with unconfigured datafd/channel
FOS: knet_handle_get_channel(knet_h1, datafd, &channel)
Test knet_handle_get_channel with valid datafd
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &old_channel)
FOE: knet_handle_get_channel(knet_h1, datafd, &channel)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_get_datafd_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_datafd_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_get_datafd incorrect knet_h
knet_handle_new at 0x3fb8d3f010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_get_datafd with invalid channel (< 0)
FOS: knet_handle_get_datafd(knet_h1, channel, &datafd)
Test knet_handle_get_datafd with invalid channel (KNET_DATAFD_MAX)
FOS: knet_handle_get_datafd(knet_h1, channel, &datafd)
Test knet_handle_get_datafd with unconfigured datafd/channel
FOS: knet_handle_get_datafd(knet_h1, channel, &datafd)
Test knet_handle_get_datafd with valid datafd
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &old_datafd, &channel)
FOE: knet_handle_get_datafd(knet_h1, channel, &datafd)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_get_stats_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_stats_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_get_stats incorrect knet_h
knet_handle_new at 0x3f9a21d010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_get_stats with NULL structure pointer
FOS: knet_handle_get_stats(knet_h1, NULL, 0)
Test knet_handle_get_stats with small structure size
FOE: knet_handle_get_stats(knet_h1, (struct knet_handle_stats *)test_byte_array, sizeof(size_t))
Test knet_handle_get_stats with valid input
FOE: knet_handle_get_stats(knet_h1, &stats, sizeof(struct knet_handle_stats))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_get_transport_reconnect_interval_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_get_transport_reconnect_interval_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_get_transport_reconnect_interval with incorrect knet_h
knet_handle_new at 0x3f80ac8010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_get_transport_reconnect_interval with incorrect msecs
FOS: knet_handle_get_transport_reconnect_interval(knet_h1, NULL)
Test knet_handle_get_transport_reconnect_interval with correct values
FOE: knet_handle_get_transport_reconnect_interval(knet_h1, &msecs)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_new_limit_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_new_limit_test
```

Exit: 0.

**Output:**

```text
Allocating 0
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Allocating 1
… 9670 output lines omitted here; the complete original log is linked below …
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
Freeing 252
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
Freeing 253
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
Freeing 254
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_new_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_new_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_new hostid 1, no logging
Test knet_handle_new hostid -1, no logging
Test knet_handle_new hostid 1, incorrect log_fd (-1)
Test knet_handle_new hostid 1, incorrect log_fd (max_fd + 1)
Test knet_handle_new hostid 1, proper log_fd, invalid log level (DEBUG + 1)
Test knet_handle_new hostid 1, proper log_fd, proper log level (DEBUG)
knet_handle_new at 0x3fb7d2a010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_get_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_get_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_pmtud_get incorrect knet_h
knet_handle_new at 0x3f7f11b010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_pmtud_get with no data_mtu
FOS: knet_handle_pmtud_get(knet_h1, NULL)
FOE: knet_handle_pmtud_get(knet_h1, &data_mtu)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_getfreq_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_getfreq_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_pmtud_getfreq incorrect knet_h
knet_handle_new at 0x3f92c1f010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_pmtud_getfreq with no interval
FOS: knet_handle_pmtud_getfreq(knet_h1, NULL)
FOE: knet_handle_pmtud_getfreq(knet_h1, &interval)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_set_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_set_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_pmtud_set incorrect knet_h
knet_handle_new at 0x3fb6bfc010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 27 output lines omitted here; the complete original log is linked below …
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: knet_handle_pmtud_get(knet_h1, &data_mtu)
Test knet_handle_pmtud_set with iface_mtu 65471
FOE: knet_handle_pmtud_set(knet_h1, iface_mtu)
[knet]: [info] pmtud: MTU manually set to: 65471
[knet]: [debug] pmtud: Notifying PMTUd to rerun
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [info] pmtud: Global data MTU changed to: 65417
Test knet_handle_pmtud_set with iface_mtu 0
FOE: knet_handle_pmtud_set(knet_h1, 0)
[knet]: [info] pmtud: MTU manually set to: 0
[knet]: [debug] pmtud: Notifying PMTUd to rerun
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 65417 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_setfreq_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_pmtud_setfreq_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_pmtud_setfreq incorrect knet_h
knet_handle_new at 0x3fb62df010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_pmtud_setfreq with 0 (incorrect)
FOS: knet_handle_pmtud_setfreq(knet_h1, 0)
Test knet_handle_pmtud_setfreq with 86401 (incorrect)
FOS: knet_handle_pmtud_setfreq(knet_h1, 86401)
Test knet_handle_pmtud_setfreq with 1 (correct)
FOE: knet_handle_pmtud_setfreq(knet_h1, 1)
[knet]: [debug] handle: PMTUd interval set to: 1 seconds
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_remove_datafd_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_remove_datafd_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_remove_datafd incorrect knet_h
knet_handle_new at 0x3fbbd6f010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_remove_datafd with no datafd
FOS: knet_handle_remove_datafd(knet_h1, datafd)
Test knet_handle_remove_datafd with invalid datafd
FOS: knet_handle_remove_datafd(knet_h1, datafd)
Test knet_handle_remove_datafd with valid datafd
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
FOE: knet_handle_remove_datafd(knet_h1, datafd)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_set_transport_reconnect_interval_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_set_transport_reconnect_interval_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_set_transport_reconnect_interval with incorrect knet_h
knet_handle_new at 0x3fb7a23010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_set_transport_reconnect_interval with incorrect msecs
FOS: knet_handle_set_transport_reconnect_interval(knet_h1, 0)
Test knet_handle_set_transport_reconnect_interval with correct values
FOE: knet_handle_set_transport_reconnect_interval(knet_h1, 2000)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_setfwd_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_setfwd_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_setfwd with invalid knet_h
Test knet_handle_setfwd with invalid param (2) 
knet_handle_new at 0x3f7e792010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
FOS: knet_handle_setfwd(knet_h1, 2)
Test knet_handle_setfwd with valid param (1) 
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
Test knet_handle_setfwd with valid param (0) 
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_handle_setprio_dscp_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_handle_setprio_dscp_test
```

Exit: 0.

**Output:**

```text
Test knet_handle_setprio_dscp incorrect knet_h
knet_handle_new at 0x3f94a70010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_handle_setprio_dscp with 100 (incorrect)
FOS: knet_handle_setprio_dscp(knet_h1, 100)
Test knet_handle_setprio_dscp with 40 (correct)
FOE: knet_handle_setprio_dscp(knet_h1, 40)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_host_add_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_host_add_test
```

Exit: 0.

**Output:**

```text
Test knet_host_add incorrect knet_h
knet_handle_new at 0x3f8d90c010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_add with hostid 1
FOE: knet_host_add(knet_h1, 1)
Test verify host_id 1 is in the host list
FOE: knet_host_get_host_list(knet_h1, host_ids, &host_ids_entries)
Test knet_host_add adding host 1 again
FOS: knet_host_add(knet_h1, 1)
[knet]: [ERROR] host: Unable to add host 1: File exists
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_host_enable_status_change_notify_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_host_enable_status_change_notify_test
```

Exit: 0.

**Output:**

```text
Test knet_host_enable_status_change_notify incorrect knet_h
knet_handle_new at 0x3f8daf8010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_enable_status_change_notify with no private_data
FOE: knet_host_enable_status_change_notify(knet_h1, NULL, host_notify)
[knet]: [debug] host: host_status_change_notify_fn enabled
Test knet_host_enable_status_change_notify with private_data
FOE: knet_host_enable_status_change_notify(knet_h1, &private_data, NULL)
[knet]: [debug] host: host_status_change_notify_fn disabled
Test knet_host_enable_status_change_notify with no host_notify fn
FOE: knet_host_enable_status_change_notify(knet_h1, NULL, NULL)
[knet]: [debug] host: host_status_change_notify_fn disabled
Test knet_host_enable_status_change_notify with host_notify fn
FOE: knet_host_enable_status_change_notify(knet_h1, NULL, host_notify)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_host_get_host_list_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_host_list_test
```

Exit: 0.

**Output:**

```text
Test knet_host_get_host_list incorrect knet_h
knet_handle_new at 0x3f81859010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_get_host_list incorrect host_ids
FOS: knet_host_get_host_list(knet_h1, NULL, &host_ids_entries)
Test knet_host_get_host_list incorrect host_ids_entries
FOS: knet_host_get_host_list(knet_h1, host_ids, NULL)
Test knet_host_get_host_list with one host
FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_get_host_list(knet_h1, host_ids, &host_ids_entries)
Test knet_host_get_host_list with zero hosts
FOE: knet_host_remove(knet_h1, 1)
FOE: knet_host_get_host_list(knet_h1, host_ids, &host_ids_entries)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_host_get_id_by_host_name_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_id_by_host_name_test
```

Exit: 0.

**Output:**

```text
Test knet_host_get_id_by_host_name incorrect knet_h
knet_handle_new at 0x3f9c8ae010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_get_id_by_host_name with incorrect name 1
FOS: knet_host_get_id_by_host_name(knet_h1, NULL, &host_id)
Test knet_host_get_id_by_host_name with incorrect host_id
FOS: knet_host_get_id_by_host_name(knet_h1, "1", NULL)
Test knet_host_get_id_by_host_name with incorrect values for name
FOE: knet_host_add(knet_h1, 1)
FOS: knet_host_get_id_by_host_name(knet_h1, "test", &host_id)
Test knet_host_get_id_by_host_name with correct values
FOE: knet_host_get_id_by_host_name(knet_h1, "1", &host_id)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_host_get_name_by_host_id_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_name_by_host_id_test
```

Exit: 0.

**Output:**

```text
Test knet_host_get_name_by_host_id incorrect knet_h
knet_handle_new at 0x3fb40cf010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_get_name_by_host_id with incorrect hostid 1
FOS: knet_host_get_name_by_host_id(knet_h1, 1, name)
[knet]: [debug] host: Host 1 not found
Test knet_host_get_name_by_host_id with incorrect name
FOS: knet_host_get_name_by_host_id(knet_h1, 1, NULL)
Test knet_host_get_name_by_host_id with correct values for hostid 1: FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_get_name_by_host_id(knet_h1, 1, name)
1
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_host_get_policy_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_policy_test
```

Exit: 0.

**Output:**

```text
Test knet_host_get_policy incorrect knet_h
knet_handle_new at 0x3f7f86f010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_get_policy incorrect host_id
FOS: knet_host_get_policy(knet_h1, 1, &policy)
[knet]: [ERROR] host: Unable to get name for host 1: Invalid argument
Test knet_host_get_policy incorrect policy
FOS: knet_host_get_policy(knet_h1, 1, NULL)
Test knet_host_get_policy correct policy
FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_set_policy(knet_h1, 1, KNET_LINK_POLICY_RR)
[knet]: [debug] host: Host 1 has new switching policy: 2
FOE: knet_host_get_policy(knet_h1, 1, &policy)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [info] host: host: 1 has 0 active links
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_host_get_status_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_host_get_status_test
```

Exit: 0.

**Output:**

```text
Test knet_host_get_status incorrect knet_h
knet_handle_new at 0x3f88e83010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_get_status with unconfigured host_id
FOS: knet_host_get_status(knet_h1, 1, &status)
[knet]: [ERROR] host: Unable to find host 1: Invalid argument
Test knet_host_get_status with incorrect status
FOE: knet_host_add(knet_h1, 1)
FOS: knet_host_get_status(knet_h1, 1, NULL)
Test knet_host_get_status with correct values
FOE: knet_host_get_status(knet_h1, 1, &status)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_host_remove_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_host_remove_test
```

Exit: 0.

**Output:**

```text
Test knet_host_add incorrect knet_h
knet_handle_new at 0x3f9042f010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 1 output lines omitted here; the complete original log is linked below …
FOS: knet_host_remove(knet_h1, 1)
[knet]: [ERROR] host: Unable to remove host 1: Invalid argument
FOE: knet_host_add(knet_h1, 1)
Test knet_host_remove with configured host_id and links
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_link_set_enable(knet_h1, 1, 0, 0)
[knet]: [ERROR] host: Unable to remove host 1, links are still configured: Device or resource busy
[knet]: [debug] link: host: 1 link: 0 is disabled
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_host_remove with configured host_id (no links)
FOE: knet_host_remove(knet_h1, 1)
FOE: knet_host_get_host_list(knet_h1, host_ids, &host_ids_entries)
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_host_set_name_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_host_set_name_test
```

Exit: 0.

**Output:**

```text
Test knet_host_set_name incorrect knet_h
knet_handle_new at 0x3f9a9d3010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_set_name with incorrect hostid 1
FOS: knet_host_set_name(knet_h1, 2, "test")
[knet]: [ERROR] host: Unable to find host 2 to set name: Invalid argument
Test knet_host_set_name with correct values
FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_set_name(knet_h1, 1, "test")
Test knet_host_set_name with correct values (name change)
FOE: knet_host_set_name(knet_h1, 1, "tes")
Test knet_host_set_name with NULL name
FOS: knet_host_set_name(knet_h1, 1, NULL)
[knet]: [ERROR] host: Unable to set name for host 1: Invalid argument
Test knet_host_set_name with duplicate name
FOE: knet_host_add(knet_h1, 2)
[knet]: [ERROR] host: Duplicated name found on host_id 1
Test knet_host_set_name with (too) long name
[knet]: [ERROR] host: Requested name for host 1 is too long: Invalid argument
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_host_set_policy_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_host_set_policy_test
```

Exit: 0.

**Output:**

```text
Test knet_host_set_policy incorrect knet_h
knet_handle_new at 0x3fac3b7010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_host_set_policy incorrect host_id
FOS: knet_host_set_policy(knet_h1, 1, KNET_LINK_POLICY_PASSIVE)
[knet]: [ERROR] host: Unable to set name for host 1: Invalid argument
Test knet_host_set_policy incorrect policy
FOS: knet_host_set_policy(knet_h1, 1, KNET_LINK_POLICY_RR + 1)
Test knet_host_set_policy correct policy
FOE: knet_host_add(knet_h1, 1)
FOE: knet_host_set_policy(knet_h1, 1, KNET_LINK_POLICY_RR)
[knet]: [debug] host: Host 1 has new switching policy: 2
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [info] host: host: 1 has 0 active links
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_add_acl_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_add_acl_test
```

Exit: 0.

**Output:**

```text
Using port 3167
Using port 3167
Test knet_link_add_acl incorrect knet_h
knet_handle_new at 0x3f91a1c010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
… 22 output lines omitted here; the complete original log is linked below …
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOS: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [ERROR] link: host 1 link 0 is a point to point connection: Invalid argument
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_link_add_acl with dynamic link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_clear_acl_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_clear_acl_test
```

Exit: 0.

**Output:**

```text
Test knet_link_clear_acl incorrect knet_h
knet_handle_new at 0x3f83c4e010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 11 output lines omitted here; the complete original log is linked below …
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOS: knet_link_clear_acl(knet_h1, 1, 0)
[knet]: [ERROR] link: host 1 link 0 is a point to point connection: Invalid argument
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_link_clear_acl with dynamic link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
FOE: knet_link_clear_acl(knet_h1, 1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_clear_config_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_clear_config_test
```

Exit: 0.

**Output:**

```text
Test knet_link_clear_config incorrect knet_h
knet_handle_new at 0x3f9ee58010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 1 output lines omitted here; the complete original log is linked below …
FOS: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_clear_config with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_clear_config(knet_h1, 1, KNET_MAX_LINK)
Test knet_link_clear_config with unconfigured linkid
FOS: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [ERROR] link: Host 1 link 0 is not configured: Invalid argument
Test knet_link_clear_config with enabled linkid
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOS: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [ERROR] link: Host 1 link 0 is currently in use: Device or resource busy
Test knet_link_clear_config with correct data
FOE: knet_link_set_enable(knet_h1, 1, 0, 0)
[knet]: [debug] link: host: 1 link: 0 is disabled
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_get_config_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_config_test
```

Exit: 0.

**Output:**

```text
Test knet_link_get_config incorrect knet_h
knet_handle_new at 0x3fb0413010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 23 output lines omitted here; the complete original log is linked below …
Test knet_link_get_config with correct parameters for static link
FOE: knet_link_get_config(knet_h1, 1, 0, &transport, &get_src, &get_dst, &dynamic, &flags)
Test knet_link_get_config with correct parameters for dynamic link
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_config(knet_h1, 1, 0, &transport, &get_src, &get_dst, &dynamic, &flags)
Test knet_link_get_config NULL transport ptr
FOS: knet_link_get_config(knet_h1, 1, 0, NULL, &get_src, &get_dst, &dynamic, &flags)
Test knet_link_get_config with flags
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, KNET_LINK_FLAG_TRAFFICHIPRIO, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: TC_PRIO_INTERACTIVE enabled on socket: 16
[knet]: [debug] transport: IPTOS_LOWDELAY enabled on socket: 16
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_config(knet_h1, 1, 0, &transport, &get_src, &get_dst, &dynamic, &flags)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_get_enable_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_enable_test
```

Exit: 0.

**Output:**

```text
Test knet_link_get_enable incorrect knet_h
knet_handle_new at 0x3fab035010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 1 output lines omitted here; the complete original log is linked below …
FOS: knet_link_get_enable(knet_h1, 1, 0, &enabled)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_enable with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_enable(knet_h1, 1, KNET_MAX_LINK, &enabled)
Test knet_link_get_enable with unconfigured link
FOS: knet_link_get_enable(knet_h1, 1, 0, &enabled)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_enable without enabled
FOS: knet_link_get_enable(knet_h1, 1, 0, NULL)
Test knet_link_get_enable with disabled link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_enable(knet_h1, 1, 0, &enabled)
Test knet_link_get_enable with enabled link
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_link_get_enable(knet_h1, 1, 0, &enabled)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_get_link_list_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_link_list_test
```

Exit: 0.

**Output:**

```text
Test knet_link_get_link_list incorrect knet_h
knet_handle_new at 0x3f7d903010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_get_link_list with unconfigured host_id
FOS: knet_link_get_link_list(knet_h1, 1, link_ids, &link_ids_entries)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_link_list with incorrect link_id
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_link_list(knet_h1, 1, NULL, &link_ids_entries)
Test knet_link_get_link_list with incorrect link_ids_entries
FOS: knet_link_get_link_list(knet_h1, 1, link_ids, NULL)
Test knet_link_get_link_list with no links
FOE: knet_link_get_link_list(knet_h1, 1, link_ids, &link_ids_entries)
Test knet_link_get_link_list with 1 link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_link_list(knet_h1, 1, link_ids, &link_ids_entries)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_get_ping_timers_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_ping_timers_test
```

Exit: 0.

**Output:**

```text
Test knet_link_get_ping_timers incorrect knet_h
knet_handle_new at 0x3f9b7e4010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_get_ping_timers with unconfigured host_id
FOS: knet_link_get_ping_timers(knet_h1, 1, 0, &interval, &timeout, &precision)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_ping_timers with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_ping_timers(knet_h1, 1, KNET_MAX_LINK, &interval, &timeout, &precision)
Test knet_link_get_ping_timers with incorrect interval
FOS: knet_link_get_ping_timers(knet_h1, 1, 0, NULL, &timeout, &precision)
Test knet_link_get_ping_timers with incorrect timeout
FOS: knet_link_get_ping_timers(knet_h1, 1, 0, &interval, NULL, &precision)
Test knet_link_get_ping_timers with incorrect interval
FOS: knet_link_get_ping_timers(knet_h1, 1, 0, &interval, &timeout, NULL)
Test knet_link_get_ping_timers with unconfigured link
FOS: knet_link_get_ping_timers(knet_h1, 1, 0, &interval, &timeout, &precision)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_ping_timers with correct values
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_ping_timers(knet_h1, 1, 0, &interval, &timeout, &precision)
DEFAULT: int: 1000 timeout: 2000 prec: 2048
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_get_pong_count_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_pong_count_test
```

Exit: 0.

**Output:**

```text
Test knet_link_get_pong_count incorrect knet_h
knet_handle_new at 0x3faa1aa010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 2 output lines omitted here; the complete original log is linked below …
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_pong_count with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_pong_count(knet_h1, 1, KNET_MAX_LINK, &pong_count)
Test knet_link_get_pong_count with incorrect pong count
FOS: knet_link_get_pong_count(knet_h1, 1, 0, NULL)
Test knet_link_get_pong_count with unconfigured link
FOS: knet_link_get_pong_count(knet_h1, 1, 0, &pong_count)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_pong_count with correct values
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_pong_count(knet_h1, 1, 0, 3)
[knet]: [debug] link: host: 1 link: 0 pong count update: 3
FOE: knet_link_get_pong_count(knet_h1, 1, 0, &pong_count)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_get_priority_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_priority_test
```

Exit: 0.

**Output:**

```text
Test knet_link_get_priority incorrect knet_h
knet_handle_new at 0x3fb9214010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 4 output lines omitted here; the complete original log is linked below …
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_priority(knet_h1, 1, KNET_MAX_LINK, &priority)
Test knet_link_get_priority with unconfigured link
FOS: knet_link_get_priority(knet_h1, 1, 0, &priority)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_priority with incorrect priority
FOS: knet_link_get_priority(knet_h1, 1, 0, NULL)
Test knet_link_get_priority with correct values
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_priority(knet_h1, 1, 0, 1)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 1)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] link: host: 1 link: 0 priority set to: 1
FOE: knet_link_get_priority(knet_h1, 1, 0, &priority)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_get_status_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_get_status_test
```

Exit: 0.

**Output:**

```text
Test knet_link_get_status incorrect knet_h
knet_handle_new at 0x3fae1e9010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_link_get_status with unconfigured host_id
FOS: knet_link_get_status(knet_h1, 1, 0, &status, sizeof(struct knet_link_status))
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_get_status with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_get_status(knet_h1, 1, KNET_MAX_LINK, &status, sizeof(struct knet_link_status))
Test knet_link_get_status with incorrect status
FOS: knet_link_get_status(knet_h1, 1, 0, NULL, 0)
Test knet_link_get_status with unconfigured link
FOS: knet_link_get_status(knet_h1, 1, 0, &status, sizeof(struct knet_link_status))
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_get_status with correct values
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_status(knet_h1, 1, 0, &status, sizeof(struct knet_link_status))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_insert_acl_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_insert_acl_test
```

Exit: 0.

**Output:**

```text
Using port 3247
Using port 3247
Test knet_link_insert_acl incorrect knet_h
knet_handle_new at 0x3fa0c83010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
… 15 output lines omitted here; the complete original log is linked below …
Test knet_link_insert_acl with non matching families
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo6, CHECK_TYPE_RANGE, CHECK_ACCEPT)
Test knet_link_insert_acl with wrong check_type
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo, CHECK_TYPE_RANGE + CHECK_TYPE_MASK + CHECK_TYPE_ADDRESS + 1, CHECK_ACCEPT)
Test knet_link_insert_acl with wrong acceptreject
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT + CHECK_REJECT + 1)
Test knet_link_insert_acl with point to point link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOS: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [ERROR] link: host 1 link 0 is a point to point connection: Invalid argument
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_link_insert_acl with dynamic link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_insert_acl(knet_h1, 1, 0, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_rm_acl_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_rm_acl_test
```

Exit: 0.

**Output:**

```text
Using port 3255
Using port 3255
Test knet_link_rm_acl incorrect knet_h
knet_handle_new at 0x3f8b260010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
… 16 output lines omitted here; the complete original log is linked below …
FOS: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo6, CHECK_TYPE_RANGE, CHECK_ACCEPT)
Test knet_link_rm_acl with wrong check_type
FOS: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_RANGE + CHECK_TYPE_MASK + CHECK_TYPE_ADDRESS + 1, CHECK_ACCEPT)
Test knet_link_rm_acl with wrong acceptreject
FOS: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT + CHECK_REJECT + 1)
Test knet_link_rm_acl with point to point link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOS: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [ERROR] link: host 1 link 0 is a point to point connection: Invalid argument
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_link_rm_acl with dynamic link
FOE: _knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 1, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_add_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
FOE: knet_link_rm_acl(knet_h1, 1, 0, &lo, &lo, CHECK_TYPE_ADDRESS, CHECK_ACCEPT)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_set_config_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_config_test
```

Exit: 0.

**Output:**

```text
Using port 0
Test knet_link_set_config incorrect knet_h
knet_handle_new at 0x3fadf4c010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
… 31 output lines omitted here; the complete original log is linked below …
FOE: knet_link_set_enable(knet_h1, 1, 0, 1)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(struct knet_link_status))
FOS: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &lo, NULL, 0)
[knet]: [ERROR] link: Host 1 link 0 is currently configured: Device or resource busy
FOE: knet_link_set_enable(knet_h1, 1, 0, 0)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] link: host: 1 link: 0 is disabled
FOE: knet_link_clear_config(knet_h1, 1, 0)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] link: host: 1 link: 0 config has been wiped
Test knet_link_set_config with static dst_addr
FOE: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &lo, &lo, 0)
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(struct knet_link_status))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_set_enable_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_enable_test
```

Exit: 0.

**Output:**

```text
Testing with UDP
Using port 3271
Using port 3272
Test knet_link_set_enable incorrect knet_h
knet_handle_new at 0x3fba8e1010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
… 129 output lines omitted here; the complete original log is linked below …
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] sctp: Received notification from rx_error for connected socket
[knet]: [debug] sctp: Processing connected error on socket: 17
[knet]: [debug] transport: FREEBIND enabled on socket: 17
[knet]: [debug] transport: PMTUDISC enabled on socket: 17
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] sctp: SCTP socket 17 received error: Operation now in progress
[knet]: [debug] sctp: SCTP socket 17 received error: Operation now in progress
[knet]: [info] sctp: SCTP connect on 17 to 127.0.0.1 port 3272 failed: Connection refused
[knet]: [debug] sctp: [event] sctp assoc change socket 17: cant str assoc
[knet]: [debug] sctp: Notifying connect thread that sockfd 17 received an error
[knet]: [debug] rx: Transport is processing sock OOB data, continue
[knet]: [debug] sctp: [event] sctp assoc change socket 17: cant str assoc
[knet]: [debug] sctp: Notifying connect thread that sockfd 17 received an error
[knet]: [debug] rx: Transport is processing sock OOB data, continue
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_set_ping_timers_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_ping_timers_test
```

Exit: 0.

**Output:**

```text
Using port 3286
Using port 3287
Test knet_link_set_ping_timers incorrect knet_h
knet_handle_new at 0x3f8ed22010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
… 2 output lines omitted here; the complete original log is linked below …
Test knet_link_set_ping_timers with unconfigured host_id
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, 2000, 2048)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_set_ping_timers with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_set_ping_timers(knet_h1, 1, KNET_MAX_LINK, 1000, 2000, 2048)
Test knet_link_set_ping_timers with incorrect interval
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 0, 2000, 2048)
Test knet_link_set_ping_timers with 0 timeout
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, 0, 2048)
Test knet_link_set_ping_timers with incorrect interval
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, 2000, 0)
Test knet_link_set_ping_timers with unconfigured link
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, 2000, 2048)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Configure linkFOE: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &src, &dst, 0)
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
Test knet_link_set_ping_timers with too small timeout
FOS: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, (KNET_THREADS_TIMERES / 2000), 2048)
[knet]: [ERROR] link: host: 1 link: 0 pong timeout: 100 too small (Invalid argument). timeout cannot be less than thread_timer_res (200 ms)
Test knet_link_set_ping_timers with correct values
FOE: knet_link_set_ping_timers(knet_h1, 1, 0, 1000, 2000, 2048)
[knet]: [debug] link: host: 1 link: 0 timeout update - interval: 1000000 timeout: 2000000 precision: 2048
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_set_pong_count_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_pong_count_test
```

Exit: 0.

**Output:**

```text
Using port 3294
Using port 3295
Test knet_link_set_pong_count incorrect knet_h
knet_handle_new at 0x3fa2873010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
… 2 output lines omitted here; the complete original log is linked below …
Test knet_link_set_pong_count with unconfigured host_id
FOS: knet_link_set_pong_count(knet_h1, 1, 0, 2)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_set_pong_count with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_set_pong_count(knet_h1, 1, KNET_MAX_LINK, 2)
Test knet_link_set_pong_count with incorrect pong count
FOS: knet_link_set_pong_count(knet_h1, 1, 0, 0)
Test knet_link_set_pong_count with unconfigured link
FOS: knet_link_set_pong_count(knet_h1, 1, 0, 2)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_set_pong_count with correct values
FOE: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &src, &dst, 0)
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_pong_count(knet_h1, 1, 0, 3)
[knet]: [debug] link: host: 1 link: 0 pong count update: 3
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: started req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_link_set_priority_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_link_set_priority_test
```

Exit: 0.

**Output:**

```text
Using port 3302
Using port 3303
Test knet_link_set_priority incorrect knet_h
knet_handle_new at 0x3f9554b010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
… 2 output lines omitted here; the complete original log is linked below …
Test knet_link_set_priority with unconfigured host_id
FOS: knet_link_set_priority(knet_h1, 1, 0, 1)
[knet]: [ERROR] link: Unable to find host 1: Invalid argument
Test knet_link_set_priority with incorrect linkid
FOE: knet_host_add(knet_h1, 1)
FOS: knet_link_set_priority(knet_h1, 1, KNET_MAX_LINK, 2)
Test knet_link_set_priority with unconfigured link
FOS: knet_link_set_priority(knet_h1, 1, 0, 1)
[knet]: [ERROR] link: host 1 link 0 is not configured: Invalid argument
Test knet_link_set_priority with correct values
FOE: knet_link_set_config(knet_h1, 1, 0, KNET_TRANSPORT_UDP, &src, &dst, 0)
[knet]: [debug] transport: FREEBIND enabled on socket: 16
[knet]: [debug] transport: PMTUDISC enabled on socket: 16
[knet]: [debug] udp: IP_RECVERR enabled on socket: 16
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 16
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 16
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_priority(knet_h1, 1, 0, 3)
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 3)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] link: host: 1 link: 0 priority set to: 3
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_id_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_id_test
```

Exit: 0.

**Output:**

```text
Testing knet_log_get_loglevel_id normal lookup
Testing knet_log_get_loglevel_id bad lookup
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_name_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_name_test
```

Exit: 0.

**Output:**

```text
Testing knet_log_get_loglevel_name normal lookup
Testing knet_log_get_loglevel_name bad lookup
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_loglevel_test
```

Exit: 0.

**Output:**

```text
Test knet_log_get_loglevel incorrect knet_h
knet_handle_new at 0x3fb0b7b010
Test knet_log_get_loglevel incorrect subsystem
FOS: knet_log_get_loglevel(knet_h1, KNET_SUB_UNKNOWN - 1, &level)
Test knet_log_get_loglevel incorrect log level
FOS: knet_log_get_loglevel(knet_h1, KNET_SUB_UNKNOWN, NULL)
Test knet_log_get_loglevel with valid parameters
FOE: knet_log_get_loglevel(knet_h1, KNET_SUB_UNKNOWN, &level)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_id_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_id_test
```

Exit: 0.

**Output:**

```text
Testing knet_log_get_subsystem_id normal lookup
Testing knet_log_get_subsystem_id bad lookup
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_name_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_log_get_subsystem_name_test
```

Exit: 0.

**Output:**

```text
Testing knet_log_get_subsystem_name normal lookup
Testing knet_log_get_subsystem_name bad lookup (within boundaries)
Testing knet_log_get_subsystem_name bad lookup (outside boundaries)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_log_set_loglevel_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_log_set_loglevel_test
```

Exit: 0.

**Output:**

```text
Test knet_log_set_loglevel incorrect knet_h
knet_handle_new at 0x3f82dbc010
Test knet_log_set_loglevel incorrect subsystem
FOS: knet_log_set_loglevel(knet_h1, KNET_SUB_UNKNOWN - 1, KNET_LOG_DEBUG)
Test knet_log_set_loglevel incorrect log level
FOS: knet_log_set_loglevel(knet_h1, KNET_SUB_UNKNOWN, KNET_LOG_TRACE + 1)
Test knet_log_set_loglevel with valid parameters
FOE: knet_log_set_loglevel(knet_h1, KNET_SUB_UNKNOWN, KNET_LOG_DEBUG)
FOE: knet_log_set_loglevel(knet_h1, KNET_SUB_UNKNOWN, KNET_LOG_TRACE)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_recv_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_recv_test
```

Exit: 0.

**Output:**

```text
Test knet_recv incorrect knet_h
knet_handle_new at 0x3f907c7010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_recv with no recv_buff
FOS: knet_recv(knet_h1, NULL, KNET_MAX_PACKET_SIZE, channel)
Test knet_recv with invalid recv_buff len (0)
FOS: knet_recv(knet_h1, recv_buff, 0, channel)
Test knet_recv with invalid recv_buff len (> KNET_MAX_PACKET_SIZE)
FOS: knet_recv(knet_h1, recv_buff, KNET_MAX_PACKET_SIZE + 1, channel)
Test knet_recv with invalid channel (-1)
FOS: knet_recv(knet_h1, recv_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_recv with invalid channel (KNET_DATAFD_MAX)
FOS: knet_recv(knet_h1, recv_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_recv with unconfigured channel
FOS: knet_recv(knet_h1, recv_buff, KNET_MAX_PACKET_SIZE, channel)
Test knet_recv with valid data
FOE: knet_handle_enable_sock_notify(knet_h1, &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h1, &datafd, &channel)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_send_compress_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_send_compress_test
```

Exit: 0.

**Output:**

```text
knet_handle_new at 0x3f947cb010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with none and valid data
… 731 output lines omitted here; the complete original log is linked below …
[knet]: [debug] rx: host: 1 link: 0 received pong: 3
[knet]: [debug] rx: host: 1 link: 0 received pong: 4
[knet]: [debug] rx: host: 1 link: 0 received pong: 5
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_handle_get_stats(knet_h1, &stats, sizeof(stats))
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_send_crypto_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_send_crypto_test
```

Exit: 0.

**Output:**

```text
knet_handle_new at 0x3f96412010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with nss and valid data
… 139 output lines omitted here; the complete original log is linked below …
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 469 to 65429
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65429
[knet]: [info] pmtud: Global data MTU changed to: 65429
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
stats look wrong: tx_packets: 18, rx_packets: 2
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_send_loopback_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_send_loopback_test
```

Exit: 0.

**Output:**

```text
knet_handle_new at 0x3fab3c5010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test configuring multiple links with loopback
… 48 output lines omitted here; the complete original log is linked below …
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(link_status))
Test knet_send with only localhost
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
FOE: knet_handle_enable_filter(knet_h1, NULL, dhost_filter)
[knet]: [debug] handle: dst_host_filter_fn enabled
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_send_sync_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_send_sync_test
```

Exit: 0.

**Output:**

```text
Test knet_send_sync incorrect knet_h
knet_handle_new at 0x3f922cd010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 48 output lines omitted here; the complete original log is linked below …
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
Test knet_send_sync with dst_host_filter returning mcast packets
Test knet_send_sync with valid data
FOE: knet_send_sync(knet_h1, send_buff, KNET_MAX_PACKET_SIZE, channel)
[knet]: [debug] tx: knet_send_sync is only supported with unicast packets for one destination
[knet]: [debug] tx: knet_send_sync is only supported with unicast packets for one destination
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_send_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_send_test
```

Exit: 0.

**Output:**

```text
Testing with UDP
Test knet_send incorrect knet_h
knet_handle_new at 0x3f976a2010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
… 188 output lines omitted here; the complete original log is linked below …
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 502 to 65461
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65461
[knet]: [info] pmtud: Global data MTU changed to: 65461
FOE: knet_handle_setfwd(knet_h1, 0)
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Data forwarding is disabled
FOE: wait_for_packet(knet_h1, 10, datafd, logfds[0], stdout)
FOE: knet_link_get_status(knet_h1, 1, 0, &link_status, sizeof(link_status))
FOE: knet_handle_setfwd(knet_h1, 1)
[knet]: [debug] handle: Data forwarding is enabled
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: started req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/api_knet_strtoaddr_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/api_knet_strtoaddr_test
```

Exit: 0.

**Output:**

```text
Checking knet_strtoaddr with invalid host
Checking knet_strtoaddr with invalid port
Checking knet_strtoaddr with invalid addr
Checking knet_strtoaddr with invalid size
Checking knet_strtoaddr with valid data (192.168.0.1:50000)
Checking knet_strtoaddr with valid data ([fd00::1]:50000)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/fun_acl_check_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/fun_acl_check_test
```

Exit: 0.

**Output:**

```text
Testing with UDP
FOE: pipe(reply_pipe)
knet_h[1] at 0x3fba989010
knet_h[2] at 0x3fb63de010
FOE: knet_host_add(knet_h[2], 1)
FOE: knet_host_add(knet_h[1], 2)
FOE: knet_handle_enable_filter(knet_h[2], NULL, dhost_filter)
FOE: dyn_knet_link_set_config(knet_h[1], 2, 0, transport, 0, AF_INET, 1, &lo0, NULL)
Using port 1025
FOE: dyn_knet_link_set_config(knet_h[2], 1, 0, transport, 0, AF_INET, 0, &lo1, &lo0)
Using port 1026
FOE: knet_handle_enable_sock_notify(knet_h[1], 0, &notify_fn)
FOE: knet_handle_enable_sock_notify(knet_h[2], 0, &notify_fn)
FOE: knet_handle_add_datafd(knet_h[1], &datafd, &channel)
FOE: knet_handle_add_datafd(knet_h[2], &datafd, &channel)
FOE: knet_link_set_enable(knet_h[1], 2, 0, 1)
FOE: knet_link_set_enable(knet_h[2], 1, 0, 1)
FOE: knet_handle_setfwd(knet_h[1], 1)
FOE: knet_handle_setfwd(knet_h[2], 1)
FOE: pthread_create(&recv_thread, NULL, recv_messages, (void *)knet_h[1])
FOE: wait_for_nodes_state(knet_h[1], TESTNODES, 1, seconds, logfds[0], stdout)
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
… 320 output lines omitted here; the complete original log is linked below …
[knet]: [info] link: Resetting MTU for link 0 because host 2 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [debug] link: host: 2 link: 0 is disabled
[knet]: [debug] link: host: 2 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 2
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
[knet]: [debug] handle: Updated flush queue request for thread TX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 1
[knet]: [debug] handle: Updated flush queue request for thread RX to 0
[knet]: [debug] udp: Received ICMP error from 127.0.0.1: Connection refused 127.0.0.1
[knet]: [debug] udp: Setting down host 1 link 0
[knet]: [debug] handle: Updated flush queue request for thread TX to 0
[knet]: [info] link: host: 1 link: 0 is down
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] handle: Data forwarding is disabled
[knet]: [debug] link: host: 1 link: 0 is disabled
[knet]: [debug] link: host: 1 link: 0 config has been wiped
[knet]: [debug] dstcache: Unable to find host: 1
[knet]: [debug] handle: Updated status for thread DST_LINK to stopped
[knet]: [debug] handle: Updated status for thread HB to stopped
[knet]: [debug] handle: Updated status for thread PMTUD to stopped
[knet]: [debug] handle: Updated status for thread RX to stopped
[knet]: [debug] handle: Updated status for thread TX to stopped
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to stopped
[knet]: [debug] handle: Updated status for thread SCTP_CONN to stopped
[knet]: [debug] handle: Checking thread: TX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: RX status: stopped req: stopped
[knet]: [debug] handle: Checking thread: HB status: stopped req: stopped
[knet]: [debug] handle: Checking thread: PMTUD status: stopped req: stopped
[knet]: [debug] handle: Checking thread: DST_LINK status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: stopped req: stopped
[knet]: [debug] handle: Checking thread: SCTP_CONN status: stopped req: stopped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/fun_config_crypto_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/fun_config_crypto_test
```

Exit: 0.

**Output:**

```text
knet_h[1] at 0x3f9b3f3010
knet_h[2] at 0x3f96e48010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 300 output lines omitted here; the complete original log is linked below …
Testing crypto config switch from 2 to 1
FOE: knet_handle_crypto_use_config(knet_h[i], 1)
[knet]: [debug] crypto: PMTUd has been reset to default
FOE: knet_handle_crypto_use_config(knet_h[i], 1)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] crypto: PMTUd has been reset to default
Testing disable crypto config and allow clear traffic
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 2)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] crypto: crypto config 2 is not enabled
FOE: knet_handle_crypto_rx_clear_traffic(knet_h[i], KNET_CRYPTO_RX_ALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 2)
[knet]: [debug] crypto: crypto config 2 is not enabled
FOE: knet_handle_crypto_rx_clear_traffic(knet_h[i], KNET_CRYPTO_RX_ALLOW_CLEAR_TRAFFIC)
[knet]: [debug] crypto: Both crypto and clear traffic allowed for RX
FOE: knet_handle_crypto_use_config(knet_h[i], 0)
[knet]: [debug] crypto: PMTUd has been reset to default
FOE: knet_handle_crypto_use_config(knet_h[i], 0)
[knet]: [debug] crypto: PMTUd has been restarget already reached
target already reached
target already reached
target already reached
et to default
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
FOE: knet_handle_crypto_set_config(knet_h[i], &knet_handle_crypto_cfg, 1)
[knet]: [debug] crypto: crypto config 1 is not enabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 2 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 2 link: 0 from 469 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 2 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 469 to 65481
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [debug] host: host_status_change_notify_fn disabled
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/fun_pmtud_crypto_test — Passed (exit 0)</summary>

Prerequisites: CAP_NET_ADMIN in the private container network namespace; loopback MTU sweep 576..65535 by 15 for four cipher/hash configurations; long-run completion; a timeout is recorded as unfinished, not a pass.

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/fun_pmtud_crypto_test
```

Exit: 0.

**Output:**

```text
Setting interface MTU to: 576
knet_handle_new at 0x3faecd8010
[knet]: [debug] sctp: Size of struct sctp_event_subscribe is 14 in kernel, 14 in user space
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to registered
[knet]: [debug] handle: Updated status for thread SCTP_LISTEN to started
[knet]: [debug] handle: Updated status for thread PMTUD to registered
[knet]: [debug] handle: Updated status for thread SCTP_CONN to started
[knet]: [debug] handle: Updated status for thread DST_LINK to registered
[knet]: [debug] handle: Updated status for thread PMTUD to started
[knet]: [debug] handle: Updated status for thread TX to registered
[knet]: [debug] handle: Updated status for thread DST_LINK to started
[knet]: [debug] handle: Updated status for thread RX to registered
[knet]: [debug] handle: Updated status for thread TX to started
[knet]: [debug] handle: Updated status for thread HB to registered
[knet]: [debug] handle: Updated status for thread HB to started
[knet]: [debug] handle: Updated status for thread RX to started
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
… 1143740 output lines omitted here; the complete original log is linked below …
[knet]: [debug] handle: Checking thread: TX status: started req: started
[knet]: [debug] handle: Checking thread: RX status: started req: started
[knet]: [debug] handle: Checking thread: HB status: started req: started
[knet]: [debug] handle: Checking thread: PMTUD status: started req: started
[knet]: [debug] handle: Checking thread: DST_LINK status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_LISTEN status: started req: started
[knet]: [debug] handle: Checking thread: SCTP_CONN status: started req: started
Test knet_send with nss and valid data
FOE: knet_handle_crypto(knet_h[1], &knet_handle_crypto_cfg)
[knet]: [debug] crypto: Initializing crypto module [nss/aes256/sha256]
[knet]: [debug] nsscrypto: Initializing nss crypto module [aes256/sha256]
[knet]: [debug] crypto: Testing if model crypt and decrypt works
[knet]: [debug] crypto: Only crypto traffic allowed for RX
[knet]: [debug] crypto: PMTUd has been reset to default
[knet]: [debug] crypto: Notifying PMTUd to rerun
FOE: knet_handle_enable_sock_notify(knet_h[1], &private_data, sock_notify)
[knet]: [debug] handle: sock_notify_fn enabled
FOE: knet_handle_add_datafd(knet_h[1], &datafd, &channel)
FOE: knet_host_add(knet_h[1], 1)
FOE: _knet_link_set_config(knet_h[1], 1, 0, KNET_TRANSPORT_UDP, 0, AF_INET, 0, &lo)
Using port 1025
[knet]: [debug] transport: FREEBIND enabled on socket: 19
[knet]: [debug] transport: PMTUDISC enabled on socket: 19
[knet]: [debug] udp: IP_RECVERR enabled on socket: 19
[knet]: [debug] udp: IP_PKTINFO enabled on socket: 19
[knet]: [debug] link: Configuring default access lists for host: 1 link: 0 socket: 19
[knet]: [debug] link: host: 1 link: 0 is configured
FOE: knet_link_set_pong_count(knet_h[1], 1, 0, 1)
[knet]: [debug] link: host: 1 link: 0 pong count update: 1
FOE: knet_link_set_enable(knet_h[1], 1, 0, 1)
FOE: wait_for_host(knet_h[1], 1, 4, logfds[0], stdout)
[knet]: [debug] host: host_status_change_notify_fn enabled
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] rx: host: 1 link: 0 received pong: 1
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [debug] link: PMTUd has been reset to default
[knet]: [debug] link: Notifying PMTUd to rerun
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [debug] host: host_status_change_notify_fn disabled
[knet]: [debug] pmtud: PMTUd request to rerun has been received
[knet]: [debug] pmtud: Starting PMTUD for host: 1 link: 0
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 469 to 65429
[knet]: [debug] pmtud: PMTUD completed for host: 1 link: 0 current link mtu: 65429
[knet]: [info] pmtud: Global data MTU changed to: 65429
FOE: knet_handle_pmtud_get(knet_h[1], &data_mtu)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/int_links_acl_ip_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/int_links_acl_ip_test
```

Exit: 0.

**Output:**

```text
Parsing rule: RA192.168.0.3
Parsing rule: AA192.168.0.1
Parsing rule: RR192.168.0.10-192.168.0.20
Parsing rule: AR192.168.0.0-192.168.0.255
Parsing rule: RM192.168.2.0/255.255.255.0
Parsing rule: AM192.168.2.0/255.255.254.0
Parsing rule: RA3ffe::3
Parsing rule: AA3ffe::1
Parsing rule: RR3ffe::10-3ffe::20
Parsing rule: AR3ffe::0-3ffe::ff
Parsing rule: RM3ffe:1::0/ffff:ffff:ffff:ffff:ffff:ffff:ffff:0
Parsing rule: AM3ffe:1::0/ffff:ffff:ffff:ffff::0
Parsing rule: RA192.168.0.3
Parsing rule: AA192.168.0.1
Parsing rule: RR192.168.0.10-192.168.0.20
Parsing rule: AR192.168.0.0-192.168.0.255
Parsing rule: RM192.168.2.0/255.255.255.0
Parsing rule: AM192.168.2.0/255.255.254.0
Parsing rule: RA3ffe::3
Parsing rule: AA3ffe::1
Parsing rule: RR3ffe::10-3ffe::20
Parsing rule: AR3ffe::0-3ffe::ff
Parsing rule: RM3ffe:1::0/ffff:ffff:ffff:ffff:ffff:ffff:ffff:0
Parsing rule: AM3ffe:1::0/ffff:ffff:ffff:ffff::0
Parsing rule: RA192.168.0.3
Parsing rule: AA192.168.0.1
Parsing rule: RR192.168.0.10-192.168.0.20
Parsing rule: AR192.168.0.0-192.168.0.255
Parsing rule: RM192.168.2.0/255.255.255.0
Parsing rule: AM192.168.2.0/255.255.254.0
Parsing rule: RA3ffe::3
Parsing rule: AA3ffe::1
Parsing rule: RR3ffe::10-3ffe::20
Parsing rule: AR3ffe::0-3ffe::ff
Parsing rule: RM3ffe:1::0/ffff:ffff:ffff:ffff:ffff:ffff:ffff:0
Parsing rule: AM3ffe:1::0/ffff:ffff:ffff:ffff::0
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/int_timediff_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/int_timediff_test
```

Exit: 0.

**Output:**

```text
Checking 10000 == 10000
Checking 4999995000 == 4999995000
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/knet_bench_test — Passed (exit 0)</summary>

Prerequisites: two private loopback UDP nodes, provisioned by the acceptance wrapper; 1 second finite throughput run with packet verification; no host network changes.

**Command and arguments:**

```sh
python3 -c 'import subprocess,sys
p=sys.argv[1];common=['"'"'-n'"'"','"'"'1,UDP/127.0.0.1'"'"','"'"'-n'"'"','"'"'2,UDP/127.0.0.2'"'"','"'"'-b'"'"','"'"'55200'"'"','"'"'-T'"'"','"'"'perf-by-time'"'"','"'"'-s'"'"','"'"'1'"'"','"'"'-S'"'"','"'"'1'"'"','"'"'-x'"'"','"'"'128'"'"','"'"'-v'"'"','"'"'-a'"'"']
children=[subprocess.Popen([p,'"'"'-t'"'"',str(i)]+common,stdout=subprocess.PIPE,stderr=subprocess.STDOUT) for i in [1,2]]
ok=True
for i,c in enumerate(children,1):
 try:out=c.communicate(timeout=90)[0]
 except subprocess.TimeoutExpired:c.kill();out=c.communicate()[0];ok=False
 print('"'"'NODE'"'"',i,'"'"'EXIT'"'"',c.returncode,flush=True);sys.stdout.buffer.write(out);sys.stdout.flush();ok=ok and c.returncode==0
sys.exit(0 if ok else 1)
' /usr/lib64/kronosnet/tests/knet_bench_test
```

Exit: 0.

**Output:**

```text
NODE 1 EXIT 0
[info]: waiting host 2 to be reachable
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 2 has no active links
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 2 has no active links
[info]: waiting host 2 to be reachable
[info]: waiting host 2 to be reachable
[knet]: [info] rx: host: 2 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 2 joined
[knet]: [info] host: host: 2 (passive) best link: 0 (pri: 0)
[knet]: [info] pmtud: PMTUD link change for host: 2 link: 0 from 522 to 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[info]: setting up rx thread
[info]: testing with 128 bytes packet size for 1 seconds.
[info]: shutting down rx thread
[knet]: [info] link: Resetting MTU for link 0 because host 2 joined
NODE 2 EXIT 0
[info]: waiting host 1 to be reachable
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
[info]: waiting host 1 to be reachable
[info]: waiting host 1 to be reachable
[knet]: [info] rx: host: 1 link: 0 is up
[knet]: [info] link: Resetting MTU for link 0 because host 1 joined
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [info] pmtud: PMTUD link change for host: 1 link: 0 from 522 to 65481
[knet]: [info] pmtud: Global data MTU changed to: 65481
[info]: setting up rx thread
[info]: waiting for perf rx thread to finish
[perf],1.0043,128,65025,7.9039,64749.1204
[info]: shutting down rx thread
[knet]: [info] link: host: 1 link: 0 is down
[knet]: [info] host: host: 1 (passive) best link: 0 (pri: 0)
[knet]: [WARNING] host: host: 1 has no active links
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/kronosnet/tests/pckt_test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/kronosnet/tests/pckt_test
```

Exit: 0.

**Output:**

```text

Kronosnet network header size printout:

KNET_HEADER_ALL_SIZE: 26
KNET_HEADER_SIZE: 6
KNET_HEADER_PING_SIZE: 26 (20)
KNET_HEADER_PMTUD_SIZE: 9 (3)
KNET_HEADER_DATA_SIZE: 14 (8)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

