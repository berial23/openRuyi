# upower — x86_64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 1 | 1 | 0 |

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/upower-1.91.5-1.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.1 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package                       Arch   Version                        Repository        Size
Installing:
 upower                       x86_64 0:1.91.5-1.1.nor.it20261201off @commandline 442.0 KiB
Installing dependencies:
 audit                        x86_64 0:4.2.1-9.3.or                 Base           1.0 MiB
 authselect                   x86_64 0:1.6.1-13.12.or               Base         226.4 KiB
 cracklib                     x86_64 0:2.10.3-5.3.or                Base           9.0 MiB
 duktape                      x86_64 0:2.7.0-6.3.or                 Base         564.8 KiB
 gawk                         x86_64 0:5.4.0-7.72.or                Base           3.2 MiB
 gzip                         x86_64 0:1.14-4.112.or                Base         376.8 KiB
 libgudev                     x86_64 0:238-6.3.or                   Base          86.2 KiB
 libpwquality                 x86_64 0:1.4.5-10.84.or               Base         110.2 KiB
 libudev-zero                 x86_64 0:1.0.5-5.3.or                 Base          42.8 KiB
 libxcrypt                    x86_64 0:4.5.2-7.24.or                Base         279.2 KiB
 mpfr                         x86_64 0:4.2.2-3.98.or                Base         795.5 KiB
 openruyi-authselect-profiles noarch 0:1.6.1-13.12.or               Base           2.7 KiB
 pam                          x86_64 0:1.7.1-11.89.or               Base           1.1 MiB
 polkit                       x86_64 0:126-8.3.or                   Base         499.3 KiB
 systemd-pam                  x86_64 0:262.2-29.10.or               Base           1.3 MiB

Transaction Summary:
 Installing:        16 packages

