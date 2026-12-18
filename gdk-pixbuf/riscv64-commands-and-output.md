# gdk-pixbuf — riscv64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 21 | 21 | 0 |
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gdk-pixbuf-2.44.8-1.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.1 MiB/s |  23.6 MiB |  00m02s
Repositories loaded.
Package           Arch    Version                        Repository        Size
Installing:
 gdk-pixbuf       riscv64 0:2.44.8-1.1.nor.it20261201off @commandline 506.0 KiB
Installing dependencies:
 libjpeg-turbo    riscv64 0:3.2.1-10.1.or                Base         822.0 KiB
 libpng           riscv64 0:1.6.58-10.8.or               Base         200.1 KiB
 libtiff          riscv64 0:4.7.0-6.11.or                Base           1.5 MiB
 shared-mime-info riscv64 0:2.4-5.21.or                  Base           2.6 MiB

Transaction Summary:
 Installing:         5 packages

Total size of inbound packages is 2 MiB. Need to download 1 MiB.
After this operation, 6 MiB extra will be used (install 6 MiB, remove 0 B).
[1/4] libpng-0:1.6.58-10.8.or.riscv64   100% |   4.8 MiB/s | 131.7 KiB |  00m00s
[2/4] libjpeg-turbo-0:3.2.1-10.1.or.ris 100% |   3.9 MiB/s | 331.6 KiB |  00m00s
[3/4] libtiff-0:4.7.0-6.11.or.riscv64   100% |   5.8 MiB/s | 567.5 KiB |  00m00s
[4/4] shared-mime-info-0:2.4-5.21.or.ri 100% |   4.3 MiB/s | 402.9 KiB |  00m00s
--------------------------------------------------------------------------------
[4/4] Total                             100% |   9.7 MiB/s |   1.4 MiB |  00m00s
Running transaction
[1/7] Verify package files              100% | 555.0   B/s |   5.0   B |  00m00s
[2/7] Prepare transaction               100% | 131.0   B/s |   5.0   B |  00m00s
[3/7] Installing libjpeg-turbo-0:3.2.1- 100% |   5.4 MiB/s | 823.7 KiB |  00m00s
[4/7] Installing libtiff-0:4.7.0-6.11.o 100% |   8.3 MiB/s |   1.5 MiB |  00m00s
[5/7] Installing shared-mime-info-0:2.4 100% |  21.5 MiB/s |   2.6 MiB |  00m00s
[6/7] Installing libpng-0:1.6.58-10.8.o 100% |  15.1 MiB/s | 201.4 KiB |  00m00s
[7/7] Installing gdk-pixbuf-0:2.44.8-1. 100% | 174.9 KiB/s | 515.5 KiB |  00m03s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gdk-pixbuf
```

Exit: 0.

```text
gdk-pixbuf-2.44.8-1.1.nor.it20261201off.riscv64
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
libtiff 0:4.7.0-6.11.or.riscv64
shared-mime-info 0:2.4-5.21.or.riscv64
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
… 17 output lines omitted here; the complete original log is linked below …
rpm 0:6.0.1-20.3.or.riscv64
popt 0:1.19-5.2.or.riscv64
gdk-pixbuf 0:2.44.8-1.1.nor.it20261201off.riscv64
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgdk_pixbuf-2.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

```text
library load OK
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/gdk-pixbuf/riscv64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gdk-pixbuf-2.44.8-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/gdk-pixbuf-tests-2.44.8-1.1.nor.it20261201on.riscv64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.4 MiB/s |  23.3 MiB |  00m01s
Repositories loaded.
Package           Arch    Version                       Repository        Size
Installing:
 gdk-pixbuf       riscv64 0:2.44.8-1.1.nor.it20261201on @commandline 506.0 KiB
 gdk-pixbuf-tests riscv64 0:2.44.8-1.1.nor.it20261201on @commandline  18.3 MiB
Installing dependencies:
 libjpeg-turbo    riscv64 0:3.2.1-10.1.or               Base         822.0 KiB
 libpng           riscv64 0:1.6.58-10.8.or              Base         200.1 KiB
 libtiff          riscv64 0:4.7.0-6.11.or               Base           1.5 MiB
 shared-mime-info riscv64 0:2.4-5.21.or                 Base           2.6 MiB

Transaction Summary:
 Installing:         6 packages

Total size of inbound packages is 7 MiB. Need to download 1 MiB.
After this operation, 24 MiB extra will be used (install 24 MiB, remove 0 B).
[1/4] libtiff-0:4.7.0-6.11.or.riscv64   100% |   8.9 MiB/s | 567.5 KiB |  00m00s
[2/4] libpng-0:1.6.58-10.8.or.riscv64   100% |   1.3 MiB/s | 131.7 KiB |  00m00s
[3/4] libjpeg-turbo-0:3.2.1-10.1.or.ris 100% |   2.6 MiB/s | 331.6 KiB |  00m00s
[4/4] shared-mime-info-0:2.4-5.21.or.ri 100% |   4.9 MiB/s | 402.9 KiB |  00m00s
--------------------------------------------------------------------------------
[4/4] Total                             100% |   8.0 MiB/s |   1.4 MiB |  00m00s
Running transaction
[1/8] Verify package files              100% | 176.0   B/s |   6.0   B |  00m00s
[2/8] Prepare transaction               100% | 146.0   B/s |   6.0   B |  00m00s
[3/8] Installing libjpeg-turbo-0:3.2.1- 100% |  44.7 MiB/s | 823.7 KiB |  00m00s
[4/8] Installing libtiff-0:4.7.0-6.11.o 100% |  41.2 MiB/s |   1.5 MiB |  00m00s
[5/8] Installing shared-mime-info-0:2.4 100% |  59.4 MiB/s |   2.6 MiB |  00m00s
[6/8] Installing libpng-0:1.6.58-10.8.o 100% |  15.1 MiB/s | 201.4 KiB |  00m00s
[7/8] Installing gdk-pixbuf-0:2.44.8-1. 100% |  12.0 MiB/s | 515.5 KiB |  00m00s
[8/8] Installing gdk-pixbuf-tests-0:2.4 100% |   6.3 MiB/s |  18.4 MiB |  00m03s
Warning: skipped OpenPGP checks for 2 packages from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gdk-pixbuf gdk-pixbuf-tests
```

Exit: 0.

```text
gdk-pixbuf-2.44.8-1.1.nor.it20261201on.riscv64
gdk-pixbuf-tests-2.44.8-1.1.nor.it20261201on.riscv64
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
libtiff 0:4.7.0-6.11.or.riscv64
shared-mime-info 0:2.4-5.21.or.riscv64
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
gdk-pixbuf-tests 0:2.44.8-1.1.nor.it20261201on.riscv64
glib 0:2.87.1-17.1.or.riscv64
openssl-3 0:3.6.5-2.1.or.riscv64
zchunk 0:1.5.3-5.41.or.riscv64
gpg-pubkey 0:0ecf7bb14ffa0e0f280c91833db57260939a6f60-6a59e7fe.(none)
nghttp2 0:1.69.0-8.13.or.riscv64
… 18 output lines omitted here; the complete original log is linked below …
rpm 0:6.0.1-20.3.or.riscv64
popt 0:1.19-5.2.or.riscv64
gdk-pixbuf 0:2.44.8-1.1.nor.it20261201on.riscv64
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

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/gdk-pixbuf/1_partyanimsm2.gif /usr/libexec/installed-tests/gdk-pixbuf/aero.gif /usr/libexec/installed-tests/gdk-pixbuf/animation /usr/libexec/installed-tests/gdk-pixbuf/bug143608-comment.jpg /usr/libexec/installed-tests/gdk-pixbuf/bug753605-atsize.jpg /usr/libexec/installed-tests/gdk-pixbuf/bug775218.jpg /usr/libexec/installed-tests/gdk-pixbuf/bug775229.pixdata /usr/libexec/installed-tests/gdk-pixbuf/bug775693.pixdata /usr/libexec/installed-tests/gdk-pixbuf/circular-table.gif /usr/libexec/installed-tests/gdk-pixbuf/cve-2015-4491 /usr/libexec/installed-tests/gdk-pixbuf/cve-2015-4491.bmp /usr/libexec/installed-tests/gdk-pixbuf/dpi.jpeg /usr/libexec/installed-tests/gdk-pixbuf/dpi.png /usr/libexec/installed-tests/gdk-pixbuf/dpi.tiff /usr/libexec/installed-tests/gdk-pixbuf/icc-profile.jpeg /usr/libexec/installed-tests/gdk-pixbuf/icc-profile.png /usr/libexec/installed-tests/gdk-pixbuf/issue205.jpg /usr/libexec/installed-tests/gdk-pixbuf/issue70.jpg /usr/libexec/installed-tests/gdk-pixbuf/large.jpg /usr/libexec/installed-tests/gdk-pixbuf/large.png /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-area-updated /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-composite /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-construction /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-dpi /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-fail /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif-circular-table /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icc /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icon-serialize /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-jpeg /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-pixdata /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-randomly-modified /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-readonly-to-mutable /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-reftest /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-resource /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-save /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale-two-step /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-short-gif-write /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-stream /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-threads /usr/libexec/installed-tests/gdk-pixbuf/premature-end.jpg /usr/libexec/installed-tests/gdk-pixbuf/premature-end.png /usr/libexec/installed-tests/gdk-pixbuf/test-animation.ani /usr/libexec/installed-tests/gdk-pixbuf/test-animation.gif /usr/libexec/installed-tests/gdk-pixbuf/test-image-rle.pixdata /usr/libexec/installed-tests/gdk-pixbuf/test-image.pixdata /usr/libexec/installed-tests/gdk-pixbuf/test-image.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/CVE-2017-2862.jpg /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/CVE-2022-48622.ani /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/DoS.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/androstanRezeptor.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug776694.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug777315.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug778204.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug778584.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug779012.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug779016-infinite.icns /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug780269.tif /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug784903-overflow-dimensions.tiff /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug785973.gif.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug793470-crasher.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/colormap-image-without-colormap.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/empty-file.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/hang_114.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.2.gif.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.2.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.2.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.gif.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.4.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.4.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.5.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.6.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.7.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.8.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/issue-95-too-narrow.xpm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/issue-95-too-short.xpm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/issue-95.xpm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/overflow-codes-max.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/overflow-codes.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/overflow.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/255-codes.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/255-codes.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes-clear.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes-clear.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/TESTS /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.rgba
```

