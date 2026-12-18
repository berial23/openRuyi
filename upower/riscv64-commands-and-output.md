# upower — riscv64 commands and output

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/upower-1.91.5-1.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.0 MiB/s |  23.4 MiB |  00m02s
Repositories loaded.
Package                       Arch    Version                        Repository        Size
Installing:
 upower                       riscv64 0:1.91.5-1.1.nor.it20261201off @commandline 409.8 KiB
Installing dependencies:
 audit                        riscv64 0:4.2.1-9.2.or                 Base         923.9 KiB
 authselect                   riscv64 0:1.6.1-13.6.or                Base         203.4 KiB
 cracklib                     riscv64 0:2.10.3-5.2.or                Base           9.0 MiB
 duktape                      riscv64 0:2.7.0-6.4.or                 Base         508.4 KiB
 gawk                         riscv64 0:5.4.0-7.9.or                 Base           3.0 MiB
 gzip                         riscv64 0:1.14-4.25.or                 Base         356.5 KiB
 libgudev                     riscv64 0:238-6.2.or                   Base          77.9 KiB
 libpwquality                 riscv64 0:1.4.5-10.11.or               Base          89.5 KiB
 libudev-zero                 riscv64 0:1.0.5-5.2.or                 Base          34.6 KiB
 libxcrypt                    riscv64 0:4.5.2-7.11.or                Base         258.9 KiB
 mpfr                         riscv64 0:4.2.2-3.25.or                Base         499.8 KiB
 openruyi-authselect-profiles noarch  0:1.6.1-13.6.or                Base           2.7 KiB
 pam                          riscv64 0:1.7.1-11.12.or               Base         833.9 KiB
 polkit                       riscv64 0:126-8.1.or                   Base         449.8 KiB
 systemd-pam                  riscv64 0:262.2-29.2.or                Base           1.1 MiB

Transaction Summary:
 Installing:        16 packages