Total size of inbound packages is 9 MiB. Need to download 8 MiB.
After this operation, 19 MiB extra will be used (install 19 MiB, remove 0 B).
[ 1/15] libgudev-0:238-6.3.or.x86_64    100% | 219.3 KiB/s |  37.1 KiB |  00m00s
[ 2/15] duktape-0:2.7.0-6.3.or.x86_64   100% | 793.0 KiB/s | 165.7 KiB |  00m00s
[ 3/15] polkit-0:126-8.3.or.x86_64      100% | 800.1 KiB/s | 176.0 KiB |  00m00s
[ 4/15] audit-0:4.2.1-9.3.or.x86_64     100% |   4.8 MiB/s | 387.5 KiB |  00m00s
[ 5/15] libxcrypt-0:4.5.2-7.24.or.x86_6 100% |   1.8 MiB/s | 133.6 KiB |  00m00s
[ 6/15] openruyi-authselect-profiles-0: 100% | 284.6 KiB/s |  10.5 KiB |  00m00s
[ 7/15] authselect-0:1.6.1-13.12.or.x86 100% |   2.2 MiB/s |  87.8 KiB |  00m00s
[ 8/15] libpwquality-0:1.4.5-10.84.or.x 100% |   1.2 MiB/s |  54.2 KiB |  00m00s
[ 9/15] gawk-0:5.4.0-7.72.or.x86_64     100% |  10.5 MiB/s |   1.6 MiB |  00m00s
[10/15] systemd-pam-0:262.2-29.10.or.x8 100% |   8.3 MiB/s | 509.2 KiB |  00m00s
[11/15] mpfr-0:4.2.2-3.98.or.x86_64     100% |   7.3 MiB/s | 388.4 KiB |  00m00s
[12/15] gzip-0:1.14-4.112.or.x86_64     100% |   3.4 MiB/s | 185.4 KiB |  00m00s
[13/15] pam-0:1.7.1-11.89.or.x86_64     100% | 686.9 KiB/s | 300.2 KiB |  00m00s
[14/15] libudev-zero-0:1.0.5-5.3.or.x86 100% | 547.0 KiB/s |  25.2 KiB |  00m00s
[15/15] cracklib-0:2.10.3-5.3.or.x86_64 100% |  15.5 MiB/s |   4.4 MiB |  00m00s
--------------------------------------------------------------------------------
[15/15] Total                           100% |   9.8 MiB/s |   8.3 MiB |  00m01s
Running transaction
[ 1/18] Verify package files            100% | 285.0   B/s |  16.0   B |  00m00s
[ 2/18] Prepare transaction             100% | 533.0   B/s |  16.0   B |  00m00s
[ 3/18] Installing libudev-zero-0:1.0.5 100% |   3.9 MiB/s |  44.1 KiB |  00m00s
[ 4/18] Installing libgudev-0:238-6.3.o 100% |   7.8 MiB/s |  87.7 KiB |  00m00s
[ 5/18] Installing gzip-0:1.14-4.112.or 100% |  21.9 MiB/s | 382.0 KiB |  00m00s
[ 6/18] Installing cracklib-0:2.10.3-5. 100% | 191.9 MiB/s |   9.0 MiB |  00m00s
[ 7/18] Installing mpfr-0:4.2.2-3.98.or 100% |  55.6 MiB/s | 796.7 KiB |  00m00s
[ 8/18] Installing gawk-0:5.4.0-7.72.or 100% |  82.6 MiB/s |   3.2 MiB |  00m00s
[ 9/18] Installing audit-0:4.2.1-9.3.or 100% |  26.2 MiB/s |   1.0 MiB |  00m00s
[10/18] Installing authselect-0:1.6.1-1 100% |   2.6 MiB/s | 234.4 KiB |  00m00s
[11/18] Installing systemd-pam-0:262.2- 100% |  80.8 MiB/s |   1.3 MiB |  00m00s
[12/18] Installing libxcrypt-0:4.5.2-7. 100% |  18.3 MiB/s | 281.2 KiB |  00m00s
[13/18] Installing pam-0:1.7.1-11.89.or 100% |  22.7 MiB/s |   1.1 MiB |  00m00s
[14/18] Installing libpwquality-0:1.4.5 100% |   8.0 MiB/s | 114.3 KiB |  00m00s
[15/18] Installing openruyi-authselect- 100% | 466.8 KiB/s |   4.7 KiB |  00m00s
[16/18] Installing duktape-0:2.7.0-6.3. 100% |  10.6 MiB/s | 566.7 KiB |  00m00s
>>> Running %pre scriptlet: polkit-0:126-8.3.or.x86_64
>>> Finished %pre scriptlet: polkit-0:126-8.3.or.x86_64
>>> Scriptlet output:
>>> /var/tmp/rpm-tmp.3RPqSZ: line 3: systemd-sysusers: command not found
>>> 
[17/18] Installing polkit-0:126-8.3.or. 100% |  12.4 MiB/s | 507.2 KiB |  00m00s
>>> [RPM] group polkitd does not exist - using root
[18/18] Installing upower-0:1.91.5-1.1. 100% |   1.8 MiB/s | 447.6 KiB |  00m00s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' upower
```

Exit: 0.

```text
upower-1.91.5-1.1.nor.it20261201off.x86_64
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
… 25 output lines omitted here; the complete original log is linked below …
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
libudev-zero 0:1.0.5-5.3.or.x86_64
libgudev 0:238-6.3.or.x86_64
gzip 0:1.14-4.112.or.x86_64
cracklib 0:2.10.3-5.3.or.x86_64
mpfr 0:4.2.2-3.98.or.x86_64
gawk 0:5.4.0-7.72.or.x86_64
audit 0:4.2.1-9.3.or.x86_64
authselect 0:1.6.1-13.12.or.x86_64
systemd-pam 0:262.2-29.10.or.x86_64
libxcrypt 0:4.5.2-7.24.or.x86_64
pam 0:1.7.1-11.89.or.x86_64
libpwquality 0:1.4.5-10.84.or.x86_64
openruyi-authselect-profiles 0:1.6.1-13.12.or.noarch
duktape 0:2.7.0-6.3.or.x86_64
polkit 0:126-8.3.or.x86_64
upower 0:1.91.5-1.1.nor.it20261201off.x86_64
```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libupower-glib.so.3"); print("UPower library load OK")'
```

Exit: 0.