Exit: 0.

```text
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
… 28 output lines omitted here; the complete original log is linked below …
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
```

#### owners-001

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.0.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.0.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.1.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.1.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.2.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.2.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.3.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.3.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.0.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.0.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.1.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.1.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.2.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.2.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.3.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.3.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image-explicit-zero-delay.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image-explicit-zero-delay.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-no-delays.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-no-delays.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-speed.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-speed.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-zero-delays.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-zero-delays.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.0.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.0.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.1.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.1.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.2.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.2.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.3.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.3.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/checkerboard.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/checkerboard.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/comment.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/comment.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth1.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth1.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth2.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth2.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth3.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth3.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth4.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth4.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth5.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth5.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth6.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth6.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth7.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth7.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth8.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth8.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/disabled-transparent.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/disabled-transparent.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-keep.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-keep.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-none.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-none.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-background.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-background.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-previous.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-previous.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/double-clears.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/double-clears.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/empty.icc /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/empty.xmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-data.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-data.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-pixels.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-pixels.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors-transparent.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors-transparent.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a-animation.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a-animation.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile-empty.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile-empty.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile.gif
```

Exit: 0.

```text
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
… 28 output lines omitted here; the complete original log is linked below …
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
```

#### owners-002

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-height.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-height.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-size.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-size.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-width.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-width.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-combine.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-combine.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-overlap.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-overlap.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/interlace.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/interlace.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-ascii-comment.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-ascii-comment.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-background.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-background.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-code.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-code.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-colors.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-colors.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-transparent.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-transparent.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-utf8-comment.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-utf8-comment.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-codes.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-codes.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-comment.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-comment.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/local-color-table.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/local-color-table.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-animexts.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-animexts.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer_max.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer_max.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-infinite.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-infinite.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-max.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-max.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-once.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-once.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/many-clears.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/many-clears.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-codes.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-codes.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-size.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-size.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear-and-eoi.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear-and-eoi.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-data.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-data.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-eoi.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-eoi.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-global-color-table.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-global-color-table.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-application-extension.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-application-extension.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-comment.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-comment.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes-max.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes-max.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/plain-text.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/plain-text.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/random-image.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/random-image.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/random_image.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/sRGB.icc /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/test.xmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent-dot.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent-dot.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent.conf
```

Exit: 0.

```text
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
… 28 output lines omitted here; the complete original log is linked below …
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
```

#### owners-003

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-application-extension.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-application-extension.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-extension.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-extension.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-dot.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-dot.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-hline2.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-hline2.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data-empty.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data-empty.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-height.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-height.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-size.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-size.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-width.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-width.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bad-header.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bmp-line-overflow.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775232.pnm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775242.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775648.qtif /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775697.jpg /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug776040.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/crash.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/decodecolormap.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/invalid.1.xpm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/invalid.2.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/invalid.4.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.jpeg /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.tiff /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.xbm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.xpm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.2.jpeg /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.2.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.2.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.3.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.4.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug696331.png.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug696331.png.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug785447.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug785447.ico.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/cat.jpg /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/cat.jpg.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/colormap-too-small.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/colormap-too-small.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/mandatory-bitmasks.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/mandatory-bitmasks.bmp.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels-2.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels-2.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/squares.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/squares.ico.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-left.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-right.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-left.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-right.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-left.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-right.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-left.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-right.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-left.tga.ref.png
```

Exit: 0.

```text
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
… 28 output lines omitted here; the complete original log is linked below …
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
```

#### owners-004

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-opaque.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-opaque.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo.ref.png /usr/share/installed-tests/gdk-pixbuf/animation.test /usr/share/installed-tests/gdk-pixbuf/cve-2015-4491.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-area-updated.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-composite.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-construction.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-dpi.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-fail.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-gif-circular-table.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-gif.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-icc.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-icon-serialize.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-jpeg.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-pixdata.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-randomly-modified.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-readonly-to-mutable.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-reftest.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-resource.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-save.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-scale-two-step.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-scale.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-short-gif-write.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-stream.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-threads.test
```

Exit: 0.

```text
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
… 6 output lines omitted here; the complete original log is linked below …
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
```

#### rpm-verify

```sh
rpm -V gdk-pixbuf gdk-pixbuf-tests
```

Exit: 1.

```text
.M.......  g /usr/lib64/gdk-pixbuf-2.0/2.10.0/loaders.cache
```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgdk_pixbuf-2.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

```text
library load OK
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/gdk-pixbuf/1_partyanimsm2.gif /usr/libexec/installed-tests/gdk-pixbuf/aero.gif /usr/libexec/installed-tests/gdk-pixbuf/animation /usr/libexec/installed-tests/gdk-pixbuf/bug143608-comment.jpg /usr/libexec/installed-tests/gdk-pixbuf/bug753605-atsize.jpg /usr/libexec/installed-tests/gdk-pixbuf/bug775218.jpg /usr/libexec/installed-tests/gdk-pixbuf/bug775229.pixdata /usr/libexec/installed-tests/gdk-pixbuf/bug775693.pixdata /usr/libexec/installed-tests/gdk-pixbuf/circular-table.gif /usr/libexec/installed-tests/gdk-pixbuf/cve-2015-4491 /usr/libexec/installed-tests/gdk-pixbuf/cve-2015-4491.bmp /usr/libexec/installed-tests/gdk-pixbuf/dpi.jpeg /usr/libexec/installed-tests/gdk-pixbuf/dpi.png /usr/libexec/installed-tests/gdk-pixbuf/dpi.tiff /usr/libexec/installed-tests/gdk-pixbuf/icc-profile.jpeg /usr/libexec/installed-tests/gdk-pixbuf/icc-profile.png /usr/libexec/installed-tests/gdk-pixbuf/issue205.jpg /usr/libexec/installed-tests/gdk-pixbuf/issue70.jpg /usr/libexec/installed-tests/gdk-pixbuf/large.jpg /usr/libexec/installed-tests/gdk-pixbuf/large.png /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-area-updated /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-composite /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-construction /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-dpi /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-fail /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif-circular-table /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icc /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icon-serialize /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-jpeg /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-pixdata /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-randomly-modified /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-readonly-to-mutable /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-reftest /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-resource /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-save /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale-two-step /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-short-gif-write /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-stream /usr/libexec/installed-tests/gdk-pixbuf/pixbuf-threads /usr/libexec/installed-tests/gdk-pixbuf/premature-end.jpg /usr/libexec/installed-tests/gdk-pixbuf/premature-end.png /usr/libexec/installed-tests/gdk-pixbuf/test-animation.ani /usr/libexec/installed-tests/gdk-pixbuf/test-animation.gif /usr/libexec/installed-tests/gdk-pixbuf/test-image-rle.pixdata /usr/libexec/installed-tests/gdk-pixbuf/test-image.pixdata /usr/libexec/installed-tests/gdk-pixbuf/test-image.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/CVE-2017-2862.jpg /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/CVE-2022-48622.ani /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/DoS.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/androstanRezeptor.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug776694.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug777315.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug778204.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug778584.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug779012.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug779016-infinite.icns /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug780269.tif /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug784903-overflow-dimensions.tiff /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug785973.gif.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug793470-crasher.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/colormap-image-without-colormap.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/empty-file.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/hang_114.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.2.gif.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.2.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.2.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.gif.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.4.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.4.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.5.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.6.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.7.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.8.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/issue-95-too-narrow.xpm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/issue-95-too-short.xpm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/issue-95.xpm /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/overflow-codes-max.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/overflow-codes.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/overflow.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/255-codes.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/255-codes.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes-clear.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes-clear.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/TESTS /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.rgba
```

Exit: 0.

```text
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
… 28 output lines omitted here; the complete original log is linked below …
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
```

#### inventory-owners-001

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.0.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.0.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.1.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.1.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.2.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.2.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.3.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.3.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.0.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.0.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.1.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.1.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.2.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.2.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.3.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.3.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image-explicit-zero-delay.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image-explicit-zero-delay.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-no-delays.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-no-delays.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-speed.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-speed.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-zero-delays.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-zero-delays.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.0.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.0.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.1.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.1.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.2.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.2.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.3.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.3.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/checkerboard.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/checkerboard.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/comment.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/comment.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth1.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth1.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth2.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth2.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth3.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth3.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth4.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth4.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth5.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth5.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth6.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth6.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth7.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth7.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth8.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth8.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/disabled-transparent.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/disabled-transparent.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-keep.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-keep.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-none.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-none.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-background.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-background.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-previous.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-previous.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/double-clears.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/double-clears.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/empty.icc /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/empty.xmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-data.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-data.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-pixels.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-pixels.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors-transparent.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors-transparent.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a-animation.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a-animation.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile-empty.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile-empty.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile.gif
```

Exit: 0.

```text
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
… 28 output lines omitted here; the complete original log is linked below …
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
```

#### inventory-owners-002

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-height.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-height.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-size.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-size.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-width.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-width.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-combine.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-combine.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-overlap.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-overlap.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/interlace.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/interlace.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-ascii-comment.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-ascii-comment.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-background.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-background.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-code.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-code.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-colors.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-colors.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-transparent.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-transparent.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-utf8-comment.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-utf8-comment.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-codes.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-codes.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-comment.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-comment.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/local-color-table.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/local-color-table.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-animexts.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-animexts.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer_max.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer_max.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-infinite.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-infinite.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-max.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-max.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-once.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-once.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/many-clears.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/many-clears.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-codes.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-codes.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-size.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-size.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear-and-eoi.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear-and-eoi.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-data.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-data.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-eoi.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-eoi.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-global-color-table.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-global-color-table.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-application-extension.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-application-extension.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-comment.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-comment.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes-max.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes-max.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/plain-text.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/plain-text.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/random-image.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/random-image.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/random_image.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/sRGB.icc /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/test.xmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent-dot.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent-dot.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent.conf
```

