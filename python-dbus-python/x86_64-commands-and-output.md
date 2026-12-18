# python-dbus-python — x86_64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 7 | 7 | 0 |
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-dbus-python-1.5.1-2.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  14.9 MiB/s |  23.8 MiB |  00m02s
Repositories loaded.
Package              Arch   Version                       Repository        Size
Installing:
 python-dbus-python  x86_64 0:1.5.1-2.1.nor.it20261201off @commandline 570.0 KiB
Installing dependencies:
 audit               x86_64 0:4.2.1-9.3.or                Base           1.0 MiB
 dbus                x86_64 0:1.16.6-20.2.or              Base         618.2 KiB
 dbus-broker         x86_64 0:37-7.3.or                   Base         236.8 KiB
 dbus-common         noarch 0:1.16.6-20.2.or              Base          16.0 KiB
 dbus-tools          x86_64 0:1.16.6-20.2.or              Base         357.5 KiB
 gawk                x86_64 0:5.4.0-7.72.or               Base           3.2 MiB
 libcap-ng           x86_64 0:0.8.5-4.111.or              Base          66.4 KiB
 mpfr                x86_64 0:4.2.2-3.98.or               Base         795.5 KiB
 systemd             x86_64 0:262.2-29.10.or              Base          11.6 MiB
 systemd-pam         x86_64 0:262.2-29.10.or              Base           1.3 MiB
 systemd-shared      x86_64 0:262.2-29.10.or              Base           8.1 MiB
 systemd-sysusers    x86_64 0:262.2-29.10.or              Base          71.7 KiB
 update-alternatives x86_64 0:1.33-12.18.or               Base          64.5 KiB

Transaction Summary:
 Installing:        14 packages

… 1 output lines omitted here; the complete original log is linked below …
After this operation, 28 MiB extra will be used (install 28 MiB, remove 0 B).
[ 1/13] dbus-common-0:1.16.6-20.2.or.no 100% | 111.7 KiB/s |  15.1 KiB |  00m00s
[ 2/13] dbus-broker-0:37-7.3.or.x86_64  100% | 579.9 KiB/s | 121.2 KiB |  00m00s
[ 3/13] dbus-0:1.16.6-20.2.or.x86_64    100% |   1.2 MiB/s | 314.2 KiB |  00m00s
[ 4/13] dbus-tools-0:1.16.6-20.2.or.x86 100% |   1.3 MiB/s | 144.2 KiB |  00m00s
[ 5/13] update-alternatives-0:1.33-12.1 100% | 882.4 KiB/s |  38.8 KiB |  00m00s
[ 6/13] libcap-ng-0:0.8.5-4.111.or.x86_ 100% | 750.6 KiB/s |  31.5 KiB |  00m00s
[ 7/13] audit-0:4.2.1-9.3.or.x86_64     100% |   5.0 MiB/s | 387.5 KiB |  00m00s
[ 8/13] systemd-pam-0:262.2-29.10.or.x8 100% |   6.5 MiB/s | 509.2 KiB |  00m00s
[ 9/13] gawk-0:5.4.0-7.72.or.x86_64     100% |   7.4 MiB/s |   1.6 MiB |  00m00s
[10/13] systemd-sysusers-0:262.2-29.10. 100% | 906.9 KiB/s |  39.9 KiB |  00m00s
[11/13] mpfr-0:4.2.2-3.98.or.x86_64     100% |   4.8 MiB/s | 388.4 KiB |  00m00s
[12/13] systemd-0:262.2-29.10.or.x86_64 100% |  10.1 MiB/s |   3.9 MiB |  00m00s
[13/13] systemd-shared-0:262.2-29.10.or 100% |  10.8 MiB/s |   3.1 MiB |  00m00s
--------------------------------------------------------------------------------
[13/13] Total                           100% |  13.6 MiB/s |  10.6 MiB |  00m01s
Running transaction
[ 1/16] Verify package files            100% | 222.0   B/s |  14.0   B |  00m00s
[ 2/16] Prepare transaction             100% | 205.0   B/s |  14.0   B |  00m00s
[ 3/16] Installing systemd-shared-0:262 100% | 140.4 MiB/s |   8.1 MiB |  00m00s
[ 4/16] Installing libcap-ng-0:0.8.5-4. 100% |   6.0 MiB/s |  68.1 KiB |  00m00s
[ 5/16] Installing systemd-sysusers-0:2 100% |   4.5 MiB/s |  73.6 KiB |  00m00s
[ 6/16] Installing mpfr-0:4.2.2-3.98.or 100% |  43.2 MiB/s | 796.7 KiB |  00m00s
[ 7/16] Installing gawk-0:5.4.0-7.72.or 100% |  51.1 MiB/s |   3.2 MiB |  00m00s
[ 8/16] Installing audit-0:4.2.1-9.3.or 100% |  18.3 MiB/s |   1.0 MiB |  00m00s
[ 9/16] Installing dbus-broker-0:37-7.3 100% |   2.4 MiB/s | 237.8 KiB |  00m00s
[10/16] Installing systemd-pam-0:262.2- 100% |  40.4 MiB/s |   1.3 MiB |  00m00s
[11/16] Installing update-alternatives- 100% |   2.5 MiB/s |  66.0 KiB |  00m00s
[12/16] Installing systemd-0:262.2-29.1 100% |  16.5 MiB/s |  11.8 MiB |  00m01s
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
[13/16] Installing dbus-tools-0:1.16.6- 100% |   6.4 MiB/s | 361.1 KiB |  00m00s
[14/16] Installing dbus-0:1.16.6-20.2.o 100% |   9.3 MiB/s | 622.2 KiB |  00m00s
[15/16] Installing dbus-common-0:1.16.6 100% | 296.5 KiB/s |  19.6 KiB |  00m00s
[16/16] Installing python-dbus-python-0 100% |  18.9 KiB/s | 581.5 KiB |  00m31s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-dbus-python
```

Exit: 0.

```text
python-dbus-python-1.5.1-2.1.nor.it20261201off.x86_64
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
mpfr 0:4.2.2-3.98.or.x86_64
p11-kit 0:0.26.5-10.81.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
systemd 0:262.2-29.10.or.x86_64
glib 0:2.90.2-19.4.or.x86_64
libblkid 0:2.42.4-17.11.or.x86_64
dbus-broker 0:37-7.3.or.x86_64
libmount 0:2.42.4-17.11.or.x86_64
gnutls-libs 0:3.8.13-11.57.or.x86_64
tzdata 0:2026f-10.3.or.x86_64
coreutils 0:9.11-13.81.or.x86_64
jitterentropy 0:3.6.3-3.107.or.x86_64
pinentry 0:1.3.2-5.18.or.x86_64
libgomp 0:16.2.0-16.23.or.x86_64
systemd-pam 0:262.2-29.10.or.x86_64
lz4 0:1.10.0-8.77.or.x86_64
nghttp2 0:1.69.0-8.76.or.x86_64
findutils 0:4.10.0-3.108.or.x86_64
libcap-ng 0:0.8.5-4.111.or.x86_64
ca-certificates 0:20251015-3.115.or.x86_64
… 23 output lines omitted here; the complete original log is linked below …
sed 0:4.9-3.115.or.x86_64
gawk 0:5.4.0-7.72.or.x86_64
libarchive 0:3.8.9-9.6.or.x86_64
libsmartcols 0:2.42.4-17.11.or.x86_64
npth 0:1.8-5.3.or.x86_64
popt 0:1.19-5.3.or.x86_64
rpm 0:6.1.0-24.2.or.x86_64
rpm-config-openruyi 0:20251216-43.1.or.noarch
python3-libs 0:3.15.2-18.10.or.x86_64
mpdecimal 0:4.0.1-5.3.or.x86_64
dbus 0:1.16.6-20.2.or.x86_64
dnf5 0:5.4.9.0-15.1.or.x86_64
python3 0:3.15.2-18.10.or.x86_64
systemd-sysusers 0:262.2-29.10.or.x86_64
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
dbus-common 0:1.16.6-20.2.or.noarch
libtasn1 0:4.21.0-6.87.or.x86_64
```

#### smoke-0

```sh
python3 -c 'import dbus; print(dbus.__version__)'
```

Exit: 0.

```text
1.5.1
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/repairs/python-dbus-python/validation/builds/python-dbus-python/x86_64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-dbus-python-1.5.1-2.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |   8.1 MiB/s |  23.8 MiB |  00m03s
Repositories loaded.
Package                     Arch   Version                      Repository        Size
Installing:
 python-dbus-python         x86_64 0:1.5.1-2.1.nor.it20261201on @commandline 910.7 KiB