```text
UPower library load OK
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/upower/x86_64/manifest.json).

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

#### udev-zero-provider-check

```sh
rpm -q libudev-zero
```

Exit: 1.

```text
package libudev-zero is not installed
```

#### install

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/upower-1.91.5-1.1.nor.it20261201on.x86_64.rpm /bundle/rpms/umockdev-0.20.0-1.1.nor.it20261201on.x86_64.rpm /bundle/rpms/python-dbusmock-0.38.1-1.nor.runtimehelper315.noarch.rpm systemd-udev
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |   2.6 MiB/s |  23.8 MiB |  00m09s
Repositories loaded.
Package                       Arch   Version                         Repository        Size
Installing:
 python-dbusmock              noarch 0:0.38.1-1.nor.runtimehelper315 @commandline 514.0 KiB
 systemd-udev                 x86_64 0:262.2-29.10.or                Base          10.5 MiB
 umockdev                     x86_64 0:0.20.0-1.1.nor.it20261201on   @commandline 562.4 KiB
 upower                       x86_64 0:1.91.5-1.1.nor.it20261201on   @commandline 739.9 KiB
Installing dependencies:
 audit                        x86_64 0:4.2.1-9.3.or                  Base           1.0 MiB
 authselect                   x86_64 0:1.6.1-13.12.or                Base         226.4 KiB
 cracklib                     x86_64 0:2.10.3-5.3.or                 Base           9.0 MiB
 dbus                         x86_64 0:1.16.6-20.2.or                Base         618.2 KiB
 dbus-broker                  x86_64 0:37-7.3.or                     Base         236.8 KiB
 dbus-common                  noarch 0:1.16.6-20.2.or                Base          16.0 KiB
 dbus-tools                   x86_64 0:1.16.6-20.2.or                Base         357.5 KiB
 duktape                      x86_64 0:2.7.0-6.3.or                  Base         564.8 KiB
 gawk                         x86_64 0:5.4.0-7.72.or                 Base           3.2 MiB
 gzip                         x86_64 0:1.14-4.112.or                 Base         376.8 KiB
 kbd                          x86_64 0:2.9.0-8.21.or                 Base           2.4 MiB
 libcap-ng                    x86_64 0:0.8.5-4.111.or                Base          66.4 KiB
 libgudev                     x86_64 0:238-6.3.or                    Base          86.2 KiB
 libpcap                      x86_64 0:1.10.7-6.23.or                Base         311.3 KiB
… 87 output lines omitted here; the complete original log is linked below …
[23/34] Installing pam-0:1.7.1-11.89.or 100% |  16.6 MiB/s |   1.1 MiB |  00m00s
[24/34] Installing libpwquality-0:1.4.5 100% |   3.5 MiB/s | 114.3 KiB |  00m00s
[25/34] Installing openruyi-authselect- 100% | 311.2 KiB/s |   4.7 KiB |  00m00s
[26/34] Installing kbd-0:2.9.0-8.21.or. 100% |  13.2 MiB/s |   2.5 MiB |  00m00s
[27/34] Installing systemd-udev-0:262.2 100% |  15.4 MiB/s |  10.5 MiB |  00m01s
>>> Running %post scriptlet: systemd-udev-0:262.2-29.10.or.x86_64
>>> Finished %post scriptlet: systemd-udev-0:262.2-29.10.or.x86_64
>>> Scriptlet output:
>>> Failed to preset unit: Unit system-systemdx2dcryptsetup.slice does not exist
>>> Failed to preset unit: Unit system-systemdx2dveritysetup.slice does not exist
>>> Failed to preset unit: Unit systemd-bsod.service does not exist
>>> Failed to preset unit: Unit systemd-homed-activate.service does not exist
>>> Failed to preset unit: Unit systemd-homed-firstboot.service does not exist
>>> Failed to preset unit: Unit systemd-homed.service does not exist
>>> Failed to preset unit: Unit systemd-network-generator.service does not exist
>>> Failed to preset unit: Unit systemd-pcrextend.socket does not exist
>>> Failed to preset unit: Unit systemd-pcrextend@.service does not exist
>>> Failed to preset unit: Unit systemd-pcrfs-root.service does not exist
>>> Failed to preset unit: Unit systemd-pcrfs@.service does not exist
>>> Failed to preset unit: Unit systemd-pcrlock-file-system.service does not exist
>>> Failed to preset unit: Unit systemd-pcrlock-firmware-code.service does not exist
>>> Failed to preset unit: Unit systemd-pcrlock-firmware-config.service does not exist
>>> Failed to preset unit: Unit systemd-pcrlock-machine-id.service does not exist
>>> Failed to preset unit: Unit systemd-pcrlock-make-policy.service does not exist
>>> Failed to preset unit: Unit systemd-pcrlock-secureboot-authority.service does not exist
>>> Failed to preset unit: Unit systemd-pcrlock-secureboot-policy.service does not exist
>>> Failed to preset unit: Unit systemd-pcrlock.socket does not exist
>>> Failed to preset unit: Unit systemd-pcrlock@.service does not exist
>>> Failed to preset unit: Unit systemd-pcrmachine.service does not exist
>>> Failed to preset unit: Unit systemd-pcrphase-initrd.service does not exist
>>> Failed to preset unit: Unit systemd-pcrphase-sysinit.service does not exist
>>> Failed to preset unit: Unit systemd-pcrphase.service does not exist
>>> 
[28/34] Installing libgudev-0:238-6.3.o 100% |   6.6 MiB/s |  87.7 KiB |  00m00s
[29/34] Installing duktape-0:2.7.0-6.3. 100% |  13.5 MiB/s | 566.7 KiB |  00m00s
>>> Running %pre scriptlet: polkit-0:126-8.3.or.x86_64
>>> Finished %pre scriptlet: polkit-0:126-8.3.or.x86_64
>>> Scriptlet output:
>>> Creating group 'polkitd' with GID 993.
>>> Creating user 'polkitd' (User for polkitd) with UID 993 and GID 993.
>>> 
[30/34] Installing polkit-0:126-8.3.or. 100% |  12.1 MiB/s | 507.2 KiB |  00m00s
[31/34] Installing libpcap-0:1.10.7-6.2 100% |  23.5 MiB/s | 312.4 KiB |  00m00s
[32/34] Installing umockdev-0:0.20.0-1. 100% |  50.1 MiB/s | 564.5 KiB |  00m00s
[33/34] Installing python-packaging-0:2 100% |  47.1 MiB/s |   1.2 MiB |  00m00s
[34/34] Installing upower-0:1.91.5-1.1. 100% | 825.7 KiB/s | 748.1 KiB |  00m01s
Warning: skipped OpenPGP checks for 3 packages from repository: @commandline
Complete!
```

