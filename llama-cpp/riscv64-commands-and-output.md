# llama-cpp — riscv64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 35 | 35 | 0 |
| Blocked data | 3 | 0 | 3 |
| Failed | 2 | 2 | 0 |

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
gpgme 0:2.3.1-8.1.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
ncurses 0:6.5-9.6.or.riscv64
tzdata 0:2026f-10.2.or.riscv64
libmount 0:2.42.4-17.5.or.riscv64
glib 0:2.87.1-17.5.or.riscv64
rpm 0:6.0.1-22.1.or.riscv64
python-unversioned-command 0:3.14.9-16.5.or.noarch
gmp 0:6.3.0-3.37.or.riscv64
openssl-3 0:3.6.5-2.3.or.riscv64
glibc-locale-base 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
json-c 0:0.19-8.5.or.riscv64
libgpg-error 0:1.61-6.3.or.riscv64
libsmartcols 0:2.42.4-17.5.or.riscv64
libunistring 0:1.4.2-6.10.or.riscv64
setup 0:2.15-11.23.or.noarch
libstdc++ 0:16.2.0-16.6.or.riscv64
bzip2 0:1.0.8-3.33.or.riscv64
zstd 0:1.5.7-5.7.or.riscv64
npth 0:1.8-5.2.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
publicsuffix-list 0:20260701-6.9.or.riscv64
openruyi-repos 0:4-6.2.or.riscv64
… 12 output lines omitted here; the complete original log is linked below …
ca-certificates-mozilla 0:2.92-6.5.or.riscv64
libdnf5 0:5.4.2.0-13.1.or.riscv64
dnf5 0:5.4.2.0-13.1.or.riscv64
libksba 0:1.8.1-6.2.or.riscv64
libgomp 0:16.2.0-16.6.or.riscv64
systemd-libs 0:262.2-29.2.or.riscv64
expat 0:2.11.0-16.1.or.riscv64
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
zlib-ng-compat 0:2.3.3-10.11.or.riscv64
gdbm-libs 0:1.26-4.30.or.riscv64
popt 0:1.19-5.2.or.riscv64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
libeconf 0:0.7.8-4.45.or.riscv64
libassuan 0:3.0.2-6.2.or.riscv64
fmt 0:12.1.0-7.10.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
mpdecimal 0:4.0.1-5.2.or.riscv64
libsolv 0:0.7.37-10.19.or.riscv64
rpm-config-openruyi 0:20251216-41.1.or.noarch
bash 0:5.3.3-9.4.or.riscv64
xz 0:5.8.4-7.4.or.riscv64
pcre2 0:10.49-15.7.or.riscv64
libselinux 0:3.10-8.22.or.riscv64
libidn2 0:2.3.8-6.7.or.riscv64
nettle 0:3.10.2-3.27.or.riscv64
libgcrypt 0:1.12.4-5.2.or.riscv64
attr 0:2.6.0-9.2.or.riscv64
acl 0:2.3.2-10.9.or.riscv64
libffi 0:3.8.0-8.3.or.riscv64
libtasn1 0:4.21.0-6.12.or.riscv64
gnutls-libs 0:3.8.13-11.18.or.riscv64
sed 0:4.9-3.27.or.riscv64
sdbus-cpp 0:2.1.0-4.28.or.riscv64
libpsl 0:0.21.5-4.57.or.riscv64
findutils 0:4.10.0-3.29.or.riscv64
lz4 0:1.10.0-8.8.or.riscv64
python3-libs 0:3.14.9-16.5.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
libblkid 0:2.42.4-17.5.or.riscv64
libarchive 0:3.8.9-9.5.or.riscv64
grep 0:3.12-3.22.or.riscv64
sqlite 0:3.54.1-11.3.or.riscv64
p11-kit 0:0.26.5-10.8.or.riscv64
ca-certificates 0:20251015-3.35.or.riscv64
python-pip-wheel 0:26.2.2-11.5.or.noarch
python3 0:3.14.9-16.5.or.riscv64
libcap 0:2.78-9.1.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
```

#### install

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/llama-cpp-0.4.1-1.nor.it20261217nativeoff.riscv64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |   9.0 MiB/s |  23.1 MiB |  00m03s
Repositories loaded.
Package    Arch    Version                           Repository        Size
Installing:
 llama-cpp riscv64 0:0.4.1-1.nor.it20261217nativeoff @commandline  12.1 MiB

Transaction Summary:
 Installing:         1 package

Total size of inbound packages is 5 MiB. Need to download 0 B.
After this operation, 12 MiB extra will be used (install 12 MiB, remove 0 B).
Running transaction
[1/3] Verify package files              100% |  47.0   B/s |   1.0   B |  00m00s
[2/3] Prepare transaction               100% |  20.0   B/s |   1.0   B |  00m00s
[3/3] Installing llama-cpp-0:0.4.1-1.no 100% |  13.7 MiB/s |  12.1 MiB |  00m01s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' llama-cpp
```

Exit: 0.

```text
llama-cpp-0.4.1-1.nor.it20261217nativeoff.riscv64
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
gpgme 0:2.3.1-8.1.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
llama-cpp 0:0.4.1-1.nor.it20261217nativeoff.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
ncurses 0:6.5-9.6.or.riscv64
tzdata 0:2026f-10.2.or.riscv64
libmount 0:2.42.4-17.5.or.riscv64
glib 0:2.87.1-17.5.or.riscv64
rpm 0:6.0.1-22.1.or.riscv64
python-unversioned-command 0:3.14.9-16.5.or.noarch
gmp 0:6.3.0-3.37.or.riscv64
openssl-3 0:3.6.5-2.3.or.riscv64
glibc-locale-base 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
json-c 0:0.19-8.5.or.riscv64
libgpg-error 0:1.61-6.3.or.riscv64
libsmartcols 0:2.42.4-17.5.or.riscv64
libunistring 0:1.4.2-6.10.or.riscv64
setup 0:2.15-11.23.or.noarch
libstdc++ 0:16.2.0-16.6.or.riscv64
bzip2 0:1.0.8-3.33.or.riscv64
zstd 0:1.5.7-5.7.or.riscv64
npth 0:1.8-5.2.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
publicsuffix-list 0:20260701-6.9.or.riscv64
… 13 output lines omitted here; the complete original log is linked below …
ca-certificates-mozilla 0:2.92-6.5.or.riscv64
libdnf5 0:5.4.2.0-13.1.or.riscv64
dnf5 0:5.4.2.0-13.1.or.riscv64
libksba 0:1.8.1-6.2.or.riscv64
libgomp 0:16.2.0-16.6.or.riscv64
systemd-libs 0:262.2-29.2.or.riscv64
expat 0:2.11.0-16.1.or.riscv64
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
zlib-ng-compat 0:2.3.3-10.11.or.riscv64
gdbm-libs 0:1.26-4.30.or.riscv64
popt 0:1.19-5.2.or.riscv64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
libeconf 0:0.7.8-4.45.or.riscv64
libassuan 0:3.0.2-6.2.or.riscv64
fmt 0:12.1.0-7.10.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
mpdecimal 0:4.0.1-5.2.or.riscv64
libsolv 0:0.7.37-10.19.or.riscv64
rpm-config-openruyi 0:20251216-41.1.or.noarch
bash 0:5.3.3-9.4.or.riscv64
xz 0:5.8.4-7.4.or.riscv64
pcre2 0:10.49-15.7.or.riscv64
libselinux 0:3.10-8.22.or.riscv64
libidn2 0:2.3.8-6.7.or.riscv64
nettle 0:3.10.2-3.27.or.riscv64
libgcrypt 0:1.12.4-5.2.or.riscv64
attr 0:2.6.0-9.2.or.riscv64
acl 0:2.3.2-10.9.or.riscv64
libffi 0:3.8.0-8.3.or.riscv64
libtasn1 0:4.21.0-6.12.or.riscv64
gnutls-libs 0:3.8.13-11.18.or.riscv64
sed 0:4.9-3.27.or.riscv64
sdbus-cpp 0:2.1.0-4.28.or.riscv64
libpsl 0:0.21.5-4.57.or.riscv64
findutils 0:4.10.0-3.29.or.riscv64
lz4 0:1.10.0-8.8.or.riscv64
python3-libs 0:3.14.9-16.5.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
libblkid 0:2.42.4-17.5.or.riscv64
libarchive 0:3.8.9-9.5.or.riscv64
grep 0:3.12-3.22.or.riscv64
sqlite 0:3.54.1-11.3.or.riscv64
p11-kit 0:0.26.5-10.8.or.riscv64
ca-certificates 0:20251015-3.35.or.riscv64
python-pip-wheel 0:26.2.2-11.5.or.noarch
python3 0:3.14.9-16.5.or.riscv64
libcap 0:2.78-9.1.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
```

#### smoke-0

```sh
/usr/bin/llama-cli --version
```

Exit: 0.

```text
version: 0.4.1-dev (build 10964, commit b29c606e28a01b1bc8c1351026a0fa6e616bf6c4)
built with GNU 16.2.0 for Linux riscv64
```

</details>

**Recorded OBS unresolvable:** Current RISC-V CPU and ROCm flavor jobs are unresolvable: libomp23-devel or libomp22-devel needs libpython3.14.so.1.0()(64bit), which the configured repository does not provide.

```text
nothing provides libpython3.14.so.1.0()(64bit) needed by libomp23-devel
```

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/build-failures/llama-cpp/riscv64/OFF/diagnosis.json).

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/architectures/riscv64/native-builds/riscv64/llama-cpp/OFF/manifest.json).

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
gpgme 0:2.3.1-8.1.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
ncurses 0:6.5-9.6.or.riscv64
tzdata 0:2026f-10.2.or.riscv64
libmount 0:2.42.4-17.5.or.riscv64
glib 0:2.87.1-17.5.or.riscv64
rpm 0:6.0.1-22.1.or.riscv64
python-unversioned-command 0:3.14.9-16.5.or.noarch
gmp 0:6.3.0-3.37.or.riscv64
openssl-3 0:3.6.5-2.3.or.riscv64
glibc-locale-base 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
json-c 0:0.19-8.5.or.riscv64
libgpg-error 0:1.61-6.3.or.riscv64
libsmartcols 0:2.42.4-17.5.or.riscv64
libunistring 0:1.4.2-6.10.or.riscv64
setup 0:2.15-11.23.or.noarch
libstdc++ 0:16.2.0-16.6.or.riscv64
bzip2 0:1.0.8-3.33.or.riscv64
zstd 0:1.5.7-5.7.or.riscv64
npth 0:1.8-5.2.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
publicsuffix-list 0:20260701-6.9.or.riscv64
openruyi-repos 0:4-6.2.or.riscv64
… 12 output lines omitted here; the complete original log is linked below …
ca-certificates-mozilla 0:2.92-6.5.or.riscv64
libdnf5 0:5.4.2.0-13.1.or.riscv64
dnf5 0:5.4.2.0-13.1.or.riscv64
libksba 0:1.8.1-6.2.or.riscv64
libgomp 0:16.2.0-16.6.or.riscv64
systemd-libs 0:262.2-29.2.or.riscv64
expat 0:2.11.0-16.1.or.riscv64
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
zlib-ng-compat 0:2.3.3-10.11.or.riscv64
gdbm-libs 0:1.26-4.30.or.riscv64
popt 0:1.19-5.2.or.riscv64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
libeconf 0:0.7.8-4.45.or.riscv64
libassuan 0:3.0.2-6.2.or.riscv64
fmt 0:12.1.0-7.10.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
mpdecimal 0:4.0.1-5.2.or.riscv64
libsolv 0:0.7.37-10.19.or.riscv64
rpm-config-openruyi 0:20251216-41.1.or.noarch
bash 0:5.3.3-9.4.or.riscv64
xz 0:5.8.4-7.4.or.riscv64
pcre2 0:10.49-15.7.or.riscv64
libselinux 0:3.10-8.22.or.riscv64
libidn2 0:2.3.8-6.7.or.riscv64
nettle 0:3.10.2-3.27.or.riscv64
libgcrypt 0:1.12.4-5.2.or.riscv64
attr 0:2.6.0-9.2.or.riscv64
acl 0:2.3.2-10.9.or.riscv64
libffi 0:3.8.0-8.3.or.riscv64
libtasn1 0:4.21.0-6.12.or.riscv64
gnutls-libs 0:3.8.13-11.18.or.riscv64
sed 0:4.9-3.27.or.riscv64
sdbus-cpp 0:2.1.0-4.28.or.riscv64
libpsl 0:0.21.5-4.57.or.riscv64
findutils 0:4.10.0-3.29.or.riscv64
lz4 0:1.10.0-8.8.or.riscv64
python3-libs 0:3.14.9-16.5.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
libblkid 0:2.42.4-17.5.or.riscv64
libarchive 0:3.8.9-9.5.or.riscv64
grep 0:3.12-3.22.or.riscv64
sqlite 0:3.54.1-11.3.or.riscv64
p11-kit 0:0.26.5-10.8.or.riscv64
ca-certificates 0:20251015-3.35.or.riscv64
python-pip-wheel 0:26.2.2-11.5.or.noarch
python3 0:3.14.9-16.5.or.riscv64
libcap 0:2.78-9.1.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
```

#### install

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/llama-cpp-0.4.1-1.nor.it20261217nativeon.riscv64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.2 MiB/s |  23.2 MiB |  00m01s
Repositories loaded.
Package    Arch    Version                          Repository        Size
Installing:
 llama-cpp riscv64 0:0.4.1-1.nor.it20261217nativeon @commandline  17.5 MiB

Transaction Summary:
 Installing:         1 package

Total size of inbound packages is 7 MiB. Need to download 0 B.
After this operation, 17 MiB extra will be used (install 17 MiB, remove 0 B).
Running transaction
[1/3] Verify package files              100% |  34.0   B/s |   1.0   B |  00m00s
[2/3] Prepare transaction               100% |  27.0   B/s |   1.0   B |  00m00s
[3/3] Installing llama-cpp-0:0.4.1-1.no 100% |  41.8 MiB/s |  17.5 MiB |  00m00s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' llama-cpp
```

Exit: 0.

```text
llama-cpp-0.4.1-1.nor.it20261217nativeon.riscv64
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
gpgme 0:2.3.1-8.1.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
ncurses 0:6.5-9.6.or.riscv64
tzdata 0:2026f-10.2.or.riscv64
libmount 0:2.42.4-17.5.or.riscv64
glib 0:2.87.1-17.5.or.riscv64
rpm 0:6.0.1-22.1.or.riscv64
python-unversioned-command 0:3.14.9-16.5.or.noarch
gmp 0:6.3.0-3.37.or.riscv64
openssl-3 0:3.6.5-2.3.or.riscv64
glibc-locale-base 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
json-c 0:0.19-8.5.or.riscv64
libgpg-error 0:1.61-6.3.or.riscv64
libsmartcols 0:2.42.4-17.5.or.riscv64
libunistring 0:1.4.2-6.10.or.riscv64
setup 0:2.15-11.23.or.noarch
libstdc++ 0:16.2.0-16.6.or.riscv64
bzip2 0:1.0.8-3.33.or.riscv64
zstd 0:1.5.7-5.7.or.riscv64
npth 0:1.8-5.2.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
publicsuffix-list 0:20260701-6.9.or.riscv64
openruyi-repos 0:4-6.2.or.riscv64
… 13 output lines omitted here; the complete original log is linked below …
libdnf5 0:5.4.2.0-13.1.or.riscv64
dnf5 0:5.4.2.0-13.1.or.riscv64
libksba 0:1.8.1-6.2.or.riscv64
libgomp 0:16.2.0-16.6.or.riscv64
systemd-libs 0:262.2-29.2.or.riscv64
expat 0:2.11.0-16.1.or.riscv64
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
zlib-ng-compat 0:2.3.3-10.11.or.riscv64
gdbm-libs 0:1.26-4.30.or.riscv64
popt 0:1.19-5.2.or.riscv64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
libeconf 0:0.7.8-4.45.or.riscv64
libassuan 0:3.0.2-6.2.or.riscv64
fmt 0:12.1.0-7.10.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
mpdecimal 0:4.0.1-5.2.or.riscv64
libsolv 0:0.7.37-10.19.or.riscv64
rpm-config-openruyi 0:20251216-41.1.or.noarch
bash 0:5.3.3-9.4.or.riscv64
xz 0:5.8.4-7.4.or.riscv64
pcre2 0:10.49-15.7.or.riscv64
libselinux 0:3.10-8.22.or.riscv64
libidn2 0:2.3.8-6.7.or.riscv64
nettle 0:3.10.2-3.27.or.riscv64
libgcrypt 0:1.12.4-5.2.or.riscv64
attr 0:2.6.0-9.2.or.riscv64
acl 0:2.3.2-10.9.or.riscv64
libffi 0:3.8.0-8.3.or.riscv64
libtasn1 0:4.21.0-6.12.or.riscv64
gnutls-libs 0:3.8.13-11.18.or.riscv64
sed 0:4.9-3.27.or.riscv64
sdbus-cpp 0:2.1.0-4.28.or.riscv64
libpsl 0:0.21.5-4.57.or.riscv64
findutils 0:4.10.0-3.29.or.riscv64
lz4 0:1.10.0-8.8.or.riscv64
python3-libs 0:3.14.9-16.5.or.riscv64
llama-cpp 0:0.4.1-1.nor.it20261217nativeon.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
libblkid 0:2.42.4-17.5.or.riscv64
libarchive 0:3.8.9-9.5.or.riscv64
grep 0:3.12-3.22.or.riscv64
sqlite 0:3.54.1-11.3.or.riscv64
p11-kit 0:0.26.5-10.8.or.riscv64
ca-certificates 0:20251015-3.35.or.riscv64
python-pip-wheel 0:26.2.2-11.5.or.noarch
python3 0:3.14.9-16.5.or.riscv64
libcap 0:2.78-9.1.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/bin/test-alloc /usr/bin/test-arg-parser /usr/bin/test-autorelease /usr/bin/test-backend-ops /usr/bin/test-backend-sampler /usr/bin/test-batch-alloc /usr/bin/test-chat /usr/bin/test-chat-analysis /usr/bin/test-chat-auto-parser /usr/bin/test-chat-peg-parser /usr/bin/test-chat-template /usr/bin/test-export-graph-ops /usr/bin/test-fusion /usr/bin/test-gbnf-validator /usr/bin/test-gguf /usr/bin/test-grammar-integration /usr/bin/test-grammar-parser /usr/bin/test-jinja /usr/bin/test-json-schema /usr/bin/test-json-schema-to-grammar /usr/bin/test-llama-archs /usr/bin/test-llama-grammar /usr/bin/test-log /usr/bin/test-model-load-cancel /usr/bin/test-model-resolution /usr/bin/test-mtmd-c-api /usr/bin/test-mtmd-impl /usr/bin/test-opt /usr/bin/test-peg-parser /usr/bin/test-quant-type-selection /usr/bin/test-reasoning-budget /usr/bin/test-recurrent-state-rollback /usr/bin/test-sampling /usr/bin/test-save-load-state /usr/bin/test-state-restore-fragmented /usr/bin/test-thread-safety /usr/bin/test-tokenizer-0 /usr/bin/test-tokenizer-1-bpe /usr/bin/test-tokenizer-1-spm /usr/bin/test-unicode
```

Exit: 0.

```text
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
```

#### rpm-verify

```sh
rpm -V llama-cpp
```

Exit: 0.

```text

```

#### smoke-0

```sh
/usr/bin/llama-cli --version
```

Exit: 0.

```text
version: 0.4.1-dev (build 10964, commit b29c606e28a01b1bc8c1351026a0fa6e616bf6c4)
built with GNU 16.2.0 for Linux riscv64
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/bin/test-alloc /usr/bin/test-arg-parser /usr/bin/test-autorelease /usr/bin/test-backend-ops /usr/bin/test-backend-sampler /usr/bin/test-batch-alloc /usr/bin/test-chat /usr/bin/test-chat-analysis /usr/bin/test-chat-auto-parser /usr/bin/test-chat-peg-parser /usr/bin/test-chat-template /usr/bin/test-export-graph-ops /usr/bin/test-fusion /usr/bin/test-gbnf-validator /usr/bin/test-gguf /usr/bin/test-grammar-integration /usr/bin/test-grammar-parser /usr/bin/test-jinja /usr/bin/test-json-schema /usr/bin/test-json-schema-to-grammar /usr/bin/test-llama-archs /usr/bin/test-llama-grammar /usr/bin/test-log /usr/bin/test-model-load-cancel /usr/bin/test-model-resolution /usr/bin/test-mtmd-c-api /usr/bin/test-mtmd-impl /usr/bin/test-opt /usr/bin/test-peg-parser /usr/bin/test-quant-type-selection /usr/bin/test-reasoning-budget /usr/bin/test-recurrent-state-rollback /usr/bin/test-sampling /usr/bin/test-save-load-state /usr/bin/test-state-restore-fragmented /usr/bin/test-thread-safety /usr/bin/test-tokenizer-0 /usr/bin/test-tokenizer-1-bpe /usr/bin/test-tokenizer-1-spm /usr/bin/test-unicode
```

Exit: 0.

```text
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
llama-cpp
```

#### inventory-rpm-integrity

```sh
rpm -V llama-cpp
```

Exit: 0.

```text

```

#### generate-upstream-dummy-models

```sh
/usr/bin/test-llama-archs -o /tmp/tester/test-models
```

Exit: 255.

```text
0.00.000.815 I save_models: clip model (dense) is unsupported, skipping
0.00.001.029 E llama_model_load_from_file_impl: no backends are loaded. hint: use ggml_backend_load() or ggml_backend_load_all() to load a backend before calling this function
encountered runtime error: failed to create llama model
main: using seed 3629817637
```

#### entry-00000

```sh
/usr/bin/test-alloc
```

Exit: 0.

```text
test_max_size_too_many_tensors PASSED
test_max_size_tensor_too_large PASSED
test_tensor_larger_than_max_size PASSED
test_not_enough_chunks PASSED
test_fill_leftover_space PASSED
test_view_inplace PASSED
test_reuse_and_free PASSED
test_merge_free_block(32) PASSED
test_merge_free_block(SIZE_MAX) PASSED
test_prefer_already_allocated_memory PASSED
test_multiple_buffer_types PASSED
test_buffer_size_zero PASSED
test_reallocation PASSED
test_graph_optimize_alloc_dep PASSED
```

#### entry-00001

```sh
/usr/bin/test-arg-parser
```

Exit: 0.

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
error while handling argument "-m": expected value for argument

usage:
-m,    --model FNAME                    model path to load
                                        (env: LLAMA_ARG_MODEL)


to show complete usage, run with -h
error while handling argument "-ngl": stoi

usage:
-ngl,  --gpu-layers, --n-gpu-layers N   max. number of layers to store in VRAM, either an exact number,
                                        'auto', or 'all' (default: auto)
                                        (env: LLAMA_ARG_N_GPU_LAYERS)


to show complete usage, run with -h
error while handling argument "-sm": invalid value

usage:
-sm,   --split-mode {none,layer,row,tensor}
                                        how to split the model across multiple GPUs, one of:
                                        - none: use one GPU only
… 7 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--repeat-last-n": error: invalid repeat-last-n = -1

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--dry-penalty-last-n": error: invalid dry-penalty-last-n = -1

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--frequency-penalty": error: frequency-penalty must be finite

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--frequency-penalty": error: frequency-penalty must be finite

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--frequency-penalty": error: frequency-penalty must be finite

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--presence-penalty": error: presence-penalty must be finite

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--presence-penalty": error: presence-penalty must be finite

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--presence-penalty": error: presence-penalty must be finite

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error: invalid argument: --draft
error while handling argument "-lm": invalid value

… 7 output lines omitted here; the complete original log is linked below …
                                        compressing
                                        - mmap+mlock: mmap + force system to keep model in RAM rather than
                                        swapping or compressing
                                        - dio: use DirectIO if available
                                        
                                        (env: LLAMA_ARG_LOAD_MODE)


to show complete usage, run with -h
error while handling argument "--spec-synth-len": invalid value

usage:
--spec-synth-len L                      target mean synthetic acceptance length, including the target token
                                        (benchmarking only)
                                        (env: LLAMA_ARG_SPEC_SYNTH_LEN)


to show complete usage, run with -h
error while handling environment variable "LLAMA_ARG_THREADS": stoi


error while handling environment variable "LLAMA_ARG_LOAD_MODE": invalid value


warn: LLAMA_ARG_MODEL environment variable is set, but will be overwritten by command line argument -m
test-arg-parser: make sure there is no duplicated arguments in any examples

test-arg-parser: test invalid usage

test-arg-parser: test valid usage

test-arg-parser: test environment variables (valid + invalid usages)

test-arg-parser: test negated environment variables

test-arg-parser: test environment variables being overwritten

test-arg-parser: test download functions

test-arg-parser: test good URL

test-arg-parser: test bad URL

test-arg-parser: test max size error
  expected error: error: cannot make GET request