Installing dependencies:
 audit                      x86_64 0:4.2.1-9.3.or               Base           1.0 MiB
 dbus                       x86_64 0:1.16.6-20.2.or             Base         618.2 KiB
 dbus-broker                x86_64 0:37-7.3.or                  Base         236.8 KiB
 dbus-common                noarch 0:1.16.6-20.2.or             Base          16.0 KiB
 dbus-tools                 x86_64 0:1.16.6-20.2.or             Base         357.5 KiB
 gawk                       x86_64 0:5.4.0-7.72.or              Base           3.2 MiB
 libcap-ng                  x86_64 0:0.8.5-4.111.or             Base          66.4 KiB
 mpfr                       x86_64 0:4.2.2-3.98.or              Base         795.5 KiB
 python-pygobject           x86_64 0:3.56.0-3.30.or             Base           1.3 MiB
 python-unversioned-command noarch 0:3.15.2-18.10.or            Base          23.0   B
 systemd                    x86_64 0:262.2-29.10.or             Base          11.6 MiB
 systemd-pam                x86_64 0:262.2-29.10.or             Base           1.3 MiB
 systemd-shared             x86_64 0:262.2-29.10.or             Base           8.1 MiB
 systemd-sysusers           x86_64 0:262.2-29.10.or             Base          71.7 KiB
 update-alternatives        x86_64 0:1.33-12.18.or              Base          64.5 KiB