#### udev-standard-library-owner

```sh
rpm -qf --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' /usr/lib64/libudev.so.1
```

Exit: 0.

```text
systemd-udev-262.2-29.10.or.x86_64
```

#### udev-provider-versions

```sh
rpm -q systemd-udev systemd-libs glibc
```

Exit: 0.

```text
systemd-udev-262.2-29.10.or.x86_64
systemd-libs-262.2-29.10.or.x86_64
glibc-2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' upower umockdev python-dbusmock
```

Exit: 0.

```text
upower-1.91.5-1.1.nor.it20261201on.x86_64
umockdev-0.20.0-1.1.nor.it20261201on.x86_64
python-dbusmock-0.38.1-1.nor.runtimehelper315.noarch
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
systemd-pam 0:262.2-29.10.or.x86_64
p11-kit 0:0.26.5-10.81.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
systemd 0:262.2-29.10.or.x86_64
kbd 0:2.9.0-8.21.or.x86_64
glib 0:2.90.2-19.4.or.x86_64
libblkid 0:2.42.4-17.11.or.x86_64
mpfr 0:4.2.2-3.98.or.x86_64
libmount 0:2.42.4-17.11.or.x86_64
gnutls-libs 0:3.8.13-11.57.or.x86_64
tzdata 0:2026f-10.3.or.x86_64
coreutils 0:9.11-13.81.or.x86_64
jitterentropy 0:3.6.3-3.107.or.x86_64
pinentry 0:1.3.2-5.18.or.x86_64
libgomp 0:16.2.0-16.23.or.x86_64
dbus-broker 0:37-7.3.or.x86_64
lz4 0:1.10.0-8.77.or.x86_64
nghttp2 0:1.69.0-8.76.or.x86_64
findutils 0:4.10.0-3.108.or.x86_64
libcap-ng 0:0.8.5-4.111.or.x86_64
… 41 output lines omitted here; the complete original log is linked below …
systemd-udev 0:262.2-29.10.or.x86_64
umockdev 0:0.20.0-1.1.nor.it20261201on.x86_64
python-packaging 0:26.4-7.1.or.noarch
upower 0:1.91.5-1.1.nor.it20261201on.x86_64
npth 0:1.8-5.3.or.x86_64
popt 0:1.19-5.3.or.x86_64
rpm 0:6.1.0-24.2.or.x86_64
rpm-config-openruyi 0:20251216-43.1.or.noarch
python3-libs 0:3.15.2-18.10.or.x86_64
mpdecimal 0:4.0.1-5.3.or.x86_64
cracklib 0:2.10.3-5.3.or.x86_64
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
dbus-tools 0:1.16.6-20.2.or.x86_64
libtasn1 0:4.21.0-6.87.or.x86_64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/upower/integration-test.py /usr/libexec/installed-tests/upower/output_checker.py /usr/libexec/installed-tests/upower/tests/logitech-g903.device /usr/libexec/installed-tests/upower/tests/steelseries-headset.device /usr/libexec/installed-tests/upower/tests/usb-headset.device /usr/libexec/installed-tests/upower/tests/wacom-bluetooth-active.device /usr/libexec/installed-tests/upower/tests/wacom-dongle-active.device /usr/libexec/installed-tests/upower/tests/wacom-dongle-waiting.device /usr/libexec/installed-tests/upower/tests/wacom-pen-digitiser.device /usr/share/installed-tests/upower/upower-integration.test
```