Exit: 0.

```text
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
… 28 output lines omitted here; the complete original log is linked below …
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
```

#### inventory-owners-003

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-application-extension.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-application-extension.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-extension.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-extension.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-dot.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-dot.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-hline2.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-hline2.rgba /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data-empty.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data-empty.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-height.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-height.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-size.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-size.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-width.conf /usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-width.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bad-header.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bmp-line-overflow.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775232.pnm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775242.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775648.qtif /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775697.jpg /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug776040.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/crash.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/decodecolormap.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/invalid.1.xpm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/invalid.2.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/invalid.4.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.gif /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.jpeg /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.tiff /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.xbm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.xpm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.2.jpeg /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.2.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.2.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.3.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.4.ppm /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug696331.png.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug696331.png.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug785447.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug785447.ico.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/cat.jpg /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/cat.jpg.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/colormap-too-small.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/colormap-too-small.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/mandatory-bitmasks.bmp /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/mandatory-bitmasks.bmp.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels-2.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels-2.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/squares.ico /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/squares.ico.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-left.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-right.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-left.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-right.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-left.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-right.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-left.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-right.tga.disabled /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-left.tga.ref.png
```

Exit: 0.

```text
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
… 28 output lines omitted here; the complete original log is linked below …
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
```

#### inventory-owners-004

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-opaque.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-opaque.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-left.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-left.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-right.tga /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-right.tga.ref.png /usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo.ref.png /usr/share/installed-tests/gdk-pixbuf/animation.test /usr/share/installed-tests/gdk-pixbuf/cve-2015-4491.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-area-updated.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-composite.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-construction.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-dpi.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-fail.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-gif-circular-table.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-gif.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-icc.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-icon-serialize.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-jpeg.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-pixdata.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-randomly-modified.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-readonly-to-mutable.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-reftest.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-resource.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-save.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-scale-two-step.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-scale.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-short-gif-write.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-stream.test /usr/share/installed-tests/gdk-pixbuf/pixbuf-threads.test
```

Exit: 0.

```text
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
… 6 output lines omitted here; the complete original log is linked below …
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
gdk-pixbuf-tests
```

#### inventory-rpm-integrity

```sh
rpm -V gdk-pixbuf gdk-pixbuf-tests
```

Exit: 1.

```text
.M.......  g /usr/lib64/gdk-pixbuf-2.0/2.10.0/loaders.cache
```

#### entry-00000

```sh
/usr/libexec/installed-tests/gdk-pixbuf/animation
```

Exit: 0.

```text
TAP version 14
# random seed: R02S15f1342941de0f42153e937363c904d8
1..2
# Start of animation tests
ok 1 /animation/gif
ok 2 /animation/ani
# End of animation tests
```

#### entry-00001

```sh
/usr/libexec/installed-tests/gdk-pixbuf/cve-2015-4491
```

Exit: 0.

```text
TAP version 14
# random seed: R02S6b2404d780b1b12e6b4b2f7afb80c94e
1..4
# Start of pixbuf tests
# Start of cve-2015-4491 tests
ok 1 /pixbuf/cve-2015-4491/original
ok 2 /pixbuf/cve-2015-4491/scale-overflow
ok 3 /pixbuf/cve-2015-4491/scale-x-overflow
ok 4 /pixbuf/cve-2015-4491/scale-y-overflow
# End of cve-2015-4491 tests
# End of pixbuf tests
```

#### entry-00002

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-area-updated
```

Exit: 0.

```text
TAP version 14
# random seed: R02S6608d394fe57d981ab21dd80efb83811
1..4
# Start of pixbuf tests
# Start of area-updated tests
ok 1 /pixbuf/area-updated/ico
# slow test /pixbuf/area-updated/ico executed in 0.52 secs
ok 2 /pixbuf/area-updated/gif
ok 3 /pixbuf/area-updated/gif2
ok 4 /pixbuf/area-updated/gif3
# End of area-updated tests
# End of pixbuf tests
```

#### entry-00003

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-composite
```

Exit: 0.

```text
TAP version 14
# random seed: R02Se40e25d26b18a9ba326ef43143cec1c8
1..2
# Start of pixbuf tests
ok 1 /pixbuf/composite1
ok 2 /pixbuf/composite2
# End of pixbuf tests
```

#### entry-00004

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-construction
```

Exit: 0.

```text
TAP version 14
# random seed: R02S78b2c1fcfc2f2dd012d85463c84b40bc
1..3
# Start of pixbuf tests
# Start of construction tests
ok 1 /pixbuf/construction/no_construct_properties
ok 2 /pixbuf/construction/pixels
ok 3 /pixbuf/construction/bytes
# End of construction tests
# End of pixbuf tests
```

#### entry-00005

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-dpi
```

Exit: 0.

```text
TAP version 14
# random seed: R02S0599ced92041ba2e57417dbcf1a18eda
1..6
# Start of pixbuf tests
# Start of dpi tests
ok 1 /pixbuf/dpi/png
ok 2 /pixbuf/dpi/png-incremental
ok 3 /pixbuf/dpi/jpeg
ok 4 /pixbuf/dpi/jpeg-incremental
ok 5 /pixbuf/dpi/tiff
ok 6 /pixbuf/dpi/tiff-incremental
# End of dpi tests
# End of pixbuf tests
```

#### entry-00006

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-fail
```

Exit: 0.

```text
TAP version 14
# random seed: R02S324a197a9e5d848edab4fc9069ebab06
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..82
# Start of pixbuf tests
# Start of fail_tiny tests
ok 1 /pixbuf/fail_tiny/CVE-2017-2862.jpg
ok 2 /pixbuf/fail_tiny/CVE-2022-48622.ani
ok 3 /pixbuf/fail_tiny/DoS.tga
ok 4 /pixbuf/fail_tiny/androstanRezeptor.tga
ok 5 /pixbuf/fail_tiny/bug776694.bmp
ok 6 /pixbuf/fail_tiny/bug777315.bmp
ok 7 /pixbuf/fail_tiny/bug778204.ico
ok 8 /pixbuf/fail_tiny/bug778584.gif
ok 9 /pixbuf/fail_tiny/bug779012.ico
ok 10 /pixbuf/fail_tiny/bug779016-infinite.icns
ok 11 /pixbuf/fail_tiny/bug780269.tif
ok 12 /pixbuf/fail_tiny/bug784903-overflow-dimensions.tiff
ok 13 /pixbuf/fail_tiny/bug785973.gif.disabled # SKIP format not supported
ok 14 /pixbuf/fail_tiny/bug793470-crasher.png
ok 15 /pixbuf/fail_tiny/colormap-image-without-colormap.tga
ok 16 /pixbuf/fail_tiny/empty-file.tga
ok 17 /pixbuf/fail_tiny/hang_114.gif
ok 18 /pixbuf/fail_tiny/invalid.1.bmp
… 3 output lines omitted here; the complete original log is linked below …
ok 22 /pixbuf/fail_tiny/invalid.1.ppm
ok 23 /pixbuf/fail_tiny/invalid.2.gif.disabled # SKIP format not supported
ok 24 /pixbuf/fail_tiny/invalid.2.png
ok 25 /pixbuf/fail_tiny/invalid.2.ppm
ok 26 /pixbuf/fail_tiny/invalid.3.gif.disabled # SKIP format not supported
ok 27 /pixbuf/fail_tiny/invalid.3.ico
… 7 output lines omitted here; the complete original log is linked below …
ok 35 /pixbuf/fail_tiny/invalid.8.ppm
ok 36 /pixbuf/fail_tiny/issue-95-too-narrow.xpm # SKIP format not supported
ok 37 /pixbuf/fail_tiny/issue-95-too-short.xpm # SKIP format not supported
ok 38 /pixbuf/fail_tiny/issue-95.xpm # SKIP format not supported
ok 39 /pixbuf/fail_tiny/overflow-codes-max.gif
ok 40 /pixbuf/fail_tiny/overflow-codes.gif
ok 41 /pixbuf/fail_tiny/overflow.tga
# End of fail_tiny tests
# Start of fail_huge tests
ok 42 /pixbuf/fail_huge/CVE-2017-2862.jpg
ok 43 /pixbuf/fail_huge/CVE-2022-48622.ani
ok 44 /pixbuf/fail_huge/DoS.tga
ok 45 /pixbuf/fail_huge/androstanRezeptor.tga
ok 46 /pixbuf/fail_huge/bug776694.bmp
ok 47 /pixbuf/fail_huge/bug777315.bmp
ok 48 /pixbuf/fail_huge/bug778204.ico
ok 49 /pixbuf/fail_huge/bug778584.gif
ok 50 /pixbuf/fail_huge/bug779012.ico
ok 51 /pixbuf/fail_huge/bug779016-infinite.icns
ok 52 /pixbuf/fail_huge/bug780269.tif
ok 53 /pixbuf/fail_huge/bug784903-overflow-dimensions.tiff
ok 54 /pixbuf/fail_huge/bug785973.gif.disabled # SKIP format not supported
ok 55 /pixbuf/fail_huge/bug793470-crasher.png
ok 56 /pixbuf/fail_huge/colormap-image-without-colormap.tga
ok 57 /pixbuf/fail_huge/empty-file.tga
ok 58 /pixbuf/fail_huge/hang_114.gif
ok 59 /pixbuf/fail_huge/invalid.1.bmp
ok 60 /pixbuf/fail_huge/invalid.1.gif
ok 61 /pixbuf/fail_huge/invalid.1.ico
ok 62 /pixbuf/fail_huge/invalid.1.png
ok 63 /pixbuf/fail_huge/invalid.1.ppm
ok 64 /pixbuf/fail_huge/invalid.2.gif.disabled # SKIP format not supported
ok 65 /pixbuf/fail_huge/invalid.2.png
ok 66 /pixbuf/fail_huge/invalid.2.ppm
ok 67 /pixbuf/fail_huge/invalid.3.gif.disabled # SKIP format not supported
ok 68 /pixbuf/fail_huge/invalid.3.ico
ok 69 /pixbuf/fail_huge/invalid.3.png
ok 70 /pixbuf/fail_huge/invalid.3.ppm
ok 71 /pixbuf/fail_huge/invalid.4.gif
ok 72 /pixbuf/fail_huge/invalid.4.png
ok 73 /pixbuf/fail_huge/invalid.5.ppm
ok 74 /pixbuf/fail_huge/invalid.6.ppm
ok 75 /pixbuf/fail_huge/invalid.7.ppm
ok 76 /pixbuf/fail_huge/invalid.8.ppm
ok 77 /pixbuf/fail_huge/issue-95-too-narrow.xpm # SKIP format not supported
ok 78 /pixbuf/fail_huge/issue-95-too-short.xpm # SKIP format not supported
ok 79 /pixbuf/fail_huge/issue-95.xpm # SKIP format not supported
ok 80 /pixbuf/fail_huge/overflow-codes-max.gif
ok 81 /pixbuf/fail_huge/overflow-codes.gif
ok 82 /pixbuf/fail_huge/overflow.tga
# End of fail_huge tests
# End of pixbuf tests
```

#### entry-00007

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif-circular-table
```