Transaction Summary:
… 7 output lines omitted here; the complete original log is linked below …
[ 4/15] python-pygobject-0:3.56.0-3.30. 100% |   1.5 MiB/s | 436.1 KiB |  00m00s
[ 5/15] dbus-broker-0:37-7.3.or.x86_64  100% |   2.4 MiB/s | 121.2 KiB |  00m00s
[ 6/15] dbus-common-0:1.16.6-20.2.or.no 100% | 301.6 KiB/s |  15.1 KiB |  00m00s
[ 7/15] update-alternatives-0:1.33-12.1 100% | 970.6 KiB/s |  38.8 KiB |  00m00s
[ 8/15] libcap-ng-0:0.8.5-4.111.or.x86_ 100% | 594.8 KiB/s |  31.5 KiB |  00m00s
[ 9/15] audit-0:4.2.1-9.3.or.x86_64     100% |   4.7 MiB/s | 387.5 KiB |  00m00s
[10/15] systemd-pam-0:262.2-29.10.or.x8 100% |   5.2 MiB/s | 509.2 KiB |  00m00s
[11/15] gawk-0:5.4.0-7.72.or.x86_64     100% |   7.8 MiB/s |   1.6 MiB |  00m00s
[12/15] systemd-sysusers-0:262.2-29.10. 100% | 752.9 KiB/s |  39.9 KiB |  00m00s
[13/15] mpfr-0:4.2.2-3.98.or.x86_64     100% |   4.7 MiB/s | 388.4 KiB |  00m00s
[14/15] systemd-shared-0:262.2-29.10.or 100% |  12.8 MiB/s |   3.1 MiB |  00m00s
[15/15] systemd-0:262.2-29.10.or.x86_64 100% |   8.3 MiB/s |   3.9 MiB |  00m00s
--------------------------------------------------------------------------------
[15/15] Total                           100% |  12.3 MiB/s |  11.0 MiB |  00m01s
Running transaction
[ 1/18] Verify package files            100% | 197.0   B/s |  16.0   B |  00m00s
[ 2/18] Prepare transaction             100% | 313.0   B/s |  16.0   B |  00m00s
[ 3/18] Installing systemd-shared-0:262 100% | 156.6 MiB/s |   8.1 MiB |  00m00s
[ 4/18] Installing libcap-ng-0:0.8.5-4. 100% |   4.7 MiB/s |  68.1 KiB |  00m00s
[ 5/18] Installing systemd-sysusers-0:2 100% |   5.5 MiB/s |  73.6 KiB |  00m00s
[ 6/18] Installing mpfr-0:4.2.2-3.98.or 100% |  51.9 MiB/s | 796.7 KiB |  00m00s
[ 7/18] Installing gawk-0:5.4.0-7.72.or 100% |  60.7 MiB/s |   3.2 MiB |  00m00s
[ 8/18] Installing audit-0:4.2.1-9.3.or 100% |  24.4 MiB/s |   1.0 MiB |  00m00s
[ 9/18] Installing dbus-broker-0:37-7.3 100% |  21.1 MiB/s | 237.8 KiB |  00m00s
[10/18] Installing systemd-pam-0:262.2- 100% |  76.0 MiB/s |   1.3 MiB |  00m00s
[11/18] Installing update-alternatives- 100% |   2.3 MiB/s |  66.0 KiB |  00m00s
[12/18] Installing systemd-0:262.2-29.1 100% |  18.3 MiB/s |  11.8 MiB |  00m01s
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
[13/18] Installing dbus-tools-0:1.16.6- 100% |  13.6 MiB/s | 361.1 KiB |  00m00s
[14/18] Installing dbus-0:1.16.6-20.2.o 100% |  16.4 MiB/s | 622.2 KiB |  00m00s
[15/18] Installing dbus-common-0:1.16.6 100% | 455.0 KiB/s |  19.6 KiB |  00m00s
[16/18] Installing python-unversioned-c 100% |  41.4 KiB/s | 424.0   B |  00m00s
[17/18] Installing python-pygobject-0:3 100% |  40.1 MiB/s |   1.3 MiB |  00m00s
[18/18] Installing python-dbus-python-0 100% |   2.7 MiB/s | 931.0 KiB |  00m00s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-dbus-python
```

Exit: 0.

```text
python-dbus-python-1.5.1-2.1.nor.it20261201on.x86_64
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
mpfr 0:4.2.2-3.98.or.x86_64
p11-kit 0:0.26.5-10.81.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
systemd 0:262.2-29.10.or.x86_64
glib 0:2.90.2-19.4.or.x86_64
libblkid 0:2.42.4-17.11.or.x86_64
dbus-broker 0:37-7.3.or.x86_64
libmount 0:2.42.4-17.11.or.x86_64
gnutls-libs 0:3.8.13-11.57.or.x86_64
tzdata 0:2026f-10.3.or.x86_64
coreutils 0:9.11-13.81.or.x86_64
jitterentropy 0:3.6.3-3.107.or.x86_64
pinentry 0:1.3.2-5.18.or.x86_64
libgomp 0:16.2.0-16.23.or.x86_64
systemd-pam 0:262.2-29.10.or.x86_64
lz4 0:1.10.0-8.77.or.x86_64
nghttp2 0:1.69.0-8.76.or.x86_64
findutils 0:4.10.0-3.108.or.x86_64
libcap-ng 0:0.8.5-4.111.or.x86_64
ca-certificates 0:20251015-3.115.or.x86_64
… 25 output lines omitted here; the complete original log is linked below …
sed 0:4.9-3.115.or.x86_64
gawk 0:5.4.0-7.72.or.x86_64
libarchive 0:3.8.9-9.6.or.x86_64
libsmartcols 0:2.42.4-17.11.or.x86_64
npth 0:1.8-5.3.or.x86_64
popt 0:1.19-5.3.or.x86_64
rpm 0:6.1.0-24.2.or.x86_64
rpm-config-openruyi 0:20251216-43.1.or.noarch
python3-libs 0:3.15.2-18.10.or.x86_64
mpdecimal 0:4.0.1-5.3.or.x86_64
dbus 0:1.16.6-20.2.or.x86_64
dnf5 0:5.4.9.0-15.1.or.x86_64
python3 0:3.15.2-18.10.or.x86_64
systemd-sysusers 0:262.2-29.10.or.x86_64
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
dbus-common 0:1.16.6-20.2.or.noarch
libtasn1 0:4.21.0-6.87.or.x86_64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/cross-test-client.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/cross-test-server.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/crosstest.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/dbus_test_utils.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-client.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-exception-py3.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-p2p.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-service.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-signals.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-standalone.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-unusable-main-loop.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/wait-for-name.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-client.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-server.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/crosstest.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/dbus_py_test.cpython-315-x86_64-linux-gnu.so /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/dbus_test_utils.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/run-test.sh /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/services/TestSuitePythonService.service /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-exception-py3.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-import-repeatedly-3.15 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-standalone.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-unusable-main-loop.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/wait-for-name.py /usr/share/installed-tests/dbus-python/run-test.sh.test /usr/share/installed-tests/dbus-python/test-client.py.test /usr/share/installed-tests/dbus-python/test-exception-py3.py.test /usr/share/installed-tests/dbus-python/test-import-repeatedly.test /usr/share/installed-tests/dbus-python/test-p2p.py.test /usr/share/installed-tests/dbus-python/test-signals.py.test /usr/share/installed-tests/dbus-python/test-standalone.py.test /usr/share/installed-tests/dbus-python/test-unusable-main-loop.py.test
```

Exit: 0.

```text
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
```

#### rpm-verify

```sh
rpm -V python-dbus-python
```

Exit: 0.

```text