test-arg-parser: all tests OK
```

#### entry-00002

```sh
/usr/bin/test-autorelease
```

Exit: 0.

```text
[33mWARNING: No model file provided. Skipping this test. Set LLAMACPP_TEST_MODELFILE=<gguf_model_path> to silence this warning and run this test.
[0m
```

#### entry-00003

```sh
/usr/bin/test-backend-ops
```

Exit: 0.

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
Testing 1 devices

Backend 1/1: CPU
  Skipping CPU backend
1/1 backends passed
[1;32mOK[0m
```

#### entry-00004

```sh
/usr/bin/test-backend-sampler
```

Exit: 0.

```text
[33mWARNING: No model file provided. Skipping this test. Set LLAMACPP_TEST_MODELFILE=<gguf_model_path> to silence this warning and run this test.
[0m
```

#### entry-00005

```sh
/usr/bin/test-batch-alloc
```

Exit: 0.

```text
init
  rejects_n_seq_max_too_large
  rejects_n_seq_max_too_large (1 assertion(s))                                  [PASS]
  rejects_invalid_token
  rejects_invalid_token (2 assertion(s))                                        [PASS]
  rejects_invalid_seq_id
  rejects_invalid_seq_id (2 assertion(s))                                       [PASS]
  autofill_defaults
  autofill_defaults (20 assertion(s))                                           [PASS]
  output_all
  output_all (2 assertion(s))                                                   [PASS]
  explicit_logits
  explicit_logits (9 assertion(s))                                              [PASS]
  pos_from_memory
  pos_from_memory (3 assertion(s))                                              [PASS]
  pos_continuity_with_memory
  pos_continuity_with_memory (3 assertion(s))                                   [PASS]
  rejects_non_continuous_positions
  rejects_non_continuous_positions (1 assertion(s))                             [PASS]
  rejects_decreasing_positions
  rejects_decreasing_positions (1 assertion(s))                                 [PASS]
  allows_equal_positions_in_seq
  allows_equal_positions_in_seq (1 assertion(s))                                [PASS]
  rejects_coupled_diverged_seqs
  rejects_coupled_diverged_seqs (2 assertion(s))                                [PASS]
init (47 assertion(s))                                                          [PASS]
split
  split_simple_chunks
  split_simple_chunks (26 assertion(s))                                         [PASS]
  split_reset_allows_resplit
  split_reset_allows_resplit (4 assertion(s))                                   [PASS]
  split_equal_unequal_lengths
  split_equal_unequal_lengths (20 assertion(s))                                 [PASS]
  split_equal_coupled
  split_equal_coupled (8 assertion(s))                                          [PASS]
  split_seq_per_sequence
  split_seq_per_sequence (15 assertion(s))                                      [PASS]
  ubatch_reserve
  ubatch_reserve (9 assertion(s))                                               [PASS]
split (82 assertion(s))                                                         [PASS]
keep_tail
  noop_when_seqs_complete
  noop_when_seqs_complete (5 assertion(s))                                      [PASS]
  defers_seq_with_short_remainder
  defers_seq_with_short_remainder (13 assertion(s))                             [PASS]
  completes_first_seq_when_all_violate
  completes_first_seq_when_all_violate (12 assertion(s))                        [PASS]
  truncates_to_preserve_tail
  truncates_to_preserve_tail (10 assertion(s))                                  [PASS]
  keeps_full_ubatch_with_sufficient_remainder
  keeps_full_ubatch_with_sufficient_remainder (6 assertion(s))                  [PASS]
  multi_seq_prefix_kept
  multi_seq_prefix_kept (8 assertion(s))                                        [PASS]
keep_tail (54 assertion(s))                                                     [PASS]
mrope
  pos_layout_and_split
  pos_layout_and_split (12 assertion(s))                                        [PASS]
  pos_jump_allowed
  pos_jump_allowed (3 assertion(s))                                             [PASS]
mrope (15 assertion(s))                                                         [PASS]

tests      : 30
assertions : 198
failures   : 0
exceptions : 0
skipped    : 0
```

#### entry-00006

```sh
/usr/bin/test-chat
```

Exit: 0.

```text
srv  server_chat_: unsupported Responses tool type 'web_search' skipped
srv  server_chat_: unsupported Responses tool type 'image_generation' skipped
srv  server_chat_: unsupported Responses tool type 'mcp' skipped
srv  server_chat_: unsupported Responses tool type 'namespace' skipped
srv  server_chat_: unsupported Responses tool type 'web_search' skipped
srv  server_chat_: unsupported Responses tool type 'image_generation' skipped
srv  server_chat_: unsupported Responses tool type 'mcp' skipped
srv  server_chat_: unsupported Responses tool type 'namespace' skipped
Test 1 passed: developer role changed to system

[38;5;126m[models/templates/Qwen3.5-4B.jinja][0m
I'm
thinking
</think>

Hello, world!
What's up?


[38;5;126m[models/templates/Qwen3.5-4B.jinja][0m
I'm
thinking
</think>

… 2781 output lines omitted here; the complete original log is linked below …


[38;5;126m[models/templates/GigaChat3.1-10B-A1.8B.jinja][0m
Hello, world!
What's up?<|function_call|>{"name": "special_function", "arguments": {"arg1": 1}}


[38;5;126m[models/templates/GigaChat3.1-10B-A1.8B.jinja][0m
world!
What's up?


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
Hello, world!
What's up?


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
<function name="python"><param name="code">print('Hello, World!')</param></function>


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
<function name="empty_args"></function>


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
<function name="python"><param name="code">print('x')</param></function>


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
<function name="html"><param name="markup"><![CDATA[<a href="/x">hi</a> </param>]]></param></function>


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
I'm thinking</think><function name="python"><param name="code">print('hey')</param></function>


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
<function name="python"><param name="code">print('x')</param></function>
<function name="python"><param name="code">print('y')</param></function>


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
 thinking</think>Hello, world!
What's up?


[chat] All tests passed!
```

#### entry-00007

```sh
/usr/bin/test-chat-analysis
```

Exit: 0.

```text

[1m[38;5;126m================================================================================
                      TEMPLATE ANALYSIS TOOL
================================================================================
[0mAnalyzing [1m[38;5;81m37[0m template(s)

[1m[38;5;126m================================================================================
                    ANALYZING TEMPLATE: models/templates/Apertus-8B-Instruct.jinja
================================================================================
[0m
[1m[38;5;81m=== Template Capabilities (from jinja::caps) ===[0m
[1m[38;5;12msupports_tools:[0m true
[1m[38;5;12msupports_tool_calls:[0m true
[1m[38;5;12msupports_system_role:[0m true
[1m[38;5;12msupports_parallel_tool_calls:[0m true
[1m[38;5;12msupports_typed_content:[0m false
[1m[38;5;12msupports_string_content:[0m true

[1m[38;5;81m=== Diff: With vs Without Tools (single user message) ===[0m
[1m[38;5;176mCommon Prefix:[0m '<|system_start|>You are Apertus, a helpful assistant created by the SwissAI initiative.
Knowledge cutoff: 2024-04
Current date: 2026-12-17<|system_end|><|developer_start|>Deliberation: enabled
Tool Capabilities:'
[1m[38;5;61mCommon Suffix:[0m '<|developer_end|><|user_start|>Hello, please help me.<|user_end|>'
… 2730 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Jinja Exception: Tool call IDs should be alphanumeric strings with length 9!

… 1169 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Callee is not a function: got Undefined (hint: 'split')

… 2682 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Jinja Exception: This model only supports single tool-calls at once!

… 200 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Jinja Exception: This model only supports single tool-calls at once!

… 200 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Jinja Exception: This model only supports single tool-calls at once!

… 55 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Unknown (built-in) filter 'length' for type None

… 39 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Jinja Exception: Tool call IDs should be alphanumeric strings with length 9!

… 147 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Cannot perform operation on null values

… 493 output lines omitted here; the complete original log is linked below …
<PROBLEM_SOLVING_WORKFLOW>
1. EXPLORATION: Thoroughly explore relevant files and understand the context before proposing solutions
2. ANALYSIS: Consider multiple approaches and select the most promising one
3. TESTING:
   * For bug fixes: Create tests to verify issues before implementing fixes
   * For new features: Consider test-driven development when appropriate
   * If the repository lacks testing infrastructure and implementing tests would require extensive setup, consult with the user before investing time in building testing infrastructure
   * If the environment is not set up to run tests, consult with the user first before investing time to install all dependencies
4. IMPLEMENTATION: Make focused, minimal changes to address the problem
5. VERIFICATION: If the environment is set up to run tests, test your implementation thoroughly, including edge cases. If the environment is not set up to run tests, consult with the user first before investing time to run tests.
</PROBLEM_SOLVING_WORKFLOW>

<SECURITY>
* Only use GITHUB_TOKEN and other credentials in ways the user has explicitly requested and would expect.
* Use APIs to work with GitHub or other platforms, unless the user asks otherwise or your task requires browsing.
</SECURITY>

<ENVIRONMENT_SETUP>
* When user asks you to run an application, don't stop if the application is not installed. Instead, please install the application and run the command again.
* If you encounter missing dependencies:
  1. First, look around in the repository for existing dependency files (requirements.txt, pyproject.toml, package.json, Gemfile, etc.)
  2. If dependency files exist, use them to install all dependencies at once (e.g., `pip install -r requirements.txt`, `npm install`, etc.)
  3. Only install individual packages directly if no dependency files are found or if only specific packages are needed
* Similarly, if you encounter missing dependencies for essential tools requested by the user, install them when possible.
</ENVIRONMENT_SETUP>

<TROUBLESHOOTING>
* If you've made repeated attempts to solve a problem but tests still fail or the user reports it's still broken:
  1. Step back and reflect on 5-7 different possible sources of the problem
  2. Assess the likelihood of each possible cause
  3. Methodically address the most likely causes, starting with the highest probability
  4. Document your reasoning process
* When you run into any major issue while executing a plan from the user, please don't try to directly work around it. Instead, propose a new plan and confirm with the user before proceeding.
</TROUBLESHOOTING>[/SYSTEM_PROMPT][INST]Hello, please help me.[/INST]I can help you with that.[INST]Thank you.[/INST]'
[1m[38;5;61mCommon Suffix:[0m ''
[1m[38;5;83mLeft (difference):[0m ''
[1m[38;5;209mRight (difference):[0m ''
Analysis failed: 
------------
While executing MemberExpression at line 74, column 24 in source:
...     {%- else %}↵            {{- message['content'][0]['text'] }}↵        {%- en...
                                           ^
Error: Cannot access property with non-string: got Integer

[1m[38;5;83m================================================================================
                      ANALYSIS COMPLETE
================================================================================
[0m
```

#### entry-00008

```sh
/usr/bin/test-chat-auto-parser
```

Exit: 0.

```text
diff_split
  calculate_diff_split basic
  calculate_diff_split basic (12 assertion(s))                                  [PASS]
  calculate_diff_split identical
  calculate_diff_split identical (16 assertion(s))                              [PASS]
  calculate_diff_split common prefix
  calculate_diff_split common prefix (12 assertion(s))                          [PASS]
  calculate_diff_split common suffix
  calculate_diff_split common suffix (12 assertion(s))                          [PASS]
  calculate_diff_split common both
  calculate_diff_split common both (16 assertion(s))                            [PASS]
  calculate_diff_split empty cases
  calculate_diff_split empty cases (20 assertion(s))                            [PASS]
  calculate_diff_split no common
  calculate_diff_split no common (12 assertion(s))                              [PASS]
  calculate_diff_split single char
  calculate_diff_split single char (16 assertion(s))                            [PASS]
  calculate_diff_split overlaps
  calculate_diff_split overlaps (20 assertion(s))                               [PASS]
  calculate_diff_split tag boundaries
  calculate_diff_split tag boundaries (31 assertion(s))                         [PASS]
  calculate_diff_split generation prompt
  calculate_diff_split generation prompt (6 assertion(s))                       [PASS]
diff_split (173 assertion(s))                                                   [PASS]
… 156 output lines omitted here; the complete original log is linked below …
  microsoft-Phi-3.5-mini-instruct.jinja (3 assertion(s))                        [PASS]
  GLM-4.6.jinja
  GLM-4.6.jinja (3 assertion(s))                                                [PASS]
  unsloth-Apriel-1.5.jinja
  unsloth-Apriel-1.5.jinja (3 assertion(s))                                     [PASS]
  GLM-4.7-Flash.jinja
  GLM-4.7-Flash.jinja (3 assertion(s))                                          [PASS]
  google-gemma-2-2b-it.jinja
  google-gemma-2-2b-it.jinja (3 assertion(s))                                   [PASS]
  ibm-granite-granite-3.3-2B-Instruct.jinja
  ibm-granite-granite-3.3-2B-Instruct.jinja (3 assertion(s))                    [PASS]
  ibm-granite-granite-4.0.jinja
  ibm-granite-granite-4.0.jinja (3 assertion(s))                                [PASS]
  CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja
  CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja (3 assertion(s))          [PASS]
  CohereForAI-c4ai-command-r-plus-tool_use.jinja
  CohereForAI-c4ai-command-r-plus-tool_use.jinja (3 assertion(s))               [PASS]
  mistralai-Mistral-Nemo-Instruct-2407.jinja
  mistralai-Mistral-Nemo-Instruct-2407.jinja (3 assertion(s))                   [PASS]
  Mistral-Small-3.2-24B-Instruct-2506.jinja
  Mistral-Small-3.2-24B-Instruct-2506.jinja (3 assertion(s))                    [PASS]
  Apertus-8B-Instruct.jinja
  Apertus-8B-Instruct.jinja (3 assertion(s))                                    [PASS]
  Apriel-1.6-15b-Thinker-fixed.jinja
  Apriel-1.6-15b-Thinker-fixed.jinja (3 assertion(s))                           [PASS]
  ByteDance-Seed-OSS.jinja
  ByteDance-Seed-OSS.jinja (3 assertion(s))                                     [PASS]
  GigaChat3.1-10B-A1.8B.jinja
  GigaChat3.1-10B-A1.8B.jinja (3 assertion(s))                                  [PASS]
  MiniMax-M2.jinja
  MiniMax-M2.jinja (3 assertion(s))                                             [PASS]
  tencent-Hy3.jinja
  tencent-Hy3.jinja (3 assertion(s))                                            [PASS]
  NVIDIA-Nemotron-Nano-v2.jinja
  NVIDIA-Nemotron-Nano-v2.jinja (3 assertion(s))                                [PASS]
  Reka-Edge.jinja
  Reka-Edge.jinja (3 assertion(s))                                              [PASS]
  llama-cpp-rwkv-world.jinja
  llama-cpp-rwkv-world.jinja (3 assertion(s))                                   [PASS]
  upstage-Solar-Open-100B.jinja
  upstage-Solar-Open-100B.jinja (3 assertion(s))                                [PASS]
role_markers_all_templates (126 assertion(s))                                   [PASS]

tests      : 111
assertions : 524
failures   : 0
exceptions : 0
skipped    : 0
```

#### entry-00009

```sh
/usr/bin/test-chat-peg-parser
```

Exit: 0.

```text
native
  content with reasoning (no generation_prompt)
  content with reasoning (no generation_prompt) (4 assertion(s))                [PASS]
  content without reasoning (no generation_prompt)
  content without reasoning (no generation_prompt) (4 assertion(s))             [PASS]
  content with reasoning_format = none (tags appear in content)
  content with reasoning_format = none (tags appear in content) (4 assertion(s)) [PASS]
  content with reasoning generation_prompt
  content with reasoning generation_prompt (4 assertion(s))                     [PASS]
  content with reasoning generation_prompt and reasoning_format = none
  content with reasoning generation_prompt and reasoning_format = none (4 assertion(s)) [PASS]
  content with closed reasoning generation_prompt (empty reasoning discarded)
  content with closed reasoning generation_prompt (empty reasoning discarded) (4 assertion(s)) [PASS]
  tools with reasoning generation_prompt
  tools with reasoning generation_prompt (6 assertion(s))                       [PASS]
  parallel tools with reasoning generation_prompt
  parallel tools with reasoning generation_prompt (12 assertion(s))             [PASS]
  response_format with reasoning generation_prompt
  response_format with reasoning generation_prompt (4 assertion(s))             [PASS]
native (46 assertion(s))                                                        [PASS]
qwen3 coder
  incremental parsing
  incremental parsing (39 assertion(s))                                         [PASS]
qwen3 coder (39 assertion(s))                                                   [PASS]
… 12 output lines omitted here; the complete original log is linked below …
  [bench] current_parse_benchmark incremental (n=20 avg=4415us rate=226/s)      [PASS]
comparison                                                                      [PASS]
prefix tool names
  parse long tool name
  parse long tool name (4 assertion(s))                                         [PASS]
  incremental parse long tool name
  incremental parse long tool name (38 assertion(s))                            [PASS]
  parse short tool name
  parse short tool name (4 assertion(s))                                        [PASS]
prefix tool names (46 assertion(s))                                             [PASS]
tagged peg parser
  basic tag extraction
  basic tag extraction (3 assertion(s))                                         [PASS]
  duplicate tags overwrite
  duplicate tags overwrite (2 assertion(s))                                     [PASS]
  no tags extracted
  no tags extracted (2 assertion(s))                                            [PASS]
  structured extraction
  structured extraction (3 assertion(s))                                        [PASS]
  partial parse
  partial parse (3 assertion(s))                                                [PASS]
  find in the middle
  find in the middle (1 assertion(s))                                           [PASS]
  fail find in the middle
  fail find in the middle (1 assertion(s))                                      [PASS]
  find function tag with name
  find function tag with name (3 assertion(s))                                  [PASS]
tagged peg parser (18 assertion(s))                                             [PASS]
permute
  accepts every ordering
  accepts every ordering (6 assertion(s))                                       [PASS]
  single element
  single element (2 assertion(s))                                               [PASS]
  grammar left-factorizes shared tails
  grammar left-factorizes shared tails (1 assertion(s))                         [PASS]
  grammar emits one rule per remaining subset
  grammar emits one rule per remaining subset (1 assertion(s))                  [PASS]
  grammar emits no rules for a single element
  grammar emits no rules for a single element (1 assertion(s))                  [PASS]
  grammar falls back to the given order when too large
  grammar falls back to the given order when too large (1 assertion(s))         [PASS]
permute (12 assertion(s))                                                       [PASS]

tests      : 39
assertions : 210
failures   : 0
exceptions : 0
skipped    : 0
```

#### entry-00010

```sh
/usr/bin/test-chat-template
```

Exit: 0.

```text
Built-in chat templates:
  bailing
  bailing-think
  bailing2
  chatglm3
  chatglm4
  chatml
  command-r
  deepseek
  deepseek-ocr
  deepseek2
  deepseek3
  exaone-moe
  exaone3
  exaone4
  falcon3
  gemma
  gigachat
  glmedge
  gpt-oss
  granite
  granite-4.0
  granite-4.1
  grok-2
… 269 output lines omitted here; the complete original log is linked below …
=== mistralai/Mistral-7B-Instruct-v0.2 (mistralai 'v1' template with a system prompt) (jinja) ===



=== Mistral-Large-Instruct-2407 (mistralai 'v3' template; modified to have system prompt at start) (jinja) ===



=== Mistral-Nemo-Instruct-2407 (mistralai 'v3-tekken' template; modified to have system prompt at start) (jinja) ===



=== mistralai/Mistral-Large-Instruct-2411 (mistralai 'v7' template) (jinja) ===



=== Infinigence/Megrez-3B-Instruct (jinja) ===



=== phi-4 (jinja) ===



=== yandex/YandexGPT-5-Lite-8B-instruct (jinja) ===



=== inclusionAI/Ling-lite (jinja) ===



=== ByteDance-Seed/Seed-OSS-36B-Instruct (jinja) ===



=== ibm-granite/granite-3.x (tool call) (jinja) ===



=== ibm-granite/granite-4.0 (tool call) (jinja) ===



=== ibm-granite/granite-4.1 (tool call) (jinja) ===


OK: All tests passed successfully.
```

#### entry-00011

```sh
/usr/bin/test-export-graph-ops -m /bundle/stories15M-q4_0.gguf -t 2
```

Exit: 0.

```text
0.00.094.052 W load: empty token at index 30143
0.00.094.939 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.00.094.947 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.00.161.083 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.166.215 I cmn          init: llama threadpool init, n_threads = 2
0.00.166.714 I pp: 13 unique ops, 192 total nodes, 72 skipped (view ops)
0.00.167.179 I tg: 13 unique ops, 192 total nodes, 72 skipped (view ops)
0.00.167.184 I 26 unique ops total
```

#### entry-00013

```sh
/usr/bin/test-gbnf-validator grammars/json.gbnf /tmp/tester/grammar-input.json
```

Exit: 0.

```text
Input string is valid according to the grammar.
```

#### entry-00014

```sh
/usr/bin/test-gguf
```

Exit: 0.

```text

gguf_init_from_reader: invalid magic characters: 'FUGG', expected 'GGUF'
gguf_init_from_reader: bad GGUF version: 0
gguf_init_from_reader: failed to read header
gguf_init_from_reader: GGUFv1 is no longer supported, please use a more up-to-date version
gguf_init_from_reader: failed to read header
gguf_init_from_reader: this GGUF file is version 4 but this software only supports up to version 3
gguf_init_from_reader: failed to read header
gguf_init_from_reader: number of key value pairs is -1 but must be in [0, 209622091746699450]
gguf_init_from_reader: failed to read header
gguf_init_from_reader: number of tensors is -1 but must be in [0, 53624256028225440]
gguf_init_from_reader: failed to read header
read: string length 18446744073709551615 exceeds maximum 1073741824
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: key 0 is empty
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: key 'my_key_0' has invalid GGUF type 13
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: duplicate key 'my_key_0' for tensors 0 and 1 
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: alignment 13 is not a power of 2
gguf_init_from_reader: key 'general.alignment' must be of type u32 but is i32
gguf_init_from_reader: tensor name 0 is too long: 87 >= 64
gguf_init_from_reader: failed to read tensor info
… 97 output lines omitted here; the complete original log is linked below …

test_handcrafted_file: handcrafted_file_type=TENSORS_SUCCESS
test_handcrafted_file:   - context_not_null: [1;32mOK[0m
test_handcrafted_file:   - check_header: [1;32mOK[0m
test_handcrafted_file:   - check_kv: [1;32mOK[0m
test_handcrafted_file:   - check_tensors: [1;32mOK[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_CUSTOM_ALIGN
test_handcrafted_file:   - context_not_null: [1;32mOK[0m
test_handcrafted_file:   - check_header: [1;32mOK[0m
test_handcrafted_file:   - check_kv: [1;32mOK[0m
test_handcrafted_file:   - check_tensors: [1;32mOK[0m

test_handcrafted_file: handcrafted_file_type=DATA_NOT_ENOUGH_DATA
test_handcrafted_file:   - context_null: [1;32mOK[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: [1;32mOK[0m

test_handcrafted_file: handcrafted_file_type=DATA_BAD_ALIGN
tesgguf_init_from_reader: tensor 'my_tensor_1' has offset 180, expected 192
gguf_init_from_reader: failed to read tensor data
gguf_init_from_reader: memory size overflow while allocating ggml context
t_handcrafted_file:   - context_null: [1;32mOK[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: [1;32mOK[0m

test_handcrafted_file: handcrafted_file_type=DATA_INCONSISTENT_ALIGN
test_handcrafted_file:   - context_null: [1;32mOK[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: [1;32mOK[0m

test_handcrafted_file: handcrafted_file_type=DATA_MEM_SIZE_OVERFLOW
test_handcrafted_file:   - context_null: [1;32mOK[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: [1;32mOK[0m

test_handcrafted_file: handcrafted_file_type=DATA_SUCCESS
test_handcrafted_file:   - context_not_null: [1;32mOK[0m
test_handcrafted_file:   - check_header: [1;32mOK[0m
test_handcrafted_file:   - check_kv: [1;32mOK[0m
test_handcrafted_file:   - check_tensors: [1;32mOK[0m
test_handcrafted_file:   - check_tensor_data: [1;32mOK[0m

test_handcrafted_file: handcrafted_file_type=DATA_CUSTOM_ALIGN
test_handcrafted_file:   - context_not_null: [1;32mOK[0m
test_handcrafted_file:   - check_header: [1;32mOK[0m
test_handcrafted_file:   - check_kv: [1;32mOK[0m
test_handcrafted_file:   - check_tensors: [1;32mOK[0m
test_handcrafted_file:   - check_tensor_data: [1;32mOK[0m

56/56 tests passed
[1;32mOK[0m
```

#### entry-00015

```sh
/usr/bin/test-grammar-integration
```

Exit: 0.

```text
⚫ Testing min 0. Schema: {
            "type": "integer",
            "minimum": 0
        }
root ::= ([0] | [1-9] [0-9]{0,15})
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "0"     "10"     "12"     "10000"   🟠 Invalid strings:
    "-1"     "-10"     "-10000"     "-100000000000000000000000000000000"     "100000000000000000000000000000000"     "00"     "01"     "-0" ⚫ Testing min 2. Schema: {
            "type": "integer",
            "minimum": 2
        }
root ::= ([1] [0-9]{1,15} | [2-9] [0-9]{0,15})
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "2"     "3"     "4"     "10"     "20"     "1234567890000000"   🟠 Invalid strings:
    "0"     "1"     "-1"     "-100"     "0"     "1"     "01"     "02"     "12345678900000000" ⚫ Testing min 456. Schema: {
            "type": "integer",
            "minimum": 456
        }
root ::= ([1-3] [0-9]{3,15} | [4] ([0-4] [0-9]{2,14} | [5] ([0-5] [0-9]{1,13} | [6-9] [0-9]{0,13}) | [6-9] [0-9]{1,14}) | [5-9] [0-9]{2,15})
space ::= | " " | "\n"{1,2} [ \t]{0,20}
… 972 output lines omitted here; the complete original log is linked below …
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
All tests passed.
```

#### entry-00016

```sh
/usr/bin/test-grammar-parser
```

Exit: 0.

```text
Testing expected failure:
        root ::= "a"{,}"
    
parse: error parsing grammar: expecting an int at ,}"
    


        root ::= "a"{,}"
    
Testing expected failure:
        root ::= (((((([^x]*){0,99}){0,99}){0,99}){0,99}){0,99}){0,99}
    
parse: error parsing grammar: number of rules that are going to be repeated multiplied by the new repetition exceeds sane defaults, please reduce the number of repetitions or rule complexity


        root ::= (((((([^x]*){0,99}){0,99}){0,99}){0,99}){0,99}){0,99}
    
Testing expected failure:
        root ::= "a"{,10}"
    
parse: error parsing grammar: expecting an int at ,10}"
    


… 39 output lines omitted here; the complete original log is linked below …
        root  ::= a+
        a     ::= "a"
    
Testing grammar:
        root  ::= "a"+
    
Testing grammar:
        root  ::= a?
        a     ::= "a"
    
Testing grammar:
        root  ::= "a"?
    
Testing grammar:
        root  ::= a*
        a     ::= "a"
    
Testing grammar:
        root  ::= "a"*
    
Testing grammar:
        root  ::= "a"{2}
    
Testing grammar:
        root  ::= "a"{2,}
    
Testing grammar:
        root  ::= "a"{ 4}
    
Testing grammar:
        root  ::= "a"{2,4}
    
Testing grammar:
        root  ::= (expr "=" term "\n")+
        expr  ::= term ([-+*/] term)*
        term  ::= [0-9]+
    
Testing grammar:
        root  ::= (expr "=" ws term "\n")+
        expr  ::= term ([-+*/] term)*
        term  ::= ident | num | "(" ws expr ")" ws
        ident ::= [a-z] [a-z0-9_]* ws
        num   ::= [0-9]+ ws
        ws    ::= [ \t\n]*
    
Testing grammar:
        root  ::= <[1000]> !<[1001]> <[1001]>
    
```

#### entry-00017

```sh
/usr/bin/test-jinja
```

Exit: 0.

```text
whitespace control
  trim_blocks removes newline after tag
  trim_blocks removes newline after tag (1 assertion(s))                        [PASS]
  lstrip_blocks removes leading whitespace
  lstrip_blocks removes leading whitespace (1 assertion(s))                     [PASS]
  for loop with trim_blocks
  for loop with trim_blocks (1 assertion(s))                                    [PASS]
  explicit strip both
  explicit strip both (1 assertion(s))                                          [PASS]
  expression whitespace control
  expression whitespace control (1 assertion(s))                                [PASS]
  inline block no newline
  inline block no newline (1 assertion(s))                                      [PASS]
whitespace control (6 assertion(s))                                             [PASS]
conditionals
  if true
  if true (1 assertion(s))                                                      [PASS]
  if false
  if false (1 assertion(s))                                                     [PASS]
  if else
  if else (1 assertion(s))                                                      [PASS]
  if elif else
  if elif else (1 assertion(s))                                                 [PASS]
  nested if
… 594 output lines omitted here; the complete original log is linked below …
  typed content, raises on string (2 assertion(s))                              [PASS]
  typed content, silently drops string
  typed content, silently drops string (2 assertion(s))                         [PASS]
caps (6 assertion(s))                                                           [PASS]
string parts
  merge joins only the neighbours with the same type
  merge joins only the neighbours with the same type (4 assertion(s))           [PASS]
string parts (4 assertion(s))                                                   [PASS]
fuzzing
  out of bound array access
  out of bound array access (100 assertion(s))                                  [PASS]
  non-existing variables
  non-existing variables (100 assertion(s))                                     [PASS]
  non-existing nested attributes
  non-existing nested attributes (100 assertion(s))                             [PASS]
  invalid filter arguments
  invalid filter arguments (100 assertion(s))                                   [PASS]
  chained filters on various types
  chained filters on various types (100 assertion(s))                           [PASS]
  invalid builtin calls
  invalid builtin calls (100 assertion(s))                                      [PASS]
  macro edge cases
  macro edge cases (13 assertion(s))                                            [PASS]
  empty and none operations
  empty and none operations (9 assertion(s))                                    [PASS]
  arithmetic edge cases
  arithmetic edge cases (7 assertion(s))                                        [PASS]
  deeply nested structures
  deeply nested structures (20 assertion(s))                                    [PASS]
  special characters in strings
  special characters in strings (6 assertion(s))                                [PASS]
  random template generation
  random template generation (100 assertion(s))                                 [PASS]
  malformed templates (should error, not crash)
  malformed templates (should error, not crash) (166 assertion(s))              [PASS]
  type coercion edge cases
  type coercion edge cases (100 assertion(s))                                   [PASS]
  fuzz builtin functions
  fuzz builtin functions (100 assertion(s))                                     [PASS]
  tojson ensure_ascii=true with invalid utf-8
  tojson ensure_ascii=true with invalid utf-8 (1 assertion(s))                  [PASS]
fuzzing (1122 assertion(s))                                                     [PASS]

tests      : 330
assertions : 1450
failures   : 0
exceptions : 0
skipped    : 11
```

#### entry-00018

```sh
/usr/bin/test-json-schema
```

Exit: 0.

```text
any
  empty schema
  empty schema (2 assertion(s))                                                 [PASS]
  keywords that do not imply a type
  keywords that do not imply a type (1 assertion(s))                            [PASS]
any (3 assertion(s))                                                            [PASS]
primitives
  null, boolean, number
  null, boolean, number (3 assertion(s))                                        [PASS]
primitives (3 assertion(s))                                                     [PASS]
integer
  unbounded
  unbounded (3 assertion(s))                                                    [PASS]
  inclusive bounds
  inclusive bounds (3 assertion(s))                                             [PASS]
  exclusive bounds are folded
  exclusive bounds are folded (3 assertion(s))                                  [PASS]
  fractional bounds round inwards
  fractional bounds round inwards (3 assertion(s))                              [PASS]
integer (12 assertion(s))                                                       [PASS]
string
  defaults
  defaults (5 assertion(s))                                                     [PASS]
  all keywords are kept
… 56 output lines omitted here; the complete original log is linked below …
  other types ignore allOf (1 assertion(s))                                     [PASS]
all_of (8 assertion(s))                                                         [PASS]
ref
  target is owned by the document
  target is owned by the document (5 assertion(s))                              [PASS]
  definitions
  definitions (3 assertion(s))                                                  [PASS]
  recursive
  recursive (6 assertion(s))                                                    [PASS]
  pointer through an array
  pointer through an array (3 assertion(s))                                     [PASS]
  targets survive moving the document
  targets survive moving the document (4 assertion(s))                          [PASS]
ref (21 assertion(s))                                                           [PASS]
may_be_string
  leaves
  leaves (8 assertion(s))                                                       [PASS]
  composites
  composites (5 assertion(s))                                                   [PASS]
  ref
  ref (3 assertion(s))                                                          [PASS]
may_be_string (16 assertion(s))                                                 [PASS]
value_types
  leaves
  leaves (7 assertion(s))                                                       [PASS]
  any_of is the union, all_of is the intersection
  any_of is the union, all_of is the intersection (3 assertion(s))              [PASS]
  ref
  ref (1 assertion(s))                                                          [PASS]
value_types (11 assertion(s))                                                   [PASS]
errors
  not a schema
  not a schema (1 assertion(s))                                                 [PASS]
  type
  type (3 assertion(s))                                                         [PASS]
  ref
  ref (7 assertion(s))                                                          [PASS]
  alternatives
  alternatives (3 assertion(s))                                                 [PASS]
  keywords
  keywords (8 assertion(s))                                                     [PASS]
errors (22 assertion(s))                                                        [PASS]

tests      : 61
assertions : 199
failures   : 0
exceptions : 0
skipped    : 0
```

#### entry-00019

```sh
/usr/bin/test-json-schema-to-grammar
```

Exit: 0.

```text
#
# JSON schema conversion
#
- min 0
- min 1
- min 3
- min 9
- min 10
- min 25
- max 30
- min -5
- min -123
- max -5
- max 1
- max 100
- min 0 max 23
- min 15 max 300
- min 5 max 30
- min -123 max 42
- min -10 max 10
- unknown type (failure expected)
Error: JSON schema conversion failed:
JSON schema error at #: unrecognized type kaboom
- invalid type (failure expected)
Error: JSON schema conversion failed:
JSON schema error at #: type must be a string or an array of strings
… 60 output lines omitted here; the complete original log is linked below …
- regexp with unbalanced parentheses (failure expected)
Error: JSON schema conversion failed:
Invalid pattern ^(a$: unbalanced parentheses
… 38 output lines omitted here; the complete original log is linked below …
- string array
- nullable string array
- tuple1
- tuple2
- array with empty items
- array with empty items and prefixItems
- number
- minItems
- maxItems 0
- maxItems 1
- maxItems 2
- min + maxItems
- min + max items with min + max values across zero
- min + max items with min + max values
- simple regexp
- regexp escapes
- regexp quote
- regexp with top-level alternation
- regexp
- required props in original order
- 1 optional prop
- N optional props
- required + optional props each in original order
- additional props
- additional props (true)
- additional props (implicit)
- empty w/o additional props
- required + additional props
- optional + additional props
- required + optional + additional props
- optional props with empty name
- optional props with nested names
- optional props with common prefix
- top-level $ref
- anyOf
- anyOf $ref
- mix of allOf, anyOf and $ref (similar to https://json.schemastore.org/tsconfig.json)
- allOf with enum schema
- allOf with multiple enum schemas
- conflicting names
- description only (no type) treated as unconstrained
- literal string with escapes
- regexp with non-capturing group
- regexp with nested non-capturing groups
- unanchored regexp
- regexp with unsupported shorthand
- regexp with unbalanced parentheses (failure expected)
- unsupported regexp in a property
```

#### entry-00021

```sh
/usr/bin/test-llama-grammar
```

Exit: 0.

```text

```

#### entry-00022

```sh
/usr/bin/test-log
```

Exit: 0.

```text
Thread 0: 1
Thread 3: 0
Thread 4: 0
I Thread 2: 1
W Thread 4: 2
Thread 4: 3
Thread 4: 4
0.00.000.705 W Thread 4: 6
0.00.000.707 I Thread 2: 2
0.00.000.708 E Thread 4: 7
Thread 0: 2
Thread 3: 2
I Thread 3: 3
W Thread 2: 5
W Thread 3: 4
0.00.000.725 E Thread 1: 1
0.00.000.727 E Thread 3: 5
I Thread 1: 2
E Thread 1: 3
I Thread 1: 4
Thread 0: 4
E Thread 1: 5
W Thread 2: 6
W Thread 3: 7
… 5983 output lines omitted here; the complete original log is linked below …
0.00.021.667 W Thread 1: 991
0.00.021.668 I Thread 1: 992
0.00.021.670 W Thread 5: 934
E Thread 5: 935
0.00.021.676 W Thread 1: 995
Thread 5: 937
Thread 1: 997
0.00.021.684 W Thread 5: 938
Thread 5: 939
Thread 1: 998
Thread 5: 940
Thread 1: 999
Thread 5: 941
Thread 5: 943
I Thread 5: 944
E Thread 5: 947
Thread 5: 948
Thread 5: 949
I Thread 5: 955
E Thread 5: 956
Thread 5: 957
Thread 5: 958
E Thread 5: 960
E Thread 5: 961
W Thread 5: 962
E Thread 5: 964
Thread 5: 965
Thread 5: 966
Thread 5: 967
Thread 5: 969
Thread 5: 970
Thread 5: 973
Thread 5: 974
W Thread 5: 975
Thread 5: 976
Thread 5: 977
W Thread 5: 980
E Thread 5: 981
W Thread 5: 982
Thread 5: 983
0.00.021.724 E Thread 5: 987
0.00.021.724 W Thread 5: 989
Thread 5: 990
Thread 5: 991
Thread 5: 993
Thread 5: 994
I Thread 5: 998
Thread 5: 999
```

#### entry-00023

```sh
/usr/bin/test-model-load-cancel
```

Exit: 0.

```text
[33mWARNING: No model file provided. Skipping this test. Set LLAMACPP_TEST_MODELFILE=<gguf_model_path> to silence this warning and run this test.
[0m
```

#### entry-00024

```sh
/usr/bin/test-model-resolution
```

Exit: 0.

```text
test-model-resolution: plan resolution on 14 cases
  flat exact tag
  flat default
  unsloth fallback
  flat hf_file
  flat missing hf_file
  subdir shards
  hole tag sidecar
  hole tag alone
  hole default anchor
  unsloth suffix mtp
  vendor prefix
  quad exact tag
  spark default anchor
  spark tag sidecar
test-model-resolution: end-to-end assembly
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
test-model-resolution: all tests OK
```

#### entry-00025

```sh
/usr/bin/test-mtmd-c-api
```

Exit: 0.

```text
mtmd_input_chunk_save: out_buf is too small, need 42 bytes, got 1
mtmd_input_chunk_load: read OOB
mtmd_input_chunk_save: out_buf is too small, need 290 bytes, got 1
mtmd_input_chunk_load: read OOB
mtmd_tokenize_from_parts: part 0 must have either text or bitmap set, not both
mtmd_tokenize_from_parts: part 0 must have either text or bitmap set, not both
mtmd_tokenize_from_parts: part 0 has null text pointer


Testing libmtmd C API...
--------

Default image marker: (null)
Total tokens in chunks: 261
Number of chunks: 2
Chunk 0 type: 0
    Text chunk with 5 tokens
    > Token 0: 1
    > Token 1: 2
    > Token 2: 3
    > Token 3: 4
    > Token 4: 5
Chunk 1 type: 1
    Image chunk with 256 tokens
    Image size: 256 x 256
    Image ID: image_1
    Chunk 0: save query rc = 0, expected_len = 42
    Chunk 0: save into too-small buffer rc = -1 (expect non-zero)
    Chunk 0: load from truncated buffer = (nil) (expect NULL)
    Chunk 0: loaded 5 text tokens (orig 5), first token 1 (orig 1)
    Chunk 1: save query rc = 0, expected_len = 290
    Chunk 1: save into too-small buffer rc = -1 (expect non-zero)
    Chunk 1: load from truncated buffer = (nil) (expect NULL)
    Chunk 1: loaded id 'image_1' (orig 'image_1')
Chunk save/load round-trip OK
tokenize part with both text and bitmap rc = 1 (expect 1)
tokenize part with neither text nor bitmap rc = 1 (expect 1)
tokenize part with null text pointer rc = 1 (expect 1)


DONE: test libmtmd C API...
```

#### entry-00026

```sh
/usr/bin/test-mtmd-impl
```

Exit: 0.

```text
mtmd_group_mergeable_bitmaps: merging 2 frames at part index 0 and 1
mtmd_group_mergeable_bitmaps: merging 2 frames at part index 0 and 1
mtmd_group_mergeable_bitmaps: no merging for part index 1
mtmd_group_mergeable_bitmaps: merging 2 frames at part index 0 and 1
mtmd_group_mergeable_bitmaps: merging 2 frames at part index 1 and 2
mtmd_group_mergeable_bitmaps: merging 2 frames at part index 0 and 1
mtmd_group_mergeable_bitmaps: no merging for part index 1
mtmd_group_mergeable_bitmaps: merging 2 frames at part index 1 and 2
mtmd_group_mergeable_bitmaps: no merging for part index 0
mtmd_group_mergeable_bitmaps: no merging for part index 2
mtmd_group_mergeable_bitmaps: no merging for part index 0
mtmd_group_mergeable_bitmaps: no merging for part index 1
mtmd_group_mergeable_bitmaps: no merging for part index 0
mtmd_group_mergeable_bitmaps: no merging for part index 1
mtmd_group_mergeable_bitmaps: no merging for part index 0
mtmd_group_mergeable_bitmaps: no merging for part index 1
mtmd_group_mergeable_bitmaps: no merging for part index 0
mtmd_group_mergeable_bitmaps: no merging for part index 1
mtmd_group_mergeable_bitmaps: no merging for part index 0
mtmd_group_mergeable_bitmaps: no merging for part index 1
mtmd_group_mergeable_bitmaps: no merging for part index 0
mtmd_group_mergeable_bitmaps: no merging for part index 1
test_image_preprocessor_lfm2
test_image_preprocessor_lfm2 (5 assertion(s))                                   [PASS]
test_temporal_merge_grouping
test_temporal_merge_grouping (24 assertion(s))                                  [PASS]

tests      : 2
assertions : 29
failures   : 0
exceptions : 0
skipped    : 0
```

#### entry-00027

```sh
/usr/bin/test-opt
```

Exit: 0.

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
Testing 1 devices

Backend 1/1: CPU
  Device description: CPU
  Device memory: 32041 MB (32041 MB free)

  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=1): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=2): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=3): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=5): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=2): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=3): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=4, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=5, ndata_batch=5): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=6, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=1): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=2): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=3): [1;32mOK[0m
… 111 output lines omitted here; the complete original log is linked below …
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=5): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=2): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=3): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=4, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=5, ndata_batch=5): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=6, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=1): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=2): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=3): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=5): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=2): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=3, ndata_batch=3): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=3, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=4, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=5, ndata_batch=5): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=6, ndata_batch=6): [1;32mOK[0m
  test_grad(): [1;32mOK[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=results_initial, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=weights_after_forward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=results_after_forward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=weights_after_forward_backward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=result_after_forward_backward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=results_initial, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=weights_after_forward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=results_after_forward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=weights_after_forward_backward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=result_after_forward_backward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=results_initial, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=weights_after_forward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=results_after_forward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=weights_after_forward_backward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=result_after_forward_backward, optimizer=sgd): [1;32mOK[0m
  test_epoch_vs_fit(): [1;32mOK[0m
  test_regression(subtest=weights): [1;32mOK[0m
  46/46 tests passed
  Backend CPU sgd: [1;32mOK[0m

2/2 backend*optimizer passed
[1;32mOK[0m
```

#### entry-00028

```sh
/usr/bin/test-peg-parser
```

Exit: 0.

```text
basic
  chars
    escape_sequence_newline
    escape_sequence_newline (1 assertion(s))                                    [PASS]
    escape_sequence_tab
    escape_sequence_tab (1 assertion(s))                                        [PASS]
    escape_sequence_backslash
    escape_sequence_backslash (1 assertion(s))                                  [PASS]
    escape_sequence_space_fail
    escape_sequence_space_fail (1 assertion(s))                                 [PASS]
    escaped_dash_a
    escaped_dash_a (1 assertion(s))                                             [PASS]
    escaped_dash_literal
    escaped_dash_literal (1 assertion(s))                                       [PASS]
    escaped_dash_z
    escaped_dash_z (1 assertion(s))                                             [PASS]
    escaped_dash_b_fail
    escaped_dash_b_fail (1 assertion(s))                                        [PASS]
  chars (8 assertion(s))                                                        [PASS]
  optional
    optional_present
    optional_present (2 assertion(s))                                           [PASS]
    optional_absent
    optional_absent (2 assertion(s))                                            [PASS]
… 326 output lines omitted here; the complete original log is linked below …
  need_more_input() parsing - incomplete single-quoted string (1 assertion(s))  [PASS]
  unicode in Python dict strings
  unicode in Python dict strings (2 assertion(s))                               [PASS]
  Python dict with unicode escapes
  Python dict with unicode escapes (2 assertion(s))                             [PASS]
  Python parser accepts double-quoted strings
  Python parser accepts double-quoted strings (2 assertion(s))                  [PASS]
  Python parser with mixed quote styles
  Python parser with mixed quote styles (2 assertion(s))                        [PASS]
  Python True/False/None
    True
    True (2 assertion(s))                                                       [PASS]
    False
    False (2 assertion(s))                                                      [PASS]
    None
    None (2 assertion(s))                                                       [PASS]
    rejects JSON-style true/false/null
    rejects JSON-style true/false/null (3 assertion(s))                         [PASS]
  Python True/False/None (9 assertion(s))                                       [PASS]
  single-quoted string content parser
    simple string
    simple string (2 assertion(s))                                              [PASS]
    string with escaped single quote
    string with escaped single quote (2 assertion(s))                           [PASS]
    string with double quotes
    string with double quotes (2 assertion(s))                                  [PASS]
    incomplete string
    incomplete string (1 assertion(s))                                          [PASS]
  single-quoted string content parser (7 assertion(s))                          [PASS]
  json() parser with flexible json-string rule
    json() rejects single quotes by default
    json() rejects single quotes by default (1 assertion(s))                    [PASS]
    json() accepts single quotes with pre-registered flexible json-string rule
    json() accepts single quotes with pre-registered flexible json-string rule (2 assertion(s)) [PASS]
    json() still accepts double quotes with flexible json-string rule
    json() still accepts double quotes with flexible json-string rule (2 assertion(s)) [PASS]
    json() accepts mixed quote styles with flexible json-string rule
    json() accepts mixed quote styles with flexible json-string rule (2 assertion(s)) [PASS]
    complex nested structure with flexible json-string rule
    complex nested structure with flexible json-string rule (2 assertion(s))    [PASS]
  json() parser with flexible json-string rule (9 assertion(s))                 [PASS]
python-dict (47 assertion(s))                                                   [PASS]

tests      : 196
assertions : 241
failures   : 0
exceptions : 0
skipped    : 0
```

#### entry-00029

```sh
/usr/bin/test-quant-type-selection
```

Exit: 0.

```text
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3-0.6B-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/Qwen3-0.6B-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/GLM-4.6V-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/GLM-4.6V-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Step-3.5-Flash-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/Step-3.5-Flash-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3-Coder-Next-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/Qwen3-Coder-Next-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3-14B-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/Qwen3-14B-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/gpt-oss-120b-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/gpt-oss-120b-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/gemma-3-4b-it-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/gemma-3-4b-it-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/bartowski/Meta-Llama-3.1-70B-Instruct-GGUF (error 8)
gguf_fetch: failed to query HF API for bartowski/Meta-Llama-3.1-70B-Instruct-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/bartowski/deepseek-ai_DeepSeek-V3.1-GGUF (error 8)
gguf_fetch: failed to query HF API for bartowski/deepseek-ai_DeepSeek-V3.1-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3.6-27B-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/Qwen3.6-27B-GGUF (HTTP -1)
=== Qwen3-0.6B ===
  SKIP  (could not fetch model metadata)

=== GLM-4.6V ===
  SKIP  (could not fetch model metadata)

=== Step-3.5-Flash ===
  SKIP  (could not fetch model metadata)

=== Qwen3-Coder-Next ===
  SKIP  (could not fetch model metadata)

=== Qwen3-14B ===
  SKIP  (could not fetch model metadata)

=== NVIDIA-Nemotron-3-Nano-30B-A3B ===
  SKIP  (could not fetch model metadata)

=== gpt-oss-120b ===
  SKIP  (could not fetch model metadata)

=== gemma-3-4b-it ===
  SKIP  (could not fetch model metadata)

=== Meta-Llama-3.1-70B-Instruct ===
  SKIP  (could not fetch model metadata)

=== DeepSeek-V3.1 ===
  SKIP  (could not fetch model metadata)

=== Qwen3.6-27B ===
  SKIP  (could not fetch model metadata)

0/0 models passed, 11 skipped
```

#### entry-00030

```sh
/usr/bin/test-reasoning-budget
```

Exit: 0.

```text
    i=0: token=100, finite_count=103, finite_token=102
    i=1: token=50, finite_count=103, finite_token=102
    i=2: token=51, finite_count=103, finite_token=102
    i=3: token=101, finite_count=103, finite_token=102
    i=4: token=52, finite_count=103, finite_token=102
  Test 'natural end before budget exhausted' passed (force_start=18446744073709551615, force_end=18446744073709551615)
    i=0: token=100, finite_count=103, finite_token=102
    i=1: token=50, finite_count=103, finite_token=102
    i=2: token=51, finite_count=103, finite_token=102
    i=3: token=52, finite_count=1, finite_token=102
    i=4: token=53, finite_count=1, finite_token=101
  Test 'budget exhausted forcing' passed (force_start=3, force_end=4)
    i=0: token=100, finite_count=1, finite_token=102
    i=1: token=50, finite_count=1, finite_token=101
    i=2: token=51, finite_count=103, finite_token=102
  Test 'activate immediately budget=0' passed (force_start=0, force_end=1)
    i=0: token=50, finite_count=103, finite_token=102
    i=1: token=51, finite_count=103, finite_token=102
    i=2: token=52, finite_count=103, finite_token=102
    i=3: token=53, finite_count=103, finite_token=102
  Test 'no start/end configured' passed (force_start=18446744073709551615, force_end=18446744073709551615)
    i=0: token=50, finite_count=103, finite_token=102
    i=1: token=51, finite_count=103, finite_token=102
    i=2: token=52, finite_count=1, finite_token=102
    i=3: token=53, finite_count=1, finite_token=101
  Test 'activate immediately with budget' passed (force_start=2, force_end=3)
    i=0: token=100, finite_count=103, finite_token=102
    i=1: token=50, finite_count=103, finite_token=102
    i=2: token=101, finite_count=103, finite_token=102
    i=3: token=100, finite_count=103, finite_token=102
    i=4: token=60, finite_count=103, finite_token=102
    i=5: token=61, finite_count=103, finite_token=102
    i=6: token=62, finite_count=1, finite_token=102
    i=7: token=63, finite_count=1, finite_token=101
  Test 'multi-block re-arms budget after DONE' passed (force_start=6, force_end=7)
    i=0: token=110, finite_count=112, finite_token=111
    i=1: token=111, finite_count=112, finite_token=111
    i=2: token=50, finite_count=112, finite_token=111
    i=3: token=51, finite_count=112, finite_token=111
    i=4: token=52, finite_count=1, finite_token=102
    i=5: token=53, finite_count=1, finite_token=101
  Test 'multiple start sequences' passed (force_start=4, force_end=5)
    i=0: token=100, finite_count=105, finite_token=104
    i=1: token=50, finite_count=105, finite_token=104
    i=2: token=103, finite_count=105, finite_token=104
    i=3: token=104, finite_count=105, finite_token=104
    i=4: token=52, finite_count=105, finite_token=104
  Test 'multiple end sequences' passed (force_start=18446744073709551615, force_end=18446744073709551615)
  Test 'manual force transition' passed
  Test 'matched end sequence' passed
Testing reasoning budget sampler... OK (12 tests passed)
Testing UTF-8 boundary detection... OK
```

#### entry-00032

```sh
/usr/bin/test-sampling
```

Exit: 0.

```text
/tmp/rpmbuild/BUILD/llama-cpp-0.4.1-build/llama.cpp-0.4.1/tests/test-sampling.cpp:97 (test_temp)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/tmp/rpmbuild/BUILD/llama-cpp-0.4.1-build/llama.cpp-0.4.1/tests/test-sampling.cpp:100 (test_temp)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/tmp/rpmbuild/BUILD/llama-cpp-0.4.1-build/llama.cpp-0.4.1/tests/test-sampling.cpp:97 (test_temp)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/tmp/rpmbuild/BUILD/llama-cpp-0.4.1-build/llama.cpp-0.4.1/tests/test-sampling.cpp:100 (test_temp)
0: 0.000000 (-inf)
1: 0.000000 (-inf)
2: 0.000000 (-inf)
3: 1.000000 (-0.916291)
-
… 439 output lines omitted here; the complete original log is linked below …
/tmp/rpmbuild/BUILD/llama-cpp-0.4.1-build/llama.cpp-0.4.1/tests/test-sampling.cpp:220 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/tmp/rpmbuild/BUILD/llama-cpp-0.4.1-build/llama.cpp-0.4.1/tests/test-sampling.cpp:217 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/tmp/rpmbuild/BUILD/llama-cpp-0.4.1-build/llama.cpp-0.4.1/tests/test-sampling.cpp:220 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
Sampler queue   k OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=1.000000
Sampler queue   k OK with n_vocab=10000 top_k=    1 top_p=1.000000 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=0.000000 min_p=1.000000
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=1.000000
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=0.000000
Sampler queue   k OK with n_vocab=10000 top_k=  100 top_p=1.000000 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=0.000300 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=0.800000 min_p=1.000000
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=0.999890
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=0.100000
Sampler queue  kp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  km OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  pk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  pm OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  mk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  mp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.999890
Sampler queue  mp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue kpm OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue kmp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue pkm OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue pmk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue mkp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue mpk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
OK
llama_sampler_init_top_k (40)              :  337.438 us/iter
llama_sampler_init_top_p (0.8f, 1)         : 15328.938 us/iter
llama_sampler_init_min_p (0.2f, 1)         : 3640.312 us/iter
llama_sampler_init_typical(0.5f, 1)        : 36981.094 us/iter
llama_sampler_init_xtc (1.0f, 0.1f, 1, 1)  : 14231.688 us/iter
```

#### entry-00034

```sh
/usr/bin/test-state-restore-fragmented -m /bundle/stories15M-q4_0.gguf -t 2 -b 256
```

Exit: 0.

```text
0.00.209.925 W load: empty token at index 30143
0.00.210.654 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.00.210.663 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.00.271.627 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.276.164 I cmn          init: llama threadpool init, n_threads = 2
main : processed prompt on seq 0, 1, 2 (70 tokens each)
main : saved seq 1 state, 484848 bytes
main : cleared seq 1 to create fragmentation
main : restored state into seq 1, 484848 bytes
main : successfully decoded with restored state, generated: ' Once'
main : SUCCESS - state restore works with fragmented KV cache
```

#### entry-00035

```sh
/usr/bin/test-thread-safety -m /bundle/stories15M-q4_0.gguf -t 2 -ngl 0 -p 'The meaning of life is' -n 128 -c 256 -ub 32 -np 4
```

Exit: 0.

```text
warning: no usable GPU found, --gpu-layers option will be ignored
warning: one possible reason is that llama.cpp was compiled without GPU support
warning: consult docs/build.md for compilation instructions
0.00.029.400 I system_info: n_threads = 2 (n_threads_batch = 2) / 8 | CPU : RISCV_V = 1 | RVV_VLEN = 32 | LLAMAFILE = 1 | OPENMP = 1 | REPACK = 1 | 
0.00.097.119 W load: empty token at index 30143
0.00.097.974 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.00.097.982 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.00.229.551 W load: empty token at index 30143
0.00.230.394 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.00.230.401 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.00.294.417 I Creating context 1/4 for model 1/2
0.00.294.527 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.294.550 I Creating context 2/4 for model 1/2
0.00.294.606 I Creating context 3/4 for model 1/2
0.00.294.764 I Creating context 4/4 for model 1/2
0.00.294.834 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.294.864 I Creating context 1/4 for model 2/2
0.00.294.931 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.295.032 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.295.075 I Creating context 2/4 for model 2/2
0.00.295.152 I Creating context 3/4 for model 2/2
0.00.295.202 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.295.273 I Creating context 4/4 for model 2/2
0.00.295.496 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.295.516 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.295.589 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.03.651.185 I Model 2/2, Context 4/4: The meaning of life is called 'hate'. He is always looking for something to help him. One day he saw a big, fat, tall tree. He wanted to see what was up there, but he was so small he couldn't reach it. He looked up and saw the birds in the branches. He was sad because he wanted to get closer to the top of the tree.
Then he saw a big, fat bird in the tree. He was so excited! He pointed to the bird and said, “I want to be at the top of that tree!” The bird looked at him and said, “No way, you can’

0.03.767.326 I Model 1/2, Context 2/4: The meaning of life is a beautiful summer day. A little girl named Lily had a dream of a special school she loved. She wanted to learn how to read and write and read and do her homework.
One day, Lily's mom told her that if she wanted to learn from the school, she could do it. Lily was so excited! She had never been to the school before.
Lily was a bit scared at first, but her mom encouraged her to try. She took a deep breath and stepped forward. She could feel the cold air coming in her tummy.
Then, Lily slowly got the

0.03.854.446 I Model 2/2, Context 3/4: The meaning of life is long and the world is a bit boring. Each day, the same thing is the start of a journey. Every time the three year olds want to go to the beach, the world is always very boring.
But then, one day, the little one had an idea. He wanted to try something different, something that could delay his journey. He started running and yelling as fast as he could.
The body on the ground was so boring that the little one could not move. He couldn't stop thinking about the journey he had wanted to leave.
But then, something amazing happened. He

0.03.860.863 I Model 1/2, Context 3/4: The meaning of life is a disobedious thing that we have to do in order to do. One day, a young boy was walking in the forest. He saw a tree that had been so close to it, he felt a sharp pain in his heart. He tried to move it, but it was too tight.
He heard a voice say, "Who's there?". He was scared, but he wanted to answer. He saw a kind old lady who was sitting nearby. She asked him, "What's wrong, little one?".
He told her what happened and she said, "You should try to be more

0.03.866.951 I Model 2/2, Context 1/4: The meaning of life is a distant mountain. On this particular day, something wonderful happened. As it came across a cave, it was very big and scary, but it was also very exciting.
A little three year old child wanted to explore the cave, so he ran into the cave. As he walked into the cave, he felt a sudden tremble on his foot. He was scared, but he kept going.
The tremble seemed to be coming closer and closer, until finally it stopped right in front of his. It was a big, scary monster! The monster roared and chased after the child.


0.03.874.513 I Model 2/2, Context 2/4: The meaning of life is coming. Alice is a girl with long blonde hair and long brown hair. Every day she walks to the store and picks up some candy. Her favourite thing to do was to buy candy. One day her mom took her to the store and Amy was so excited! 
Alice saw a shiny penny in the store window. She ran over to it and wanted to buy it. She asked her mom if she could have it and her mom said no.
Alice was sad and she started to cry. Suddenly, an old man appeared. He said to Amy, "Why

0.03.944.138 I Model 1/2, Context 1/4: The meaning of life is called winter. Today is the winter, and it is so cold. Mum and Papa are making something yummy for dinner. 
Alice is in the house and she loves playing in the snow. She is having so much fun! 
But then Mum and Papa tell her it was time to come inside. But Alice didn't want to stop playing in winter! 
Mum and Papa said it was time to go and Alice was sad. She said she didn't want to be late for dinner, but Mum and Papa said it was time to go. 
Alice was not happy

0.03.944.899 I Model 1/2, Context 4/4: The meaning of life is in mind and it will be a long journey.
The little girl was on the journey with her family. She was so excited to see new things and meet new people.
Her mom said, "Mommy, look!" She looked up and saw a big, tall tree. Her mom smiled and said, "That tree is so big!"
The little girl was so excited she couldn't stand still. She said, "I want to climb the tree!" Her mom said, "Not yet, sweetheart. You have to wait."
The little girl started to cry. She was so sad and she was

0.03.946.099 I All threads finished without errors.
```

#### entry-00036

```sh
python3 -c 'import json,subprocess,sys,pathlib
rows=[]
for model in json.loads(sys.argv[1]):
 command=['"'"'/usr/bin/test-tokenizer-0'"'"',model];print('"'"'COMMAND'"'"',json.dumps(command),flush=True)
 child=subprocess.run(command);row={'"'"'command'"'"':command,'"'"'exit_code'"'"':child.returncode};rows.append(row);print('"'"'RESULT'"'"',json.dumps(row),flush=True)
pathlib.Path('"'"'/tmp/tester/tokenizer-case-results.json'"'"').write_text(json.dumps(rows,indent=2)+'"'"'\n'"'"');sys.exit(0 if all(r['"'"'exit_code'"'"']==0 for r in rows) else 1)
' '["models/ggml-vocab-bert-bge.gguf", "models/ggml-vocab-command-r.gguf", "models/ggml-vocab-deepseek-coder.gguf", "models/ggml-vocab-deepseek-llm.gguf", "models/ggml-vocab-falcon.gguf", "models/ggml-vocab-gemma-4.gguf", "models/ggml-vocab-gpt-2.gguf", "models/ggml-vocab-llama-bpe.gguf", "models/ggml-vocab-llama-spm.gguf", "models/ggml-vocab-mpt.gguf", "models/ggml-vocab-phi-3.gguf", "models/ggml-vocab-qwen2.gguf", "models/ggml-vocab-qwen35.gguf", "models/ggml-vocab-refact.gguf", "models/ggml-vocab-starcoder.gguf"]'
```

Exit: 0.

```text
COMMAND ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-bert-bge.gguf"]
main : reading vocab from: 'models/ggml-vocab-bert-bge.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 20 key-value pairs and 0 tensors from models/ggml-vocab-bert-bge.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = bert
llama_model_loader: - kv   1:                               general.name str              = bert-bge
llama_model_loader: - kv   2:                           bert.block_count u32              = 12
llama_model_loader: - kv   3:                        bert.context_length u32              = 512
llama_model_loader: - kv   4:                      bert.embedding_length u32              = 384
llama_model_loader: - kv   5:                   bert.feed_forward_length u32              = 1536
llama_model_loader: - kv   6:                  bert.attention.head_count u32              = 12
llama_model_loader: - kv   7:          bert.attention.layer_norm_epsilon f32              = 0.000000
llama_model_loader: - kv   8:                          general.file_type u32              = 1
llama_model_loader: - kv   9:                      bert.attention.causal bool             = false
llama_model_loader: - kv  10:            tokenizer.ggml.token_type_count u32              = 2
llama_model_loader: - kv  11:                       tokenizer.ggml.model str              = bert
llama_model_loader: - kv  12:                         tokenizer.ggml.pre str              = bert-bge
llama_model_loader: - kv  13:                      tokenizer.ggml.tokens arr[str,30522]   = ["[PAD]", "[unused0]", "[unused1]", "...
llama_model_loader: - kv  14:                  tokenizer.ggml.token_type arr[i32,30522]   = [3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  15:            tokenizer.ggml.unknown_token_id u32              = 100
llama_model_loader: - kv  16:          tokenizer.ggml.seperator_token_id u32              = 102
llama_model_loader: - kv  17:            tokenizer.ggml.padding_token_id u32              = 0
llama_model_loader: - kv  18:                tokenizer.ggml.cls_token_id u32              = 101
… 4721 output lines omitted here; the complete original log is linked below …
tok: 72 34269 102 33245 17234 121 

src: 'Hello'
res: 'Hello'
tok: 8302 

src: 'Hello World'
res: 'Hello World'
tok: 8302 10914 

src: 'Hello world'
res: 'Hello world'
tok: 8302 5810 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 8302 49 5810 38 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 8302 49 553 44 483 38 4998 904 863 18445 247 1037 4995 13379 2924 9515 17823 54 56 54 57 54 58 54 11904 47892 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 4850 244 57 244 162 159 17722 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 124 53 57 61 244 60 121 1726 12568 10240 1519 8290 

src: 'Äpfel'
res: 'Äpfel'
tok: 163 250 7146 361 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 39916 8389 1059 9504 40216 13858 2073 8983 12571 1539 10721 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 14566 246 14566 152 14566 265 30428 257 14566 261 30428 248 14566 268 14566 153 14566 277 30428 247 14566 277 14566 133 14566 152 14566 251 14566 247 14566 273 14566 251 30428 247 14566 255 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 3822 272 246 327 4434 46 18445 152 46030 45022 142 13878 327 12585 19884 33773 40920 751 46 41839 327 2605 22716 708 1421 2840 4387 2421 46 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-starcoder.gguf"], "exit_code": 0}
```

#### entry-00037

```sh
/usr/bin/test-tokenizer-1-bpe models/ggml-vocab-gpt-2.gguf
```

Exit: 2.

```text
main : reading vocab from: 'models/ggml-vocab-gpt-2.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 16 key-value pairs and 0 tensors from models/ggml-vocab-gpt-2.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = gpt2
llama_model_loader: - kv   1:                               general.name str              = gpt-2
llama_model_loader: - kv   2:                           gpt2.block_count u32              = 12
llama_model_loader: - kv   3:                        gpt2.context_length u32              = 1024
llama_model_loader: - kv   4:                      gpt2.embedding_length u32              = 768
llama_model_loader: - kv   5:                   gpt2.feed_forward_length u32              = 3072
llama_model_loader: - kv   6:                  gpt2.attention.head_count u32              = 12
llama_model_loader: - kv   7:          gpt2.attention.layer_norm_epsilon f32              = 0.000010
llama_model_loader: - kv   8:                          general.file_type u32              = 1
llama_model_loader: - kv   9:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  10:                         tokenizer.ggml.pre str              = gpt-2
llama_model_loader: - kv  11:                      tokenizer.ggml.tokens arr[str,50257]   = ["!", "\"", "#", "$", "%", "&", "'", ...
llama_model_loader: - kv  12:                  tokenizer.ggml.token_type arr[i32,50257]   = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  13:                      tokenizer.ggml.merges arr[str,50000]   = ["Ġ t", "Ġ a", "h e", "i n", "r e",...
llama_model_loader: - kv  14:                tokenizer.ggml.bos_token_id u32              = 50256
llama_model_loader: - kv  15:                tokenizer.ggml.eos_token_id u32              = 50256
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (nan BPW) 
init_tokenizer: initializing tokenizer for type 2
load: 0 unused tokens
load: printing all EOG tokens:
load:   - 50256 ('<|endoftext|>')
load: special tokens cache size = 1
load: token to piece cache size = 0.3060 MB
print_info: arch                  = gpt2
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = BPE
print_info: n_vocab               = 50257
print_info: n_merges              = 50000
print_info: BOS token             = 50256 '<|endoftext|>'
print_info: EOS token             = 50256 '<|endoftext|>'
print_info: EOT token             = 50256 '<|endoftext|>'
print_info: LF token              = 198 'Ċ'
print_info: EOG token             = 50256 '<|endoftext|>'
print_info: max token length      = 256
llama_model_load: vocab only - skipping tensors
llama_context: constructing llama_context
llama_context: n_seq_max             = 1
llama_context: n_ctx                 = 512
llama_context: n_ctx_seq             = 512
llama_context: n_batch               = 512
llama_context: n_ubatch              = 512
llama_context: causal_attn           = 1
llama_context: flash_attn            = auto
llama_context: kv_unified            = false
llama_context: freq_base             = 0.0
llama_context: freq_scale            = 1
llama_context: n_rs_seq              = 0
llama_context: n_outputs_max         = 512
llama_context: n_outputs_max_per_seq = 1
llama_context: n_ctx_seq (512) > n_ctx_train (0) -- possible training context overflow
main : error: token 94 detokenizes to '�'(1) but tokenization of this detokenizes to '�'(3)
```

#### entry-00038

```sh
/usr/bin/test-tokenizer-1-spm models/ggml-vocab-llama-spm.gguf
```

Exit: 0.

```text
main : reading vocab from: 'models/ggml-vocab-llama-spm.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 22 key-value pairs and 0 tensors from models/ggml-vocab-llama-spm.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = llama
llama_model_loader: - kv   1:                               general.name str              = llama-spm
llama_model_loader: - kv   2:                          llama.block_count u32              = 32
llama_model_loader: - kv   3:                       llama.context_length u32              = 4096
llama_model_loader: - kv   4:                     llama.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  llama.feed_forward_length u32              = 11008
llama_model_loader: - kv   6:                 llama.attention.head_count u32              = 32
llama_model_loader: - kv   7:              llama.attention.head_count_kv u32              = 32
llama_model_loader: - kv   8:     llama.attention.layer_norm_rms_epsilon f32              = 0.000010
llama_model_loader: - kv   9:                          general.file_type u32              = 1
llama_model_loader: - kv  10:                           llama.vocab_size u32              = 32000
llama_model_loader: - kv  11:                 llama.rope.dimension_count u32              = 128
llama_model_loader: - kv  12:                       tokenizer.ggml.model str              = llama
llama_model_loader: - kv  13:                         tokenizer.ggml.pre str              = default
llama_model_loader: - kv  14:                      tokenizer.ggml.tokens arr[str,32000]   = ["<unk>", "<s>", "</s>", "<0x00>", "<...
llama_model_loader: - kv  15:                      tokenizer.ggml.scores arr[f32,32000]   = [0.000000, 0.000000, 0.000000, 0.0000...
llama_model_loader: - kv  16:                  tokenizer.ggml.token_type arr[i32,32000]   = [2, 3, 3, 6, 6, 6, 6, 6, 6, 6, 6, 6, ...
llama_model_loader: - kv  17:                tokenizer.ggml.bos_token_id u32              = 1
llama_model_loader: - kv  18:                tokenizer.ggml.eos_token_id u32              = 2
llama_model_loader: - kv  19:            tokenizer.ggml.unknown_token_id u32              = 0
llama_model_loader: - kv  20:               tokenizer.ggml.add_bos_token bool             = true
llama_model_loader: - kv  21:               tokenizer.ggml.add_eos_token bool             = false
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (nan BPW) 
init_tokenizer: initializing tokenizer for type 1
load: 0 unused tokens
load: control token:      1 '<s>' is not marked as EOG
load: printing all EOG tokens:
load:   - 2 ('</s>')
load: special tokens cache size = 3
load: token to piece cache size = 0.1684 MB
print_info: arch                  = llama
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = SPM
print_info: n_vocab               = 32000
print_info: n_merges              = 0
print_info: BOS token             = 1 '<s>'
print_info: EOS token             = 2 '</s>'
print_info: UNK token             = 0 '<unk>'
print_info: LF token              = 13 '<0x0A>'
print_info: EOG token             = 2 '</s>'
print_info: max token length      = 48
llama_model_load: vocab only - skipping tensors
llama_context: constructing llama_context
llama_context: n_seq_max             = 1
llama_context: n_ctx                 = 512
llama_context: n_ctx_seq             = 512
llama_context: n_batch               = 512
llama_context: n_ubatch              = 512
llama_context: causal_attn           = 1
llama_context: flash_attn            = auto
llama_context: kv_unified            = false
llama_context: freq_base             = 0.0
llama_context: freq_scale            = 1
llama_context: n_rs_seq              = 0
llama_context: n_outputs_max         = 512
llama_context: n_outputs_max_per_seq = 1
llama_context: n_ctx_seq (512) > n_ctx_train (0) -- possible training context overflow
```

#### entry-00039

```sh
/usr/bin/test-unicode
```

Exit: 0.

```text

```

</details>

**Recorded OBS unresolvable:** Current RISC-V CPU and ROCm flavor jobs are unresolvable: libomp23-devel or libomp22-devel needs libpython3.14.so.1.0()(64bit), which the configured repository does not provide.

```text
nothing provides libpython3.14.so.1.0()(64bit) needed by libomp23-devel
```

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/build-failures/llama-cpp/riscv64/ON/diagnosis.json).

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/architectures/riscv64/native-builds/riscv64/llama-cpp/ON/manifest.json).

## tests ON — skipped, prerequisite-limited and failed entries

<details open>
<summary>/usr/bin/test-fusion — Blocked data</summary>

Fusion regression checking requires a trusted device-specific baseline CSV; generating it from the binary under test cannot establish a regression result.

Prerequisites: reference fusion baseline CSV for CPU or the actual target device; matching generated test models; supplied by the native installed model generator.

**Candidate command and known arguments (not executed):**

```sh
/usr/bin/test-fusion
```

Exit: not applicable. No process output exists because the entry was not executed.

</details>

<details open>
<summary>/usr/bin/test-llama-archs — Failed (exit 255)</summary>

Installed test-llama-archs reports no backends loaded in GGML_BACKEND_DL mode.

**Command and arguments:**

```sh
/usr/bin/test-llama-archs -o /tmp/tester/test-models
```

Exit: 255.

**Output:**

```text
0.00.000.815 I save_models: clip model (dense) is unsupported, skipping
0.00.001.029 E llama_model_load_from_file_impl: no backends are loaded. hint: use ggml_backend_load() or ggml_backend_load_all() to load a backend before calling this function
encountered runtime error: failed to create llama model
main: using seed 3629817637
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details open>
<summary>/usr/bin/test-recurrent-state-rollback — Blocked data</summary>

The installed dummy model generator failed; the four exact upstream recurrent model fixtures are unavailable.

Prerequisites: qwen35-dense.gguf; nemotron_h-dense.gguf; deepseek4-moe.gguf; kimi-k3-moe.gguf; working installed test-llama-archs -o generator.

**Candidate command and known arguments (not executed):**

```sh
python3 -c 'import subprocess,sys;rc=0
for n in ["qwen35-dense.gguf","nemotron_h-dense.gguf","deepseek4-moe.gguf","kimi-k3-moe.gguf"]:
 p=sys.argv[2]+"/"+n;print("RECURRENT MODEL",p,flush=True);c=subprocess.run([sys.argv[1],"-m",p,"-t","2"]);rc=rc or c.returncode
sys.exit(rc)' /usr/bin/test-recurrent-state-rollback /tmp/tester/test-models
```

Exit: not applicable. No process output exists because the entry was not executed.

</details>

<details open>
<summary>/usr/bin/test-save-load-state — Blocked data</summary>

The installed upstream dummy model generator failed before producing the required architecture corpus.

Prerequisites: generated .gguf model directory from test-llama-archs -o; working dynamic backend initialization in that installed generator; raw failure preserved.

**Candidate command and known arguments (not executed):**

```sh
/usr/bin/test-save-load-state --models /tmp/tester/test-models -t 2
```

Exit: not applicable. No process output exists because the entry was not executed.

</details>

<details open>
<summary>/usr/bin/test-tokenizer-1-bpe — Failed (exit 2)</summary>

**Command and arguments:**

```sh
/usr/bin/test-tokenizer-1-bpe models/ggml-vocab-gpt-2.gguf
```

Exit: 2.

**Output:**

```text
main : reading vocab from: 'models/ggml-vocab-gpt-2.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 16 key-value pairs and 0 tensors from models/ggml-vocab-gpt-2.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = gpt2
llama_model_loader: - kv   1:                               general.name str              = gpt-2
llama_model_loader: - kv   2:                           gpt2.block_count u32              = 12
llama_model_loader: - kv   3:                        gpt2.context_length u32              = 1024
llama_model_loader: - kv   4:                      gpt2.embedding_length u32              = 768
llama_model_loader: - kv   5:                   gpt2.feed_forward_length u32              = 3072
llama_model_loader: - kv   6:                  gpt2.attention.head_count u32              = 12
llama_model_loader: - kv   7:          gpt2.attention.layer_norm_epsilon f32              = 0.000010
llama_model_loader: - kv   8:                          general.file_type u32              = 1
llama_model_loader: - kv   9:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  10:                         tokenizer.ggml.pre str              = gpt-2
llama_model_loader: - kv  11:                      tokenizer.ggml.tokens arr[str,50257]   = ["!", "\"", "#", "$", "%", "&", "'", ...
llama_model_loader: - kv  12:                  tokenizer.ggml.token_type arr[i32,50257]   = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  13:                      tokenizer.ggml.merges arr[str,50000]   = ["Ġ t", "Ġ a", "h e", "i n", "r e",...
llama_model_loader: - kv  14:                tokenizer.ggml.bos_token_id u32              = 50256
llama_model_loader: - kv  15:                tokenizer.ggml.eos_token_id u32              = 50256
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (nan BPW) 
init_tokenizer: initializing tokenizer for type 2
load: 0 unused tokens
load: printing all EOG tokens:
load:   - 50256 ('<|endoftext|>')
load: special tokens cache size = 1
load: token to piece cache size = 0.3060 MB
print_info: arch                  = gpt2
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = BPE
print_info: n_vocab               = 50257
print_info: n_merges              = 50000
print_info: BOS token             = 50256 '<|endoftext|>'
print_info: EOS token             = 50256 '<|endoftext|>'
print_info: EOT token             = 50256 '<|endoftext|>'
print_info: LF token              = 198 'Ċ'
print_info: EOG token             = 50256 '<|endoftext|>'
print_info: max token length      = 256
llama_model_load: vocab only - skipping tensors
llama_context: constructing llama_context
llama_context: n_seq_max             = 1
llama_context: n_ctx                 = 512
llama_context: n_ctx_seq             = 512
llama_context: n_batch               = 512
llama_context: n_ubatch              = 512
llama_context: causal_attn           = 1
llama_context: flash_attn            = auto
llama_context: kv_unified            = false
llama_context: freq_base             = 0.0
llama_context: freq_scale            = 1
llama_context: n_rs_seq              = 0
llama_context: n_outputs_max         = 512
llama_context: n_outputs_max_per_seq = 1
llama_context: n_ctx_seq (512) > n_ctx_train (0) -- possible training context overflow
main : error: token 94 detokenizes to '�'(1) but tokenization of this detokenizes to '�'(3)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

## tests ON — passed entries

<details>
<summary>/usr/bin/test-alloc — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-alloc
```

Exit: 0.

**Output:**

```text
test_max_size_too_many_tensors PASSED
test_max_size_tensor_too_large PASSED
test_tensor_larger_than_max_size PASSED
test_not_enough_chunks PASSED
test_fill_leftover_space PASSED
test_view_inplace PASSED
test_reuse_and_free PASSED
test_merge_free_block(32) PASSED
test_merge_free_block(SIZE_MAX) PASSED
test_prefer_already_allocated_memory PASSED
test_multiple_buffer_types PASSED
test_buffer_size_zero PASSED
test_reallocation PASSED
test_graph_optimize_alloc_dep PASSED
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-arg-parser — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-arg-parser
```

Exit: 0.

**Output:**

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
error while handling argument "-m": expected value for argument

usage:
-m,    --model FNAME                    model path to load
                                        (env: LLAMA_ARG_MODEL)


to show complete usage, run with -h
error while handling argument "-ngl": stoi

usage:
-ngl,  --gpu-layers, --n-gpu-layers N   max. number of layers to store in VRAM, either an exact number,
                                        'auto', or 'all' (default: auto)
                                        (env: LLAMA_ARG_N_GPU_LAYERS)


to show complete usage, run with -h
error while handling argument "-sm": invalid value

usage:
-sm,   --split-mode {none,layer,row,tensor}
                                        how to split the model across multiple GPUs, one of:
                                        - none: use one GPU only
… 7 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--repeat-last-n": error: invalid repeat-last-n = -1

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--dry-penalty-last-n": error: invalid dry-penalty-last-n = -1

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--frequency-penalty": error: frequency-penalty must be finite

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--frequency-penalty": error: frequency-penalty must be finite

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--frequency-penalty": error: frequency-penalty must be finite

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--presence-penalty": error: presence-penalty must be finite

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--presence-penalty": error: presence-penalty must be finite

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error while handling argument "--presence-penalty": error: presence-penalty must be finite

… 5 output lines omitted here; the complete original log is linked below …
to show complete usage, run with -h
error: invalid argument: --draft
error while handling argument "-lm": invalid value

… 7 output lines omitted here; the complete original log is linked below …
                                        compressing
                                        - mmap+mlock: mmap + force system to keep model in RAM rather than
                                        swapping or compressing
                                        - dio: use DirectIO if available
                                        
                                        (env: LLAMA_ARG_LOAD_MODE)


to show complete usage, run with -h
error while handling argument "--spec-synth-len": invalid value

usage:
--spec-synth-len L                      target mean synthetic acceptance length, including the target token
                                        (benchmarking only)
                                        (env: LLAMA_ARG_SPEC_SYNTH_LEN)


to show complete usage, run with -h
error while handling environment variable "LLAMA_ARG_THREADS": stoi


error while handling environment variable "LLAMA_ARG_LOAD_MODE": invalid value


warn: LLAMA_ARG_MODEL environment variable is set, but will be overwritten by command line argument -m
test-arg-parser: make sure there is no duplicated arguments in any examples

test-arg-parser: test invalid usage

test-arg-parser: test valid usage

test-arg-parser: test environment variables (valid + invalid usages)

test-arg-parser: test negated environment variables

test-arg-parser: test environment variables being overwritten

test-arg-parser: test download functions

test-arg-parser: test good URL

test-arg-parser: test bad URL

test-arg-parser: test max size error
  expected error: error: cannot make GET request

test-arg-parser: all tests OK
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-autorelease — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-autorelease
```

Exit: 0.

**Output:**

```text
[33mWARNING: No model file provided. Skipping this test. Set LLAMACPP_TEST_MODELFILE=<gguf_model_path> to silence this warning and run this test.
[0m
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-backend-ops — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-backend-ops
```

Exit: 0.

**Output:**

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
Testing 1 devices

Backend 1/1: CPU
  Skipping CPU backend
1/1 backends passed
[1;32mOK[0m
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-backend-sampler — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-backend-sampler
```

Exit: 0.

**Output:**

```text
[33mWARNING: No model file provided. Skipping this test. Set LLAMACPP_TEST_MODELFILE=<gguf_model_path> to silence this warning and run this test.
[0m
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-batch-alloc — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-batch-alloc
```

Exit: 0.

**Output:**

```text
init
  rejects_n_seq_max_too_large
  rejects_n_seq_max_too_large (1 assertion(s))                                  [PASS]
  rejects_invalid_token
  rejects_invalid_token (2 assertion(s))                                        [PASS]
  rejects_invalid_seq_id
  rejects_invalid_seq_id (2 assertion(s))                                       [PASS]
  autofill_defaults
  autofill_defaults (20 assertion(s))                                           [PASS]
  output_all
  output_all (2 assertion(s))                                                   [PASS]
  explicit_logits
  explicit_logits (9 assertion(s))                                              [PASS]
  pos_from_memory
  pos_from_memory (3 assertion(s))                                              [PASS]
  pos_continuity_with_memory
  pos_continuity_with_memory (3 assertion(s))                                   [PASS]
  rejects_non_continuous_positions
  rejects_non_continuous_positions (1 assertion(s))                             [PASS]
  rejects_decreasing_positions
  rejects_decreasing_positions (1 assertion(s))                                 [PASS]
  allows_equal_positions_in_seq
  allows_equal_positions_in_seq (1 assertion(s))                                [PASS]
  rejects_coupled_diverged_seqs
  rejects_coupled_diverged_seqs (2 assertion(s))                                [PASS]
init (47 assertion(s))                                                          [PASS]
split
  split_simple_chunks
  split_simple_chunks (26 assertion(s))                                         [PASS]
  split_reset_allows_resplit
  split_reset_allows_resplit (4 assertion(s))                                   [PASS]
  split_equal_unequal_lengths
  split_equal_unequal_lengths (20 assertion(s))                                 [PASS]
  split_equal_coupled
  split_equal_coupled (8 assertion(s))                                          [PASS]
  split_seq_per_sequence
  split_seq_per_sequence (15 assertion(s))                                      [PASS]
  ubatch_reserve
  ubatch_reserve (9 assertion(s))                                               [PASS]
split (82 assertion(s))                                                         [PASS]
keep_tail
  noop_when_seqs_complete
  noop_when_seqs_complete (5 assertion(s))                                      [PASS]
  defers_seq_with_short_remainder
  defers_seq_with_short_remainder (13 assertion(s))                             [PASS]
  completes_first_seq_when_all_violate
  completes_first_seq_when_all_violate (12 assertion(s))                        [PASS]
  truncates_to_preserve_tail
  truncates_to_preserve_tail (10 assertion(s))                                  [PASS]
  keeps_full_ubatch_with_sufficient_remainder
  keeps_full_ubatch_with_sufficient_remainder (6 assertion(s))                  [PASS]
  multi_seq_prefix_kept
  multi_seq_prefix_kept (8 assertion(s))                                        [PASS]
keep_tail (54 assertion(s))                                                     [PASS]
mrope
  pos_layout_and_split
  pos_layout_and_split (12 assertion(s))                                        [PASS]
  pos_jump_allowed
  pos_jump_allowed (3 assertion(s))                                             [PASS]
mrope (15 assertion(s))                                                         [PASS]

tests      : 30
assertions : 198
failures   : 0
exceptions : 0
skipped    : 0
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-chat — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-chat
```

Exit: 0.

**Output:**

```text
srv  server_chat_: unsupported Responses tool type 'web_search' skipped
srv  server_chat_: unsupported Responses tool type 'image_generation' skipped
srv  server_chat_: unsupported Responses tool type 'mcp' skipped
srv  server_chat_: unsupported Responses tool type 'namespace' skipped
srv  server_chat_: unsupported Responses tool type 'web_search' skipped
srv  server_chat_: unsupported Responses tool type 'image_generation' skipped
srv  server_chat_: unsupported Responses tool type 'mcp' skipped
srv  server_chat_: unsupported Responses tool type 'namespace' skipped
Test 1 passed: developer role changed to system

[38;5;126m[models/templates/Qwen3.5-4B.jinja][0m
I'm
thinking
</think>

Hello, world!
What's up?


[38;5;126m[models/templates/Qwen3.5-4B.jinja][0m
I'm
thinking
</think>

… 2781 output lines omitted here; the complete original log is linked below …


[38;5;126m[models/templates/GigaChat3.1-10B-A1.8B.jinja][0m
Hello, world!
What's up?<|function_call|>{"name": "special_function", "arguments": {"arg1": 1}}


[38;5;126m[models/templates/GigaChat3.1-10B-A1.8B.jinja][0m
world!
What's up?


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
Hello, world!
What's up?


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
<function name="python"><param name="code">print('Hello, World!')</param></function>


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
<function name="empty_args"></function>


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
<function name="python"><param name="code">print('x')</param></function>


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
<function name="html"><param name="markup"><![CDATA[<a href="/x">hi</a> </param>]]></param></function>


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
I'm thinking</think><function name="python"><param name="code">print('hey')</param></function>


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
<function name="python"><param name="code">print('x')</param></function>
<function name="python"><param name="code">print('y')</param></function>


[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja][0m
 thinking</think>Hello, world!
What's up?


[chat] All tests passed!
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-chat-analysis — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-chat-analysis
```

Exit: 0.

**Output:**

```text

[1m[38;5;126m================================================================================
                      TEMPLATE ANALYSIS TOOL
================================================================================
[0mAnalyzing [1m[38;5;81m37[0m template(s)

[1m[38;5;126m================================================================================
                    ANALYZING TEMPLATE: models/templates/Apertus-8B-Instruct.jinja
================================================================================
[0m
[1m[38;5;81m=== Template Capabilities (from jinja::caps) ===[0m
[1m[38;5;12msupports_tools:[0m true
[1m[38;5;12msupports_tool_calls:[0m true
[1m[38;5;12msupports_system_role:[0m true
[1m[38;5;12msupports_parallel_tool_calls:[0m true
[1m[38;5;12msupports_typed_content:[0m false
[1m[38;5;12msupports_string_content:[0m true

[1m[38;5;81m=== Diff: With vs Without Tools (single user message) ===[0m
[1m[38;5;176mCommon Prefix:[0m '<|system_start|>You are Apertus, a helpful assistant created by the SwissAI initiative.
Knowledge cutoff: 2024-04
Current date: 2026-12-17<|system_end|><|developer_start|>Deliberation: enabled
Tool Capabilities:'
[1m[38;5;61mCommon Suffix:[0m '<|developer_end|><|user_start|>Hello, please help me.<|user_end|>'
… 2730 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Jinja Exception: Tool call IDs should be alphanumeric strings with length 9!

… 1169 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Callee is not a function: got Undefined (hint: 'split')

… 2682 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Jinja Exception: This model only supports single tool-calls at once!

… 200 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Jinja Exception: This model only supports single tool-calls at once!

… 200 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Jinja Exception: This model only supports single tool-calls at once!

… 55 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Unknown (built-in) filter 'length' for type None

… 39 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Jinja Exception: Tool call IDs should be alphanumeric strings with length 9!

… 147 output lines omitted here; the complete original log is linked below …
                                           ^
Error: Cannot perform operation on null values

… 493 output lines omitted here; the complete original log is linked below …
<PROBLEM_SOLVING_WORKFLOW>
1. EXPLORATION: Thoroughly explore relevant files and understand the context before proposing solutions
2. ANALYSIS: Consider multiple approaches and select the most promising one
3. TESTING:
   * For bug fixes: Create tests to verify issues before implementing fixes
   * For new features: Consider test-driven development when appropriate
   * If the repository lacks testing infrastructure and implementing tests would require extensive setup, consult with the user before investing time in building testing infrastructure
   * If the environment is not set up to run tests, consult with the user first before investing time to install all dependencies
4. IMPLEMENTATION: Make focused, minimal changes to address the problem
5. VERIFICATION: If the environment is set up to run tests, test your implementation thoroughly, including edge cases. If the environment is not set up to run tests, consult with the user first before investing time to run tests.
</PROBLEM_SOLVING_WORKFLOW>

<SECURITY>
* Only use GITHUB_TOKEN and other credentials in ways the user has explicitly requested and would expect.
* Use APIs to work with GitHub or other platforms, unless the user asks otherwise or your task requires browsing.
</SECURITY>

<ENVIRONMENT_SETUP>
* When user asks you to run an application, don't stop if the application is not installed. Instead, please install the application and run the command again.
* If you encounter missing dependencies:
  1. First, look around in the repository for existing dependency files (requirements.txt, pyproject.toml, package.json, Gemfile, etc.)
  2. If dependency files exist, use them to install all dependencies at once (e.g., `pip install -r requirements.txt`, `npm install`, etc.)
  3. Only install individual packages directly if no dependency files are found or if only specific packages are needed
* Similarly, if you encounter missing dependencies for essential tools requested by the user, install them when possible.
</ENVIRONMENT_SETUP>

<TROUBLESHOOTING>
* If you've made repeated attempts to solve a problem but tests still fail or the user reports it's still broken:
  1. Step back and reflect on 5-7 different possible sources of the problem
  2. Assess the likelihood of each possible cause
  3. Methodically address the most likely causes, starting with the highest probability
  4. Document your reasoning process
* When you run into any major issue while executing a plan from the user, please don't try to directly work around it. Instead, propose a new plan and confirm with the user before proceeding.
</TROUBLESHOOTING>[/SYSTEM_PROMPT][INST]Hello, please help me.[/INST]I can help you with that.[INST]Thank you.[/INST]'
[1m[38;5;61mCommon Suffix:[0m ''
[1m[38;5;83mLeft (difference):[0m ''
[1m[38;5;209mRight (difference):[0m ''
Analysis failed: 
------------
While executing MemberExpression at line 74, column 24 in source:
...     {%- else %}↵            {{- message['content'][0]['text'] }}↵        {%- en...
                                           ^
Error: Cannot access property with non-string: got Integer

[1m[38;5;83m================================================================================
                      ANALYSIS COMPLETE
================================================================================
[0m
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-chat-auto-parser — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-chat-auto-parser
```

Exit: 0.

**Output:**

```text
diff_split
  calculate_diff_split basic
  calculate_diff_split basic (12 assertion(s))                                  [PASS]
  calculate_diff_split identical
  calculate_diff_split identical (16 assertion(s))                              [PASS]
  calculate_diff_split common prefix
  calculate_diff_split common prefix (12 assertion(s))                          [PASS]
  calculate_diff_split common suffix
  calculate_diff_split common suffix (12 assertion(s))                          [PASS]
  calculate_diff_split common both
  calculate_diff_split common both (16 assertion(s))                            [PASS]
  calculate_diff_split empty cases
  calculate_diff_split empty cases (20 assertion(s))                            [PASS]
  calculate_diff_split no common
  calculate_diff_split no common (12 assertion(s))                              [PASS]
  calculate_diff_split single char
  calculate_diff_split single char (16 assertion(s))                            [PASS]
  calculate_diff_split overlaps
  calculate_diff_split overlaps (20 assertion(s))                               [PASS]
  calculate_diff_split tag boundaries
  calculate_diff_split tag boundaries (31 assertion(s))                         [PASS]
  calculate_diff_split generation prompt
  calculate_diff_split generation prompt (6 assertion(s))                       [PASS]
diff_split (173 assertion(s))                                                   [PASS]
… 156 output lines omitted here; the complete original log is linked below …
  microsoft-Phi-3.5-mini-instruct.jinja (3 assertion(s))                        [PASS]
  GLM-4.6.jinja
  GLM-4.6.jinja (3 assertion(s))                                                [PASS]
  unsloth-Apriel-1.5.jinja
  unsloth-Apriel-1.5.jinja (3 assertion(s))                                     [PASS]
  GLM-4.7-Flash.jinja
  GLM-4.7-Flash.jinja (3 assertion(s))                                          [PASS]
  google-gemma-2-2b-it.jinja
  google-gemma-2-2b-it.jinja (3 assertion(s))                                   [PASS]
  ibm-granite-granite-3.3-2B-Instruct.jinja
  ibm-granite-granite-3.3-2B-Instruct.jinja (3 assertion(s))                    [PASS]
  ibm-granite-granite-4.0.jinja
  ibm-granite-granite-4.0.jinja (3 assertion(s))                                [PASS]
  CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja
  CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja (3 assertion(s))          [PASS]
  CohereForAI-c4ai-command-r-plus-tool_use.jinja
  CohereForAI-c4ai-command-r-plus-tool_use.jinja (3 assertion(s))               [PASS]
  mistralai-Mistral-Nemo-Instruct-2407.jinja
  mistralai-Mistral-Nemo-Instruct-2407.jinja (3 assertion(s))                   [PASS]
  Mistral-Small-3.2-24B-Instruct-2506.jinja
  Mistral-Small-3.2-24B-Instruct-2506.jinja (3 assertion(s))                    [PASS]
  Apertus-8B-Instruct.jinja
  Apertus-8B-Instruct.jinja (3 assertion(s))                                    [PASS]
  Apriel-1.6-15b-Thinker-fixed.jinja
  Apriel-1.6-15b-Thinker-fixed.jinja (3 assertion(s))                           [PASS]
  ByteDance-Seed-OSS.jinja
  ByteDance-Seed-OSS.jinja (3 assertion(s))                                     [PASS]
  GigaChat3.1-10B-A1.8B.jinja
  GigaChat3.1-10B-A1.8B.jinja (3 assertion(s))                                  [PASS]
  MiniMax-M2.jinja
  MiniMax-M2.jinja (3 assertion(s))                                             [PASS]
  tencent-Hy3.jinja
  tencent-Hy3.jinja (3 assertion(s))                                            [PASS]
  NVIDIA-Nemotron-Nano-v2.jinja
  NVIDIA-Nemotron-Nano-v2.jinja (3 assertion(s))                                [PASS]
  Reka-Edge.jinja
  Reka-Edge.jinja (3 assertion(s))                                              [PASS]
  llama-cpp-rwkv-world.jinja
  llama-cpp-rwkv-world.jinja (3 assertion(s))                                   [PASS]
  upstage-Solar-Open-100B.jinja
  upstage-Solar-Open-100B.jinja (3 assertion(s))                                [PASS]
role_markers_all_templates (126 assertion(s))                                   [PASS]

tests      : 111
assertions : 524
failures   : 0
exceptions : 0
skipped    : 0
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-chat-peg-parser — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-chat-peg-parser
```

Exit: 0.

**Output:**

```text
native
  content with reasoning (no generation_prompt)
  content with reasoning (no generation_prompt) (4 assertion(s))                [PASS]
  content without reasoning (no generation_prompt)
  content without reasoning (no generation_prompt) (4 assertion(s))             [PASS]
  content with reasoning_format = none (tags appear in content)
  content with reasoning_format = none (tags appear in content) (4 assertion(s)) [PASS]
  content with reasoning generation_prompt
  content with reasoning generation_prompt (4 assertion(s))                     [PASS]
  content with reasoning generation_prompt and reasoning_format = none
  content with reasoning generation_prompt and reasoning_format = none (4 assertion(s)) [PASS]
  content with closed reasoning generation_prompt (empty reasoning discarded)
  content with closed reasoning generation_prompt (empty reasoning discarded) (4 assertion(s)) [PASS]
  tools with reasoning generation_prompt
  tools with reasoning generation_prompt (6 assertion(s))                       [PASS]
  parallel tools with reasoning generation_prompt
  parallel tools with reasoning generation_prompt (12 assertion(s))             [PASS]
  response_format with reasoning generation_prompt
  response_format with reasoning generation_prompt (4 assertion(s))             [PASS]
native (46 assertion(s))                                                        [PASS]
qwen3 coder
  incremental parsing
  incremental parsing (39 assertion(s))                                         [PASS]
qwen3 coder (39 assertion(s))                                                   [PASS]
… 12 output lines omitted here; the complete original log is linked below …
  [bench] current_parse_benchmark incremental (n=20 avg=4415us rate=226/s)      [PASS]
comparison                                                                      [PASS]
prefix tool names
  parse long tool name
  parse long tool name (4 assertion(s))                                         [PASS]
  incremental parse long tool name
  incremental parse long tool name (38 assertion(s))                            [PASS]
  parse short tool name
  parse short tool name (4 assertion(s))                                        [PASS]
prefix tool names (46 assertion(s))                                             [PASS]
tagged peg parser
  basic tag extraction
  basic tag extraction (3 assertion(s))                                         [PASS]
  duplicate tags overwrite
  duplicate tags overwrite (2 assertion(s))                                     [PASS]
  no tags extracted
  no tags extracted (2 assertion(s))                                            [PASS]
  structured extraction
  structured extraction (3 assertion(s))                                        [PASS]
  partial parse
  partial parse (3 assertion(s))                                                [PASS]
  find in the middle
  find in the middle (1 assertion(s))                                           [PASS]
  fail find in the middle
  fail find in the middle (1 assertion(s))                                      [PASS]
  find function tag with name
  find function tag with name (3 assertion(s))                                  [PASS]
tagged peg parser (18 assertion(s))                                             [PASS]
permute
  accepts every ordering
  accepts every ordering (6 assertion(s))                                       [PASS]
  single element
  single element (2 assertion(s))                                               [PASS]
  grammar left-factorizes shared tails
  grammar left-factorizes shared tails (1 assertion(s))                         [PASS]
  grammar emits one rule per remaining subset
  grammar emits one rule per remaining subset (1 assertion(s))                  [PASS]
  grammar emits no rules for a single element
  grammar emits no rules for a single element (1 assertion(s))                  [PASS]
  grammar falls back to the given order when too large
  grammar falls back to the given order when too large (1 assertion(s))         [PASS]
permute (12 assertion(s))                                                       [PASS]

tests      : 39
assertions : 210
failures   : 0
exceptions : 0
skipped    : 0
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-chat-template — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-chat-template
```

Exit: 0.

**Output:**

```text
Built-in chat templates:
  bailing
  bailing-think
  bailing2
  chatglm3
  chatglm4
  chatml
  command-r
  deepseek
  deepseek-ocr
  deepseek2
  deepseek3
  exaone-moe
  exaone3
  exaone4
  falcon3
  gemma
  gigachat
  glmedge
  gpt-oss
  granite
  granite-4.0
  granite-4.1
  grok-2
… 269 output lines omitted here; the complete original log is linked below …
=== mistralai/Mistral-7B-Instruct-v0.2 (mistralai 'v1' template with a system prompt) (jinja) ===



=== Mistral-Large-Instruct-2407 (mistralai 'v3' template; modified to have system prompt at start) (jinja) ===



=== Mistral-Nemo-Instruct-2407 (mistralai 'v3-tekken' template; modified to have system prompt at start) (jinja) ===



=== mistralai/Mistral-Large-Instruct-2411 (mistralai 'v7' template) (jinja) ===



=== Infinigence/Megrez-3B-Instruct (jinja) ===



=== phi-4 (jinja) ===



=== yandex/YandexGPT-5-Lite-8B-instruct (jinja) ===



=== inclusionAI/Ling-lite (jinja) ===



=== ByteDance-Seed/Seed-OSS-36B-Instruct (jinja) ===



=== ibm-granite/granite-3.x (tool call) (jinja) ===



=== ibm-granite/granite-4.0 (tool call) (jinja) ===



=== ibm-granite/granite-4.1 (tool call) (jinja) ===


OK: All tests passed successfully.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-export-graph-ops — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-export-graph-ops -m /bundle/stories15M-q4_0.gguf -t 2
```

Exit: 0.

**Output:**

```text
0.00.094.052 W load: empty token at index 30143
0.00.094.939 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.00.094.947 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.00.161.083 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.166.215 I cmn          init: llama threadpool init, n_threads = 2
0.00.166.714 I pp: 13 unique ops, 192 total nodes, 72 skipped (view ops)
0.00.167.179 I tg: 13 unique ops, 192 total nodes, 72 skipped (view ops)
0.00.167.184 I 26 unique ops total
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-gbnf-validator — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-gbnf-validator grammars/json.gbnf /tmp/tester/grammar-input.json
```

Exit: 0.

**Output:**

```text
Input string is valid according to the grammar.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-gguf — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-gguf
```

Exit: 0.

**Output:**

```text

gguf_init_from_reader: invalid magic characters: 'FUGG', expected 'GGUF'
gguf_init_from_reader: bad GGUF version: 0
gguf_init_from_reader: failed to read header
gguf_init_from_reader: GGUFv1 is no longer supported, please use a more up-to-date version
gguf_init_from_reader: failed to read header
gguf_init_from_reader: this GGUF file is version 4 but this software only supports up to version 3
gguf_init_from_reader: failed to read header
gguf_init_from_reader: number of key value pairs is -1 but must be in [0, 209622091746699450]
gguf_init_from_reader: failed to read header
gguf_init_from_reader: number of tensors is -1 but must be in [0, 53624256028225440]
gguf_init_from_reader: failed to read header
read: string length 18446744073709551615 exceeds maximum 1073741824
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: key 0 is empty
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: key 'my_key_0' has invalid GGUF type 13
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: duplicate key 'my_key_0' for tensors 0 and 1 
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: alignment 13 is not a power of 2
gguf_init_from_reader: key 'general.alignment' must be of type u32 but is i32
gguf_init_from_reader: tensor name 0 is too long: 87 >= 64
gguf_init_from_reader: failed to read tensor info
… 97 output lines omitted here; the complete original log is linked below …

test_handcrafted_file: handcrafted_file_type=TENSORS_SUCCESS
test_handcrafted_file:   - context_not_null: [1;32mOK[0m
test_handcrafted_file:   - check_header: [1;32mOK[0m
test_handcrafted_file:   - check_kv: [1;32mOK[0m
test_handcrafted_file:   - check_tensors: [1;32mOK[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_CUSTOM_ALIGN
test_handcrafted_file:   - context_not_null: [1;32mOK[0m
test_handcrafted_file:   - check_header: [1;32mOK[0m
test_handcrafted_file:   - check_kv: [1;32mOK[0m
test_handcrafted_file:   - check_tensors: [1;32mOK[0m

test_handcrafted_file: handcrafted_file_type=DATA_NOT_ENOUGH_DATA
test_handcrafted_file:   - context_null: [1;32mOK[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: [1;32mOK[0m

test_handcrafted_file: handcrafted_file_type=DATA_BAD_ALIGN
tesgguf_init_from_reader: tensor 'my_tensor_1' has offset 180, expected 192
gguf_init_from_reader: failed to read tensor data
gguf_init_from_reader: memory size overflow while allocating ggml context
t_handcrafted_file:   - context_null: [1;32mOK[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: [1;32mOK[0m

test_handcrafted_file: handcrafted_file_type=DATA_INCONSISTENT_ALIGN
test_handcrafted_file:   - context_null: [1;32mOK[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: [1;32mOK[0m

test_handcrafted_file: handcrafted_file_type=DATA_MEM_SIZE_OVERFLOW
test_handcrafted_file:   - context_null: [1;32mOK[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: [1;32mOK[0m

test_handcrafted_file: handcrafted_file_type=DATA_SUCCESS
test_handcrafted_file:   - context_not_null: [1;32mOK[0m
test_handcrafted_file:   - check_header: [1;32mOK[0m
test_handcrafted_file:   - check_kv: [1;32mOK[0m
test_handcrafted_file:   - check_tensors: [1;32mOK[0m
test_handcrafted_file:   - check_tensor_data: [1;32mOK[0m

test_handcrafted_file: handcrafted_file_type=DATA_CUSTOM_ALIGN
test_handcrafted_file:   - context_not_null: [1;32mOK[0m
test_handcrafted_file:   - check_header: [1;32mOK[0m
test_handcrafted_file:   - check_kv: [1;32mOK[0m
test_handcrafted_file:   - check_tensors: [1;32mOK[0m
test_handcrafted_file:   - check_tensor_data: [1;32mOK[0m

56/56 tests passed
[1;32mOK[0m
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-grammar-integration — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-grammar-integration
```

Exit: 0.

**Output:**

```text
⚫ Testing min 0. Schema: {
            "type": "integer",
            "minimum": 0
        }
root ::= ([0] | [1-9] [0-9]{0,15})
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "0"     "10"     "12"     "10000"   🟠 Invalid strings:
    "-1"     "-10"     "-10000"     "-100000000000000000000000000000000"     "100000000000000000000000000000000"     "00"     "01"     "-0" ⚫ Testing min 2. Schema: {
            "type": "integer",
            "minimum": 2
        }
root ::= ([1] [0-9]{1,15} | [2-9] [0-9]{0,15})
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "2"     "3"     "4"     "10"     "20"     "1234567890000000"   🟠 Invalid strings:
    "0"     "1"     "-1"     "-100"     "0"     "1"     "01"     "02"     "12345678900000000" ⚫ Testing min 456. Schema: {
            "type": "integer",
            "minimum": 456
        }
root ::= ([1-3] [0-9]{3,15} | [4] ([0-4] [0-9]{2,14} | [5] ([0-5] [0-9]{1,13} | [6-9] [0-9]{0,13}) | [6-9] [0-9]{1,14}) | [5-9] [0-9]{2,15})
space ::= | " " | "\n"{1,2} [ \t]{0,20}
… 972 output lines omitted here; the complete original log is linked below …
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
All tests passed.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-grammar-parser — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-grammar-parser
```

Exit: 0.

**Output:**

```text
Testing expected failure:
        root ::= "a"{,}"
    
parse: error parsing grammar: expecting an int at ,}"
    


        root ::= "a"{,}"
    
Testing expected failure:
        root ::= (((((([^x]*){0,99}){0,99}){0,99}){0,99}){0,99}){0,99}
    
parse: error parsing grammar: number of rules that are going to be repeated multiplied by the new repetition exceeds sane defaults, please reduce the number of repetitions or rule complexity


        root ::= (((((([^x]*){0,99}){0,99}){0,99}){0,99}){0,99}){0,99}
    
Testing expected failure:
        root ::= "a"{,10}"
    
parse: error parsing grammar: expecting an int at ,10}"
    


… 39 output lines omitted here; the complete original log is linked below …
        root  ::= a+
        a     ::= "a"
    
Testing grammar:
        root  ::= "a"+
    
Testing grammar:
        root  ::= a?
        a     ::= "a"
    
Testing grammar:
        root  ::= "a"?
    
Testing grammar:
        root  ::= a*
        a     ::= "a"
    
Testing grammar:
        root  ::= "a"*
    
Testing grammar:
        root  ::= "a"{2}
    
Testing grammar:
        root  ::= "a"{2,}
    
Testing grammar:
        root  ::= "a"{ 4}
    
Testing grammar:
        root  ::= "a"{2,4}
    
Testing grammar:
        root  ::= (expr "=" term "\n")+
        expr  ::= term ([-+*/] term)*
        term  ::= [0-9]+
    
Testing grammar:
        root  ::= (expr "=" ws term "\n")+
        expr  ::= term ([-+*/] term)*
        term  ::= ident | num | "(" ws expr ")" ws
        ident ::= [a-z] [a-z0-9_]* ws
        num   ::= [0-9]+ ws
        ws    ::= [ \t\n]*
    
Testing grammar:
        root  ::= <[1000]> !<[1001]> <[1001]>
    
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-jinja — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-jinja
```

Exit: 0.

**Output:**

```text
whitespace control
  trim_blocks removes newline after tag
  trim_blocks removes newline after tag (1 assertion(s))                        [PASS]
  lstrip_blocks removes leading whitespace
  lstrip_blocks removes leading whitespace (1 assertion(s))                     [PASS]
  for loop with trim_blocks
  for loop with trim_blocks (1 assertion(s))                                    [PASS]
  explicit strip both
  explicit strip both (1 assertion(s))                                          [PASS]
  expression whitespace control
  expression whitespace control (1 assertion(s))                                [PASS]
  inline block no newline
  inline block no newline (1 assertion(s))                                      [PASS]
whitespace control (6 assertion(s))                                             [PASS]
conditionals
  if true
  if true (1 assertion(s))                                                      [PASS]
  if false
  if false (1 assertion(s))                                                     [PASS]
  if else
  if else (1 assertion(s))                                                      [PASS]
  if elif else
  if elif else (1 assertion(s))                                                 [PASS]
  nested if
… 594 output lines omitted here; the complete original log is linked below …
  typed content, raises on string (2 assertion(s))                              [PASS]
  typed content, silently drops string
  typed content, silently drops string (2 assertion(s))                         [PASS]
caps (6 assertion(s))                                                           [PASS]
string parts
  merge joins only the neighbours with the same type
  merge joins only the neighbours with the same type (4 assertion(s))           [PASS]
string parts (4 assertion(s))                                                   [PASS]
fuzzing
  out of bound array access
  out of bound array access (100 assertion(s))                                  [PASS]
  non-existing variables
  non-existing variables (100 assertion(s))                                     [PASS]
  non-existing nested attributes
  non-existing nested attributes (100 assertion(s))                             [PASS]
  invalid filter arguments
  invalid filter arguments (100 assertion(s))                                   [PASS]
  chained filters on various types
  chained filters on various types (100 assertion(s))                           [PASS]
  invalid builtin calls
  invalid builtin calls (100 assertion(s))                                      [PASS]
  macro edge cases
  macro edge cases (13 assertion(s))                                            [PASS]
  empty and none operations
  empty and none operations (9 assertion(s))                                    [PASS]
  arithmetic edge cases
  arithmetic edge cases (7 assertion(s))                                        [PASS]
  deeply nested structures
  deeply nested structures (20 assertion(s))                                    [PASS]
  special characters in strings
  special characters in strings (6 assertion(s))                                [PASS]
  random template generation
  random template generation (100 assertion(s))                                 [PASS]
  malformed templates (should error, not crash)
  malformed templates (should error, not crash) (166 assertion(s))              [PASS]
  type coercion edge cases
  type coercion edge cases (100 assertion(s))                                   [PASS]
  fuzz builtin functions
  fuzz builtin functions (100 assertion(s))                                     [PASS]
  tojson ensure_ascii=true with invalid utf-8
  tojson ensure_ascii=true with invalid utf-8 (1 assertion(s))                  [PASS]
fuzzing (1122 assertion(s))                                                     [PASS]

tests      : 330
assertions : 1450
failures   : 0
exceptions : 0
skipped    : 11
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-json-schema — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-json-schema
```

Exit: 0.

**Output:**

```text
any
  empty schema
  empty schema (2 assertion(s))                                                 [PASS]
  keywords that do not imply a type
  keywords that do not imply a type (1 assertion(s))                            [PASS]
any (3 assertion(s))                                                            [PASS]
primitives
  null, boolean, number
  null, boolean, number (3 assertion(s))                                        [PASS]
primitives (3 assertion(s))                                                     [PASS]
integer
  unbounded
  unbounded (3 assertion(s))                                                    [PASS]
  inclusive bounds
  inclusive bounds (3 assertion(s))                                             [PASS]
  exclusive bounds are folded
  exclusive bounds are folded (3 assertion(s))                                  [PASS]
  fractional bounds round inwards
  fractional bounds round inwards (3 assertion(s))                              [PASS]
integer (12 assertion(s))                                                       [PASS]
string
  defaults
  defaults (5 assertion(s))                                                     [PASS]
  all keywords are kept
… 56 output lines omitted here; the complete original log is linked below …
  other types ignore allOf (1 assertion(s))                                     [PASS]
all_of (8 assertion(s))                                                         [PASS]
ref
  target is owned by the document
  target is owned by the document (5 assertion(s))                              [PASS]
  definitions
  definitions (3 assertion(s))                                                  [PASS]
  recursive
  recursive (6 assertion(s))                                                    [PASS]
  pointer through an array
  pointer through an array (3 assertion(s))                                     [PASS]
  targets survive moving the document
  targets survive moving the document (4 assertion(s))                          [PASS]
ref (21 assertion(s))                                                           [PASS]
may_be_string
  leaves
  leaves (8 assertion(s))                                                       [PASS]
  composites
  composites (5 assertion(s))                                                   [PASS]
  ref
  ref (3 assertion(s))                                                          [PASS]
may_be_string (16 assertion(s))                                                 [PASS]
value_types
  leaves
  leaves (7 assertion(s))                                                       [PASS]
  any_of is the union, all_of is the intersection
  any_of is the union, all_of is the intersection (3 assertion(s))              [PASS]
  ref
  ref (1 assertion(s))                                                          [PASS]
value_types (11 assertion(s))                                                   [PASS]
errors
  not a schema
  not a schema (1 assertion(s))                                                 [PASS]
  type
  type (3 assertion(s))                                                         [PASS]
  ref
  ref (7 assertion(s))                                                          [PASS]
  alternatives
  alternatives (3 assertion(s))                                                 [PASS]
  keywords
  keywords (8 assertion(s))                                                     [PASS]
errors (22 assertion(s))                                                        [PASS]

tests      : 61
assertions : 199
failures   : 0
exceptions : 0
skipped    : 0
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-json-schema-to-grammar — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-json-schema-to-grammar
```

Exit: 0.

**Output:**

```text
#
# JSON schema conversion
#
- min 0
- min 1
- min 3
- min 9
- min 10
- min 25
- max 30
- min -5
- min -123
- max -5
- max 1
- max 100
- min 0 max 23
- min 15 max 300
- min 5 max 30
- min -123 max 42
- min -10 max 10
- unknown type (failure expected)
Error: JSON schema conversion failed:
JSON schema error at #: unrecognized type kaboom
- invalid type (failure expected)
Error: JSON schema conversion failed:
JSON schema error at #: type must be a string or an array of strings
… 60 output lines omitted here; the complete original log is linked below …
- regexp with unbalanced parentheses (failure expected)
Error: JSON schema conversion failed:
Invalid pattern ^(a$: unbalanced parentheses
… 38 output lines omitted here; the complete original log is linked below …
- string array
- nullable string array
- tuple1
- tuple2
- array with empty items
- array with empty items and prefixItems
- number
- minItems
- maxItems 0
- maxItems 1
- maxItems 2
- min + maxItems
- min + max items with min + max values across zero
- min + max items with min + max values
- simple regexp
- regexp escapes
- regexp quote
- regexp with top-level alternation
- regexp
- required props in original order
- 1 optional prop
- N optional props
- required + optional props each in original order
- additional props
- additional props (true)
- additional props (implicit)
- empty w/o additional props
- required + additional props
- optional + additional props
- required + optional + additional props
- optional props with empty name
- optional props with nested names
- optional props with common prefix
- top-level $ref
- anyOf
- anyOf $ref
- mix of allOf, anyOf and $ref (similar to https://json.schemastore.org/tsconfig.json)
- allOf with enum schema
- allOf with multiple enum schemas
- conflicting names
- description only (no type) treated as unconstrained
- literal string with escapes
- regexp with non-capturing group
- regexp with nested non-capturing groups
- unanchored regexp
- regexp with unsupported shorthand
- regexp with unbalanced parentheses (failure expected)
- unsupported regexp in a property
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-llama-grammar — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-llama-grammar
```

Exit: 0.

**Output:**

```text

```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-log — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-log
```

Exit: 0.

**Output:**

```text
Thread 0: 1
Thread 3: 0
Thread 4: 0
I Thread 2: 1
W Thread 4: 2
Thread 4: 3
Thread 4: 4
0.00.000.705 W Thread 4: 6
0.00.000.707 I Thread 2: 2
0.00.000.708 E Thread 4: 7
Thread 0: 2
Thread 3: 2
I Thread 3: 3
W Thread 2: 5
W Thread 3: 4
0.00.000.725 E Thread 1: 1
0.00.000.727 E Thread 3: 5
I Thread 1: 2
E Thread 1: 3
I Thread 1: 4
Thread 0: 4
E Thread 1: 5
W Thread 2: 6
W Thread 3: 7
… 5983 output lines omitted here; the complete original log is linked below …
0.00.021.667 W Thread 1: 991
0.00.021.668 I Thread 1: 992
0.00.021.670 W Thread 5: 934
E Thread 5: 935
0.00.021.676 W Thread 1: 995
Thread 5: 937
Thread 1: 997
0.00.021.684 W Thread 5: 938
Thread 5: 939
Thread 1: 998
Thread 5: 940
Thread 1: 999
Thread 5: 941
Thread 5: 943
I Thread 5: 944
E Thread 5: 947
Thread 5: 948
Thread 5: 949
I Thread 5: 955
E Thread 5: 956
Thread 5: 957
Thread 5: 958
E Thread 5: 960
E Thread 5: 961
W Thread 5: 962
E Thread 5: 964
Thread 5: 965
Thread 5: 966
Thread 5: 967
Thread 5: 969
Thread 5: 970
Thread 5: 973
Thread 5: 974
W Thread 5: 975
Thread 5: 976
Thread 5: 977
W Thread 5: 980
E Thread 5: 981
W Thread 5: 982
Thread 5: 983
0.00.021.724 E Thread 5: 987
0.00.021.724 W Thread 5: 989
Thread 5: 990
Thread 5: 991
Thread 5: 993
Thread 5: 994
I Thread 5: 998
Thread 5: 999
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-model-load-cancel — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-model-load-cancel
```

Exit: 0.

**Output:**

```text
[33mWARNING: No model file provided. Skipping this test. Set LLAMACPP_TEST_MODELFILE=<gguf_model_path> to silence this warning and run this test.
[0m
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-model-resolution — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-model-resolution
```

Exit: 0.

**Output:**

```text
test-model-resolution: plan resolution on 14 cases
  flat exact tag
  flat default
  unsloth fallback
  flat hf_file
  flat missing hf_file
  subdir shards
  hole tag sidecar
  hole tag alone
  hole default anchor
  unsloth suffix mtp
  vendor prefix
  quad exact tag
  spark default anchor
  spark tag sidecar
test-model-resolution: end-to-end assembly
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
test-model-resolution: all tests OK
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-mtmd-c-api — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-mtmd-c-api
```

Exit: 0.

**Output:**

```text
mtmd_input_chunk_save: out_buf is too small, need 42 bytes, got 1
mtmd_input_chunk_load: read OOB
mtmd_input_chunk_save: out_buf is too small, need 290 bytes, got 1
mtmd_input_chunk_load: read OOB
mtmd_tokenize_from_parts: part 0 must have either text or bitmap set, not both
mtmd_tokenize_from_parts: part 0 must have either text or bitmap set, not both
mtmd_tokenize_from_parts: part 0 has null text pointer


Testing libmtmd C API...
--------

Default image marker: (null)
Total tokens in chunks: 261
Number of chunks: 2
Chunk 0 type: 0
    Text chunk with 5 tokens
    > Token 0: 1
    > Token 1: 2
    > Token 2: 3
    > Token 3: 4
    > Token 4: 5
Chunk 1 type: 1
    Image chunk with 256 tokens
    Image size: 256 x 256
    Image ID: image_1
    Chunk 0: save query rc = 0, expected_len = 42
    Chunk 0: save into too-small buffer rc = -1 (expect non-zero)
    Chunk 0: load from truncated buffer = (nil) (expect NULL)
    Chunk 0: loaded 5 text tokens (orig 5), first token 1 (orig 1)
    Chunk 1: save query rc = 0, expected_len = 290
    Chunk 1: save into too-small buffer rc = -1 (expect non-zero)
    Chunk 1: load from truncated buffer = (nil) (expect NULL)
    Chunk 1: loaded id 'image_1' (orig 'image_1')
Chunk save/load round-trip OK
tokenize part with both text and bitmap rc = 1 (expect 1)
tokenize part with neither text nor bitmap rc = 1 (expect 1)
tokenize part with null text pointer rc = 1 (expect 1)


DONE: test libmtmd C API...
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-mtmd-impl — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-mtmd-impl
```

Exit: 0.

**Output:**

```text
mtmd_group_mergeable_bitmaps: merging 2 frames at part index 0 and 1
mtmd_group_mergeable_bitmaps: merging 2 frames at part index 0 and 1
mtmd_group_mergeable_bitmaps: no merging for part index 1
mtmd_group_mergeable_bitmaps: merging 2 frames at part index 0 and 1
mtmd_group_mergeable_bitmaps: merging 2 frames at part index 1 and 2
mtmd_group_mergeable_bitmaps: merging 2 frames at part index 0 and 1
mtmd_group_mergeable_bitmaps: no merging for part index 1
mtmd_group_mergeable_bitmaps: merging 2 frames at part index 1 and 2
mtmd_group_mergeable_bitmaps: no merging for part index 0
mtmd_group_mergeable_bitmaps: no merging for part index 2
mtmd_group_mergeable_bitmaps: no merging for part index 0
mtmd_group_mergeable_bitmaps: no merging for part index 1
mtmd_group_mergeable_bitmaps: no merging for part index 0
mtmd_group_mergeable_bitmaps: no merging for part index 1
mtmd_group_mergeable_bitmaps: no merging for part index 0
mtmd_group_mergeable_bitmaps: no merging for part index 1
mtmd_group_mergeable_bitmaps: no merging for part index 0
mtmd_group_mergeable_bitmaps: no merging for part index 1
mtmd_group_mergeable_bitmaps: no merging for part index 0
mtmd_group_mergeable_bitmaps: no merging for part index 1
mtmd_group_mergeable_bitmaps: no merging for part index 0
mtmd_group_mergeable_bitmaps: no merging for part index 1
test_image_preprocessor_lfm2
test_image_preprocessor_lfm2 (5 assertion(s))                                   [PASS]
test_temporal_merge_grouping
test_temporal_merge_grouping (24 assertion(s))                                  [PASS]

tests      : 2
assertions : 29
failures   : 0
exceptions : 0
skipped    : 0
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-opt — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-opt
```

Exit: 0.

**Output:**

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
Testing 1 devices

Backend 1/1: CPU
  Device description: CPU
  Device memory: 32041 MB (32041 MB free)

  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=1): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=2): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=3): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=5): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=2): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=3): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=4, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=5, ndata_batch=5): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=6, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=1): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=2): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=3): [1;32mOK[0m
… 111 output lines omitted here; the complete original log is linked below …
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=5): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=2): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=3): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=4, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=5, ndata_batch=5): [1;32mOK[0m
  test_dataset(shuffle=no, ndata_shard=6, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=1): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=2): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=3): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=5): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=2): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=3, ndata_batch=3): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=3, ndata_batch=6): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=4, ndata_batch=4): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=5, ndata_batch=5): [1;32mOK[0m
  test_dataset(shuffle=yes, ndata_shard=6, ndata_batch=6): [1;32mOK[0m
  test_grad(): [1;32mOK[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=results_initial, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=weights_after_forward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=results_after_forward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=weights_after_forward_backward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=result_after_forward_backward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=results_initial, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=weights_after_forward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=results_after_forward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=weights_after_forward_backward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=result_after_forward_backward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=results_initial, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=weights_after_forward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=results_after_forward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=weights_after_forward_backward, optimizer=sgd): [1;32mOK[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=result_after_forward_backward, optimizer=sgd): [1;32mOK[0m
  test_epoch_vs_fit(): [1;32mOK[0m
  test_regression(subtest=weights): [1;32mOK[0m
  46/46 tests passed
  Backend CPU sgd: [1;32mOK[0m

2/2 backend*optimizer passed
[1;32mOK[0m
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-peg-parser — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-peg-parser
```

Exit: 0.

**Output:**

```text
basic
  chars
    escape_sequence_newline
    escape_sequence_newline (1 assertion(s))                                    [PASS]
    escape_sequence_tab
    escape_sequence_tab (1 assertion(s))                                        [PASS]
    escape_sequence_backslash
    escape_sequence_backslash (1 assertion(s))                                  [PASS]
    escape_sequence_space_fail
    escape_sequence_space_fail (1 assertion(s))                                 [PASS]
    escaped_dash_a
    escaped_dash_a (1 assertion(s))                                             [PASS]
    escaped_dash_literal
    escaped_dash_literal (1 assertion(s))                                       [PASS]
    escaped_dash_z
    escaped_dash_z (1 assertion(s))                                             [PASS]
    escaped_dash_b_fail
    escaped_dash_b_fail (1 assertion(s))                                        [PASS]
  chars (8 assertion(s))                                                        [PASS]
  optional
    optional_present
    optional_present (2 assertion(s))                                           [PASS]
    optional_absent
    optional_absent (2 assertion(s))                                            [PASS]
… 326 output lines omitted here; the complete original log is linked below …
  need_more_input() parsing - incomplete single-quoted string (1 assertion(s))  [PASS]
  unicode in Python dict strings
  unicode in Python dict strings (2 assertion(s))                               [PASS]
  Python dict with unicode escapes
  Python dict with unicode escapes (2 assertion(s))                             [PASS]
  Python parser accepts double-quoted strings
  Python parser accepts double-quoted strings (2 assertion(s))                  [PASS]
  Python parser with mixed quote styles
  Python parser with mixed quote styles (2 assertion(s))                        [PASS]
  Python True/False/None
    True
    True (2 assertion(s))                                                       [PASS]
    False
    False (2 assertion(s))                                                      [PASS]
    None
    None (2 assertion(s))                                                       [PASS]
    rejects JSON-style true/false/null
    rejects JSON-style true/false/null (3 assertion(s))                         [PASS]
  Python True/False/None (9 assertion(s))                                       [PASS]
  single-quoted string content parser
    simple string
    simple string (2 assertion(s))                                              [PASS]
    string with escaped single quote
    string with escaped single quote (2 assertion(s))                           [PASS]
    string with double quotes
    string with double quotes (2 assertion(s))                                  [PASS]
    incomplete string
    incomplete string (1 assertion(s))                                          [PASS]
  single-quoted string content parser (7 assertion(s))                          [PASS]
  json() parser with flexible json-string rule
    json() rejects single quotes by default
    json() rejects single quotes by default (1 assertion(s))                    [PASS]
    json() accepts single quotes with pre-registered flexible json-string rule
    json() accepts single quotes with pre-registered flexible json-string rule (2 assertion(s)) [PASS]
    json() still accepts double quotes with flexible json-string rule
    json() still accepts double quotes with flexible json-string rule (2 assertion(s)) [PASS]
    json() accepts mixed quote styles with flexible json-string rule
    json() accepts mixed quote styles with flexible json-string rule (2 assertion(s)) [PASS]
    complex nested structure with flexible json-string rule
    complex nested structure with flexible json-string rule (2 assertion(s))    [PASS]
  json() parser with flexible json-string rule (9 assertion(s))                 [PASS]
python-dict (47 assertion(s))                                                   [PASS]

tests      : 196
assertions : 241
failures   : 0
exceptions : 0
skipped    : 0
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-quant-type-selection — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-quant-type-selection
```

Exit: 0.

**Output:**

```text
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3-0.6B-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/Qwen3-0.6B-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/GLM-4.6V-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/GLM-4.6V-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Step-3.5-Flash-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/Step-3.5-Flash-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3-Coder-Next-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/Qwen3-Coder-Next-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3-14B-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/Qwen3-14B-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/gpt-oss-120b-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/gpt-oss-120b-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/gemma-3-4b-it-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/gemma-3-4b-it-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/bartowski/Meta-Llama-3.1-70B-Instruct-GGUF (error 8)
gguf_fetch: failed to query HF API for bartowski/Meta-Llama-3.1-70B-Instruct-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/bartowski/deepseek-ai_DeepSeek-V3.1-GGUF (error 8)
gguf_fetch: failed to query HF API for bartowski/deepseek-ai_DeepSeek-V3.1-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3.6-27B-GGUF (error 8)
gguf_fetch: failed to query HF API for ggml-org/Qwen3.6-27B-GGUF (HTTP -1)
=== Qwen3-0.6B ===
  SKIP  (could not fetch model metadata)

=== GLM-4.6V ===
  SKIP  (could not fetch model metadata)

=== Step-3.5-Flash ===
  SKIP  (could not fetch model metadata)

=== Qwen3-Coder-Next ===
  SKIP  (could not fetch model metadata)

=== Qwen3-14B ===
  SKIP  (could not fetch model metadata)

=== NVIDIA-Nemotron-3-Nano-30B-A3B ===
  SKIP  (could not fetch model metadata)

=== gpt-oss-120b ===
  SKIP  (could not fetch model metadata)

=== gemma-3-4b-it ===
  SKIP  (could not fetch model metadata)

=== Meta-Llama-3.1-70B-Instruct ===
  SKIP  (could not fetch model metadata)

=== DeepSeek-V3.1 ===
  SKIP  (could not fetch model metadata)

=== Qwen3.6-27B ===
  SKIP  (could not fetch model metadata)

0/0 models passed, 11 skipped
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-reasoning-budget — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-reasoning-budget
```

Exit: 0.

**Output:**

```text
    i=0: token=100, finite_count=103, finite_token=102
    i=1: token=50, finite_count=103, finite_token=102
    i=2: token=51, finite_count=103, finite_token=102
    i=3: token=101, finite_count=103, finite_token=102
    i=4: token=52, finite_count=103, finite_token=102
  Test 'natural end before budget exhausted' passed (force_start=18446744073709551615, force_end=18446744073709551615)
    i=0: token=100, finite_count=103, finite_token=102
    i=1: token=50, finite_count=103, finite_token=102
    i=2: token=51, finite_count=103, finite_token=102
    i=3: token=52, finite_count=1, finite_token=102
    i=4: token=53, finite_count=1, finite_token=101
  Test 'budget exhausted forcing' passed (force_start=3, force_end=4)
    i=0: token=100, finite_count=1, finite_token=102
    i=1: token=50, finite_count=1, finite_token=101
    i=2: token=51, finite_count=103, finite_token=102
  Test 'activate immediately budget=0' passed (force_start=0, force_end=1)
    i=0: token=50, finite_count=103, finite_token=102
    i=1: token=51, finite_count=103, finite_token=102
    i=2: token=52, finite_count=103, finite_token=102
    i=3: token=53, finite_count=103, finite_token=102
  Test 'no start/end configured' passed (force_start=18446744073709551615, force_end=18446744073709551615)
    i=0: token=50, finite_count=103, finite_token=102
    i=1: token=51, finite_count=103, finite_token=102
    i=2: token=52, finite_count=1, finite_token=102
    i=3: token=53, finite_count=1, finite_token=101
  Test 'activate immediately with budget' passed (force_start=2, force_end=3)
    i=0: token=100, finite_count=103, finite_token=102
    i=1: token=50, finite_count=103, finite_token=102
    i=2: token=101, finite_count=103, finite_token=102
    i=3: token=100, finite_count=103, finite_token=102
    i=4: token=60, finite_count=103, finite_token=102
    i=5: token=61, finite_count=103, finite_token=102
    i=6: token=62, finite_count=1, finite_token=102
    i=7: token=63, finite_count=1, finite_token=101
  Test 'multi-block re-arms budget after DONE' passed (force_start=6, force_end=7)
    i=0: token=110, finite_count=112, finite_token=111
    i=1: token=111, finite_count=112, finite_token=111
    i=2: token=50, finite_count=112, finite_token=111
    i=3: token=51, finite_count=112, finite_token=111
    i=4: token=52, finite_count=1, finite_token=102
    i=5: token=53, finite_count=1, finite_token=101
  Test 'multiple start sequences' passed (force_start=4, force_end=5)
    i=0: token=100, finite_count=105, finite_token=104
    i=1: token=50, finite_count=105, finite_token=104
    i=2: token=103, finite_count=105, finite_token=104
    i=3: token=104, finite_count=105, finite_token=104
    i=4: token=52, finite_count=105, finite_token=104
  Test 'multiple end sequences' passed (force_start=18446744073709551615, force_end=18446744073709551615)
  Test 'manual force transition' passed
  Test 'matched end sequence' passed
Testing reasoning budget sampler... OK (12 tests passed)
Testing UTF-8 boundary detection... OK
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-sampling — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-sampling
```

Exit: 0.

**Output:**

```text
/tmp/rpmbuild/BUILD/llama-cpp-0.4.1-build/llama.cpp-0.4.1/tests/test-sampling.cpp:97 (test_temp)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/tmp/rpmbuild/BUILD/llama-cpp-0.4.1-build/llama.cpp-0.4.1/tests/test-sampling.cpp:100 (test_temp)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/tmp/rpmbuild/BUILD/llama-cpp-0.4.1-build/llama.cpp-0.4.1/tests/test-sampling.cpp:97 (test_temp)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/tmp/rpmbuild/BUILD/llama-cpp-0.4.1-build/llama.cpp-0.4.1/tests/test-sampling.cpp:100 (test_temp)
0: 0.000000 (-inf)
1: 0.000000 (-inf)
2: 0.000000 (-inf)
3: 1.000000 (-0.916291)
-
… 439 output lines omitted here; the complete original log is linked below …
/tmp/rpmbuild/BUILD/llama-cpp-0.4.1-build/llama.cpp-0.4.1/tests/test-sampling.cpp:220 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/tmp/rpmbuild/BUILD/llama-cpp-0.4.1-build/llama.cpp-0.4.1/tests/test-sampling.cpp:217 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/tmp/rpmbuild/BUILD/llama-cpp-0.4.1-build/llama.cpp-0.4.1/tests/test-sampling.cpp:220 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
Sampler queue   k OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=1.000000
Sampler queue   k OK with n_vocab=10000 top_k=    1 top_p=1.000000 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=0.000000 min_p=1.000000
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=1.000000
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=0.000000
Sampler queue   k OK with n_vocab=10000 top_k=  100 top_p=1.000000 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=0.000300 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=0.800000 min_p=1.000000
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=0.999890
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=0.100000
Sampler queue  kp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  km OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  pk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  pm OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  mk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  mp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.999890
Sampler queue  mp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue kpm OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue kmp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue pkm OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue pmk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue mkp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue mpk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
OK
llama_sampler_init_top_k (40)              :  337.438 us/iter
llama_sampler_init_top_p (0.8f, 1)         : 15328.938 us/iter
llama_sampler_init_min_p (0.2f, 1)         : 3640.312 us/iter
llama_sampler_init_typical(0.5f, 1)        : 36981.094 us/iter
llama_sampler_init_xtc (1.0f, 0.1f, 1, 1)  : 14231.688 us/iter
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-state-restore-fragmented — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-state-restore-fragmented -m /bundle/stories15M-q4_0.gguf -t 2 -b 256
```

Exit: 0.

**Output:**

```text
0.00.209.925 W load: empty token at index 30143
0.00.210.654 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.00.210.663 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.00.271.627 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.276.164 I cmn          init: llama threadpool init, n_threads = 2
main : processed prompt on seq 0, 1, 2 (70 tokens each)
main : saved seq 1 state, 484848 bytes
main : cleared seq 1 to create fragmentation
main : restored state into seq 1, 484848 bytes
main : successfully decoded with restored state, generated: ' Once'
main : SUCCESS - state restore works with fragmented KV cache
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-thread-safety — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-thread-safety -m /bundle/stories15M-q4_0.gguf -t 2 -ngl 0 -p 'The meaning of life is' -n 128 -c 256 -ub 32 -np 4
```

Exit: 0.

**Output:**

```text
warning: no usable GPU found, --gpu-layers option will be ignored
warning: one possible reason is that llama.cpp was compiled without GPU support
warning: consult docs/build.md for compilation instructions
0.00.029.400 I system_info: n_threads = 2 (n_threads_batch = 2) / 8 | CPU : RISCV_V = 1 | RVV_VLEN = 32 | LLAMAFILE = 1 | OPENMP = 1 | REPACK = 1 | 
0.00.097.119 W load: empty token at index 30143
0.00.097.974 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.00.097.982 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.00.229.551 W load: empty token at index 30143
0.00.230.394 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.00.230.401 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.00.294.417 I Creating context 1/4 for model 1/2
0.00.294.527 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.294.550 I Creating context 2/4 for model 1/2
0.00.294.606 I Creating context 3/4 for model 1/2
0.00.294.764 I Creating context 4/4 for model 1/2
0.00.294.834 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.294.864 I Creating context 1/4 for model 2/2
0.00.294.931 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.295.032 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.295.075 I Creating context 2/4 for model 2/2
0.00.295.152 I Creating context 3/4 for model 2/2
0.00.295.202 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.295.273 I Creating context 4/4 for model 2/2
0.00.295.496 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.295.516 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.295.589 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.03.651.185 I Model 2/2, Context 4/4: The meaning of life is called 'hate'. He is always looking for something to help him. One day he saw a big, fat, tall tree. He wanted to see what was up there, but he was so small he couldn't reach it. He looked up and saw the birds in the branches. He was sad because he wanted to get closer to the top of the tree.
Then he saw a big, fat bird in the tree. He was so excited! He pointed to the bird and said, “I want to be at the top of that tree!” The bird looked at him and said, “No way, you can’

0.03.767.326 I Model 1/2, Context 2/4: The meaning of life is a beautiful summer day. A little girl named Lily had a dream of a special school she loved. She wanted to learn how to read and write and read and do her homework.
One day, Lily's mom told her that if she wanted to learn from the school, she could do it. Lily was so excited! She had never been to the school before.
Lily was a bit scared at first, but her mom encouraged her to try. She took a deep breath and stepped forward. She could feel the cold air coming in her tummy.
Then, Lily slowly got the

0.03.854.446 I Model 2/2, Context 3/4: The meaning of life is long and the world is a bit boring. Each day, the same thing is the start of a journey. Every time the three year olds want to go to the beach, the world is always very boring.
But then, one day, the little one had an idea. He wanted to try something different, something that could delay his journey. He started running and yelling as fast as he could.
The body on the ground was so boring that the little one could not move. He couldn't stop thinking about the journey he had wanted to leave.
But then, something amazing happened. He

0.03.860.863 I Model 1/2, Context 3/4: The meaning of life is a disobedious thing that we have to do in order to do. One day, a young boy was walking in the forest. He saw a tree that had been so close to it, he felt a sharp pain in his heart. He tried to move it, but it was too tight.
He heard a voice say, "Who's there?". He was scared, but he wanted to answer. He saw a kind old lady who was sitting nearby. She asked him, "What's wrong, little one?".
He told her what happened and she said, "You should try to be more

0.03.866.951 I Model 2/2, Context 1/4: The meaning of life is a distant mountain. On this particular day, something wonderful happened. As it came across a cave, it was very big and scary, but it was also very exciting.
A little three year old child wanted to explore the cave, so he ran into the cave. As he walked into the cave, he felt a sudden tremble on his foot. He was scared, but he kept going.
The tremble seemed to be coming closer and closer, until finally it stopped right in front of his. It was a big, scary monster! The monster roared and chased after the child.


0.03.874.513 I Model 2/2, Context 2/4: The meaning of life is coming. Alice is a girl with long blonde hair and long brown hair. Every day she walks to the store and picks up some candy. Her favourite thing to do was to buy candy. One day her mom took her to the store and Amy was so excited! 
Alice saw a shiny penny in the store window. She ran over to it and wanted to buy it. She asked her mom if she could have it and her mom said no.
Alice was sad and she started to cry. Suddenly, an old man appeared. He said to Amy, "Why

0.03.944.138 I Model 1/2, Context 1/4: The meaning of life is called winter. Today is the winter, and it is so cold. Mum and Papa are making something yummy for dinner. 
Alice is in the house and she loves playing in the snow. She is having so much fun! 
But then Mum and Papa tell her it was time to come inside. But Alice didn't want to stop playing in winter! 
Mum and Papa said it was time to go and Alice was sad. She said she didn't want to be late for dinner, but Mum and Papa said it was time to go. 
Alice was not happy

0.03.944.899 I Model 1/2, Context 4/4: The meaning of life is in mind and it will be a long journey.
The little girl was on the journey with her family. She was so excited to see new things and meet new people.
Her mom said, "Mommy, look!" She looked up and saw a big, tall tree. Her mom smiled and said, "That tree is so big!"
The little girl was so excited she couldn't stand still. She said, "I want to climb the tree!" Her mom said, "Not yet, sweetheart. You have to wait."
The little girl started to cry. She was so sad and she was

0.03.946.099 I All threads finished without errors.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-tokenizer-0 — Passed (exit 0)</summary>

**Command and arguments:**

```sh
python3 -c 'import json,subprocess,sys,pathlib
rows=[]
for model in json.loads(sys.argv[1]):
 command=['"'"'/usr/bin/test-tokenizer-0'"'"',model];print('"'"'COMMAND'"'"',json.dumps(command),flush=True)
 child=subprocess.run(command);row={'"'"'command'"'"':command,'"'"'exit_code'"'"':child.returncode};rows.append(row);print('"'"'RESULT'"'"',json.dumps(row),flush=True)
pathlib.Path('"'"'/tmp/tester/tokenizer-case-results.json'"'"').write_text(json.dumps(rows,indent=2)+'"'"'\n'"'"');sys.exit(0 if all(r['"'"'exit_code'"'"']==0 for r in rows) else 1)
' '["models/ggml-vocab-bert-bge.gguf", "models/ggml-vocab-command-r.gguf", "models/ggml-vocab-deepseek-coder.gguf", "models/ggml-vocab-deepseek-llm.gguf", "models/ggml-vocab-falcon.gguf", "models/ggml-vocab-gemma-4.gguf", "models/ggml-vocab-gpt-2.gguf", "models/ggml-vocab-llama-bpe.gguf", "models/ggml-vocab-llama-spm.gguf", "models/ggml-vocab-mpt.gguf", "models/ggml-vocab-phi-3.gguf", "models/ggml-vocab-qwen2.gguf", "models/ggml-vocab-qwen35.gguf", "models/ggml-vocab-refact.gguf", "models/ggml-vocab-starcoder.gguf"]'
```

Exit: 0.

**Output:**

```text
COMMAND ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-bert-bge.gguf"]
main : reading vocab from: 'models/ggml-vocab-bert-bge.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 20 key-value pairs and 0 tensors from models/ggml-vocab-bert-bge.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = bert
llama_model_loader: - kv   1:                               general.name str              = bert-bge
llama_model_loader: - kv   2:                           bert.block_count u32              = 12
llama_model_loader: - kv   3:                        bert.context_length u32              = 512
llama_model_loader: - kv   4:                      bert.embedding_length u32              = 384
llama_model_loader: - kv   5:                   bert.feed_forward_length u32              = 1536
llama_model_loader: - kv   6:                  bert.attention.head_count u32              = 12
llama_model_loader: - kv   7:          bert.attention.layer_norm_epsilon f32              = 0.000000
llama_model_loader: - kv   8:                          general.file_type u32              = 1
llama_model_loader: - kv   9:                      bert.attention.causal bool             = false
llama_model_loader: - kv  10:            tokenizer.ggml.token_type_count u32              = 2
llama_model_loader: - kv  11:                       tokenizer.ggml.model str              = bert
llama_model_loader: - kv  12:                         tokenizer.ggml.pre str              = bert-bge
llama_model_loader: - kv  13:                      tokenizer.ggml.tokens arr[str,30522]   = ["[PAD]", "[unused0]", "[unused1]", "...
llama_model_loader: - kv  14:                  tokenizer.ggml.token_type arr[i32,30522]   = [3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  15:            tokenizer.ggml.unknown_token_id u32              = 100
llama_model_loader: - kv  16:          tokenizer.ggml.seperator_token_id u32              = 102
llama_model_loader: - kv  17:            tokenizer.ggml.padding_token_id u32              = 0
llama_model_loader: - kv  18:                tokenizer.ggml.cls_token_id u32              = 101
… 4721 output lines omitted here; the complete original log is linked below …
tok: 72 34269 102 33245 17234 121 

src: 'Hello'
res: 'Hello'
tok: 8302 

src: 'Hello World'
res: 'Hello World'
tok: 8302 10914 

src: 'Hello world'
res: 'Hello world'
tok: 8302 5810 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 8302 49 5810 38 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 8302 49 553 44 483 38 4998 904 863 18445 247 1037 4995 13379 2924 9515 17823 54 56 54 57 54 58 54 11904 47892 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 4850 244 57 244 162 159 17722 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 124 53 57 61 244 60 121 1726 12568 10240 1519 8290 

src: 'Äpfel'
res: 'Äpfel'
tok: 163 250 7146 361 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 39916 8389 1059 9504 40216 13858 2073 8983 12571 1539 10721 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 14566 246 14566 152 14566 265 30428 257 14566 261 30428 248 14566 268 14566 153 14566 277 30428 247 14566 277 14566 133 14566 152 14566 251 14566 247 14566 273 14566 251 30428 247 14566 255 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 3822 272 246 327 4434 46 18445 152 46030 45022 142 13878 327 12585 19884 33773 40920 751 46 41839 327 2605 22716 708 1421 2840 4387 2421 46 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-starcoder.gguf"], "exit_code": 0}
```

The complete original output is retained in the profile archive linked in the appendix.

Subcases:

```json
[
  {
    "command": [
      "/usr/bin/test-tokenizer-0",
      "models/ggml-vocab-bert-bge.gguf"
    ],
    "exit_code": 0
  },
  {
    "command": [
      "/usr/bin/test-tokenizer-0",
      "models/ggml-vocab-command-r.gguf"
    ],
    "exit_code": 0
  },
  {
    "command": [
      "/usr/bin/test-tokenizer-0",
      "models/ggml-vocab-deepseek-coder.gguf"
    ],
    "exit_code": 0
  },
  {
    "command": [
      "/usr/bin/test-tokenizer-0",
      "models/ggml-vocab-deepseek-llm.gguf"
    ],
    "exit_code": 0
  },
  {
    "command": [
      "/usr/bin/test-tokenizer-0",
      "models/ggml-vocab-falcon.gguf"
    ],
    "exit_code": 0
  },
  {
    "command": [
      "/usr/bin/test-tokenizer-0",
      "models/ggml-vocab-gemma-4.gguf"
    ],
    "exit_code": 0
  },
  {
    "command": [
      "/usr/bin/test-tokenizer-0",
      "models/ggml-vocab-gpt-2.gguf"
    ],
    "exit_code": 0
  },
  {
    "command": [
      "/usr/bin/test-tokenizer-0",
      "models/ggml-vocab-llama-bpe.gguf"
    ],
    "exit_code": 0
  },
  {
    "command": [
      "/usr/bin/test-tokenizer-0",
      "models/ggml-vocab-llama-spm.gguf"
    ],
    "exit_code": 0
  },
  {
    "command": [
      "/usr/bin/test-tokenizer-0",
      "models/ggml-vocab-mpt.gguf"
    ],
    "exit_code": 0
  },
  {
    "command": [
      "/usr/bin/test-tokenizer-0",
      "models/ggml-vocab-phi-3.gguf"
    ],
    "exit_code": 0
  },
  {
    "command": [
      "/usr/bin/test-tokenizer-0",
      "models/ggml-vocab-qwen2.gguf"
    ],
    "exit_code": 0
  },
  {
    "command": [
      "/usr/bin/test-tokenizer-0",
      "models/ggml-vocab-qwen35.gguf"
    ],
    "exit_code": 0
  },
  {
    "command": [
      "/usr/bin/test-tokenizer-0",
      "models/ggml-vocab-refact.gguf"
    ],
    "exit_code": 0
  },
  {
    "command": [
      "/usr/bin/test-tokenizer-0",
      "models/ggml-vocab-starcoder.gguf"
    ],
    "exit_code": 0
  }
]
```

Registered case:

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-bert-bge.gguf
```

```text
main : reading vocab from: 'models/ggml-vocab-bert-bge.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 20 key-value pairs and 0 tensors from models/ggml-vocab-bert-bge.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = bert
llama_model_loader: - kv   1:                               general.name str              = bert-bge
llama_model_loader: - kv   2:                           bert.block_count u32              = 12
llama_model_loader: - kv   3:                        bert.context_length u32              = 512
llama_model_loader: - kv   4:                      bert.embedding_length u32              = 384
llama_model_loader: - kv   5:                   bert.feed_forward_length u32              = 1536
llama_model_loader: - kv   6:                  bert.attention.head_count u32              = 12
llama_model_loader: - kv   7:          bert.attention.layer_norm_epsilon f32              = 0.000000
llama_model_loader: - kv   8:                          general.file_type u32              = 1
llama_model_loader: - kv   9:                      bert.attention.causal bool             = false
llama_model_loader: - kv  10:            tokenizer.ggml.token_type_count u32              = 2
llama_model_loader: - kv  11:                       tokenizer.ggml.model str              = bert
llama_model_loader: - kv  12:                         tokenizer.ggml.pre str              = bert-bge
llama_model_loader: - kv  13:                      tokenizer.ggml.tokens arr[str,30522]   = ["[PAD]", "[unused0]", "[unused1]", "...
llama_model_loader: - kv  14:                  tokenizer.ggml.token_type arr[i32,30522]   = [3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  15:            tokenizer.ggml.unknown_token_id u32              = 100
llama_model_loader: - kv  16:          tokenizer.ggml.seperator_token_id u32              = 102
llama_model_loader: - kv  17:            tokenizer.ggml.padding_token_id u32              = 0
llama_model_loader: - kv  18:                tokenizer.ggml.cls_token_id u32              = 101
llama_model_loader: - kv  19:               tokenizer.ggml.mask_token_id u32              = 103
… 203 output lines omitted here; the complete original log is linked below …
tok: 12731 2050 19710 

src: 'Hello'
res: ' hello'
tok: 7592 

src: 'Hello World'
res: ' hello world'
tok: 7592 2088 

src: 'Hello world'
res: ' hello world'
tok: 7592 2088 

src: 'Hello, world!'
res: ' hello, world!'
tok: 7592 1010 2088 999 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: ' hello, y'all! how are you[UNK]? 我[UNK][UNK] apple[UNK][UNK] 1314151 天 ～'
tok: 7592 1010 1061 1005 2035 999 2129 2024 2017 100 1029 1855 100 100 6207 100 100 14677 23632 22203 1811 1995 

src: 'ied 4 ½ months'
res: ' ied 4 ½ months'
tok: 29464 2094 1018 1092 2706 

src: 'w048 7tuijk dsdfhu'
res: ' w048 7tuijk dsdfhu'
tok: 1059 2692 18139 1021 8525 28418 2243 16233 20952 6979 

src: 'Äpfel'
res: ' apfel'
tok: 9706 7959 2140 

src: 'нещо на Български'
res: ' нещо на български'
tok: 1192 15290 29754 14150 1192 10260 1181 29755 29436 29741 10260 16856 29747 23925 10325 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: '[UNK]'
tok: 100 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '[UNK] ( normal )[UNK] ( multiple emojis concatenated )[UNK] ( only emoji that has its own token )'
tok: 100 1006 3671 1007 100 1006 3674 7861 29147 2483 9530 16280 23854 1007 100 1006 2069 7861 29147 2072 2008 2038 2049 2219 19204 1007 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-bert-bge.gguf"], "exit_code": 0}
```

Registered case:

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-command-r.gguf
```

```text
main : reading vocab from: 'models/ggml-vocab-command-r.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 27 key-value pairs and 0 tensors from models/ggml-vocab-command-r.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = command-r
llama_model_loader: - kv   1:                               general.name str              = command-r
llama_model_loader: - kv   2:                      command-r.block_count u32              = 40
llama_model_loader: - kv   3:                   command-r.context_length u32              = 131072
llama_model_loader: - kv   4:                 command-r.embedding_length u32              = 8192
llama_model_loader: - kv   5:              command-r.feed_forward_length u32              = 22528
llama_model_loader: - kv   6:             command-r.attention.head_count u32              = 64
llama_model_loader: - kv   7:          command-r.attention.head_count_kv u32              = 64
llama_model_loader: - kv   8:                   command-r.rope.freq_base f32              = 8000000.000000
llama_model_loader: - kv   9:     command-r.attention.layer_norm_epsilon f32              = 0.000010
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                      command-r.logit_scale f32              = 0.062500
llama_model_loader: - kv  12:                command-r.rope.scaling.type str              = none
llama_model_loader: - kv  13:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  14:                         tokenizer.ggml.pre str              = command-r
llama_model_loader: - kv  15:                      tokenizer.ggml.tokens arr[str,256000]  = ["<PAD>", "<UNK>", "<CLS>", "<SEP>", ...
llama_model_loader: - kv  16:                  tokenizer.ggml.token_type arr[i32,256000]  = [3, 3, 3, 3, 3, 3, 3, 3, 1, 1, 1, 1, ...
llama_model_loader: - kv  17:                      tokenizer.ggml.merges arr[str,253333]  = ["Ġ Ġ", "Ġ t", "e r", "i n", "Ġ a...
llama_model_loader: - kv  18:                tokenizer.ggml.bos_token_id u32              = 5
llama_model_loader: - kv  19:                tokenizer.ggml.eos_token_id u32              = 255001
… 235 output lines omitted here; the complete original log is linked below …
tok: 42 30719 12584 

src: 'Hello'
res: 'Hello'
tok: 28339 

src: 'Hello World'
res: 'Hello World'
tok: 28339 3930 

src: 'Hello world'
res: 'Hello world'
tok: 28339 3845 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 28339 19 3845 8 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
tok: 28339 19 1770 14 1954 8 4070 1955 1933 80503 231 5691 12081 13336 2648 29325 14315 24 26 24 27 24 28 24 5123 18372 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 2536 228 27 228 22957 6983 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 94 23 27 31 228 30 21213 20752 39267 6405 9980 

src: 'Äpfel'
res: 'Äpfel'
tok: 90711 87 20910 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 4929 40071 2196 3236 8750 1764 37097 41168 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 38111 230 174833 38111 249 86325 241 38111 245 86325 232 38111 252 38111 123 38111 261 165 24629 38111 261 38111 103 174833 38111 235 38111 231 38111 257 38111 235 165 24629 38111 239 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 2226 256 230 1737 18258 16 80503 122 35927 2226 242 112 57462 1737 54457 223165 106230 2096 16 48389 1737 10203 109160 1875 2222 2517 3342 12523 16 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-command-r.gguf"], "exit_code": 0}
```

Registered case:

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-deepseek-coder.gguf
```

```text
main : reading vocab from: 'models/ggml-vocab-deepseek-coder.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 25 key-value pairs and 0 tensors from models/ggml-vocab-deepseek-coder.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = llama
llama_model_loader: - kv   1:                               general.name str              = deepseek-coder
llama_model_loader: - kv   2:                          llama.block_count u32              = 32
llama_model_loader: - kv   3:                       llama.context_length u32              = 16384
llama_model_loader: - kv   4:                     llama.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  llama.feed_forward_length u32              = 11008
llama_model_loader: - kv   6:                 llama.attention.head_count u32              = 32
llama_model_loader: - kv   7:              llama.attention.head_count_kv u32              = 32
llama_model_loader: - kv   8:                       llama.rope.freq_base f32              = 100000.000000
llama_model_loader: - kv   9:     llama.attention.layer_norm_rms_epsilon f32              = 0.000001
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                           llama.vocab_size u32              = 32256
llama_model_loader: - kv  12:                 llama.rope.dimension_count u32              = 128
llama_model_loader: - kv  13:                    llama.rope.scaling.type str              = linear
llama_model_loader: - kv  14:                  llama.rope.scaling.factor f32              = 4.000000
llama_model_loader: - kv  15:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  16:                         tokenizer.ggml.pre str              = deepseek-coder
llama_model_loader: - kv  17:                      tokenizer.ggml.tokens arr[str,32256]   = ["!", "\"", "#", "$", "%", "&", "'", ...
llama_model_loader: - kv  18:                  tokenizer.ggml.token_type arr[i32,32256]   = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  19:                      tokenizer.ggml.merges arr[str,31757]   = ["Ġ Ġ", "Ġ t", "Ġ a", "i n", "h e...
… 232 output lines omitted here; the complete original log is linked below …
tok: 34 155 119 242 64 24297 155 119 216 83 

src: 'Hello'
res: 'Hello'
tok: 17535 

src: 'Hello World'
res: 'Hello World'
tok: 17535 5414 

src: 'Hello world'
res: 'Hello world'
tok: 17535 1835 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 17535 11 1835 0 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
tok: 17535 11 320 6 435 0 1717 417 340 12394 233 210 3015 19100 608 9413 2668 16 18 16 19 16 20 16 1393 169 121 239 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 1050 207 19 207 19192 4217 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 86 15 19 23 207 22 83 3963 27659 26078 3934 14072 

src: 'Äpfel'
res: 'Äpfel'
tok: 125 213 26862 282 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 1593 6478 616 2251 14994 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 155 239 209 155 239 114 155 239 228 155 240 220 155 239 224 155 240 211 155 239 231 155 239 115 155 239 240 155 240 210 155 239 240 155 239 95 155 239 114 155 239 214 155 239 210 155 239 236 155 239 214 155 240 210 155 239 218 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 10047 235 209 334 8760 8 12394 233 114 350 222 10047 221 104 169 116 224 334 4684 3909 992 24330 262 29651 612 8 207 156 237 214 334 5950 992 78 12896 344 638 891 1372 10736 8 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-deepseek-coder.gguf"], "exit_code": 0}
```

Registered case:

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-deepseek-llm.gguf
```

```text
main : reading vocab from: 'models/ggml-vocab-deepseek-llm.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 23 key-value pairs and 0 tensors from models/ggml-vocab-deepseek-llm.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = llama
llama_model_loader: - kv   1:                               general.name str              = deepseek-llm
llama_model_loader: - kv   2:                          llama.block_count u32              = 30
llama_model_loader: - kv   3:                       llama.context_length u32              = 4096
llama_model_loader: - kv   4:                     llama.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  llama.feed_forward_length u32              = 11008
llama_model_loader: - kv   6:                 llama.attention.head_count u32              = 32
llama_model_loader: - kv   7:              llama.attention.head_count_kv u32              = 32
llama_model_loader: - kv   8:                       llama.rope.freq_base f32              = 10000.000000
llama_model_loader: - kv   9:     llama.attention.layer_norm_rms_epsilon f32              = 0.000001
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                           llama.vocab_size u32              = 102400
llama_model_loader: - kv  12:                 llama.rope.dimension_count u32              = 128
llama_model_loader: - kv  13:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  14:                         tokenizer.ggml.pre str              = deepseek-llm
llama_model_loader: - kv  15:                      tokenizer.ggml.tokens arr[str,102400]  = ["!", "\"", "#", "$", "%", "&", "'", ...
llama_model_loader: - kv  16:                  tokenizer.ggml.token_type arr[i32,102400]  = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  17:                      tokenizer.ggml.merges arr[str,99757]   = ["Ġ Ġ", "Ġ t", "Ġ a", "i n", "h e...
llama_model_loader: - kv  18:                tokenizer.ggml.bos_token_id u32              = 100000
llama_model_loader: - kv  19:                tokenizer.ggml.eos_token_id u32              = 100001
… 221 output lines omitted here; the complete original log is linked below …
tok: 34 32555 242 64 23708 32555 216 83 

src: 'Hello'
res: 'Hello'
tok: 17464 

src: 'Hello World'
res: 'Hello World'
tok: 17464 5427 

src: 'Hello world'
res: 'Hello world'
tok: 17464 1843 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 17464 11 1843 0 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
tok: 17464 11 320 6 436 0 1724 418 340 33701 210 3025 19017 612 9407 2681 16 18 16 19 16 20 16 1398 68940 239 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 1052 207 19 207 19109 4223 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 86 15 19 23 207 22 83 3970 27519 26016 3944 14025 

src: 'Äpfel'
res: 'Äpfel'
tok: 82077 26723 282 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 1603 6476 620 91754 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 71374 209 71374 114 71374 228 155 240 220 71374 224 155 240 211 71374 231 71374 115 71374 240 155 240 210 71374 240 71374 95 71374 114 71374 214 71374 210 71374 236 71374 214 155 240 210 71374 218 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 10044 95300 334 8754 8 33701 114 350 222 10044 221 104 46713 334 34732 996 24250 262 80923 8 207 37103 214 334 5956 89213 344 643 895 1377 10728 8 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-deepseek-llm.gguf"], "exit_code": 0}
```

Registered case:

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-falcon.gguf
```

```text
main : reading vocab from: 'models/ggml-vocab-falcon.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 18 key-value pairs and 0 tensors from models/ggml-vocab-falcon.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = falcon
llama_model_loader: - kv   1:                               general.name str              = Falcon
llama_model_loader: - kv   2:                      falcon.context_length u32              = 2048
llama_model_loader: - kv   3:                  falcon.tensor_data_layout str              = jploski
llama_model_loader: - kv   4:                    falcon.embedding_length u32              = 4544
llama_model_loader: - kv   5:                 falcon.feed_forward_length u32              = 18176
llama_model_loader: - kv   6:                         falcon.block_count u32              = 32
llama_model_loader: - kv   7:                falcon.attention.head_count u32              = 71
llama_model_loader: - kv   8:             falcon.attention.head_count_kv u32              = 1
llama_model_loader: - kv   9:        falcon.attention.layer_norm_epsilon f32              = 0.000010
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  12:                         tokenizer.ggml.pre str              = falcon
llama_model_loader: - kv  13:                      tokenizer.ggml.tokens arr[str,65024]   = [">>TITLE<<", ">>ABSTRACT<<", ">>INTR...
llama_model_loader: - kv  14:                  tokenizer.ggml.token_type arr[i32,65024]   = [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, ...
llama_model_loader: - kv  15:                      tokenizer.ggml.merges arr[str,64784]   = ["Ġ t", "Ġ a", "i n", "h e", "r e",...
llama_model_loader: - kv  16:                tokenizer.ggml.eos_token_id u32              = 11
llama_model_loader: - kv  17:                tokenizer.ggml.bos_token_id u32              = 11
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
… 225 output lines omitted here; the complete original log is linked below …
tok: 46 19768 239 76 9634 19768 213 95 

src: 'Hello'
res: 'Hello'
tok: 9856 

src: 'Hello World'
res: 'Hello World'
tok: 9856 2889 

src: 'Hello world'
res: 'Hello world'
tok: 9856 1079 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 9856 23 1079 12 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 9856 23 291 18 436 12 1265 362 299 8196 207 204 42 50087 123 2727 20300 32022 133 234 17419 30137 28 7858 181 133 236 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 878 204 31 3068 133 2137 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 98 55866 204 34 16682 7149 36190 6869 11481 

src: 'Äpfel'
res: 'Äpfel'
tok: 34502 18614 286 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 150 133 6207 151 215 150 134 5052 133 6279 5052 223 151 216 49679 123 53110 47043 7795 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 38154 206 38154 126 38154 225 167 237 217 38154 221 167 237 208 38154 228 38154 127 38154 237 167 237 207 38154 237 38154 107 38154 126 38154 211 38154 207 38154 233 38154 211 167 237 207 38154 215 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 2571 232 206 204 19 11003 20 8196 126 283 219 48778 116 13392 204 19 51831 732 63209 1741 7955 522 20 22438 211 204 19 7927 53360 325 504 701 946 10930 20 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-falcon.gguf"], "exit_code": 0}
```

Registered case:

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-gemma-4.gguf
```

```text
main : reading vocab from: 'models/ggml-vocab-gemma-4.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 42 key-value pairs and 0 tensors from models/ggml-vocab-gemma-4.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = gemma4
llama_model_loader: - kv   1:                               general.type str              = model
llama_model_loader: - kv   2:                               general.name str              = 47b6801b24d15ff9bcd8c96dfaea0be9ed3a0301
llama_model_loader: - kv   3:                           general.finetune str              = 47b6801b24d15ff9bcd8c96dfaea0be9ed3a0301
llama_model_loader: - kv   4:                         gemma4.block_count u32              = 30
llama_model_loader: - kv   5:                      gemma4.context_length u32              = 262144
llama_model_loader: - kv   6:                    gemma4.embedding_length u32              = 2816
llama_model_loader: - kv   7:                 gemma4.feed_forward_length u32              = 2112
llama_model_loader: - kv   8:                gemma4.attention.head_count u32              = 16
llama_model_loader: - kv   9:             gemma4.attention.head_count_kv arr[i32,30]      = [8, 8, 8, 8, 8, 2, 8, 8, 8, 8, 8, 2, ...
llama_model_loader: - kv  10:                      gemma4.rope.freq_base f32              = 1000000.000000
llama_model_loader: - kv  11:                  gemma4.rope.freq_base_swa f32              = 10000.000000
llama_model_loader: - kv  12:    gemma4.attention.layer_norm_rms_epsilon f32              = 0.000001
llama_model_loader: - kv  13:                        gemma4.expert_count u32              = 128
llama_model_loader: - kv  14:                   gemma4.expert_used_count u32              = 8
llama_model_loader: - kv  15:                gemma4.attention.key_length u32              = 512
llama_model_loader: - kv  16:              gemma4.attention.value_length u32              = 512
llama_model_loader: - kv  17:                          general.file_type u32              = 1
llama_model_loader: - kv  18:             gemma4.final_logit_softcapping f32              = 30.000000
llama_model_loader: - kv  19:            gemma4.attention.sliding_window u32              = 1024
… 264 output lines omitted here; the complete original log is linked below …
tok: 236780 29719 33154 

src: 'Hello'
res: 'Hello'
tok: 9259 

src: 'Hello World'
res: 'Hello World'
tok: 9259 4109 

src: 'Hello world'
res: 'Hello world'
tok: 9259 1902 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 9259 236764 1902 236888 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 9259 236764 570 236789 712 236888 2088 659 611 170124 2360 62133 237075 17641 11700 236770 236800 236770 236812 236770 236810 236770 237471 238352 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 1178 236743 236812 47041 3794 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 236765 236771 236812 236828 236743 236832 11372 12065 31806 3405 9360 

src: 'Äpfel'
res: 'Äpfel'
tok: 239122 22744 535 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 1337 12515 1333 4632 165543 3830 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 234889 63031 219876 66212 239077 237907 144494 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 242015 568 7382 236768 236743 247717 237243 248989 238178 568 43819 111730 150567 236768 113452 568 8960 64334 600 815 1061 1852 8369 236768 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-gemma-4.gguf"], "exit_code": 0}
```

Registered case:

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-gpt-2.gguf
```

```text
main : reading vocab from: 'models/ggml-vocab-gpt-2.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 16 key-value pairs and 0 tensors from models/ggml-vocab-gpt-2.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = gpt2
llama_model_loader: - kv   1:                               general.name str              = gpt-2
llama_model_loader: - kv   2:                           gpt2.block_count u32              = 12
llama_model_loader: - kv   3:                        gpt2.context_length u32              = 1024
llama_model_loader: - kv   4:                      gpt2.embedding_length u32              = 768
llama_model_loader: - kv   5:                   gpt2.feed_forward_length u32              = 3072
llama_model_loader: - kv   6:                  gpt2.attention.head_count u32              = 12
llama_model_loader: - kv   7:          gpt2.attention.layer_norm_epsilon f32              = 0.000010
llama_model_loader: - kv   8:                          general.file_type u32              = 1
llama_model_loader: - kv   9:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  10:                         tokenizer.ggml.pre str              = gpt-2
llama_model_loader: - kv  11:                      tokenizer.ggml.tokens arr[str,50257]   = ["!", "\"", "#", "$", "%", "&", "'", ...
llama_model_loader: - kv  12:                  tokenizer.ggml.token_type arr[i32,50257]   = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  13:                      tokenizer.ggml.merges arr[str,50000]   = ["Ġ t", "Ġ a", "h e", "i n", "r e",...
llama_model_loader: - kv  14:                tokenizer.ggml.bos_token_id u32              = 50256
llama_model_loader: - kv  15:                tokenizer.ggml.eos_token_id u32              = 50256
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (nan BPW) 
init_tokenizer: initializing tokenizer for type 2
… 212 output lines omitted here; the complete original log is linked below …
tok: 34 157 119 255 64 16049 157 119 229 83 

src: 'Hello'
res: 'Hello'
tok: 15496 

src: 'Hello World'
res: 'Hello World'
tok: 15496 2159 

src: 'Hello world'
res: 'Hello world'
tok: 15496 995 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 15496 11 995 0 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 15496 11 331 6 439 0 1374 389 345 30325 223 5633 22755 239 46349 111 28839 101 18040 32432 98 43291 1485 1415 24309 25465 171 121 252 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 798 604 25208 1933 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 86 47202 767 28047 45961 288 82 7568 13415 

src: 'Äpfel'
res: 'Äpfel'
tok: 127 226 79 69 417 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 22177 16843 141 231 15166 12466 121 16142 12466 239 141 232 30143 140 111 16142 21169 21727 31583 18849 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 157 252 222 157 252 114 157 252 241 157 253 233 157 252 237 157 253 224 157 252 244 157 252 115 157 252 253 157 253 223 157 252 253 157 252 95 157 252 114 157 252 227 157 252 223 157 252 249 157 252 227 157 253 223 157 252 231 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 8582 248 222 357 11265 8 30325 114 447 235 8582 234 104 37929 357 48101 795 13210 271 1673 36686 515 8 14519 227 357 8807 44805 326 468 663 898 11241 8 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-gpt-2.gguf"], "exit_code": 0}
```

Registered case:

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-llama-bpe.gguf
```

```text
main : reading vocab from: 'models/ggml-vocab-llama-bpe.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 20 key-value pairs and 0 tensors from models/ggml-vocab-llama-bpe.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = llama
llama_model_loader: - kv   1:                               general.name str              = llama-bpe
llama_model_loader: - kv   2:                          llama.block_count u32              = 32
llama_model_loader: - kv   3:                       llama.context_length u32              = 8192
llama_model_loader: - kv   4:                     llama.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  llama.feed_forward_length u32              = 14336
llama_model_loader: - kv   6:                 llama.attention.head_count u32              = 32
llama_model_loader: - kv   7:              llama.attention.head_count_kv u32              = 8
llama_model_loader: - kv   8:                       llama.rope.freq_base f32              = 500000.000000
llama_model_loader: - kv   9:     llama.attention.layer_norm_rms_epsilon f32              = 0.000010
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                           llama.vocab_size u32              = 128256
llama_model_loader: - kv  12:                 llama.rope.dimension_count u32              = 128
llama_model_loader: - kv  13:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  14:                         tokenizer.ggml.pre str              = llama-bpe
llama_model_loader: - kv  15:                      tokenizer.ggml.tokens arr[str,128256]  = ["!", "\"", "#", "$", "%", "&", "'", ...
llama_model_loader: - kv  16:                  tokenizer.ggml.token_type arr[i32,128256]  = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  17:                      tokenizer.ggml.merges arr[str,280147]  = ["Ġ Ġ", "Ġ ĠĠĠ", "ĠĠ ĠĠ", "...
llama_model_loader: - kv  18:                tokenizer.ggml.bos_token_id u32              = 128000
llama_model_loader: - kv  19:                tokenizer.ggml.eos_token_id u32              = 128001
… 472 output lines omitted here; the complete original log is linked below …
tok: 34 91163 101798 

src: 'Hello'
res: 'Hello'
tok: 9906 

src: 'Hello World'
res: 'Hello World'
tok: 9906 4435 

src: 'Hello world'
res: 'Hello world'
tok: 9906 1917 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 9906 11 1917 0 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 9906 11 379 65948 0 2650 527 499 27623 223 949 37046 101067 19000 23182 102301 9263 18136 16 36827 21909 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 1142 220 19 220 27154 4038 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 86 23904 220 22 83 2005 42908 11729 3013 17156 

src: 'Äpfel'
res: 'Äpfel'
tok: 88075 16276 301 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 79862 102118 13373 64571 34694 3114 112203 80112 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 21549 222 98629 241 45358 233 21549 237 45358 224 21549 244 21549 115 21549 253 45358 223 21549 253 21549 95 98629 227 21549 223 21549 249 21549 227 45358 223 21549 231 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 9468 248 222 320 8416 8 27623 114 102470 9468 234 104 31643 320 36773 100166 98634 8 26602 227 320 3323 43465 430 706 1202 1866 4037 8 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-llama-bpe.gguf"], "exit_code": 0}
```

Registered case:

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-llama-spm.gguf
```

```text
main : reading vocab from: 'models/ggml-vocab-llama-spm.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 22 key-value pairs and 0 tensors from models/ggml-vocab-llama-spm.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = llama
llama_model_loader: - kv   1:                               general.name str              = llama-spm
llama_model_loader: - kv   2:                          llama.block_count u32              = 32
llama_model_loader: - kv   3:                       llama.context_length u32              = 4096
llama_model_loader: - kv   4:                     llama.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  llama.feed_forward_length u32              = 11008
llama_model_loader: - kv   6:                 llama.attention.head_count u32              = 32
llama_model_loader: - kv   7:              llama.attention.head_count_kv u32              = 32
llama_model_loader: - kv   8:     llama.attention.layer_norm_rms_epsilon f32              = 0.000010
llama_model_loader: - kv   9:                          general.file_type u32              = 1
llama_model_loader: - kv  10:                           llama.vocab_size u32              = 32000
llama_model_loader: - kv  11:                 llama.rope.dimension_count u32              = 128
llama_model_loader: - kv  12:                       tokenizer.ggml.model str              = llama
llama_model_loader: - kv  13:                         tokenizer.ggml.pre str              = default
llama_model_loader: - kv  14:                      tokenizer.ggml.tokens arr[str,32000]   = ["<unk>", "<s>", "</s>", "<0x00>", "<...
llama_model_loader: - kv  15:                      tokenizer.ggml.scores arr[f32,32000]   = [0.000000, 0.000000, 0.000000, 0.0000...
llama_model_loader: - kv  16:                  tokenizer.ggml.token_type arr[i32,32000]   = [2, 3, 3, 6, 6, 6, 6, 6, 6, 6, 6, 6, ...
llama_model_loader: - kv  17:                tokenizer.ggml.bos_token_id u32              = 1
llama_model_loader: - kv  18:                tokenizer.ggml.eos_token_id u32              = 2
llama_model_loader: - kv  19:            tokenizer.ggml.unknown_token_id u32              = 0
… 219 output lines omitted here; the complete original log is linked below …
tok: 315 228 190 176 29874 10630 30529 29873 

src: 'Hello'
res: 'Hello'
tok: 15043 

src: 'Hello World'
res: 'Hello World'
tok: 15043 2787 

src: 'Hello world'
res: 'Hello world'
tok: 15043 3186 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 15043 29892 3186 29991 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
tok: 15043 29892 343 29915 497 29991 1128 526 366 29871 243 162 155 132 1577 30672 31522 30505 11548 31041 30732 29896 29941 29896 29946 29896 29945 29896 30408 30739 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 474 287 29871 29946 29871 30226 7378 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 281 29900 29946 29947 29871 29955 9161 13535 18031 2176 6905 

src: 'Äpfel'
res: 'Äpfel'
tok: 11585 7810 295 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 1538 4851 665 1386 29713 1305 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 29871 31849 31324 31934 228 162 142 228 161 146 228 162 133 228 161 153 228 161 186 31708 228 162 132 31708 228 161 165 31324 228 161 136 228 161 132 228 161 158 228 161 136 228 162 132 228 161 140 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 29871 243 162 157 131 313 8945 29897 29871 243 162 155 185 30722 243 162 143 174 30598 313 20787 953 3848 275 16125 630 29897 29871 31681 313 6194 953 29877 2397 393 756 967 1914 5993 29897 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-llama-spm.gguf"], "exit_code": 0}
```

Registered case:

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-mpt.gguf
```

```text
main : reading vocab from: 'models/ggml-vocab-mpt.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 17 key-value pairs and 0 tensors from models/ggml-vocab-mpt.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = mpt
llama_model_loader: - kv   1:                               general.name str              = mpt
llama_model_loader: - kv   2:                         mpt.context_length u32              = 2048
llama_model_loader: - kv   3:                       mpt.embedding_length u32              = 4096
llama_model_loader: - kv   4:                            mpt.block_count u32              = 32
llama_model_loader: - kv   5:                    mpt.feed_forward_length u32              = 16384
llama_model_loader: - kv   6:                   mpt.attention.head_count u32              = 32
llama_model_loader: - kv   7:           mpt.attention.layer_norm_epsilon f32              = 0.000010
llama_model_loader: - kv   8:               mpt.attention.max_alibi_bias f32              = 8.000000
llama_model_loader: - kv   9:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  10:                         tokenizer.ggml.pre str              = mpt
llama_model_loader: - kv  11:                      tokenizer.ggml.tokens arr[str,50432]   = ["<|endoftext|>", "<|padding|>", "!",...
llama_model_loader: - kv  12:                  tokenizer.ggml.token_type arr[i32,50432]   = [3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  13:                      tokenizer.ggml.merges arr[str,50009]   = ["Ġ Ġ", "Ġ t", "Ġ a", "h e", "i n...
llama_model_loader: - kv  14:                tokenizer.ggml.bos_token_id u32              = 0
llama_model_loader: - kv  15:                tokenizer.ggml.eos_token_id u32              = 0
llama_model_loader: - kv  16:            tokenizer.ggml.unknown_token_id u32              = 0
print_info: file format = GGUF V3 (latest)
print_info: file type   = (guessed) all F32
print_info: file size   = 0.00 MiB (nan BPW) 
… 215 output lines omitted here; the complete original log is linked below …
tok: 36 6829 244 66 17721 35177 85 

src: 'Hello'
res: 'Hello'
tok: 12092 

src: 'Hello World'
res: 'Hello World'
tok: 12092 3645 

src: 'Hello world'
res: 'Hello world'
tok: 12092 1533 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 12092 13 1533 2 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 12092 13 340 8 455 2 1359 403 368 49042 212 3736 15367 41197 13610 19934 41869 21275 1012 1047 18795 40120 20422 241 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 728 577 24142 2607 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 88 27244 818 16853 16392 20505 4989 11917 

src: 'Äpfel'
res: 'Äpfel'
tok: 37515 18569 293 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 32520 11514 1068 8713 38177 13396 3415 9925 12559 10453 1389 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 18081 211 18081 116 18081 230 39936 222 18081 226 39936 213 18081 233 18081 117 18081 242 39936 212 18081 242 18081 97 18081 116 18081 216 18081 212 18081 238 18081 216 39936 212 18081 220 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 14931 237 211 313 6320 10 49042 116 325 224 14931 223 106 171 118 226 313 34263 802 13511 261 32147 456 10 3384 239 216 313 7483 802 80 8020 326 556 697 1211 10669 10 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-mpt.gguf"], "exit_code": 0}
```

Registered case:

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-phi-3.gguf
```

```text
main : reading vocab from: 'models/ggml-vocab-phi-3.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 26 key-value pairs and 0 tensors from models/ggml-vocab-phi-3.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = phi3
llama_model_loader: - kv   1:                               general.name str              = Phi3
llama_model_loader: - kv   2:                        phi3.context_length u32              = 4096
llama_model_loader: - kv   3:  phi3.rope.scaling.original_context_length u32              = 4096
llama_model_loader: - kv   4:                      phi3.embedding_length u32              = 3072
llama_model_loader: - kv   5:                   phi3.feed_forward_length u32              = 8192
llama_model_loader: - kv   6:                           phi3.block_count u32              = 32
llama_model_loader: - kv   7:                  phi3.attention.head_count u32              = 32
llama_model_loader: - kv   8:               phi3.attention.head_count_kv u32              = 32
llama_model_loader: - kv   9:      phi3.attention.layer_norm_rms_epsilon f32              = 0.000010
llama_model_loader: - kv  10:                  phi3.rope.dimension_count u32              = 96
llama_model_loader: - kv  11:                        phi3.rope.freq_base f32              = 10000.000000
llama_model_loader: - kv  12:                          general.file_type u32              = 1
llama_model_loader: - kv  13:                       tokenizer.ggml.model str              = llama
llama_model_loader: - kv  14:                         tokenizer.ggml.pre str              = default
llama_model_loader: - kv  15:                      tokenizer.ggml.tokens arr[str,32064]   = ["<unk>", "<s>", "</s>", "<0x00>", "<...
llama_model_loader: - kv  16:                      tokenizer.ggml.scores arr[f32,32064]   = [-1000.000000, -1000.000000, -1000.00...
llama_model_loader: - kv  17:                  tokenizer.ggml.token_type arr[i32,32064]   = [3, 3, 4, 6, 6, 6, 6, 6, 6, 6, 6, 6, ...
llama_model_loader: - kv  18:                tokenizer.ggml.bos_token_id u32              = 1
llama_model_loader: - kv  19:                tokenizer.ggml.eos_token_id u32              = 32000
… 240 output lines omitted here; the complete original log is linked below …
tok: 315 228 190 176 29874 10630 30529 29873 

src: 'Hello'
res: 'Hello'
tok: 15043 

src: 'Hello World'
res: 'Hello World'
tok: 15043 2787 

src: 'Hello world'
res: 'Hello world'
tok: 15043 3186 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 15043 29892 3186 29991 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
tok: 15043 29892 343 29915 497 29991 1128 526 366 29871 243 162 155 132 1577 30672 31522 30505 11548 31041 30732 29896 29941 29896 29946 29896 29945 29896 30408 30739 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 474 287 29871 29946 29871 30226 7378 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 281 29900 29946 29947 29871 29955 9161 13535 18031 2176 6905 

src: 'Äpfel'
res: 'Äpfel'
tok: 11585 7810 295 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 1538 4851 665 1386 29713 1305 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 29871 31849 31324 31934 228 162 142 228 161 146 228 162 133 228 161 153 228 161 186 31708 228 162 132 31708 228 161 165 31324 228 161 136 228 161 132 228 161 158 228 161 136 228 162 132 228 161 140 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 29871 243 162 157 131 313 8945 29897 29871 243 162 155 185 30722 243 162 143 174 30598 313 20787 953 3848 275 16125 630 29897 29871 31681 313 6194 953 29877 2397 393 756 967 1914 5993 29897 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-phi-3.gguf"], "exit_code": 0}
```

Registered case:

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-qwen2.gguf
```

```text
main : reading vocab from: 'models/ggml-vocab-qwen2.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 20 key-value pairs and 0 tensors from models/ggml-vocab-qwen2.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = qwen2
llama_model_loader: - kv   1:                               general.name str              = qwen2
llama_model_loader: - kv   2:                          qwen2.block_count u32              = 32
llama_model_loader: - kv   3:                       qwen2.context_length u32              = 32768
llama_model_loader: - kv   4:                     qwen2.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  qwen2.feed_forward_length u32              = 11008
llama_model_loader: - kv   6:                 qwen2.attention.head_count u32              = 32
llama_model_loader: - kv   7:              qwen2.attention.head_count_kv u32              = 32
llama_model_loader: - kv   8:                       qwen2.rope.freq_base f32              = 1000000.000000
llama_model_loader: - kv   9:     qwen2.attention.layer_norm_rms_epsilon f32              = 0.000001
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  12:                         tokenizer.ggml.pre str              = qwen2
llama_model_loader: - kv  13:                      tokenizer.ggml.tokens arr[str,151936]  = ["!", "\"", "#", "$", "%", "&", "'", ...
llama_model_loader: - kv  14:                  tokenizer.ggml.token_type arr[i32,151936]  = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  15:                      tokenizer.ggml.merges arr[str,151387]  = ["Ġ Ġ", "ĠĠ ĠĠ", "i n", "Ġ t",...
llama_model_loader: - kv  16:                tokenizer.ggml.eos_token_id u32              = 151643
llama_model_loader: - kv  17:            tokenizer.ggml.padding_token_id u32              = 151643
llama_model_loader: - kv  18:                tokenizer.ggml.bos_token_id u32              = 151643
llama_model_loader: - kv  19:                    tokenizer.chat_template str              = {% for message in messages %}{% if lo...
… 223 output lines omitted here; the complete original log is linked below …
tok: 34 90063 128324 

src: 'Hello'
res: 'Hello'
tok: 9707 

src: 'Hello World'
res: 'Hello World'
tok: 9707 4337 

src: 'Hello world'
res: 'Hello world'
tok: 9707 1879 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 9707 11 1879 0 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
tok: 9707 11 379 64848 0 2585 525 498 26525 223 937 104100 18493 22377 99257 16 18 16 19 16 20 16 35727 21216 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 1122 220 19 220 26062 3951 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 86 15 19 23 220 22 83 1963 41808 11472 2940 16739 

src: 'Äpfel'
res: 'Äpfel'
tok: 86975 15897 301 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 78762 14144 1456 13073 63471 33594 3038 133178 79012 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 146394 97529 241 44258 233 146568 44258 224 147603 20879 115 146280 44258 223 146280 147272 97529 227 147805 148301 147270 44258 223 146848 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 145836 320 8252 8 26525 114 378 235 149921 30543 320 35673 99066 97534 8 25521 227 320 3243 42365 429 702 1181 1828 3950 8 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-qwen2.gguf"], "exit_code": 0}
```

Registered case:

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-qwen35.gguf
```

```text
main : reading vocab from: 'models/ggml-vocab-qwen35.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 20 key-value pairs and 0 tensors from models/ggml-vocab-qwen35.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = qwen2
llama_model_loader: - kv   1:                               general.name str              = qwen2
llama_model_loader: - kv   2:                          qwen2.block_count u32              = 32
llama_model_loader: - kv   3:                       qwen2.context_length u32              = 32768
llama_model_loader: - kv   4:                     qwen2.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  qwen2.feed_forward_length u32              = 11008
llama_model_loader: - kv   6:                 qwen2.attention.head_count u32              = 32
llama_model_loader: - kv   7:              qwen2.attention.head_count_kv u32              = 32
llama_model_loader: - kv   8:                       qwen2.rope.freq_base f32              = 1000000.000000
llama_model_loader: - kv   9:     qwen2.attention.layer_norm_rms_epsilon f32              = 0.000001
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  12:                         tokenizer.ggml.pre str              = qwen35
llama_model_loader: - kv  13:                      tokenizer.ggml.tokens arr[str,151936]  = ["!", "\"", "#", "$", "%", "&", "'", ...
llama_model_loader: - kv  14:                  tokenizer.ggml.token_type arr[i32,151936]  = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  15:                      tokenizer.ggml.merges arr[str,151387]  = ["Ġ Ġ", "ĠĠ ĠĠ", "i n", "Ġ t",...
llama_model_loader: - kv  16:                tokenizer.ggml.eos_token_id u32              = 151643
llama_model_loader: - kv  17:            tokenizer.ggml.padding_token_id u32              = 151643
llama_model_loader: - kv  18:                tokenizer.ggml.bos_token_id u32              = 151643
llama_model_loader: - kv  19:                    tokenizer.chat_template str              = {% for message in messages %}{% if lo...
… 239 output lines omitted here; the complete original log is linked below …
tok: 9707 11 1879 0 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
tok: 9707 11 379 64848 0 2585 525 498 26525 223 937 104100 18493 22377 99257 16 18 16 19 16 20 16 35727 21216 

src: 'Vieết Nam'
res: 'Vieết Nam'
tok: 53 645 51580 29974 

src: 'àààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààà'
res: 'àààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààà'
tok: 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 

src: 'é'
res: 'é'
tok: 68 53839 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 1122 220 19 220 26062 3951 

src: 'résumé'
res: 'résumé'
tok: 265 53839 31323 53839 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 86 15 19 23 220 22 83 1963 41808 11472 2940 16739 

src: 'Äpfel'
res: 'Äpfel'
tok: 86975 15897 301 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 78762 14144 1456 13073 63471 33594 3038 133178 79012 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 146394 97529 241 44258 233 146568 44258 224 147603 20879 115 146280 44258 223 146280 147272 97529 227 147805 148301 147270 44258 223 146848 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 145836 320 8252 8 26525 114 378 235 149921 30543 320 35673 99066 97534 8 25521 227 320 3243 42365 429 702 1181 1828 3950 8 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-qwen35.gguf"], "exit_code": 0}
```

Registered case:

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-refact.gguf
```

```text
main : reading vocab from: 'models/ggml-vocab-refact.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 18 key-value pairs and 0 tensors from models/ggml-vocab-refact.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = refact
llama_model_loader: - kv   1:                               general.name str              = Refact
llama_model_loader: - kv   2:                      refact.context_length u32              = 4096
llama_model_loader: - kv   3:                    refact.embedding_length u32              = 2048
llama_model_loader: - kv   4:                 refact.feed_forward_length u32              = 5632
llama_model_loader: - kv   5:                         refact.block_count u32              = 32
llama_model_loader: - kv   6:                refact.attention.head_count u32              = 32
llama_model_loader: - kv   7:             refact.attention.head_count_kv u32              = 1
llama_model_loader: - kv   8:    refact.attention.layer_norm_rms_epsilon f32              = 0.000010
llama_model_loader: - kv   9:                          general.file_type u32              = 1
llama_model_loader: - kv  10:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  11:                         tokenizer.ggml.pre str              = refact
llama_model_loader: - kv  12:                      tokenizer.ggml.tokens arr[str,49216]   = ["<|endoftext|>", "<fim_prefix>", "<f...
llama_model_loader: - kv  13:                  tokenizer.ggml.token_type arr[i32,49216]   = [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, ...
llama_model_loader: - kv  14:                      tokenizer.ggml.merges arr[str,48891]   = ["Ġ Ġ", "ĠĠ ĠĠ", "ĠĠĠĠ ĠĠ...
llama_model_loader: - kv  15:                tokenizer.ggml.bos_token_id u32              = 0
llama_model_loader: - kv  16:                tokenizer.ggml.eos_token_id u32              = 0
llama_model_loader: - kv  17:            tokenizer.ggml.unknown_token_id u32              = 0
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
… 240 output lines omitted here; the complete original log is linked below …
tok: 53 33934 83 33217 17102 102 

src: 'Hello'
res: 'Hello'
tok: 8279 

src: 'Hello World'
res: 'Hello World'
tok: 8279 10896 

src: 'Hello world'
res: 'Hello world'
tok: 8279 5788 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 8279 30 5788 19 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 8279 30 533 25 464 19 4971 884 844 18458 228 1018 4982 13368 2909 9513 17827 35 37 35 38 35 39 35 11873 47838 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 4833 225 38 225 143 140 17723 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 105 34 38 42 225 41 102 1707 12530 10180 1479 8278 

src: 'Äpfel'
res: 'Äpfel'
tok: 144 231 7132 342 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 39862 8372 1039 9446 40242 13852 2053 8949 12531 1520 10700 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 14574 227 14574 133 14574 246 30457 238 14574 242 30457 229 14574 249 14574 134 14574 258 30457 228 14574 258 14574 114 14574 133 14574 232 14574 228 14574 254 14574 232 30457 228 14574 236 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 3807 253 227 308 4382 27 18458 133 46113 44967 123 13868 308 12565 19775 33071 40824 733 27 41889 308 2585 22680 688 1401 2819 4369 2404 27 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-refact.gguf"], "exit_code": 0}
```

Registered case:

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-starcoder.gguf
```

```text
main : reading vocab from: 'models/ggml-vocab-starcoder.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 19 key-value pairs and 0 tensors from models/ggml-vocab-starcoder.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = starcoder2
llama_model_loader: - kv   1:                               general.name str              = starcoder
llama_model_loader: - kv   2:                     starcoder2.block_count u32              = 30
llama_model_loader: - kv   3:                  starcoder2.context_length u32              = 16384
llama_model_loader: - kv   4:                starcoder2.embedding_length u32              = 3072
llama_model_loader: - kv   5:             starcoder2.feed_forward_length u32              = 12288
llama_model_loader: - kv   6:            starcoder2.attention.head_count u32              = 24
llama_model_loader: - kv   7:         starcoder2.attention.head_count_kv u32              = 2
llama_model_loader: - kv   8:                  starcoder2.rope.freq_base f32              = 999999.437500
llama_model_loader: - kv   9:    starcoder2.attention.layer_norm_epsilon f32              = 0.000010
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  12:                         tokenizer.ggml.pre str              = starcoder
llama_model_loader: - kv  13:                      tokenizer.ggml.tokens arr[str,49152]   = ["<|endoftext|>", "<fim_prefix>", "<f...
llama_model_loader: - kv  14:                  tokenizer.ggml.token_type arr[i32,49152]   = [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, ...
llama_model_loader: - kv  15:                      tokenizer.ggml.merges arr[str,48872]   = ["Ġ Ġ", "ĠĠ ĠĠ", "ĠĠĠĠ ĠĠ...
llama_model_loader: - kv  16:                tokenizer.ggml.bos_token_id u32              = 0
llama_model_loader: - kv  17:                tokenizer.ggml.eos_token_id u32              = 0
llama_model_loader: - kv  18:            tokenizer.ggml.unknown_token_id u32              = 0
print_info: file format = GGUF V3 (latest)
… 258 output lines omitted here; the complete original log is linked below …
tok: 72 34269 102 33245 17234 121 

src: 'Hello'
res: 'Hello'
tok: 8302 

src: 'Hello World'
res: 'Hello World'
tok: 8302 10914 

src: 'Hello world'
res: 'Hello world'
tok: 8302 5810 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 8302 49 5810 38 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 8302 49 553 44 483 38 4998 904 863 18445 247 1037 4995 13379 2924 9515 17823 54 56 54 57 54 58 54 11904 47892 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 4850 244 57 244 162 159 17722 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 124 53 57 61 244 60 121 1726 12568 10240 1519 8290 

src: 'Äpfel'
res: 'Äpfel'
tok: 163 250 7146 361 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 39916 8389 1059 9504 40216 13858 2073 8983 12571 1539 10721 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 14566 246 14566 152 14566 265 30428 257 14566 261 30428 248 14566 268 14566 153 14566 277 30428 247 14566 277 14566 133 14566 152 14566 251 14566 247 14566 273 14566 251 30428 247 14566 255 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 3822 272 246 327 4434 46 18445 152 46030 45022 142 13878 327 12585 19884 33773 40920 751 46 41839 327 2605 22716 708 1421 2840 4387 2421 46 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-starcoder.gguf"], "exit_code": 0}
```

</details>

<details>
<summary>/usr/bin/test-tokenizer-1-spm — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-tokenizer-1-spm models/ggml-vocab-llama-spm.gguf
```

Exit: 0.

**Output:**

```text
main : reading vocab from: 'models/ggml-vocab-llama-spm.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu.so
llama_model_loader: loaded meta data with 22 key-value pairs and 0 tensors from models/ggml-vocab-llama-spm.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = llama
llama_model_loader: - kv   1:                               general.name str              = llama-spm
llama_model_loader: - kv   2:                          llama.block_count u32              = 32
llama_model_loader: - kv   3:                       llama.context_length u32              = 4096
llama_model_loader: - kv   4:                     llama.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  llama.feed_forward_length u32              = 11008
llama_model_loader: - kv   6:                 llama.attention.head_count u32              = 32
llama_model_loader: - kv   7:              llama.attention.head_count_kv u32              = 32
llama_model_loader: - kv   8:     llama.attention.layer_norm_rms_epsilon f32              = 0.000010
llama_model_loader: - kv   9:                          general.file_type u32              = 1
llama_model_loader: - kv  10:                           llama.vocab_size u32              = 32000
llama_model_loader: - kv  11:                 llama.rope.dimension_count u32              = 128
llama_model_loader: - kv  12:                       tokenizer.ggml.model str              = llama
llama_model_loader: - kv  13:                         tokenizer.ggml.pre str              = default
llama_model_loader: - kv  14:                      tokenizer.ggml.tokens arr[str,32000]   = ["<unk>", "<s>", "</s>", "<0x00>", "<...
llama_model_loader: - kv  15:                      tokenizer.ggml.scores arr[f32,32000]   = [0.000000, 0.000000, 0.000000, 0.0000...
llama_model_loader: - kv  16:                  tokenizer.ggml.token_type arr[i32,32000]   = [2, 3, 3, 6, 6, 6, 6, 6, 6, 6, 6, 6, ...
llama_model_loader: - kv  17:                tokenizer.ggml.bos_token_id u32              = 1
llama_model_loader: - kv  18:                tokenizer.ggml.eos_token_id u32              = 2
llama_model_loader: - kv  19:            tokenizer.ggml.unknown_token_id u32              = 0
llama_model_loader: - kv  20:               tokenizer.ggml.add_bos_token bool             = true
llama_model_loader: - kv  21:               tokenizer.ggml.add_eos_token bool             = false
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (nan BPW) 
init_tokenizer: initializing tokenizer for type 1
load: 0 unused tokens
load: control token:      1 '<s>' is not marked as EOG
load: printing all EOG tokens:
load:   - 2 ('</s>')
load: special tokens cache size = 3
load: token to piece cache size = 0.1684 MB
print_info: arch                  = llama
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = SPM
print_info: n_vocab               = 32000
print_info: n_merges              = 0
print_info: BOS token             = 1 '<s>'
print_info: EOS token             = 2 '</s>'
print_info: UNK token             = 0 '<unk>'
print_info: LF token              = 13 '<0x0A>'
print_info: EOG token             = 2 '</s>'
print_info: max token length      = 48
llama_model_load: vocab only - skipping tensors
llama_context: constructing llama_context
llama_context: n_seq_max             = 1
llama_context: n_ctx                 = 512
llama_context: n_ctx_seq             = 512
llama_context: n_batch               = 512
llama_context: n_ubatch              = 512
llama_context: causal_attn           = 1
llama_context: flash_attn            = auto
llama_context: kv_unified            = false
llama_context: freq_base             = 0.0
llama_context: freq_scale            = 1
llama_context: n_rs_seq              = 0
llama_context: n_outputs_max         = 512
llama_context: n_outputs_max_per_seq = 1
llama_context: n_ctx_seq (512) > n_ctx_train (0) -- possible training context overflow
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/test-unicode — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/test-unicode
```

Exit: 0.

**Output:**

```text

```

The complete original output is retained in the profile archive linked in the appendix.

</details>