Exit: 0.

```text
TAP version 14
# random seed: R02S89768b3c32680e03ebdf1f85c05e8cfa
1..1
# Start of pixbuf tests
# Start of gif tests
ok 1 /pixbuf/gif/circular-table
# End of gif tests
# End of pixbuf tests
```

#### entry-00008

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif
```

Exit: 0.

```text
TAP version 14
# random seed: R02S2add6a36de0d4b5bcedef2ed91bd8157
1..66
# Start of pixbuf tests
# Start of gif tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /pixbuf/gif/depth1
ok 2 /pixbuf/gif/depth2
ok 3 /pixbuf/gif/depth3
ok 4 /pixbuf/gif/depth4
ok 5 /pixbuf/gif/depth5
ok 6 /pixbuf/gif/depth6
ok 7 /pixbuf/gif/depth7
ok 8 /pixbuf/gif/depth8
ok 9 /pixbuf/gif/four-colors
ok 10 /pixbuf/gif/local-color-table
ok 11 /pixbuf/gif/no-global-color-table
ok 12 /pixbuf/gif/zero-width
ok 13 /pixbuf/gif/zero-height
ok 14 /pixbuf/gif/zero-size
ok 15 /pixbuf/gif/invalid-background
ok 16 /pixbuf/gif/all-reds
ok 17 /pixbuf/gif/all-greens
ok 18 /pixbuf/gif/all-blues
… 2 output lines omitted here; the complete original log is linked below …
ok 21 /pixbuf/gif/image-overlap-bg
ok 22 /pixbuf/gif/image-outside-bg
ok 23 /pixbuf/gif/missing-pixels
ok 24 /pixbuf/gif/extra-pixels
ok 25 /pixbuf/gif/extra-data
ok 26 /pixbuf/gif/no-clear
ok 27 /pixbuf/gif/no-eoi
ok 28 /pixbuf/gif/no-clear-and-eoi
ok 29 /pixbuf/gif/invalid-colors
ok 30 /pixbuf/gif/max-width
ok 31 /pixbuf/gif/max-height
ok 32 /pixbuf/gif/4095-codes-clear
ok 33 /pixbuf/gif/4095-codes
ok 34 /pixbuf/gif/255-codes
ok 35 /pixbuf/gif/large-codes
ok 36 /pixbuf/gif/max-codes
ok 37 /pixbuf/gif/transparent
ok 38 /pixbuf/gif/invalid-transparent
ok 39 /pixbuf/gif/disabled-transparent
ok 40 /pixbuf/gif/loop-infinite
ok 41 /pixbuf/gif/loop-once
ok 42 /pixbuf/gif/loop-max
ok 43 /pixbuf/gif/loop-buffer
ok 44 /pixbuf/gif/loop-buffer_max
ok 45 /pixbuf/gif/loop-animexts
ok 46 /pixbuf/gif/animation
ok 47 /pixbuf/gif/animation-speed
ok 48 /pixbuf/gif/animation-no-delays
ok 49 /pixbuf/gif/animation-zero-delays
ok 50 /pixbuf/gif/dispose-none
ok 51 /pixbuf/gif/dispose-keep
ok 52 /pixbuf/gif/dispose-restore-background
ok 53 /pixbuf/gif/comment
ok 54 /pixbuf/gif/large-comment
ok 55 /pixbuf/gif/nul-comment
ok 56 /pixbuf/gif/invalid-ascii-comment
ok 57 /pixbuf/gif/invalid-utf8-comment
ok 58 /pixbuf/gif/plain-text
ok 59 /pixbuf/gif/xmp-data
ok 60 /pixbuf/gif/xmp-data-empty
ok 61 /pixbuf/gif/icc-color-profile
ok 62 /pixbuf/gif/icc-color-profile-empty
ok 63 /pixbuf/gif/unknown-application-extension
ok 64 /pixbuf/gif/nul-application-extension
ok 65 /pixbuf/gif/gif87a
ok 66 /pixbuf/gif/gif87a-animation
# End of gif tests
# End of pixbuf tests
```

#### entry-00009

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icc
```

Exit: 0.

```text
TAP version 14
# random seed: R02S784e032ce90f540407e678843bda5535
1..4
# Start of pixbuf tests
# Start of icc tests
ok 1 /pixbuf/icc/png
ok 2 /pixbuf/icc/jpeg
# Start of png tests
ok 3 /pixbuf/icc/png/incremental
# End of png tests
# Start of jpeg tests
ok 4 /pixbuf/icc/jpeg/incremental
# End of jpeg tests
# End of icc tests
# End of pixbuf tests
```

#### entry-00010

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icon-serialize
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sb2c512f9c844b30f6f6102e2420bbdbf
1..1
# Start of pixbuf tests
# Start of icon tests
ok 1 /pixbuf/icon/serialize
# End of icon tests
# End of pixbuf tests
```

#### entry-00011

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-jpeg
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sad462af7e77dcc26f3fa8a3df300dd5f
1..4
# Start of pixbuf tests
# Start of jpeg tests
ok 1 /pixbuf/jpeg/inverted_cmyk_jpeg
ok 2 /pixbuf/jpeg/bug775218
ok 3 /pixbuf/jpeg/at_size
ok 4 /pixbuf/jpeg/issue70
# End of jpeg tests
# End of pixbuf tests
```