```

#### smoke-0

```sh
python3 -c 'import dbus; print(dbus.__version__)'
```

Exit: 0.

```text
1.5.1
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/cross-test-client.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/cross-test-server.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/crosstest.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/dbus_test_utils.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-client.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-exception-py3.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-p2p.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-service.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-signals.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-standalone.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-unusable-main-loop.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/wait-for-name.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-client.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-server.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/crosstest.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/dbus_py_test.cpython-315-x86_64-linux-gnu.so /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/dbus_test_utils.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/run-test.sh /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/services/TestSuitePythonService.service /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-exception-py3.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-import-repeatedly-3.15 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-standalone.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-unusable-main-loop.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/wait-for-name.py /usr/share/installed-tests/dbus-python/run-test.sh.test /usr/share/installed-tests/dbus-python/test-client.py.test /usr/share/installed-tests/dbus-python/test-exception-py3.py.test /usr/share/installed-tests/dbus-python/test-import-repeatedly.test /usr/share/installed-tests/dbus-python/test-p2p.py.test /usr/share/installed-tests/dbus-python/test-signals.py.test /usr/share/installed-tests/dbus-python/test-standalone.py.test /usr/share/installed-tests/dbus-python/test-unusable-main-loop.py.test
```

Exit: 0.

```text
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
```

#### inventory-rpm-integrity

```sh
rpm -V python-dbus-python
```

Exit: 0.

```text

```

#### entry-00000

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/run-test.sh
```

Exit: 0.

```text
# DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests
# DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests
# PYTHONPATH=
# PYTHON=/usr/bin/python3
# running cross-test (for better diagnostics use mjj29's dbus-test)
dbus-daemon[56]: [session uid=2000 pid=56 pidfd=5] Connection :1.0 (uid=2000 pid=60 comm="dbus-monitor" label="unconfined_u:unconfined_r:spc_t:s0") became a monitor.
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-server.py:35: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
INFO:cross-test-server:running...
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-client.py:38: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
INFO:cross-test-client:running...
… 174 output lines omitted here; the complete original log is linked below …
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDouble ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityByteArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityByteArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityBoolArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityBoolArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDoubleArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDoubleArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityStringArray ok
#    org.freedesktop.DBus.Binding.Tests.Sum ok
#    org.freedesktop.DBus.Binding.Tests.Sum ok
#    org.freedesktop.DBus.Binding.Tests.InvertMapping ok
#    org.freedesktop.DBus.Binding.Tests.DeStruct ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Trigger ok
#    org.freedesktop.DBus.Binding.TestSignals.Trigger ok
#    org.freedesktop.DBus.Binding.Tests.Exit ok
# ==== end ====
1..5
```