Exit: 0.

```text
upower
upower
upower
upower
upower
upower
upower
upower
upower
upower
```

#### rpm-verify

```sh
rpm -V upower umockdev python-dbusmock
```

Exit: 0.

```text

```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libupower-glib.so.3"); print("UPower library load OK")'
```

Exit: 0.

```text
UPower library load OK
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/upower/integration-test.py /usr/libexec/installed-tests/upower/output_checker.py /usr/libexec/installed-tests/upower/tests/logitech-g903.device /usr/libexec/installed-tests/upower/tests/steelseries-headset.device /usr/libexec/installed-tests/upower/tests/usb-headset.device /usr/libexec/installed-tests/upower/tests/wacom-bluetooth-active.device /usr/libexec/installed-tests/upower/tests/wacom-dongle-active.device /usr/libexec/installed-tests/upower/tests/wacom-dongle-waiting.device /usr/libexec/installed-tests/upower/tests/wacom-pen-digitiser.device /usr/share/installed-tests/upower/upower-integration.test
```

Exit: 0.

```text
upower
upower
upower
upower
upower
upower
upower
upower
upower
upower
```

#### inventory-rpm-integrity

```sh
rpm -V upower umockdev python-dbusmock
```

Exit: 0.

```text

```

#### entry-00000

```sh
/usr/libexec/installed-tests/upower/integration-test.py
```

Exit: -9 (timeout).

```text
Testing installed system binaries
1797473711.720 GetAll /org/freedesktop/PolicyKit1/Authority org.freedesktop.PolicyKit1.Authority
[32mTI:02:15:11	[34mfailed to find files in 'UPower.conf.d': Error opening directory “/tmp/UPower.conf.d”: No such file or directory
[0m1797473711.725 GetAll /org/freedesktop/login1 org.freedesktop.login1.Manager
1797473711.726 Inhibit "sleep" "UPower" "Pause device polling" "delay"
[32mTI:02:15:11	[34mAcquired inhibitor lock (7, delay)
[0m[32mTI:02:15:11	[34mStarting upowerd version 1.91.5
[0m[32mTI:02:15:11	[34mExported UpDevice with path /org/freedesktop/UPower/devices/DisplayDevice
[0m[32mTI:02:15:11	[34mExported Keyboard backlight with path /org/freedesktop/UPower/KbdBacklight
[0m[32mTI:02:15:11	[34mdaemon now coldplug
[0m[32mTI:02:15:11	[34mnot a switch [/tmp/umockdev.22KE03/sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3/../capabilities/sw]
[0m[32mTI:02:15:11	[34mnot a switch [/tmp/umockdev.22KE03/sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3/capabilities/sw]
[0m[32mTI:02:15:11	[34mregistering subsystem : input
[0m[32mTI:02:15:11	[34mReceived uevent add on device /sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3
[0m[32mTI:02:15:11	[34muevent subsystem input
[0m[32mTI:02:15:11	[34mdevice /sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3 has parent id: /sys/devices/usb1/bluetooth/hci0/hci0:01
[0m[32mTI:02:15:11	[34mregistering subsystem : power_supply
[0m[32mTI:02:15:11	[34mReceived uevent add on device /sys/devices/usb1/bluetooth/hci0/hci0:01/1/power_supply/hid-11:22:33:44:aa:bb-battery
[0m[32mTI:02:15:11	[34muevent subsystem power_supply
[0m[32mTI:02:15:11	[34mfailed to coldplug hid-11:22:33:44:aa:bb-battery
[0m[32mTI:02:15:11	[34musing id: generic_id
[0m[32mTI:02:15:11	[34mfailed to get data from /tmp/upower-history-ydi069b7/history-rate-generic_id.dat as file does not exist
[0m[32mTI:02:15:11	[34mfailed to get data from /tmp/upower-history-ydi069b7/history-charge-generic_id.dat as file does not exist
[0m[32mTI:02:15:11	[34mfailed to get data from /tmp/upower-history-ydi069b7/history-time-full-generic_id.dat as file does not exist
… 3545 output lines omitted here; the complete original log is linked below …
[0m1797473826.911 GetAll /org/freedesktop/login1 org.freedesktop.login1.Manager
1797473826.912 Inhibit "sleep" "UPower" "Pause device polling" "delay"
[32mTI:02:17:06	[34mAcquired inhibitor lock (7, delay)
[0m[32mTI:02:17:06	[34mStarting upowerd version 1.91.5
[0m[32mTI:02:17:06	[34mExported UpDevice with path /org/freedesktop/UPower/devices/DisplayDevice
[0m[32mTI:02:17:06	[34mExported Keyboard backlight with path /org/freedesktop/UPower/KbdBacklight
[0m[32mTI:02:17:06	[34mdaemon now coldplug
[0m[32mTI:02:17:06	[34mregistering subsystem : input
[0m[32mTI:02:17:06	[34mregistering subsystem : power_supply
[0m[32mTI:02:17:06	[34mReceived uevent add on device /sys/devices/BAT0
[0m[32mTI:02:17:06	[34muevent subsystem power_supply
[0m[32mTI:02:17:06	[34musing present voltage (alternate)
[0m[32mTI:02:17:06	[34mfailed to read battery charge threshold: Failed to open file “/tmp/upower-history-jtbyivti/charging-threshold-status”: No such file or directory
[0m[32mTI:02:17:06	[34musing id: 80
[0m[32mTI:02:17:06	[34mfailed to get data from /tmp/upower-history-jtbyivti/history-rate-80.dat as file does not exist
[0m[32mTI:02:17:06	[34mfailed to get data from /tmp/upower-history-jtbyivti/history-charge-80.dat as file does not exist
[0m[32mTI:02:17:06	[34mfailed to get data from /tmp/upower-history-jtbyivti/history-time-full-80.dat as file does not exist
[0m[32mTI:02:17:06	[34mfailed to get data from /tmp/upower-history-jtbyivti/history-time-empty-80.dat as file does not exist
[0m[32mTI:02:17:06	[34mfailed to get data from /tmp/upower-history-jtbyivti/history-voltage-80.dat as file does not exist
[0m[32mTI:02:17:06	[34msaving in 600 seconds
[0m[32mTI:02:17:06	[34msaving in 600 seconds
[0m[32mTI:02:17:06	[34msaving in 600 seconds
[0m[32mTI:02:17:06	[34madded native-path: BAT0
[0m[32mTI:02:17:06	[34mExported UpDevice with path /org/freedesktop/UPower/devices/battery_BAT0
[0m[32mTI:02:17:06	[34mdevice BAT0 has parent id: (null)
[0m[32mTI:02:17:06	[34mGot new device from udev enumerator: 0x55b23a2e1650
[0m[32mTI:02:17:06	[34madded BAT0
[0m[32mTI:02:17:06	[34memitting added: /org/freedesktop/UPower/devices/battery_BAT0
[0m[32mTI:02:17:06	[34mregistering subsystem : usb
[0m[32mTI:02:17:06	[34mregistering subsystem : usbmisc
[0m[32mTI:02:17:06	[34mregistering subsystem : sound
[0m[32mTI:02:17:06	[34mregistering subsystem : leds
[0m[32mTI:02:17:06	[34mon_battery = yes
[0m[32mTI:02:17:06	[34mwarning_level = none
[0m[32mTI:02:17:06	[34mdaemon now not coldplug
[0m[32mTI:02:17:06	[34mBlueZ disappeared
[0m[32mTI:02:17:07	[34mReceived uevent change on device /sys/devices/BAT0
[0m[32mTI:02:17:07	[34muevent subsystem power_supply
[0m[32mTI:02:17:07	[34mrefreshing device for path /sys/devices/BAT0
[0m[32mTI:02:17:07	[34musing present voltage (alternate)
[0m[32mTI:02:17:07	[34msaving to disk earlier due to low power
[0m[32mTI:02:17:07	[34msaving in 5 seconds
[0m[32mTI:02:17:07	[34mon_battery = yes
[0m[32mTI:02:17:07	[34mwarning_level = action
[0m[32mTI:02:17:07	[34mAbout to take action in 20 seconds
[0m1797473827.013 Inhibit "sleep" "UPower" "Execute critical action" "block"
[32mTI:02:17:07	[34mAcquired inhibitor lock (10, block)
[0m
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/upower/x86_64-tests-on/manifest.json).

## tests ON — passed entries

<details>
<summary>/usr/share/installed-tests/upower/upower-integration.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/upower/integration-test.py
```

Exit: 0.

**Output:**

```text
Testing installed system binaries
1797474498.771 GetAll /org/freedesktop/PolicyKit1/Authority org.freedesktop.PolicyKit1.Authority
[32mTI:02:28:18	[34mfailed to find files in 'UPower.conf.d': Error opening directory “/tmp/UPower.conf.d”: No such file or directory
[0m1797474498.777 GetAll /org/freedesktop/login1 org.freedesktop.login1.Manager
1797474498.780 Inhibit "sleep" "UPower" "Pause device polling" "delay"
[32mTI:02:28:18	[34mAcquired inhibitor lock (7, delay)
[0m[32mTI:02:28:18	[34mStarting upowerd version 1.91.5
[0m[32mTI:02:28:18	[34mExported UpDevice with path /org/freedesktop/UPower/devices/DisplayDevice
[0m[32mTI:02:28:18	[34mExported Keyboard backlight with path /org/freedesktop/UPower/KbdBacklight
[0m[32mTI:02:28:18	[34mdaemon now coldplug
[0m[32mTI:02:28:18	[34mnot a switch [/tmp/umockdev.JJWU03/sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3/../capabilities/sw]
[0m[32mTI:02:28:18	[34mnot a switch [/tmp/umockdev.JJWU03/sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3/capabilities/sw]
[0m[32mTI:02:28:18	[34mregistering subsystem : input
[0m[32mTI:02:28:18	[34mReceived uevent add on device /sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3
[0m[32mTI:02:28:18	[34muevent subsystem input
[0m[32mTI:02:28:18	[34mdevice /sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3 has parent id: /sys/devices/usb1/bluetooth/hci0/hci0:01
[0m[32mTI:02:28:18	[34mregistering subsystem : power_supply
[0m[32mTI:02:28:18	[34mReceived uevent add on device /sys/devices/usb1/bluetooth/hci0/hci0:01/1/power_supply/hid-11:22:33:44:aa:bb-battery
[0m[32mTI:02:28:18	[34muevent subsystem power_supply
[0m[32mTI:02:28:18	[34mfailed to coldplug hid-11:22:33:44:aa:bb-battery
[0m[32mTI:02:28:18	[34musing id: generic_id
[0m[32mTI:02:28:18	[34mfailed to get data from /tmp/upower-history-pm4tmc7e/history-rate-generic_id.dat as file does not exist
[0m[32mTI:02:28:18	[34mfailed to get data from /tmp/upower-history-pm4tmc7e/history-charge-generic_id.dat as file does not exist
[0m[32mTI:02:28:18	[34mfailed to get data from /tmp/upower-history-pm4tmc7e/history-time-full-generic_id.dat as file does not exist
… 4254 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:32:23	[34mfailed to find files in 'UPower.conf.d': Error opening directory “/tmp/UPower.conf.d”: No such file or directory
… 161 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:32:25	[34mon_battery = no
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:32:28	[34mon_battery = no
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:32:30	[34mon_battery = no
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:32:32	[34mon_battery = no
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:32:34	[34mon_battery = no
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[02:32:36.509]	device changed:     /org/freedesktop/UPower/devices/battery_hidpp_battery_0
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:32:38	[34mon_battery = no
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:32:40	[34mon_battery = no
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:32:42	[34mon_battery = no
… 175 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
.1797474765.502 GetAll /org/freedesktop/PolicyKit1/Authority org.freedesktop.PolicyKit1.Authority
… 5449 output lines omitted here; the complete original log is linked below …
[0m[32mTI:02:34:06	[34mup_device_supply_sibling_discovered (device: /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.0/0003:056A:0084.001F/power_supply/wacom_battery_11, sibling: /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127)
[0m[32mTI:02:34:06	[34mnot a switch [/tmp/umockdev.33KL03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/event28/../capabilities/sw]
[0m[32mTI:02:34:06	[34mnot a switch [/tmp/umockdev.33KL03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/event28/capabilities/sw]
[0m[32mTI:02:34:06	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/event28
[0m[32mTI:02:34:06	[34muevent subsystem input
[0m[32mTI:02:34:06	[34mdevice /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/event28 has parent id: (null)
[0m[32mTI:02:34:06	[34mnot a switch [/tmp/umockdev.33KL03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/js4/../capabilities/sw]
[0m[32mTI:02:34:06	[34mnot a switch [/tmp/umockdev.33KL03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/js4/capabilities/sw]
[0m[32mTI:02:34:06	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/input127::wacom-0.0
[0m[32mTI:02:34:06	[34mnot a switch [/tmp/umockdev.33KL03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/../capabilities/sw]
[0m[32mTI:02:34:06	[34mnot a switch [/tmp/umockdev.33KL03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/capabilities/sw]
[0m[32mTI:02:34:06	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/input127::wacom-0.1
[0m[32mTI:02:34:06	[34mnot a switch [/tmp/umockdev.33KL03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/event29/../capabilities/sw]
[0m[32mTI:02:34:06	[34mnot a switch [/tmp/umockdev.33KL03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/event29/capabilities/sw]
[0m[32mTI:02:34:06	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/input127::wacom-0.2
[0m[32mTI:02:34:06	[34mnot a switch [/tmp/umockdev.33KL03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/mouse4/../capabilities/sw]
[0m[32mTI:02:34:06	[34mnot a switch [/tmp/umockdev.33KL03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/mouse4/capabilities/sw]
[0m[32mTI:02:34:06	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/input127::wacom-0.3
[0m[32mTI:02:34:06	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/js4
[0m[32mTI:02:34:06	[34muevent subsystem input
[0m[32mTI:02:34:06	[34mdevice /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/js4 has parent id: (null)
[0m[32mTI:02:34:06	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129
[0m[32mTI:02:34:06	[34muevent subsystem input
[0m[32mTI:02:34:06	[34mdevice /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129 has parent id: /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1
[0m[32mTI:02:34:06	[34mup_device_supply_sibling_discovered (device: /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.0/0003:056A:0084.001F/power_supply/wacom_battery_11, sibling: /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129)
[0m[32mTI:02:34:06	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/event29
[0m[32mTI:02:34:06	[34muevent subsystem input
[0m[32mTI:02:34:06	[34mdevice /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/event29 has parent id: (null)
[0m[32mTI:02:34:06	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/mouse4
[0m[32mTI:02:34:06	[34muevent subsystem input
[0m[32mTI:02:34:06	[34mdevice /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/mouse4 has parent id: (null)
[0m[32mTI:02:34:06	[34mon_battery = no
[0m[32mTI:02:34:07	[34mHandling SIGTERM
[0m[32mTI:02:34:07	[34mculled 0 of 1
[0m[32mTI:02:34:07	[34msaved /tmp/upower-history-kl7_dxj2/history-rate-Wacom_Intuos5_touch_M_(WL).dat
[0m[32mTI:02:34:07	[34mculled 0 of 2
[0m[32mTI:02:34:07	[34msaved /tmp/upower-history-kl7_dxj2/history-charge-Wacom_Intuos5_touch_M_(WL).dat
[0m[32mTI:02:34:07	[34mculled 0 of 1
[0m[32mTI:02:34:07	[34msaved /tmp/upower-history-kl7_dxj2/history-time-full-Wacom_Intuos5_touch_M_(WL).dat
[0m[32mTI:02:34:07	[34mculled 0 of 1
[0m[32mTI:02:34:07	[34msaved /tmp/upower-history-kl7_dxj2/history-time-empty-Wacom_Intuos5_touch_M_(WL).dat
[0m[32mTI:02:34:07	[34mculled 0 of 1
[0m[32mTI:02:34:07	[34msaved /tmp/upower-history-kl7_dxj2/history-voltage-Wacom_Intuos5_touch_M_(WL).dat
[0m.
----------------------------------------------------------------------
Ran 96 tests in 349.144s

OK
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