#### entry-00012

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-pixdata
```

Exit: 0.

```text
TAP version 14
# random seed: R02S215d17283b9fb9a204841b93049c4e75
1..4
# Start of pixbuf tests
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 48
# GdkPixbuf-DEBUG: 	Rowstride: 192, Length: 9240
# GdkPixbuf-DEBUG: 	Copy pixels == false
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 48
# GdkPixbuf-DEBUG: 	Rowstride: 192, Length: 9240
# GdkPixbuf-DEBUG: 	Copy pixels == false
ok 1 /pixbuf/pixdata
# Start of pixdata tests
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 89 x 96
# GdkPixbuf-DEBUG: 	Rowstride: 356, Length: 34200
# GdkPixbuf-DEBUG: 	Copy pixels == false
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding rle
# GdkPixbuf-DEBUG: 	Dimensions: 89 x 96
# GdkPixbuf-DEBUG: 	Rowstride: 356, Length: 8406
# GdkPixbuf-DEBUG: 	Copy pixels == false
ok 2 /pixbuf/pixdata/success
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 4144
# GdkPixbuf-DEBUG: 	Rowstride: 256, Length: 80
# GdkPixbuf-DEBUG: 	Copy pixels == true
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 4144
# GdkPixbuf-DEBUG: 	Rowstride: 256, Length: 80
# GdkPixbuf-DEBUG: 	Copy pixels == false
ok 3 /pixbuf/pixdata/bug775693
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 4144
# GdkPixbuf-DEBUG: 	Rowstride: 256, Length: 80
# GdkPixbuf-DEBUG: 	Copy pixels == true
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 4144
# GdkPixbuf-DEBUG: 	Rowstride: 256, Length: 80
# GdkPixbuf-DEBUG: 	Copy pixels == false
ok 4 /pixbuf/pixdata/bug775229
# End of pixdata tests
# End of pixbuf tests
```

#### entry-00013

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-randomly-modified
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sa0c2a74c78537c1ab1e783043d460afd
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# Modified image is written to pixbuf-randomly-modified-image
1..67
# Start of pixbuf tests
# Start of randomly-modified tests
ok 1 /pixbuf/randomly-modified/bad-header.ico
ok 2 /pixbuf/randomly-modified/bmp-line-overflow.bmp
ok 3 /pixbuf/randomly-modified/bug775232.pnm
ok 4 /pixbuf/randomly-modified/bug775242.bmp
ok 5 /pixbuf/randomly-modified/bug775648.qtif
ok 6 /pixbuf/randomly-modified/bug775697.jpg
ok 7 /pixbuf/randomly-modified/bug776040.ico
ok 8 /pixbuf/randomly-modified/crash.ico
ok 9 /pixbuf/randomly-modified/decodecolormap.bmp
ok 10 /pixbuf/randomly-modified/invalid.1.xpm
ok 11 /pixbuf/randomly-modified/invalid.2.ico
ok 12 /pixbuf/randomly-modified/invalid.4.ppm
ok 13 /pixbuf/randomly-modified/valid.1.bmp
ok 14 /pixbuf/randomly-modified/valid.1.gif
ok 15 /pixbuf/randomly-modified/valid.1.jpeg
ok 16 /pixbuf/randomly-modified/valid.1.png
ok 17 /pixbuf/randomly-modified/valid.1.ppm
… 7 output lines omitted here; the complete original log is linked below …
ok 24 /pixbuf/randomly-modified/valid.2.tga
ok 25 /pixbuf/randomly-modified/valid.3.ppm
ok 26 /pixbuf/randomly-modified/valid.4.ppm
# Start of fail tests
ok 27 /pixbuf/randomly-modified/fail/CVE-2017-2862.jpg
ok 28 /pixbuf/randomly-modified/fail/CVE-2022-48622.ani
ok 29 /pixbuf/randomly-modified/fail/DoS.tga
ok 30 /pixbuf/randomly-modified/fail/androstanRezeptor.tga
ok 31 /pixbuf/randomly-modified/fail/bug776694.bmp
ok 32 /pixbuf/randomly-modified/fail/bug777315.bmp
ok 33 /pixbuf/randomly-modified/fail/bug778204.ico
ok 34 /pixbuf/randomly-modified/fail/bug778584.gif
ok 35 /pixbuf/randomly-modified/fail/bug779012.ico
ok 36 /pixbuf/randomly-modified/fail/bug779016-infinite.icns
ok 37 /pixbuf/randomly-modified/fail/bug780269.tif
ok 38 /pixbuf/randomly-modified/fail/bug784903-overflow-dimensions.tiff
ok 39 /pixbuf/randomly-modified/fail/bug785973.gif.disabled
ok 40 /pixbuf/randomly-modified/fail/bug793470-crasher.png
ok 41 /pixbuf/randomly-modified/fail/colormap-image-without-colormap.tga
ok 42 /pixbuf/randomly-modified/fail/empty-file.tga
ok 43 /pixbuf/randomly-modified/fail/hang_114.gif
ok 44 /pixbuf/randomly-modified/fail/invalid.1.bmp
ok 45 /pixbuf/randomly-modified/fail/invalid.1.gif
ok 46 /pixbuf/randomly-modified/fail/invalid.1.ico
ok 47 /pixbuf/randomly-modified/fail/invalid.1.png
ok 48 /pixbuf/randomly-modified/fail/invalid.1.ppm
ok 49 /pixbuf/randomly-modified/fail/invalid.2.gif.disabled
ok 50 /pixbuf/randomly-modified/fail/invalid.2.png
ok 51 /pixbuf/randomly-modified/fail/invalid.2.ppm
ok 52 /pixbuf/randomly-modified/fail/invalid.3.gif.disabled
ok 53 /pixbuf/randomly-modified/fail/invalid.3.ico
ok 54 /pixbuf/randomly-modified/fail/invalid.3.png
ok 55 /pixbuf/randomly-modified/fail/invalid.3.ppm
ok 56 /pixbuf/randomly-modified/fail/invalid.4.gif
ok 57 /pixbuf/randomly-modified/fail/invalid.4.png
ok 58 /pixbuf/randomly-modified/fail/invalid.5.ppm
ok 59 /pixbuf/randomly-modified/fail/invalid.6.ppm
ok 60 /pixbuf/randomly-modified/fail/invalid.7.ppm
ok 61 /pixbuf/randomly-modified/fail/invalid.8.ppm
ok 62 /pixbuf/randomly-modified/fail/issue-95-too-narrow.xpm
ok 63 /pixbuf/randomly-modified/fail/issue-95-too-short.xpm
ok 64 /pixbuf/randomly-modified/fail/issue-95.xpm
ok 65 /pixbuf/randomly-modified/fail/overflow-codes-max.gif
ok 66 /pixbuf/randomly-modified/fail/overflow-codes.gif
ok 67 /pixbuf/randomly-modified/fail/overflow.tga
# End of fail tests
# End of randomly-modified tests
# End of pixbuf tests
```

#### entry-00014

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-readonly-to-mutable
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sbc8c46136fe457c3626d2de20af37bbf
1..2
# Start of pixbuf tests
# Start of readonly tests
ok 1 /pixbuf/readonly/mutate
ok 2 /pixbuf/readonly/readpixelbytes
# End of readonly tests
# End of pixbuf tests
```

#### entry-00015

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-reftest
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sa3a81e35bbf676a2b4c85673a7ec08aa
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..52
# Start of pixbuf tests
# Start of reftest tests
ok 1 /pixbuf/reftest/bug696331.png.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug785447.ico.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug785447.ico'
ok 2 /pixbuf/reftest/bug785447.ico
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/cat.jpg.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/cat.jpg'
ok 3 /pixbuf/reftest/cat.jpg
ok 4 /pixbuf/reftest/colormap-too-small.tga.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/mandatory-bitmasks.bmp.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/mandatory-bitmasks.bmp'
ok 5 /pixbuf/reftest/mandatory-bitmasks.bmp
ok 6 /pixbuf/reftest/rle-too-many-pixels-2.tga.disabled # SKIP format not supported
ok 7 /pixbuf/reftest/rle-too-many-pixels.tga.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/squares.ico.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/squares.ico'
ok 8 /pixbuf/reftest/squares.ico
# Start of tga tests
ok 9 /pixbuf/reftest/tga/gtk-logo-16bpp-bottom-left.tga.disabled # SKIP format not supported
ok 10 /pixbuf/reftest/tga/gtk-logo-16bpp-bottom-right.tga.disabled # SKIP format not supported
ok 11 /pixbuf/reftest/tga/gtk-logo-16bpp-top-left.tga.disabled # SKIP format not supported
ok 12 /pixbuf/reftest/tga/gtk-logo-16bpp-top-right.tga.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-left.tga'
… 14 output lines omitted here; the complete original log is linked below …
ok 20 /pixbuf/reftest/tga/gtk-logo-32bpp-top-right.tga
ok 21 /pixbuf/reftest/tga/gtk-logo-cmap-8bpp-bottom-left.tga.disabled # SKIP format not supported
ok 22 /pixbuf/reftest/tga/gtk-logo-cmap-8bpp-bottom-right.tga.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-left.tga'
… 2 output lines omitted here; the complete original log is linked below …
ok 24 /pixbuf/reftest/tga/gtk-logo-cmap-8bpp-top-right.tga
ok 25 /pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-bottom-left.tga.disabled # SKIP format not supported
ok 26 /pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-bottom-right.tga.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-left.tga'
… 6 output lines omitted here; the complete original log is linked below …
ok 30 /pixbuf/reftest/tga/gtk-logo-gray-16bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-left.tga'
ok 31 /pixbuf/reftest/tga/gtk-logo-gray-16bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-right.tga'
ok 32 /pixbuf/reftest/tga/gtk-logo-gray-16bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-left.tga'
ok 33 /pixbuf/reftest/tga/gtk-logo-gray-8bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-right.tga'
ok 34 /pixbuf/reftest/tga/gtk-logo-gray-8bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-left.tga'
ok 35 /pixbuf/reftest/tga/gtk-logo-gray-8bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-right.tga'
ok 36 /pixbuf/reftest/tga/gtk-logo-gray-8bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga'
ok 37 /pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga'
ok 38 /pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-left.tga'
ok 39 /pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-right.tga'
ok 40 /pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga'
ok 41 /pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga'
ok 42 /pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-left.tga'
ok 43 /pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-right.tga'
ok 44 /pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-left.tga'
ok 45 /pixbuf/reftest/tga/gtk-logo-rle-24bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-right.tga'
ok 46 /pixbuf/reftest/tga/gtk-logo-rle-24bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-left.tga'
ok 47 /pixbuf/reftest/tga/gtk-logo-rle-24bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-right.tga'
ok 48 /pixbuf/reftest/tga/gtk-logo-rle-24bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-left.tga'
ok 49 /pixbuf/reftest/tga/gtk-logo-rle-32bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-right.tga'
ok 50 /pixbuf/reftest/tga/gtk-logo-rle-32bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-left.tga'
ok 51 /pixbuf/reftest/tga/gtk-logo-rle-32bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-right.tga'
ok 52 /pixbuf/reftest/tga/gtk-logo-rle-32bpp-top-right.tga
# End of tga tests
# End of reftest tests
# End of pixbuf tests
```

#### entry-00016

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-resource
```

Exit: 0.

```text
TAP version 14
# random seed: R02S40c0e3e83595f33150e8033cb7ba20d1
1..2
# Start of pixbuf tests
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 48
# GdkPixbuf-DEBUG: 	Rowstride: 192, Length: 9240
# GdkPixbuf-DEBUG: 	Copy pixels == false
ok 1 /pixbuf/resource
# Start of resource tests
ok 2 /pixbuf/resource/at-scale
# End of resource tests
# End of pixbuf tests
```

#### entry-00017

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-save
```

Exit: 0.

```text
TAP version 14
# random seed: R02S64b6d029ca08e91bd1fbc007ba8487e7
1..3
# Start of pixbuf tests
# Start of save tests
ok 1 /pixbuf/save/roundtrip
ok 2 /pixbuf/save/options
ok 3 /pixbuf/save/ico
# End of save tests
# End of pixbuf tests
```

#### entry-00018

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale-two-step
```

Exit: 0.

```text
TAP version 14
# random seed: R02S28efdeb86f5f6c39bc1c7b3c708c65ec
1..9
# Start of pixbuf tests
# Start of scale tests
# Start of two-step tests
ok 1 /pixbuf/scale/two-step/tiles
ok 2 /pixbuf/scale/two-step/bilinear
ok 3 /pixbuf/scale/two-step/hyper
# Start of offset tests
ok 4 /pixbuf/scale/two-step/offset/tiles
ok 5 /pixbuf/scale/two-step/offset/bilinear
ok 6 /pixbuf/scale/two-step/offset/hyper
# End of offset tests
# Start of dest tests
ok 7 /pixbuf/scale/two-step/dest/tiles
ok 8 /pixbuf/scale/two-step/dest/bilinear
ok 9 /pixbuf/scale/two-step/dest/hyper
# End of dest tests
# End of two-step tests
# End of scale tests
# End of pixbuf tests
```

#### entry-00019

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale
```

Exit: 0.