Total size of inbound packages is 8 MiB. Need to download 8 MiB.
After this operation, 18 MiB extra will be used (install 18 MiB, remove 0 B).
[ 1/15] libgudev-0:238-6.2.or.riscv64   100% | 339.2 KiB/s |  36.6 KiB |  00m00s
[ 2/15] polkit-0:126-8.1.or.riscv64     100% |   1.0 MiB/s | 175.4 KiB |  00m00s
[ 3/15] duktape-0:2.7.0-6.4.or.riscv64  100% | 491.1 KiB/s | 177.3 KiB |  00m00s
[ 4/15] libxcrypt-0:4.5.2-7.11.or.riscv 100% |   1.7 MiB/s | 139.3 KiB |  00m00s
[ 5/15] pam-0:1.7.1-11.12.or.riscv64    100% | 775.9 KiB/s | 298.7 KiB |  00m00s
[ 6/15] audit-0:4.2.1-9.2.or.riscv64    100% | 993.4 KiB/s | 386.4 KiB |  00m00s
[ 7/15] openruyi-authselect-profiles-0: 100% |  83.1 KiB/s |  10.6 KiB |  00m00s
[ 8/15] authselect-0:1.6.1-13.6.or.risc 100% |   1.4 MiB/s |  85.8 KiB |  00m00s
[ 9/15] libpwquality-0:1.4.5-10.11.or.r 100% | 966.1 KiB/s |  53.1 KiB |  00m00s
[10/15] systemd-pam-0:262.2-29.2.or.ris 100% |   3.7 MiB/s | 501.9 KiB |  00m00s
[11/15] mpfr-0:4.2.2-3.25.or.riscv64    100% |   2.1 MiB/s | 298.1 KiB |  00m00s
[12/15] gawk-0:5.4.0-7.9.or.riscv64     100% |   4.5 MiB/s |   1.6 MiB |  00m00s
[13/15] gzip-0:1.14-4.25.or.riscv64     100% |   1.4 MiB/s | 178.0 KiB |  00m00s
[14/15] libudev-zero-0:1.0.5-5.2.or.ris 100% | 335.8 KiB/s |  25.5 KiB |  00m00s
[15/15] cracklib-0:2.10.3-5.2.or.riscv6 100% |   8.6 MiB/s |   4.4 MiB |  00m01s
--------------------------------------------------------------------------------
[15/15] Total                           100% |   6.1 MiB/s |   8.2 MiB |  00m01s
Running transaction
[ 1/18] Verify package files            100% | 355.0   B/s |  16.0   B |  00m00s
[ 2/18] Prepare transaction             100% | 301.0   B/s |  16.0   B |  00m00s
[ 3/18] Installing libudev-zero-0:1.0.5 100% | 131.8 KiB/s |  35.9 KiB |  00m00s
[ 4/18] Installing libgudev-0:238-6.2.o 100% | 192.9 KiB/s |  79.5 KiB |  00m00s
[ 5/18] Installing gzip-0:1.14-4.25.or. 100% |   1.5 MiB/s | 361.8 KiB |  00m00s
[ 6/18] Installing cracklib-0:2.10.3-5. 100% |  45.5 MiB/s |   9.0 MiB |  00m00s
[ 7/18] Installing mpfr-0:4.2.2-3.25.or 100% | 602.9 KiB/s | 501.0 KiB |  00m01s
[ 8/18] Installing gawk-0:5.4.0-7.9.or. 100% |  16.6 MiB/s |   3.0 MiB |  00m00s
[ 9/18] Installing audit-0:4.2.1-9.2.or 100% |   7.4 MiB/s | 941.4 KiB |  00m00s
[10/18] Installing authselect-0:1.6.1-1 100% |   3.2 MiB/s | 211.4 KiB |  00m00s
[11/18] Installing systemd-pam-0:262.2- 100% |  21.2 MiB/s |   1.1 MiB |  00m00s
[12/18] Installing libxcrypt-0:4.5.2-7. 100% |   5.8 MiB/s | 260.9 KiB |  00m00s
[13/18] Installing pam-0:1.7.1-11.12.or 100% |   4.8 MiB/s | 861.9 KiB |  00m00s
[14/18] Installing libpwquality-0:1.4.5 100% |   1.3 MiB/s |  93.6 KiB |  00m00s
[15/18] Installing openruyi-authselect- 100% |  93.4 KiB/s |   4.7 KiB |  00m00s
[16/18] Installing duktape-0:2.7.0-6.4. 100% |   6.4 MiB/s | 510.4 KiB |  00m00s
>>> Running %pre scriptlet: polkit-0:126-8.1.or.riscv64
>>> Finished %pre scriptlet: polkit-0:126-8.1.or.riscv64
>>> Scriptlet output:
>>> /var/tmp/rpm-tmp.ZzDNPC: line 3: systemd-sysusers: command not found
>>> 
[17/18] Installing polkit-0:126-8.1.or. 100% |   4.2 MiB/s | 457.7 KiB |  00m00s
>>> [RPM] group polkitd does not exist - using root
[18/18] Installing upower-0:1.91.5-1.1. 100% | 876.4 KiB/s | 415.4 KiB |  00m00s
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
upower-1.91.5-1.1.nor.it20261201off.riscv64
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
gzip 0:1.14-4.25.or.riscv64
cracklib 0:2.10.3-5.2.or.riscv64
mpfr 0:4.2.2-3.25.or.riscv64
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
… 28 output lines omitted here; the complete original log is linked below …
zstd 0:1.5.7-5.5.or.riscv64
mpdecimal 0:4.0.1-5.2.or.riscv64
libsolv 0:0.7.37-10.19.or.riscv64
rpm-config-openruyi 0:20251216-41.1.or.noarch
audit 0:4.2.1-9.2.or.riscv64
authselect 0:1.6.1-13.6.or.riscv64
libpwquality 0:1.4.5-10.11.or.riscv64
openruyi-authselect-profiles 0:1.6.1-13.6.or.noarch
duktape 0:2.7.0-6.4.or.riscv64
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
pam 0:1.7.1-11.12.or.riscv64
polkit 0:126-8.1.or.riscv64
upower 0:1.91.5-1.1.nor.it20261201off.riscv64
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
python3 -c 'import ctypes; ctypes.CDLL("libupower-glib.so.3"); print("UPower library load OK")'
```

Exit: 0.

```text
UPower library load OK
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/upower/riscv64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/upower-1.91.5-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/umockdev-0.20.0-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/python-dbusmock-0.38.1-1.nor.runtimehelper315.noarch.rpm /bundle/rpms/python-dbus-python-1.5.1-2.1.nor.it20261201off.riscv64.rpm /bundle/rpms/python3-3.15.2-18.14.or.riscv64.rpm /bundle/rpms/python3-libs-3.15.2-18.14.or.riscv64.rpm /bundle/rpms/python-pygobject-3.56.0-3.20.or.riscv64.rpm /bundle/rpms/libffi-3.8.0-8.5.or.riscv64.rpm /bundle/rpms/python-unversioned-command-3.15.2-18.14.or.noarch.rpm /bundle/rpms/python-packaging-26.4-7.2.or.noarch.rpm /bundle/rpms/at-spi2-core-2.58.2-5.14.or.riscv64.rpm systemd-udev
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.9 MiB/s |  23.1 MiB |  00m01s
Repositories loaded.
Package                                 Arch    Version                         Repository        Size
Upgrading:
 libffi                                 riscv64 0:3.8.0-8.5.or                  @commandline  35.0 KiB
   replacing libffi                     riscv64 0:3.8.0-8.3.or                  Base          35.0 KiB
 python-unversioned-command             noarch  0:3.15.2-18.14.or               @commandline  23.0   B
   replacing python-unversioned-command noarch  0:3.14.9-16.5.or                Base          23.0   B
 python3                                riscv64 0:3.15.2-18.14.or               @commandline  23.2 KiB
   replacing python3                    riscv64 0:3.14.9-16.5.or                Base          23.3 KiB
 python3-libs                           riscv64 0:3.15.2-18.14.or               @commandline  46.6 MiB
   replacing python3-libs               riscv64 0:3.14.9-16.5.or                Base          43.1 MiB