#### entry-00001

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py
```

Exit: 0.

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py:38: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
dbus-daemon[77]: [session uid=2000 pid=77 pidfd=5] Activating service name='org.freedesktop.DBus.TestSuitePythonService' requested by ':1.0' (uid=2000 pid=78 comm="/usr/bin/python3 /usr/lib64/python3.15/site-packag" label="unconfined_u:unconfined_r:spc_t:s0")
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:50: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:116: DeprecationWarning: dbus.service.signal::path_keyword has been deprecated since dbus-python 0.82.0, and will not work on objects that support multiple object paths
  @dbus.service.signal(IFACE, signature='ss', path_keyword='path')
INFO:test-service:entering main
INFO:test-service:getting session bus
INFO:test-service:getting bus name org.freedesktop.DBus.TestSuitePythonService
dbus-daemon[77]: [session uid=2000 pid=77 pidfd=5] Successfully activated service 'org.freedesktop.DBus.TestSuitePythonService'
INFO:test-service:making TestObject
… 10 output lines omitted here; the complete original log is linked below …
....ERROR:dbus.service:Unable to append (('', ''),) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append (('', '', ''),) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append ([],) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append ({},) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append (['', ''],) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append (['', '', ''],) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
INFO:test-service:Emitting SignalOneString with ('',)
… 12 output lines omitted here; the complete original log is linked below …
INFO:test-service:SignalOneString(['', '', ''])
ERROR:dbus.service:Unable to append () to message with signature ss: <class 'TypeError'>: More items found in D-Bus signature than in Python arguments
ERROR:dbus.service:Unable to append ('', '', '') to message with signature ss: <class 'TypeError'>: Fewer items found in D-Bus signature than in Python arguments
ERROR:dbus.service:Unable to append () to message with signature ss: <class 'TypeError'>: More items found in D-Bus signature than in Python arguments
ERROR:dbus.service:Unable to append ('', '', '') to message with signature ss: <class 'TypeError'>: Fewer items found in D-Bus signature than in Python arguments
INFO:test-service:Emitting SignalTwoStrings with ('',)
… 8 output lines omitted here; the complete original log is linked below …
INFO:test-service:ReturnStruct(dbus.UInt32(0)) -> ''
ERROR:dbus.service:Unable to append ('',) to message with signature (ss): <class 'TypeError'>: More items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(1)) -> ('', '')
INFO:test-service:ReturnStruct(dbus.UInt32(2)) -> ('', '', '')
ERROR:dbus.service:Unable to append (('', '', ''),) to message with signature (ss): <class 'TypeError'>: Fewer items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(3)) -> []
ERROR:dbus.service:Unable to append ([],) to message with signature (ss): <class 'TypeError'>: More items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(4)) -> {}
ERROR:dbus.service:Unable to append ({},) to message with signature (ss): <class 'TypeError'>: More items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(5)) -> ['', '']
INFO:test-service:ReturnStruct(dbus.UInt32(6)) -> ['', '', '']
ERROR:dbus.service:Unable to append (['', '', ''],) to message with signature (ss): <class 'TypeError'>: Fewer items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:Emitting SignalStruct with ('',)
… 19 output lines omitted here; the complete original log is linked below …
INFO:test-service:Emitting SignalArray with (['', '', ''],)
ERROR:dbus.service:Unable to append (('', ''),) to message with signature a{ss}: <class 'TypeError'>: tuple indices must be integers or slices, not str
ERROR:dbus.service:Unable to append (('', '', ''),) to message with signature a{ss}: <class 'TypeError'>: tuple indices must be integers or slices, not str
ERROR:dbus.service:Unable to append (['', ''],) to message with signature a{ss}: <class 'TypeError'>: list indices must be integers or slices, not str
ERROR:dbus.service:Unable to append (['', '', ''],) to message with signature a{ss}: <class 'TypeError'>: list indices must be integers or slices, not str
INFO:test-service:Emitting SignalDict with ('',)
… 12 output lines omitted here; the complete original log is linked below …
OK
1..1

… 35 output lines omitted here; the complete original log is linked below …
calling AsynchronousMethod with True True ('a', 1, False, [1, 2], {1: 2})
Expected failure: <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.RuntimeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py", line 298, in AsynchronousMethod
… 4 output lines omitted here; the complete original log is linked below …
calling AsynchronousMethod with False True ('a', 1, False, [1, 2], {1: 2})
Expected failure: <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.RuntimeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py", line 298, in AsynchronousMethod
… 163 output lines omitted here; the complete original log is linked below …
    </method>
    <method name="RaiseDBusExceptionNoTraceback">
    </method>
    <method name="RaiseDBusExceptionWithTraceback">
    </method>
… 55 output lines omitted here; the complete original log is linked below …
ReturnOneString('') returned dbus.String('')
ReturnOneString(('', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString([]) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString({}) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString(['', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 17 output lines omitted here; the complete original log is linked below …
Trying correct behaviour of ReturnTwoStrings
ReturnTwoStrings('') raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 7 output lines omitted here; the complete original log is linked below …
ReturnTwoStrings(('', '')) returned (dbus.String(''), dbus.String(''))
ReturnTwoStrings(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnTwoStrings([]) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnTwoStrings({}) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 740, in _message_cb
… 4 output lines omitted here; the complete original log is linked below …
ReturnTwoStrings(['', '']) returned (dbus.String(''), dbus.String(''))
ReturnTwoStrings(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 17 output lines omitted here; the complete original log is linked below …
Trying correct behaviour of ReturnStruct
ReturnStruct('') raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 7 output lines omitted here; the complete original log is linked below …
ReturnStruct(('', '')) returned dbus.Struct((dbus.String(''), dbus.String('')), signature=None)
ReturnStruct(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnStruct([]) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnStruct({}) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 7 output lines omitted here; the complete original log is linked below …
ReturnStruct(['', '']) returned dbus.Struct((dbus.String(''), dbus.String('')), signature=None)
ReturnStruct(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 36 output lines omitted here; the complete original log is linked below …
ReturnDict('') returned dbus.Dictionary({}, signature=dbus.Signature('ss'))
ReturnDict(('', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: tuple indices must be integers or slices, not str

ReturnDict(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: tuple indices must be integers or slices, not str

ReturnDict([]) returned dbus.Dictionary({}, signature=dbus.Signature('ss'))
ReturnDict({}) returned dbus.Dictionary({}, signature=dbus.Signature('ss'))
ReturnDict(['', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: list indices must be integers or slices, not str

ReturnDict(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: list indices must be integers or slices, not str


Trying correct emission of SignalDict
EmitSignal(SignalDict, '') appeared to succeed
EmitSignal(SignalDict, ('', '')) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalDict, ('', '', '')) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalDict, []) appeared to succeed
EmitSignal(SignalDict, {}) appeared to succeed
EmitSignal(SignalDict, ['', '']) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalDict, ['', '', '']) raised <class 'dbus.exceptions.DBusException'>

ok 1 - <unittest.runner.TextTestResult run=39 errors=0 failures=0> (tap module not available)
```

#### entry-00002

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-exception-py3.py
```

Exit: 0.

```text
..
----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=2 errors=0 failures=0> (tap module not available)
```

#### entry-00003

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-import-repeatedly-3.15
```

Exit: 0.

```text
1..1
ok 1 # SKIP https://gitlab.freedesktop.org/dbus/dbus-python/-/issues/55
```

#### entry-00004

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py
```

Exit: 0.

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py:35: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
dbus-daemon[91]: [session uid=2000 pid=91 pidfd=5] Activating service name='org.freedesktop.DBus.TestSuitePythonService' requested by ':1.0' (uid=2000 pid=92 comm="/usr/bin/python3 /usr/lib64/python3.15/site-packag" label="unconfined_u:unconfined_r:spc_t:s0")
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:50: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:116: DeprecationWarning: dbus.service.signal::path_keyword has been deprecated since dbus-python 0.82.0, and will not work on objects that support multiple object paths
  @dbus.service.signal(IFACE, signature='ss', path_keyword='path')
INFO:test-service:entering main
INFO:test-service:getting session bus
INFO:test-service:getting bus name org.freedesktop.DBus.TestSuitePythonService
dbus-daemon[91]: [session uid=2000 pid=91 pidfd=5] Successfully activated service 'org.freedesktop.DBus.TestSuitePythonService'
INFO:test-service:making TestObject
INFO:test-service:making TestGObject
INFO:test-service:making Fallback
INFO:test-service:creating mainloop
INFO:test-service:running
....
----------------------------------------------------------------------
Ran 4 tests in 0.236s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=4 errors=0 failures=0> (tap module not available)
```