```text
TAP version 14
# random seed: R02S9f0034cab38578c2f206a6c00e6b4d3c
1..18
# Start of pixbuf tests
# Start of scale tests
ok 1 /pixbuf/scale/png
ok 2 /pixbuf/scale/bmp
ok 3 /pixbuf/scale/gif
ok 4 /pixbuf/scale/jpeg
ok 5 /pixbuf/scale/tga
ok 6 /pixbuf/scale/xpm
ok 7 /pixbuf/scale/xbm
# Start of halve-checkerboard tests
ok 8 /pixbuf/scale/halve-checkerboard/nearest
ok 9 /pixbuf/scale/halve-checkerboard/tiles
ok 10 /pixbuf/scale/halve-checkerboard/bilinear
ok 11 /pixbuf/scale/halve-checkerboard/hyper
# End of halve-checkerboard tests
# Start of offset tests
ok 12 /pixbuf/scale/offset/nearest
ok 13 /pixbuf/scale/offset/tiles
ok 14 /pixbuf/scale/offset/bilinear
ok 15 /pixbuf/scale/offset/hyper
# End of offset tests
# Start of dest tests
ok 16 /pixbuf/scale/dest/nearest
ok 17 /pixbuf/scale/dest/tiles
ok 18 /pixbuf/scale/dest/bilinear
# End of dest tests
# End of scale tests
# End of pixbuf tests
```

#### entry-00020

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-short-gif-write
```

Exit: 0.

```text
TAP version 14
# random seed: R02S1485944326de635cf0f2efa8ce256ccb
1..2
# Start of animation tests
ok 1 /animation/short_gif_write
ok 2 /animation/load_first_frame
# End of animation tests
```

#### entry-00021

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-stream
```

Exit: 0.

```text
TAP version 14
# random seed: R02S2e9781f7d80de1df124af5d612980ad9
1..4
# Start of pixbuf tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /pixbuf/stream
# Start of stream tests
ok 2 /pixbuf/stream/async
ok 3 /pixbuf/stream/scale
# Start of scale tests
ok 4 /pixbuf/stream/scale/async
# End of scale tests
# End of stream tests
# End of pixbuf tests
```

#### entry-00022

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-threads
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sf1732231c364e301c1b97f637b69db1f
1..1
# Start of pixbuf tests
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.jpeg
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.png
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.gif
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.bmp
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.2.jpeg
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.tga
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.tiff
ok 1 /pixbuf/threads
# End of pixbuf tests
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/gdk-pixbuf/riscv64-tests-on/manifest.json).

## tests ON — skipped, prerequisite-limited and failed entries