Installing:
 at-spi2-core                           riscv64 0:2.58.2-5.14.or                @commandline 971.6 KiB
 python-dbus-python                     riscv64 0:1.5.1-2.1.nor.it20261201off   @commandline 548.4 KiB
 python-dbusmock                        noarch  0:0.38.1-1.nor.runtimehelper315 @commandline 514.0 KiB
 python-packaging                       noarch  0:26.4-7.2.or                   @commandline   1.2 MiB
 python-pygobject                       riscv64 0:3.56.0-3.20.or                @commandline   1.2 MiB
 systemd-udev                           riscv64 0:262.2-29.2.or                 Base          10.4 MiB
 umockdev                               riscv64 0:0.20.0-1.1.nor.it20261201on   @commandline 507.1 KiB
 upower                                 riscv64 0:1.91.5-1.1.nor.it20261201on   @commandline 707.7 KiB
Installing dependencies:
 audit                                  riscv64 0:4.2.1-9.2.or                  Base         923.9 KiB
… 110 output lines omitted here; the complete original log is linked below …
>>> Finished %post scriptlet: systemd-udev-0:262.2-29.2.or.riscv64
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
[37/49] Installing libgudev-0:238-6.2.o 100% |   6.5 MiB/s |  79.5 KiB |  00m00s
[38/49] Installing python-dbusmock-0:0. 100% |  18.3 MiB/s | 525.8 KiB |  00m00s
[39/49] Installing duktape-0:2.7.0-6.4. 100% |   7.6 MiB/s | 510.4 KiB |  00m00s
>>> Running %pre scriptlet: polkit-0:126-8.1.or.riscv64
>>> Finished %pre scriptlet: polkit-0:126-8.1.or.riscv64
>>> Scriptlet output:
>>> Creating group 'polkitd' with GID 993.
>>> Creating user 'polkitd' (User for polkitd) with UID 993 and GID 993.
>>> 
[40/49] Installing polkit-0:126-8.1.or. 100% |   7.5 MiB/s | 457.7 KiB |  00m00s
[41/49] Installing libpcap-0:1.10.7-6.8 100% |  21.3 MiB/s | 284.2 KiB |  00m00s
[42/49] Installing umockdev-0:0.20.0-1. 100% |  27.6 MiB/s | 509.2 KiB |  00m00s
[43/49] Installing upower-0:1.91.5-1.1. 100% |  11.3 MiB/s | 715.8 KiB |  00m00s
[44/49] Installing at-spi2-core-0:2.58. 100% |  25.1 MiB/s | 978.4 KiB |  00m00s
[45/49] Upgrading python-unversioned-co 100% |  51.8 KiB/s | 424.0   B |  00m00s
[46/49] Removing python-unversioned-com 100% | 285.0   B/s |   2.0   B |  00m00s
[47/49] Removing python3-0:3.14.9-16.5. 100% | 800.0   B/s |  12.0   B |  00m00s
[48/49] Removing python3-libs-0:3.14.9- 100% |   8.4 KiB/s |   2.3 KiB |  00m00s
[49/49] Removing libffi-0:3.8.0-8.3.or. 100% |   2.0   B/s |   7.0   B |  00m03s
Warning: skipped OpenPGP checks for 11 packages from repository: @commandline
Complete!
```

#### udev-standard-library-owner

```sh
rpm -qf --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' /usr/lib64/libudev.so.1
```

Exit: 0.

```text
systemd-udev-262.2-29.2.or.riscv64
```

#### udev-provider-versions

```sh
rpm -q systemd-udev systemd-libs glibc
```

Exit: 0.

```text
systemd-udev-262.2-29.2.or.riscv64
systemd-libs-262.2-29.2.or.riscv64
glibc-2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' upower umockdev python-dbusmock python-dbus-python python3 python3-libs python-pygobject libffi python-unversioned-command python-packaging at-spi2-core
```

Exit: 0.

```text
upower-1.91.5-1.1.nor.it20261201on.riscv64
umockdev-0.20.0-1.1.nor.it20261201on.riscv64
python-dbusmock-0.38.1-1.nor.runtimehelper315.noarch
python-dbus-python-1.5.1-2.1.nor.it20261201off.riscv64
python3-3.15.2-18.14.or.riscv64
python3-libs-3.15.2-18.14.or.riscv64
python-pygobject-3.56.0-3.20.or.riscv64
libffi-3.8.0-8.5.or.riscv64
python-unversioned-command-3.15.2-18.14.or.noarch
python-packaging-26.4-7.2.or.noarch
at-spi2-core-2.58.2-5.14.or.riscv64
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
audit 0:4.2.1-9.2.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
ncurses 0:6.5-9.6.or.riscv64
tzdata 0:2026f-10.2.or.riscv64
libmount 0:2.42.4-17.5.or.riscv64
glib 0:2.87.1-17.5.or.riscv64
rpm 0:6.0.1-22.1.or.riscv64
gmp 0:6.3.0-3.37.or.riscv64
openssl-3 0:3.6.5-2.3.or.riscv64
glibc-locale-base 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
json-c 0:0.19-8.5.or.riscv64
libgpg-error 0:1.61-6.3.or.riscv64
libsmartcols 0:2.42.4-17.5.or.riscv64
libunistring 0:1.4.2-6.10.or.riscv64
setup 0:2.15-11.23.or.noarch
at-spi2-core 0:2.58.2-5.14.or.riscv64
libstdc++ 0:16.2.0-16.6.or.riscv64
bzip2 0:1.0.8-3.33.or.riscv64
zstd 0:1.5.7-5.7.or.riscv64
npth 0:1.8-5.2.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
publicsuffix-list 0:20260701-6.9.or.riscv64
… 51 output lines omitted here; the complete original log is linked below …
libsolv 0:0.7.37-10.19.or.riscv64
rpm-config-openruyi 0:20251216-41.1.or.noarch
bash 0:5.3.3-9.4.or.riscv64
xz 0:5.8.4-7.4.or.riscv64
pcre2 0:10.49-15.7.or.riscv64
libselinux 0:3.10-8.22.or.riscv64
libpwquality 0:1.4.5-10.11.or.riscv64
update-alternatives 0:1.33-12.10.or.riscv64
dbus-tools 0:1.16.2-18.1.or.riscv64
dbus-common 0:1.16.2-18.1.or.noarch
libidn2 0:2.3.8-6.7.or.riscv64
libcap-ng 0:0.8.5-4.26.or.riscv64
systemd-pam 0:262.2-29.2.or.riscv64
nettle 0:3.10.2-3.27.or.riscv64
libgcrypt 0:1.12.4-5.2.or.riscv64
attr 0:2.6.0-9.2.or.riscv64
acl 0:2.3.2-10.9.or.riscv64
libxcb 0:1.17.0-6.13.or.riscv64
libXext 0:1.3.7-7.11.or.riscv64
python-unversioned-command 0:3.15.2-18.14.or.noarch
libtasn1 0:4.21.0-6.12.or.riscv64
libffi 0:3.8.0-8.5.or.riscv64
gnutls-libs 0:3.8.13-11.18.or.riscv64
sed 0:4.9-3.27.or.riscv64
sdbus-cpp 0:2.1.0-4.28.or.riscv64
libpsl 0:0.21.5-4.57.or.riscv64
findutils 0:4.10.0-3.29.or.riscv64
lz4 0:1.10.0-8.8.or.riscv64
libgudev 0:238-6.2.or.riscv64
python-dbusmock 0:0.38.1-1.nor.runtimehelper315.noarch
duktape 0:2.7.0-6.4.or.riscv64
polkit 0:126-8.1.or.riscv64
umockdev 0:0.20.0-1.1.nor.it20261201on.riscv64
upower 0:1.91.5-1.1.nor.it20261201on.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
systemd 0:262.2-29.2.or.riscv64
libblkid 0:2.42.4-17.5.or.riscv64
libarchive 0:3.8.9-9.5.or.riscv64
grep 0:3.12-3.22.or.riscv64
sqlite 0:3.54.1-11.3.or.riscv64
p11-kit 0:0.26.5-10.8.or.riscv64
ca-certificates 0:20251015-3.35.or.riscv64
python-pip-wheel 0:26.2.2-11.5.or.noarch
libcap 0:2.78-9.1.or.riscv64
python-packaging 0:26.4-7.2.or.noarch
systemd-sysusers 0:262.2-29.2.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
python3-libs 0:3.15.2-18.14.or.riscv64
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
rpm -V upower umockdev python-dbusmock python-dbus-python python3 python3-libs python-pygobject libffi python-unversioned-command python-packaging at-spi2-core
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
rpm -V upower umockdev python-dbusmock python-dbus-python python3 python3-libs python-pygobject libffi python-unversioned-command python-packaging at-spi2-core
```

Exit: 0.

```text