#### entry-00005

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py
```

Exit: 0.

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py:36: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
INFO:test-signals:dbus found at '/usr/lib64/python3.15/site-packages/dbus/__init__.py'
INFO:test-signals:_dbus_bindings found at '/usr/lib64/python3.15/site-packages/_dbus_bindings.cpython-315-x86_64-linux-gnu.so'
INFO:test-signals:Starting unit test
INFO:test-signals:setUp()
dbus-daemon[96]: [session uid=2000 pid=96 pidfd=5] Activating service name='org.freedesktop.DBus.TestSuitePythonService' requested by ':1.0' (uid=2000 pid=97 comm="/usr/bin/python3 /usr/lib64/python3.15/site-packag" label="unconfined_u:unconfined_r:spc_t:s0")
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:50: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:116: DeprecationWarning: dbus.service.signal::path_keyword has been deprecated since dbus-python 0.82.0, and will not work on objects that support multiple object paths
  @dbus.service.signal(IFACE, signature='ss', path_keyword='path')
INFO:test-service:entering main
… 100 output lines omitted here; the complete original log is linked below …
  GLib.source_remove(source_id)
.INFO:test-signals:setUp()
INFO:test-signals:Testing Signal
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for Signal: current state Signal
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing SignalAgain
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for SignalAgain: current state SignalAgain
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing SignalAgain
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for SignalAgain: current state SignalAgain
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing Signal
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for Signal: current state Signal
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.
----------------------------------------------------------------------
Ran 10 tests in 4.312s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=10 errors=0 failures=0> (tap module not available)
```

#### entry-00006

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-standalone.py
```

Exit: 0.

```text
INFO:test-standalone:dbus found at '/usr/lib64/python3.15/site-packages/dbus/__init__.py'
INFO:test-standalone:_dbus_bindings found at '/usr/lib64/python3.15/site-packages/_dbus_bindings.cpython-315-x86_64-linux-gnu.so'
....................................................
----------------------------------------------------------------------
Ran 52 tests in 0.019s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=52 errors=0 failures=0> (tap module not available)
```

#### entry-00007

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-unusable-main-loop.py
```

Exit: 0.

```text
.
----------------------------------------------------------------------
Ran 1 test in 0.003s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=1 errors=0 failures=0> (tap module not available)
```

</details>

**Recorded OBS failed:** Version 1.5.1 installs test helpers beneath Python sitearch/dbus/installed-tests/test, while the conditional %files list still requires /usr/libexec/installed-tests/dbus-python. Both ON builds fail RPM file-list processing.

```text
[   20s] ++ jobs -p
[   20s] + exit 0
[   20s] Processing files: python-dbus-python-1.5.1-1.1.nor.it20261201on.x86_64
[   20s] error: Directory not found: /home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build/BUILDROOT/usr/libexec/installed-tests
[   20s] error: Directory not found: /home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build/BUILDROOT/usr/libexec/installed-tests/dbus-python
[   20s] Executing(%doc): /usr/bin/bash -e /var/tmp/rpm-tmp.4GTzB1
[   20s] + umask 022
[   20s] + cd /home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build
[   20s] + cd python-dbus-python-1.5.1
[   20s] + DOCDIR=/home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build/BUILDROOT/usr/share/doc/python-dbus-python
[   20s] + exit 0
[   20s] Processing files: python-dbus-python-1.5.1-1.1.nor.it20261201on.x86_64
[   20s] error: Directory not found: /home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build/BUILDROOT/usr/libexec/installed-tests
[   20s] error: Directory not found: /home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build/BUILDROOT/usr/libexec/installed-tests/dbus-python
[   20s] Executing(%doc): /usr/bin/bash -e /var/tmp/rpm-tmp.4GTzB1
[   20s] + umask 022
[   20s] + cd /home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build
[   20s] + cd python-dbus-python-1.5.1
[   20s] + DOCDIR=/home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build/BUILDROOT/usr/share/doc/python-dbus-python
[   20s] + export LC_ALL=C.UTF-8
```

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/build-failures/python-dbus-python/x86_64/ON/diagnosis.json).

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/repairs/python-dbus-python/validation/builds/python-dbus-python/x86_64-tests-on/manifest.json).

## tests ON — skipped, prerequisite-limited and failed entries