<details open>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-fail.test — Passed with upstream skips (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-fail
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S324a197a9e5d848edab4fc9069ebab06
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..82
# Start of pixbuf tests
# Start of fail_tiny tests
ok 1 /pixbuf/fail_tiny/CVE-2017-2862.jpg
ok 2 /pixbuf/fail_tiny/CVE-2022-48622.ani
ok 3 /pixbuf/fail_tiny/DoS.tga
ok 4 /pixbuf/fail_tiny/androstanRezeptor.tga
ok 5 /pixbuf/fail_tiny/bug776694.bmp
ok 6 /pixbuf/fail_tiny/bug777315.bmp
ok 7 /pixbuf/fail_tiny/bug778204.ico
ok 8 /pixbuf/fail_tiny/bug778584.gif
ok 9 /pixbuf/fail_tiny/bug779012.ico
ok 10 /pixbuf/fail_tiny/bug779016-infinite.icns
ok 11 /pixbuf/fail_tiny/bug780269.tif
ok 12 /pixbuf/fail_tiny/bug784903-overflow-dimensions.tiff
ok 13 /pixbuf/fail_tiny/bug785973.gif.disabled # SKIP format not supported
ok 14 /pixbuf/fail_tiny/bug793470-crasher.png
ok 15 /pixbuf/fail_tiny/colormap-image-without-colormap.tga
ok 16 /pixbuf/fail_tiny/empty-file.tga
ok 17 /pixbuf/fail_tiny/hang_114.gif
ok 18 /pixbuf/fail_tiny/invalid.1.bmp
… 3 output lines omitted here; the complete original log is linked below …
ok 22 /pixbuf/fail_tiny/invalid.1.ppm
ok 23 /pixbuf/fail_tiny/invalid.2.gif.disabled # SKIP format not supported
ok 24 /pixbuf/fail_tiny/invalid.2.png
ok 25 /pixbuf/fail_tiny/invalid.2.ppm
ok 26 /pixbuf/fail_tiny/invalid.3.gif.disabled # SKIP format not supported
ok 27 /pixbuf/fail_tiny/invalid.3.ico
… 7 output lines omitted here; the complete original log is linked below …
ok 35 /pixbuf/fail_tiny/invalid.8.ppm
ok 36 /pixbuf/fail_tiny/issue-95-too-narrow.xpm # SKIP format not supported
ok 37 /pixbuf/fail_tiny/issue-95-too-short.xpm # SKIP format not supported
ok 38 /pixbuf/fail_tiny/issue-95.xpm # SKIP format not supported
ok 39 /pixbuf/fail_tiny/overflow-codes-max.gif
ok 40 /pixbuf/fail_tiny/overflow-codes.gif
ok 41 /pixbuf/fail_tiny/overflow.tga
# End of fail_tiny tests
# Start of fail_huge tests
ok 42 /pixbuf/fail_huge/CVE-2017-2862.jpg
ok 43 /pixbuf/fail_huge/CVE-2022-48622.ani
ok 44 /pixbuf/fail_huge/DoS.tga
ok 45 /pixbuf/fail_huge/androstanRezeptor.tga
ok 46 /pixbuf/fail_huge/bug776694.bmp
ok 47 /pixbuf/fail_huge/bug777315.bmp
ok 48 /pixbuf/fail_huge/bug778204.ico
ok 49 /pixbuf/fail_huge/bug778584.gif
ok 50 /pixbuf/fail_huge/bug779012.ico
ok 51 /pixbuf/fail_huge/bug779016-infinite.icns
ok 52 /pixbuf/fail_huge/bug780269.tif
ok 53 /pixbuf/fail_huge/bug784903-overflow-dimensions.tiff
ok 54 /pixbuf/fail_huge/bug785973.gif.disabled # SKIP format not supported
ok 55 /pixbuf/fail_huge/bug793470-crasher.png
ok 56 /pixbuf/fail_huge/colormap-image-without-colormap.tga
ok 57 /pixbuf/fail_huge/empty-file.tga
ok 58 /pixbuf/fail_huge/hang_114.gif
ok 59 /pixbuf/fail_huge/invalid.1.bmp
ok 60 /pixbuf/fail_huge/invalid.1.gif
ok 61 /pixbuf/fail_huge/invalid.1.ico
ok 62 /pixbuf/fail_huge/invalid.1.png
ok 63 /pixbuf/fail_huge/invalid.1.ppm
ok 64 /pixbuf/fail_huge/invalid.2.gif.disabled # SKIP format not supported
ok 65 /pixbuf/fail_huge/invalid.2.png
ok 66 /pixbuf/fail_huge/invalid.2.ppm
ok 67 /pixbuf/fail_huge/invalid.3.gif.disabled # SKIP format not supported
ok 68 /pixbuf/fail_huge/invalid.3.ico
ok 69 /pixbuf/fail_huge/invalid.3.png
ok 70 /pixbuf/fail_huge/invalid.3.ppm
ok 71 /pixbuf/fail_huge/invalid.4.gif
ok 72 /pixbuf/fail_huge/invalid.4.png
ok 73 /pixbuf/fail_huge/invalid.5.ppm
ok 74 /pixbuf/fail_huge/invalid.6.ppm
ok 75 /pixbuf/fail_huge/invalid.7.ppm
ok 76 /pixbuf/fail_huge/invalid.8.ppm
ok 77 /pixbuf/fail_huge/issue-95-too-narrow.xpm # SKIP format not supported
ok 78 /pixbuf/fail_huge/issue-95-too-short.xpm # SKIP format not supported
ok 79 /pixbuf/fail_huge/issue-95.xpm # SKIP format not supported
ok 80 /pixbuf/fail_huge/overflow-codes-max.gif
ok 81 /pixbuf/fail_huge/overflow-codes.gif
ok 82 /pixbuf/fail_huge/overflow.tga
# End of fail_huge tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details open>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-reftest.test — Passed with upstream skips (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-reftest
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sa3a81e35bbf676a2b4c85673a7ec08aa
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..52
# Start of pixbuf tests
# Start of reftest tests
ok 1 /pixbuf/reftest/bug696331.png.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug785447.ico.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug785447.ico'
ok 2 /pixbuf/reftest/bug785447.ico
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/cat.jpg.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/cat.jpg'
ok 3 /pixbuf/reftest/cat.jpg
ok 4 /pixbuf/reftest/colormap-too-small.tga.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/mandatory-bitmasks.bmp.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/mandatory-bitmasks.bmp'
ok 5 /pixbuf/reftest/mandatory-bitmasks.bmp
ok 6 /pixbuf/reftest/rle-too-many-pixels-2.tga.disabled # SKIP format not supported
ok 7 /pixbuf/reftest/rle-too-many-pixels.tga.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/squares.ico.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/squares.ico'
ok 8 /pixbuf/reftest/squares.ico
# Start of tga tests
ok 9 /pixbuf/reftest/tga/gtk-logo-16bpp-bottom-left.tga.disabled # SKIP format not supported
ok 10 /pixbuf/reftest/tga/gtk-logo-16bpp-bottom-right.tga.disabled # SKIP format not supported
ok 11 /pixbuf/reftest/tga/gtk-logo-16bpp-top-left.tga.disabled # SKIP format not supported
ok 12 /pixbuf/reftest/tga/gtk-logo-16bpp-top-right.tga.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-left.tga'
… 14 output lines omitted here; the complete original log is linked below …
ok 20 /pixbuf/reftest/tga/gtk-logo-32bpp-top-right.tga
ok 21 /pixbuf/reftest/tga/gtk-logo-cmap-8bpp-bottom-left.tga.disabled # SKIP format not supported
ok 22 /pixbuf/reftest/tga/gtk-logo-cmap-8bpp-bottom-right.tga.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-left.tga'
… 2 output lines omitted here; the complete original log is linked below …
ok 24 /pixbuf/reftest/tga/gtk-logo-cmap-8bpp-top-right.tga
ok 25 /pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-bottom-left.tga.disabled # SKIP format not supported
ok 26 /pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-bottom-right.tga.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-left.tga'
… 6 output lines omitted here; the complete original log is linked below …
ok 30 /pixbuf/reftest/tga/gtk-logo-gray-16bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-left.tga'
ok 31 /pixbuf/reftest/tga/gtk-logo-gray-16bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-right.tga'
ok 32 /pixbuf/reftest/tga/gtk-logo-gray-16bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-left.tga'
ok 33 /pixbuf/reftest/tga/gtk-logo-gray-8bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-right.tga'
ok 34 /pixbuf/reftest/tga/gtk-logo-gray-8bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-left.tga'
ok 35 /pixbuf/reftest/tga/gtk-logo-gray-8bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-right.tga'
ok 36 /pixbuf/reftest/tga/gtk-logo-gray-8bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga'
ok 37 /pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga'
ok 38 /pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-left.tga'
ok 39 /pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-right.tga'
ok 40 /pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga'
ok 41 /pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga'
ok 42 /pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-left.tga'
ok 43 /pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-right.tga'
ok 44 /pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-left.tga'
ok 45 /pixbuf/reftest/tga/gtk-logo-rle-24bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-right.tga'
ok 46 /pixbuf/reftest/tga/gtk-logo-rle-24bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-left.tga'
ok 47 /pixbuf/reftest/tga/gtk-logo-rle-24bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-right.tga'
ok 48 /pixbuf/reftest/tga/gtk-logo-rle-24bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-left.tga'
ok 49 /pixbuf/reftest/tga/gtk-logo-rle-32bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-right.tga'
ok 50 /pixbuf/reftest/tga/gtk-logo-rle-32bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-left.tga'
ok 51 /pixbuf/reftest/tga/gtk-logo-rle-32bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-right.tga'
ok 52 /pixbuf/reftest/tga/gtk-logo-rle-32bpp-top-right.tga
# End of tga tests
# End of reftest tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

## tests ON — passed entries

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/animation.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/animation
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S15f1342941de0f42153e937363c904d8
1..2
# Start of animation tests
ok 1 /animation/gif
ok 2 /animation/ani
# End of animation tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/cve-2015-4491.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/cve-2015-4491
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S6b2404d780b1b12e6b4b2f7afb80c94e
1..4
# Start of pixbuf tests
# Start of cve-2015-4491 tests
ok 1 /pixbuf/cve-2015-4491/original
ok 2 /pixbuf/cve-2015-4491/scale-overflow
ok 3 /pixbuf/cve-2015-4491/scale-x-overflow
ok 4 /pixbuf/cve-2015-4491/scale-y-overflow
# End of cve-2015-4491 tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-area-updated.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-area-updated
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S6608d394fe57d981ab21dd80efb83811
1..4
# Start of pixbuf tests
# Start of area-updated tests
ok 1 /pixbuf/area-updated/ico
# slow test /pixbuf/area-updated/ico executed in 0.52 secs
ok 2 /pixbuf/area-updated/gif
ok 3 /pixbuf/area-updated/gif2
ok 4 /pixbuf/area-updated/gif3
# End of area-updated tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-composite.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-composite
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Se40e25d26b18a9ba326ef43143cec1c8
1..2
# Start of pixbuf tests
ok 1 /pixbuf/composite1
ok 2 /pixbuf/composite2
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-construction.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-construction
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S78b2c1fcfc2f2dd012d85463c84b40bc
1..3
# Start of pixbuf tests
# Start of construction tests
ok 1 /pixbuf/construction/no_construct_properties
ok 2 /pixbuf/construction/pixels
ok 3 /pixbuf/construction/bytes
# End of construction tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-dpi.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-dpi
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S0599ced92041ba2e57417dbcf1a18eda
1..6
# Start of pixbuf tests
# Start of dpi tests
ok 1 /pixbuf/dpi/png
ok 2 /pixbuf/dpi/png-incremental
ok 3 /pixbuf/dpi/jpeg
ok 4 /pixbuf/dpi/jpeg-incremental
ok 5 /pixbuf/dpi/tiff
ok 6 /pixbuf/dpi/tiff-incremental
# End of dpi tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-gif-circular-table.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif-circular-table
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S89768b3c32680e03ebdf1f85c05e8cfa
1..1
# Start of pixbuf tests
# Start of gif tests
ok 1 /pixbuf/gif/circular-table
# End of gif tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-gif.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S2add6a36de0d4b5bcedef2ed91bd8157
1..66
# Start of pixbuf tests
# Start of gif tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /pixbuf/gif/depth1
ok 2 /pixbuf/gif/depth2
ok 3 /pixbuf/gif/depth3
ok 4 /pixbuf/gif/depth4
ok 5 /pixbuf/gif/depth5
ok 6 /pixbuf/gif/depth6
ok 7 /pixbuf/gif/depth7
ok 8 /pixbuf/gif/depth8
ok 9 /pixbuf/gif/four-colors
ok 10 /pixbuf/gif/local-color-table
ok 11 /pixbuf/gif/no-global-color-table
ok 12 /pixbuf/gif/zero-width
ok 13 /pixbuf/gif/zero-height
ok 14 /pixbuf/gif/zero-size
ok 15 /pixbuf/gif/invalid-background
ok 16 /pixbuf/gif/all-reds
ok 17 /pixbuf/gif/all-greens
ok 18 /pixbuf/gif/all-blues
… 2 output lines omitted here; the complete original log is linked below …
ok 21 /pixbuf/gif/image-overlap-bg
ok 22 /pixbuf/gif/image-outside-bg
ok 23 /pixbuf/gif/missing-pixels
ok 24 /pixbuf/gif/extra-pixels
ok 25 /pixbuf/gif/extra-data
ok 26 /pixbuf/gif/no-clear
ok 27 /pixbuf/gif/no-eoi
ok 28 /pixbuf/gif/no-clear-and-eoi
ok 29 /pixbuf/gif/invalid-colors
ok 30 /pixbuf/gif/max-width
ok 31 /pixbuf/gif/max-height
ok 32 /pixbuf/gif/4095-codes-clear
ok 33 /pixbuf/gif/4095-codes
ok 34 /pixbuf/gif/255-codes
ok 35 /pixbuf/gif/large-codes
ok 36 /pixbuf/gif/max-codes
ok 37 /pixbuf/gif/transparent
ok 38 /pixbuf/gif/invalid-transparent
ok 39 /pixbuf/gif/disabled-transparent
ok 40 /pixbuf/gif/loop-infinite
ok 41 /pixbuf/gif/loop-once
ok 42 /pixbuf/gif/loop-max
ok 43 /pixbuf/gif/loop-buffer
ok 44 /pixbuf/gif/loop-buffer_max
ok 45 /pixbuf/gif/loop-animexts
ok 46 /pixbuf/gif/animation
ok 47 /pixbuf/gif/animation-speed
ok 48 /pixbuf/gif/animation-no-delays
ok 49 /pixbuf/gif/animation-zero-delays
ok 50 /pixbuf/gif/dispose-none
ok 51 /pixbuf/gif/dispose-keep
ok 52 /pixbuf/gif/dispose-restore-background
ok 53 /pixbuf/gif/comment
ok 54 /pixbuf/gif/large-comment
ok 55 /pixbuf/gif/nul-comment
ok 56 /pixbuf/gif/invalid-ascii-comment
ok 57 /pixbuf/gif/invalid-utf8-comment
ok 58 /pixbuf/gif/plain-text
ok 59 /pixbuf/gif/xmp-data
ok 60 /pixbuf/gif/xmp-data-empty
ok 61 /pixbuf/gif/icc-color-profile
ok 62 /pixbuf/gif/icc-color-profile-empty
ok 63 /pixbuf/gif/unknown-application-extension
ok 64 /pixbuf/gif/nul-application-extension
ok 65 /pixbuf/gif/gif87a
ok 66 /pixbuf/gif/gif87a-animation
# End of gif tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-icc.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icc
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S784e032ce90f540407e678843bda5535
1..4
# Start of pixbuf tests
# Start of icc tests
ok 1 /pixbuf/icc/png
ok 2 /pixbuf/icc/jpeg
# Start of png tests
ok 3 /pixbuf/icc/png/incremental
# End of png tests
# Start of jpeg tests
ok 4 /pixbuf/icc/jpeg/incremental
# End of jpeg tests
# End of icc tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-icon-serialize.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icon-serialize
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sb2c512f9c844b30f6f6102e2420bbdbf
1..1
# Start of pixbuf tests
# Start of icon tests
ok 1 /pixbuf/icon/serialize
# End of icon tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-jpeg.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-jpeg
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sad462af7e77dcc26f3fa8a3df300dd5f
1..4
# Start of pixbuf tests
# Start of jpeg tests
ok 1 /pixbuf/jpeg/inverted_cmyk_jpeg
ok 2 /pixbuf/jpeg/bug775218
ok 3 /pixbuf/jpeg/at_size
ok 4 /pixbuf/jpeg/issue70
# End of jpeg tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-pixdata.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-pixdata
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S215d17283b9fb9a204841b93049c4e75
1..4
# Start of pixbuf tests
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 48
# GdkPixbuf-DEBUG: 	Rowstride: 192, Length: 9240
# GdkPixbuf-DEBUG: 	Copy pixels == false
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 48
# GdkPixbuf-DEBUG: 	Rowstride: 192, Length: 9240
# GdkPixbuf-DEBUG: 	Copy pixels == false
ok 1 /pixbuf/pixdata
# Start of pixdata tests
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 89 x 96
# GdkPixbuf-DEBUG: 	Rowstride: 356, Length: 34200
# GdkPixbuf-DEBUG: 	Copy pixels == false
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding rle
# GdkPixbuf-DEBUG: 	Dimensions: 89 x 96
# GdkPixbuf-DEBUG: 	Rowstride: 356, Length: 8406
# GdkPixbuf-DEBUG: 	Copy pixels == false
ok 2 /pixbuf/pixdata/success
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 4144
# GdkPixbuf-DEBUG: 	Rowstride: 256, Length: 80
# GdkPixbuf-DEBUG: 	Copy pixels == true
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 4144
# GdkPixbuf-DEBUG: 	Rowstride: 256, Length: 80
# GdkPixbuf-DEBUG: 	Copy pixels == false
ok 3 /pixbuf/pixdata/bug775693
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 4144
# GdkPixbuf-DEBUG: 	Rowstride: 256, Length: 80
# GdkPixbuf-DEBUG: 	Copy pixels == true
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 4144
# GdkPixbuf-DEBUG: 	Rowstride: 256, Length: 80
# GdkPixbuf-DEBUG: 	Copy pixels == false
ok 4 /pixbuf/pixdata/bug775229
# End of pixdata tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-randomly-modified.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-randomly-modified
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sa0c2a74c78537c1ab1e783043d460afd
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# Modified image is written to pixbuf-randomly-modified-image
1..67
# Start of pixbuf tests
# Start of randomly-modified tests
ok 1 /pixbuf/randomly-modified/bad-header.ico
ok 2 /pixbuf/randomly-modified/bmp-line-overflow.bmp
ok 3 /pixbuf/randomly-modified/bug775232.pnm
ok 4 /pixbuf/randomly-modified/bug775242.bmp
ok 5 /pixbuf/randomly-modified/bug775648.qtif
ok 6 /pixbuf/randomly-modified/bug775697.jpg
ok 7 /pixbuf/randomly-modified/bug776040.ico
ok 8 /pixbuf/randomly-modified/crash.ico
ok 9 /pixbuf/randomly-modified/decodecolormap.bmp
ok 10 /pixbuf/randomly-modified/invalid.1.xpm
ok 11 /pixbuf/randomly-modified/invalid.2.ico
ok 12 /pixbuf/randomly-modified/invalid.4.ppm
ok 13 /pixbuf/randomly-modified/valid.1.bmp
ok 14 /pixbuf/randomly-modified/valid.1.gif
ok 15 /pixbuf/randomly-modified/valid.1.jpeg
ok 16 /pixbuf/randomly-modified/valid.1.png
ok 17 /pixbuf/randomly-modified/valid.1.ppm
… 7 output lines omitted here; the complete original log is linked below …
ok 24 /pixbuf/randomly-modified/valid.2.tga
ok 25 /pixbuf/randomly-modified/valid.3.ppm
ok 26 /pixbuf/randomly-modified/valid.4.ppm
# Start of fail tests
ok 27 /pixbuf/randomly-modified/fail/CVE-2017-2862.jpg
ok 28 /pixbuf/randomly-modified/fail/CVE-2022-48622.ani
ok 29 /pixbuf/randomly-modified/fail/DoS.tga
ok 30 /pixbuf/randomly-modified/fail/androstanRezeptor.tga
ok 31 /pixbuf/randomly-modified/fail/bug776694.bmp
ok 32 /pixbuf/randomly-modified/fail/bug777315.bmp
ok 33 /pixbuf/randomly-modified/fail/bug778204.ico
ok 34 /pixbuf/randomly-modified/fail/bug778584.gif
ok 35 /pixbuf/randomly-modified/fail/bug779012.ico
ok 36 /pixbuf/randomly-modified/fail/bug779016-infinite.icns
ok 37 /pixbuf/randomly-modified/fail/bug780269.tif
ok 38 /pixbuf/randomly-modified/fail/bug784903-overflow-dimensions.tiff
ok 39 /pixbuf/randomly-modified/fail/bug785973.gif.disabled
ok 40 /pixbuf/randomly-modified/fail/bug793470-crasher.png
ok 41 /pixbuf/randomly-modified/fail/colormap-image-without-colormap.tga
ok 42 /pixbuf/randomly-modified/fail/empty-file.tga
ok 43 /pixbuf/randomly-modified/fail/hang_114.gif
ok 44 /pixbuf/randomly-modified/fail/invalid.1.bmp
ok 45 /pixbuf/randomly-modified/fail/invalid.1.gif
ok 46 /pixbuf/randomly-modified/fail/invalid.1.ico
ok 47 /pixbuf/randomly-modified/fail/invalid.1.png
ok 48 /pixbuf/randomly-modified/fail/invalid.1.ppm
ok 49 /pixbuf/randomly-modified/fail/invalid.2.gif.disabled
ok 50 /pixbuf/randomly-modified/fail/invalid.2.png
ok 51 /pixbuf/randomly-modified/fail/invalid.2.ppm
ok 52 /pixbuf/randomly-modified/fail/invalid.3.gif.disabled
ok 53 /pixbuf/randomly-modified/fail/invalid.3.ico
ok 54 /pixbuf/randomly-modified/fail/invalid.3.png
ok 55 /pixbuf/randomly-modified/fail/invalid.3.ppm
ok 56 /pixbuf/randomly-modified/fail/invalid.4.gif
ok 57 /pixbuf/randomly-modified/fail/invalid.4.png
ok 58 /pixbuf/randomly-modified/fail/invalid.5.ppm
ok 59 /pixbuf/randomly-modified/fail/invalid.6.ppm
ok 60 /pixbuf/randomly-modified/fail/invalid.7.ppm
ok 61 /pixbuf/randomly-modified/fail/invalid.8.ppm
ok 62 /pixbuf/randomly-modified/fail/issue-95-too-narrow.xpm
ok 63 /pixbuf/randomly-modified/fail/issue-95-too-short.xpm
ok 64 /pixbuf/randomly-modified/fail/issue-95.xpm
ok 65 /pixbuf/randomly-modified/fail/overflow-codes-max.gif
ok 66 /pixbuf/randomly-modified/fail/overflow-codes.gif
ok 67 /pixbuf/randomly-modified/fail/overflow.tga
# End of fail tests
# End of randomly-modified tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-readonly-to-mutable.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-readonly-to-mutable
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sbc8c46136fe457c3626d2de20af37bbf
1..2
# Start of pixbuf tests
# Start of readonly tests
ok 1 /pixbuf/readonly/mutate
ok 2 /pixbuf/readonly/readpixelbytes
# End of readonly tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-resource.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-resource
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S40c0e3e83595f33150e8033cb7ba20d1
1..2
# Start of pixbuf tests
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 48
# GdkPixbuf-DEBUG: 	Rowstride: 192, Length: 9240
# GdkPixbuf-DEBUG: 	Copy pixels == false
ok 1 /pixbuf/resource
# Start of resource tests
ok 2 /pixbuf/resource/at-scale
# End of resource tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-save.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-save
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S64b6d029ca08e91bd1fbc007ba8487e7
1..3
# Start of pixbuf tests
# Start of save tests
ok 1 /pixbuf/save/roundtrip
ok 2 /pixbuf/save/options
ok 3 /pixbuf/save/ico
# End of save tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-scale-two-step.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale-two-step
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S28efdeb86f5f6c39bc1c7b3c708c65ec
1..9
# Start of pixbuf tests
# Start of scale tests
# Start of two-step tests
ok 1 /pixbuf/scale/two-step/tiles
ok 2 /pixbuf/scale/two-step/bilinear
ok 3 /pixbuf/scale/two-step/hyper
# Start of offset tests
ok 4 /pixbuf/scale/two-step/offset/tiles
ok 5 /pixbuf/scale/two-step/offset/bilinear
ok 6 /pixbuf/scale/two-step/offset/hyper
# End of offset tests
# Start of dest tests
ok 7 /pixbuf/scale/two-step/dest/tiles
ok 8 /pixbuf/scale/two-step/dest/bilinear
ok 9 /pixbuf/scale/two-step/dest/hyper
# End of dest tests
# End of two-step tests
# End of scale tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-scale.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S9f0034cab38578c2f206a6c00e6b4d3c
1..18
# Start of pixbuf tests
# Start of scale tests
ok 1 /pixbuf/scale/png
ok 2 /pixbuf/scale/bmp
ok 3 /pixbuf/scale/gif
ok 4 /pixbuf/scale/jpeg
ok 5 /pixbuf/scale/tga
ok 6 /pixbuf/scale/xpm
ok 7 /pixbuf/scale/xbm
# Start of halve-checkerboard tests
ok 8 /pixbuf/scale/halve-checkerboard/nearest
ok 9 /pixbuf/scale/halve-checkerboard/tiles
ok 10 /pixbuf/scale/halve-checkerboard/bilinear
ok 11 /pixbuf/scale/halve-checkerboard/hyper
# End of halve-checkerboard tests
# Start of offset tests
ok 12 /pixbuf/scale/offset/nearest
ok 13 /pixbuf/scale/offset/tiles
ok 14 /pixbuf/scale/offset/bilinear
ok 15 /pixbuf/scale/offset/hyper
# End of offset tests
# Start of dest tests
ok 16 /pixbuf/scale/dest/nearest
ok 17 /pixbuf/scale/dest/tiles
ok 18 /pixbuf/scale/dest/bilinear
# End of dest tests
# End of scale tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-short-gif-write.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-short-gif-write
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S1485944326de635cf0f2efa8ce256ccb
1..2
# Start of animation tests
ok 1 /animation/short_gif_write
ok 2 /animation/load_first_frame
# End of animation tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-stream.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-stream
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S2e9781f7d80de1df124af5d612980ad9
1..4
# Start of pixbuf tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /pixbuf/stream
# Start of stream tests
ok 2 /pixbuf/stream/async
ok 3 /pixbuf/stream/scale
# Start of scale tests
ok 4 /pixbuf/stream/scale/async
# End of scale tests
# End of stream tests
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/gdk-pixbuf/pixbuf-threads.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-threads
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sf1732231c364e301c1b97f637b69db1f
1..1
# Start of pixbuf tests
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.jpeg
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.png
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.gif
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.bmp
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.2.jpeg
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.tga
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.tiff
ok 1 /pixbuf/threads
# End of pixbuf tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