```

#### entry-00000

```sh
/usr/libexec/installed-tests/upower/integration-test.py
```

Exit: 0.

```text
Testing installed system binaries
1797474627.286 GetAll /org/freedesktop/PolicyKit1/Authority org.freedesktop.PolicyKit1.Authority
[32mTI:02:30:27	[34mfailed to find files in 'UPower.conf.d': Error opening directory “/tmp/UPower.conf.d”: No such file or directory
[0m1797474627.289 GetAll /org/freedesktop/login1 org.freedesktop.login1.Manager
1797474627.290 Inhibit "sleep" "UPower" "Pause device polling" "delay"
[32mTI:02:30:27	[34mAcquired inhibitor lock (7, delay)
[0m[32mTI:02:30:27	[34mStarting upowerd version 1.91.5
[0m[32mTI:02:30:27	[34mExported UpDevice with path /org/freedesktop/UPower/devices/DisplayDevice
[0m[32mTI:02:30:27	[34mExported Keyboard backlight with path /org/freedesktop/UPower/KbdBacklight
[0m[32mTI:02:30:27	[34mdaemon now coldplug
[0m[32mTI:02:30:27	[34mnot a switch [/tmp/umockdev.LMPH03/sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3/../capabilities/sw]
[0m[32mTI:02:30:27	[34mnot a switch [/tmp/umockdev.LMPH03/sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3/capabilities/sw]
[0m[32mTI:02:30:27	[34mregistering subsystem : input
[0m[32mTI:02:30:27	[34mReceived uevent add on device /sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3
[0m[32mTI:02:30:27	[34muevent subsystem input
[0m[32mTI:02:30:27	[34mdevice /sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3 has parent id: /sys/devices/usb1/bluetooth/hci0/hci0:01
[0m[32mTI:02:30:27	[34mregistering subsystem : power_supply
[0m[32mTI:02:30:27	[34mReceived uevent add on device /sys/devices/usb1/bluetooth/hci0/hci0:01/1/power_supply/hid-11:22:33:44:aa:bb-battery
[0m[32mTI:02:30:27	[34muevent subsystem power_supply
[0m[32mTI:02:30:27	[34mfailed to coldplug hid-11:22:33:44:aa:bb-battery
[0m[32mTI:02:30:27	[34musing id: generic_id
[0m[32mTI:02:30:27	[34mfailed to get data from /tmp/upower-history-uzsyeqec/history-rate-generic_id.dat as file does not exist
[0m[32mTI:02:30:27	[34mfailed to get data from /tmp/upower-history-uzsyeqec/history-charge-generic_id.dat as file does not exist
[0m[32mTI:02:30:27	[34mfailed to get data from /tmp/upower-history-uzsyeqec/history-time-full-generic_id.dat as file does not exist
… 4237 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:34:44	[34mfailed to find files in 'UPower.conf.d': Error opening directory “/tmp/UPower.conf.d”: No such file or directory
… 161 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:34:46	[34mon_battery = no
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:34:48	[34mon_battery = no
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:34:50	[34mon_battery = no
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:34:52	[34mon_battery = no
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:34:54	[34mon_battery = no
… 161 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:34:56	[34mReceived uevent change on device /sys/devices/pci0000:00/0000:00:14.0/usb1/1-8/1-8:1.3/0003:046D:0A87.0004/power_supply/hidpp_battery_0
… 169 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
1797474899.039 GetAll /org/freedesktop/PolicyKit1/Authority org.freedesktop.PolicyKit1.Authority
… 162 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:35:01	[34mon_battery = no
… 161 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:35:03	[34mReceived uevent change on device /sys/devices/pci0000:00/0000:00:14.0/usb1/1-8/1-8:1.3/0003:046D:0A87.0004/power_supply/hidpp_battery_0
… 178 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
.1797474906.178 GetAll /org/freedesktop/PolicyKit1/Authority org.freedesktop.PolicyKit1.Authority
… 5452 output lines omitted here; the complete original log is linked below …
[0m[32mTI:02:36:33	[34mup_device_supply_sibling_discovered (device: /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.0/0003:056A:0084.001F/power_supply/wacom_battery_11, sibling: /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127)
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/event28/../capabilities/sw]
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/event28/capabilities/sw]
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/event28
[0m[32mTI:02:36:33	[34muevent subsystem input
[0m[32mTI:02:36:33	[34mdevice /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/event28 has parent id: (null)
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/js4/../capabilities/sw]
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/js4/capabilities/sw]
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/input127::wacom-0.0
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/../capabilities/sw]
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/capabilities/sw]
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/input127::wacom-0.1
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/event29/../capabilities/sw]
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/event29/capabilities/sw]
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/input127::wacom-0.2
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/mouse4/../capabilities/sw]
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/mouse4/capabilities/sw]
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/input127::wacom-0.3
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/js4
[0m[32mTI:02:36:33	[34muevent subsystem input
[0m[32mTI:02:36:33	[34mdevice /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/js4 has parent id: (null)
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129
[0m[32mTI:02:36:33	[34muevent subsystem input
[0m[32mTI:02:36:33	[34mdevice /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129 has parent id: /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1
[0m[32mTI:02:36:33	[34mup_device_supply_sibling_discovered (device: /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.0/0003:056A:0084.001F/power_supply/wacom_battery_11, sibling: /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129)
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/event29
[0m[32mTI:02:36:33	[34muevent subsystem input
[0m[32mTI:02:36:33	[34mdevice /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/event29 has parent id: (null)
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/mouse4
[0m[32mTI:02:36:33	[34muevent subsystem input
[0m[32mTI:02:36:33	[34mdevice /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/mouse4 has parent id: (null)
[0m[32mTI:02:36:33	[34mon_battery = no
[0m[32mTI:02:36:33	[34mHandling SIGTERM
[0m[32mTI:02:36:33	[34mculled 0 of 1
[0m[32mTI:02:36:33	[34msaved /tmp/upower-history-0vbp6323/history-rate-Wacom_Intuos5_touch_M_(WL).dat
[0m[32mTI:02:36:33	[34mculled 0 of 2
[0m[32mTI:02:36:33	[34msaved /tmp/upower-history-0vbp6323/history-charge-Wacom_Intuos5_touch_M_(WL).dat
[0m[32mTI:02:36:33	[34mculled 0 of 1
[0m[32mTI:02:36:33	[34msaved /tmp/upower-history-0vbp6323/history-time-full-Wacom_Intuos5_touch_M_(WL).dat
[0m[32mTI:02:36:33	[34mculled 0 of 1
[0m[32mTI:02:36:33	[34msaved /tmp/upower-history-0vbp6323/history-time-empty-Wacom_Intuos5_touch_M_(WL).dat
[0m[32mTI:02:36:33	[34mculled 0 of 1
[0m[32mTI:02:36:33	[34msaved /tmp/upower-history-0vbp6323/history-voltage-Wacom_Intuos5_touch_M_(WL).dat
[0m.
----------------------------------------------------------------------
Ran 96 tests in 367.349s

OK
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/upower/riscv64-tests-on/manifest.json).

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
1797474627.286 GetAll /org/freedesktop/PolicyKit1/Authority org.freedesktop.PolicyKit1.Authority
[32mTI:02:30:27	[34mfailed to find files in 'UPower.conf.d': Error opening directory “/tmp/UPower.conf.d”: No such file or directory
[0m1797474627.289 GetAll /org/freedesktop/login1 org.freedesktop.login1.Manager
1797474627.290 Inhibit "sleep" "UPower" "Pause device polling" "delay"
[32mTI:02:30:27	[34mAcquired inhibitor lock (7, delay)
[0m[32mTI:02:30:27	[34mStarting upowerd version 1.91.5
[0m[32mTI:02:30:27	[34mExported UpDevice with path /org/freedesktop/UPower/devices/DisplayDevice
[0m[32mTI:02:30:27	[34mExported Keyboard backlight with path /org/freedesktop/UPower/KbdBacklight
[0m[32mTI:02:30:27	[34mdaemon now coldplug
[0m[32mTI:02:30:27	[34mnot a switch [/tmp/umockdev.LMPH03/sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3/../capabilities/sw]
[0m[32mTI:02:30:27	[34mnot a switch [/tmp/umockdev.LMPH03/sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3/capabilities/sw]
[0m[32mTI:02:30:27	[34mregistering subsystem : input
[0m[32mTI:02:30:27	[34mReceived uevent add on device /sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3
[0m[32mTI:02:30:27	[34muevent subsystem input
[0m[32mTI:02:30:27	[34mdevice /sys/devices/usb1/bluetooth/hci0/hci0:01/input2/mouse3 has parent id: /sys/devices/usb1/bluetooth/hci0/hci0:01
[0m[32mTI:02:30:27	[34mregistering subsystem : power_supply
[0m[32mTI:02:30:27	[34mReceived uevent add on device /sys/devices/usb1/bluetooth/hci0/hci0:01/1/power_supply/hid-11:22:33:44:aa:bb-battery
[0m[32mTI:02:30:27	[34muevent subsystem power_supply
[0m[32mTI:02:30:27	[34mfailed to coldplug hid-11:22:33:44:aa:bb-battery
[0m[32mTI:02:30:27	[34musing id: generic_id
[0m[32mTI:02:30:27	[34mfailed to get data from /tmp/upower-history-uzsyeqec/history-rate-generic_id.dat as file does not exist
[0m[32mTI:02:30:27	[34mfailed to get data from /tmp/upower-history-uzsyeqec/history-charge-generic_id.dat as file does not exist
[0m[32mTI:02:30:27	[34mfailed to get data from /tmp/upower-history-uzsyeqec/history-time-full-generic_id.dat as file does not exist
… 4237 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:34:44	[34mfailed to find files in 'UPower.conf.d': Error opening directory “/tmp/UPower.conf.d”: No such file or directory
… 161 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:34:46	[34mon_battery = no
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:34:48	[34mon_battery = no
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:34:50	[34mon_battery = no
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:34:52	[34mon_battery = no
… 164 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:34:54	[34mon_battery = no
… 161 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:34:56	[34mReceived uevent change on device /sys/devices/pci0000:00/0000:00:14.0/usb1/1-8/1-8:1.3/0003:046D:0A87.0004/power_supply/hidpp_battery_0
… 169 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
1797474899.039 GetAll /org/freedesktop/PolicyKit1/Authority org.freedesktop.PolicyKit1.Authority
… 162 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:35:01	[34mon_battery = no
… 161 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
[32mTI:02:35:03	[34mReceived uevent change on device /sys/devices/pci0000:00/0000:00:14.0/usb1/1-8/1-8:1.3/0003:046D:0A87.0004/power_supply/hidpp_battery_0
… 178 output lines omitted here; the complete original log is linked below …
  _warn("subprocess %s is still running" % self.pid,
ResourceWarning: Enable tracemalloc to get the object allocation traceback
.1797474906.178 GetAll /org/freedesktop/PolicyKit1/Authority org.freedesktop.PolicyKit1.Authority
… 5452 output lines omitted here; the complete original log is linked below …
[0m[32mTI:02:36:33	[34mup_device_supply_sibling_discovered (device: /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.0/0003:056A:0084.001F/power_supply/wacom_battery_11, sibling: /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127)
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/event28/../capabilities/sw]
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/event28/capabilities/sw]
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/event28
[0m[32mTI:02:36:33	[34muevent subsystem input
[0m[32mTI:02:36:33	[34mdevice /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/event28 has parent id: (null)
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/js4/../capabilities/sw]
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/js4/capabilities/sw]
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/input127::wacom-0.0
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/../capabilities/sw]
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/capabilities/sw]
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/input127::wacom-0.1
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/event29/../capabilities/sw]
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/event29/capabilities/sw]
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/input127::wacom-0.2
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/mouse4/../capabilities/sw]
[0m[32mTI:02:36:33	[34mnot a switch [/tmp/umockdev.26KX03/sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/mouse4/capabilities/sw]
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/input127::wacom-0.3
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/js4
[0m[32mTI:02:36:33	[34muevent subsystem input
[0m[32mTI:02:36:33	[34mdevice /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.1/0003:056A:0084.0020/input/input127/js4 has parent id: (null)
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129
[0m[32mTI:02:36:33	[34muevent subsystem input
[0m[32mTI:02:36:33	[34mdevice /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129 has parent id: /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1
[0m[32mTI:02:36:33	[34mup_device_supply_sibling_discovered (device: /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.0/0003:056A:0084.001F/power_supply/wacom_battery_11, sibling: /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129)
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/event29
[0m[32mTI:02:36:33	[34muevent subsystem input
[0m[32mTI:02:36:33	[34mdevice /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/event29 has parent id: (null)
[0m[32mTI:02:36:33	[34mReceived uevent add on device /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/mouse4
[0m[32mTI:02:36:33	[34muevent subsystem input
[0m[32mTI:02:36:33	[34mdevice /sys/devices/pci0000:00/0000:00:1a.0/usb1/1-1/1-1.1/1-1.1:1.2/0003:056A:0084.0021/input/input129/mouse4 has parent id: (null)
[0m[32mTI:02:36:33	[34mon_battery = no
[0m[32mTI:02:36:33	[34mHandling SIGTERM
[0m[32mTI:02:36:33	[34mculled 0 of 1
[0m[32mTI:02:36:33	[34msaved /tmp/upower-history-0vbp6323/history-rate-Wacom_Intuos5_touch_M_(WL).dat
[0m[32mTI:02:36:33	[34mculled 0 of 2
[0m[32mTI:02:36:33	[34msaved /tmp/upower-history-0vbp6323/history-charge-Wacom_Intuos5_touch_M_(WL).dat
[0m[32mTI:02:36:33	[34mculled 0 of 1
[0m[32mTI:02:36:33	[34msaved /tmp/upower-history-0vbp6323/history-time-full-Wacom_Intuos5_touch_M_(WL).dat
[0m[32mTI:02:36:33	[34mculled 0 of 1
[0m[32mTI:02:36:33	[34msaved /tmp/upower-history-0vbp6323/history-time-empty-Wacom_Intuos5_touch_M_(WL).dat
[0m[32mTI:02:36:33	[34mculled 0 of 1
[0m[32mTI:02:36:33	[34msaved /tmp/upower-history-0vbp6323/history-voltage-Wacom_Intuos5_touch_M_(WL).dat
[0m.
----------------------------------------------------------------------
Ran 96 tests in 367.349s

OK
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