<details open>
<summary>/usr/share/installed-tests/dbus-python/test-import-repeatedly.test — Passed with upstream skips (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-import-repeatedly-3.15
```

Exit: 0.

**Output:**

```text
1..1
ok 1 # SKIP https://gitlab.freedesktop.org/dbus/dbus-python/-/issues/55
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

## tests ON — passed entries

<details>
<summary>/usr/share/installed-tests/dbus-python/run-test.sh.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/run-test.sh
```

Exit: 0.

**Output:**

```text
# DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests
# DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests
# PYTHONPATH=
# PYTHON=/usr/bin/python3
# running cross-test (for better diagnostics use mjj29's dbus-test)
dbus-daemon[56]: [session uid=2000 pid=56 pidfd=5] Connection :1.0 (uid=2000 pid=60 comm="dbus-monitor" label="unconfined_u:unconfined_r:spc_t:s0") became a monitor.
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-server.py:35: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
INFO:cross-test-server:running...
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-client.py:38: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
INFO:cross-test-client:running...
… 174 output lines omitted here; the complete original log is linked below …
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDouble ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityByteArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityByteArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityBoolArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityBoolArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDoubleArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDoubleArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityStringArray ok
#    org.freedesktop.DBus.Binding.Tests.Sum ok
#    org.freedesktop.DBus.Binding.Tests.Sum ok
#    org.freedesktop.DBus.Binding.Tests.InvertMapping ok
#    org.freedesktop.DBus.Binding.Tests.DeStruct ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Trigger ok
#    org.freedesktop.DBus.Binding.TestSignals.Trigger ok
#    org.freedesktop.DBus.Binding.Tests.Exit ok
# ==== end ====
1..5
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/dbus-python/test-client.py.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py
```

Exit: 0.

**Output:**

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py:38: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
dbus-daemon[77]: [session uid=2000 pid=77 pidfd=5] Activating service name='org.freedesktop.DBus.TestSuitePythonService' requested by ':1.0' (uid=2000 pid=78 comm="/usr/bin/python3 /usr/lib64/python3.15/site-packag" label="unconfined_u:unconfined_r:spc_t:s0")
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:50: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:116: DeprecationWarning: dbus.service.signal::path_keyword has been deprecated since dbus-python 0.82.0, and will not work on objects that support multiple object paths
  @dbus.service.signal(IFACE, signature='ss', path_keyword='path')
INFO:test-service:entering main
INFO:test-service:getting session bus
INFO:test-service:getting bus name org.freedesktop.DBus.TestSuitePythonService
dbus-daemon[77]: [session uid=2000 pid=77 pidfd=5] Successfully activated service 'org.freedesktop.DBus.TestSuitePythonService'
INFO:test-service:making TestObject
… 10 output lines omitted here; the complete original log is linked below …
....ERROR:dbus.service:Unable to append (('', ''),) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append (('', '', ''),) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append ([],) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append ({},) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append (['', ''],) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append (['', '', ''],) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
INFO:test-service:Emitting SignalOneString with ('',)
… 12 output lines omitted here; the complete original log is linked below …
INFO:test-service:SignalOneString(['', '', ''])
ERROR:dbus.service:Unable to append () to message with signature ss: <class 'TypeError'>: More items found in D-Bus signature than in Python arguments
ERROR:dbus.service:Unable to append ('', '', '') to message with signature ss: <class 'TypeError'>: Fewer items found in D-Bus signature than in Python arguments
ERROR:dbus.service:Unable to append () to message with signature ss: <class 'TypeError'>: More items found in D-Bus signature than in Python arguments
ERROR:dbus.service:Unable to append ('', '', '') to message with signature ss: <class 'TypeError'>: Fewer items found in D-Bus signature than in Python arguments
INFO:test-service:Emitting SignalTwoStrings with ('',)
… 8 output lines omitted here; the complete original log is linked below …
INFO:test-service:ReturnStruct(dbus.UInt32(0)) -> ''
ERROR:dbus.service:Unable to append ('',) to message with signature (ss): <class 'TypeError'>: More items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(1)) -> ('', '')
INFO:test-service:ReturnStruct(dbus.UInt32(2)) -> ('', '', '')
ERROR:dbus.service:Unable to append (('', '', ''),) to message with signature (ss): <class 'TypeError'>: Fewer items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(3)) -> []
ERROR:dbus.service:Unable to append ([],) to message with signature (ss): <class 'TypeError'>: More items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(4)) -> {}
ERROR:dbus.service:Unable to append ({},) to message with signature (ss): <class 'TypeError'>: More items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(5)) -> ['', '']
INFO:test-service:ReturnStruct(dbus.UInt32(6)) -> ['', '', '']
ERROR:dbus.service:Unable to append (['', '', ''],) to message with signature (ss): <class 'TypeError'>: Fewer items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:Emitting SignalStruct with ('',)
… 19 output lines omitted here; the complete original log is linked below …
INFO:test-service:Emitting SignalArray with (['', '', ''],)
ERROR:dbus.service:Unable to append (('', ''),) to message with signature a{ss}: <class 'TypeError'>: tuple indices must be integers or slices, not str
ERROR:dbus.service:Unable to append (('', '', ''),) to message with signature a{ss}: <class 'TypeError'>: tuple indices must be integers or slices, not str
ERROR:dbus.service:Unable to append (['', ''],) to message with signature a{ss}: <class 'TypeError'>: list indices must be integers or slices, not str
ERROR:dbus.service:Unable to append (['', '', ''],) to message with signature a{ss}: <class 'TypeError'>: list indices must be integers or slices, not str
INFO:test-service:Emitting SignalDict with ('',)
… 12 output lines omitted here; the complete original log is linked below …
OK
1..1

… 35 output lines omitted here; the complete original log is linked below …
calling AsynchronousMethod with True True ('a', 1, False, [1, 2], {1: 2})
Expected failure: <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.RuntimeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py", line 298, in AsynchronousMethod
… 4 output lines omitted here; the complete original log is linked below …
calling AsynchronousMethod with False True ('a', 1, False, [1, 2], {1: 2})
Expected failure: <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.RuntimeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py", line 298, in AsynchronousMethod
… 163 output lines omitted here; the complete original log is linked below …
    </method>
    <method name="RaiseDBusExceptionNoTraceback">
    </method>
    <method name="RaiseDBusExceptionWithTraceback">
    </method>
… 55 output lines omitted here; the complete original log is linked below …
ReturnOneString('') returned dbus.String('')
ReturnOneString(('', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString([]) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString({}) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString(['', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 17 output lines omitted here; the complete original log is linked below …
Trying correct behaviour of ReturnTwoStrings
ReturnTwoStrings('') raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 7 output lines omitted here; the complete original log is linked below …
ReturnTwoStrings(('', '')) returned (dbus.String(''), dbus.String(''))
ReturnTwoStrings(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnTwoStrings([]) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnTwoStrings({}) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 740, in _message_cb
… 4 output lines omitted here; the complete original log is linked below …
ReturnTwoStrings(['', '']) returned (dbus.String(''), dbus.String(''))
ReturnTwoStrings(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 17 output lines omitted here; the complete original log is linked below …
Trying correct behaviour of ReturnStruct
ReturnStruct('') raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 7 output lines omitted here; the complete original log is linked below …
ReturnStruct(('', '')) returned dbus.Struct((dbus.String(''), dbus.String('')), signature=None)
ReturnStruct(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnStruct([]) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnStruct({}) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 7 output lines omitted here; the complete original log is linked below …
ReturnStruct(['', '']) returned dbus.Struct((dbus.String(''), dbus.String('')), signature=None)
ReturnStruct(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 36 output lines omitted here; the complete original log is linked below …
ReturnDict('') returned dbus.Dictionary({}, signature=dbus.Signature('ss'))
ReturnDict(('', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: tuple indices must be integers or slices, not str

ReturnDict(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: tuple indices must be integers or slices, not str

ReturnDict([]) returned dbus.Dictionary({}, signature=dbus.Signature('ss'))
ReturnDict({}) returned dbus.Dictionary({}, signature=dbus.Signature('ss'))
ReturnDict(['', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: list indices must be integers or slices, not str

ReturnDict(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: list indices must be integers or slices, not str


Trying correct emission of SignalDict
EmitSignal(SignalDict, '') appeared to succeed
EmitSignal(SignalDict, ('', '')) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalDict, ('', '', '')) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalDict, []) appeared to succeed
EmitSignal(SignalDict, {}) appeared to succeed
EmitSignal(SignalDict, ['', '']) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalDict, ['', '', '']) raised <class 'dbus.exceptions.DBusException'>

ok 1 - <unittest.runner.TextTestResult run=39 errors=0 failures=0> (tap module not available)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/dbus-python/test-exception-py3.py.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-exception-py3.py
```

Exit: 0.

**Output:**

```text
..
----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=2 errors=0 failures=0> (tap module not available)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/dbus-python/test-p2p.py.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py
```

Exit: 0.

**Output:**

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py:35: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
dbus-daemon[91]: [session uid=2000 pid=91 pidfd=5] Activating service name='org.freedesktop.DBus.TestSuitePythonService' requested by ':1.0' (uid=2000 pid=92 comm="/usr/bin/python3 /usr/lib64/python3.15/site-packag" label="unconfined_u:unconfined_r:spc_t:s0")
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:50: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:116: DeprecationWarning: dbus.service.signal::path_keyword has been deprecated since dbus-python 0.82.0, and will not work on objects that support multiple object paths
  @dbus.service.signal(IFACE, signature='ss', path_keyword='path')
INFO:test-service:entering main
INFO:test-service:getting session bus
INFO:test-service:getting bus name org.freedesktop.DBus.TestSuitePythonService
dbus-daemon[91]: [session uid=2000 pid=91 pidfd=5] Successfully activated service 'org.freedesktop.DBus.TestSuitePythonService'
INFO:test-service:making TestObject
INFO:test-service:making TestGObject
INFO:test-service:making Fallback
INFO:test-service:creating mainloop
INFO:test-service:running
....
----------------------------------------------------------------------
Ran 4 tests in 0.236s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=4 errors=0 failures=0> (tap module not available)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/dbus-python/test-signals.py.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py
```

Exit: 0.

**Output:**

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py:36: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
INFO:test-signals:dbus found at '/usr/lib64/python3.15/site-packages/dbus/__init__.py'
INFO:test-signals:_dbus_bindings found at '/usr/lib64/python3.15/site-packages/_dbus_bindings.cpython-315-x86_64-linux-gnu.so'
INFO:test-signals:Starting unit test
INFO:test-signals:setUp()
dbus-daemon[96]: [session uid=2000 pid=96 pidfd=5] Activating service name='org.freedesktop.DBus.TestSuitePythonService' requested by ':1.0' (uid=2000 pid=97 comm="/usr/bin/python3 /usr/lib64/python3.15/site-packag" label="unconfined_u:unconfined_r:spc_t:s0")
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:50: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:116: DeprecationWarning: dbus.service.signal::path_keyword has been deprecated since dbus-python 0.82.0, and will not work on objects that support multiple object paths
  @dbus.service.signal(IFACE, signature='ss', path_keyword='path')
INFO:test-service:entering main
… 100 output lines omitted here; the complete original log is linked below …
  GLib.source_remove(source_id)
.INFO:test-signals:setUp()
INFO:test-signals:Testing Signal
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for Signal: current state Signal
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing SignalAgain
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for SignalAgain: current state SignalAgain
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing SignalAgain
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for SignalAgain: current state SignalAgain
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing Signal
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for Signal: current state Signal
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.
----------------------------------------------------------------------
Ran 10 tests in 4.312s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=10 errors=0 failures=0> (tap module not available)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/dbus-python/test-standalone.py.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-standalone.py
```

Exit: 0.

**Output:**

```text
INFO:test-standalone:dbus found at '/usr/lib64/python3.15/site-packages/dbus/__init__.py'
INFO:test-standalone:_dbus_bindings found at '/usr/lib64/python3.15/site-packages/_dbus_bindings.cpython-315-x86_64-linux-gnu.so'
....................................................
----------------------------------------------------------------------
Ran 52 tests in 0.019s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=52 errors=0 failures=0> (tap module not available)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/dbus-python/test-unusable-main-loop.py.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-unusable-main-loop.py
```

Exit: 0.

**Output:**

```text
.
----------------------------------------------------------------------
Ran 1 test in 0.003s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=1 errors=0 failures=0> (tap module not available)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

