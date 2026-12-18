# kpipewire — riscv64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Environment prerequisites missing | 3 | 0 | 3 |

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/kpipewire-6.8.2-6.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  14.6 MiB/s |  23.5 MiB |  00m02s
Repositories loaded.
Package                        Arch    Version                                 Repository        Size
Upgrading:
 glibc                         riscv64 0:2.44+git20261107.c5c6fc6f449d-26.4.or Base           4.0 MiB
   replacing glibc             riscv64 0:2.44+git20261107.c5c6fc6f449d-26.3.or Base           4.0 MiB
 glibc-locale-base             riscv64 0:2.44+git20261107.c5c6fc6f449d-26.4.or Base           6.2 MiB
   replacing glibc-locale-base riscv64 0:2.44+git20261107.c5c6fc6f449d-26.3.or Base           6.2 MiB
 systemd-libs                  riscv64 0:262.2-29.2.or                         Base           2.1 MiB
   replacing systemd-libs      riscv64 0:261.1-25.2.or                         Base           2.0 MiB
 xz                            riscv64 0:5.8.4-7.4.or                          Base         630.8 KiB
   replacing xz                riscv64 0:5.8.4-7.3.or                          Base         630.8 KiB
 zlib-ng-compat                riscv64 0:2.3.3-10.11.or                        Base         122.4 KiB
   replacing zlib-ng-compat    riscv64 0:2.3.3-10.10.or                        Base         122.4 KiB
Installing:
 kpipewire                     riscv64 0:6.8.2-6.1.nor.it20261201off           @commandline 552.6 KiB
Installing dependencies:
 SDL2                          riscv64 0:2.32.10-8.3.or                        Base           1.6 MiB
 alsa-lib                      riscv64 0:1.2.15.3-9.11.or                      Base           1.4 MiB
 at-spi2-core                  riscv64 0:2.58.2-5.13.or                        Base         984.0 KiB
 audit                         riscv64 0:4.2.1-9.2.or                          Base         923.9 KiB
 authselect                    riscv64 0:1.6.1-13.6.or                         Base         203.4 KiB
 avahi                         riscv64 0:0.9~rc5-9.2.or                        Base           1.2 MiB
… 580 output lines omitted here; the complete original log is linked below …
[168/189] Installing libinput-0:1.32.0- 100% |   5.4 MiB/s | 631.7 KiB |  00m00s
[169/189] Installing qt6-qtbase-gui-0:6 100% |  71.5 MiB/s |  23.5 MiB |  00m00s
[170/189] Installing qt6-qtsvg-0:6.12.1 100% |   8.9 MiB/s | 809.2 KiB |  00m00s
[171/189] Installing qt6-qtdeclarative- 100% |  81.9 MiB/s |  63.4 MiB |  00m01s
[172/189] Installing kf6-kcoreaddons-0: 100% |  18.4 MiB/s |   2.2 MiB |  00m00s
[173/189] Installing kf6-ki18n-0:6.32.0 100% |  87.6 MiB/s |  17.6 MiB |  00m00s
[174/189] Installing iso-codes-0:4.18.0 100% |  53.5 MiB/s |  21.6 MiB |  00m00s
[175/189] Installing gstreamer-plugins- 100% |  18.2 MiB/s |   5.9 MiB |  00m00s
[176/189] Installing pulseaudio-0:17.0- 100% |  15.9 MiB/s |   4.4 MiB |  00m00s
>>> Running %post scriptlet: pulseaudio-0:17.0-11.9.or.riscv64
>>> Finished %post scriptlet: pulseaudio-0:17.0-11.9.or.riscv64
>>> Scriptlet output:
>>> Created symlink '/etc/systemd/user/sockets.target.wants/pulseaudio.socket' → '/usr/lib/systemd/user/pulseaudio.socket'.
>>> Created symlink '/etc/systemd/user/default.target.wants/pulseaudio.service' → '/usr/lib/systemd/user/pulseaudio.service'.
>>> 
[177/189] Installing libcanberra-0:0.30 100% |   1.7 MiB/s | 207.2 KiB |  00m00s
[178/189] Installing pipewire-0:1.5.84- 100% |  34.4 MiB/s |  42.7 MiB |  00m01s
>>> Running %post scriptlet: pipewire-0:1.5.84-12.12.or.riscv64
>>> Finished %post scriptlet: pipewire-0:1.5.84-12.12.or.riscv64
>>> Scriptlet output:
>>> Created symlink '/etc/systemd/user/default.target.wants/pipewire.service' → '/usr/lib/systemd/user/pipewire.service'.
>>> Created symlink '/etc/systemd/user/sockets.target.wants/pipewire.socket' → '/usr/lib/systemd/user/pipewire.socket'.
>>> Created symlink '/etc/systemd/user/default.target.wants/pipewire-pulse.service' → '/usr/lib/systemd/user/pipewire-pulse.service'.
>>> Created symlink '/etc/systemd/user/sockets.target.wants/pipewire-pulse.socket' → '/usr/lib/systemd/user/pipewire-pulse.socket'.
>>> 
[179/189] Installing pipewire-jack-0:1. 100% |   7.9 MiB/s | 442.2 KiB |  00m00s
[180/189] Installing libssh-config-0:0. 100% |  24.9 KiB/s | 816.0   B |  00m00s
[181/189] Installing libssh-0:0.12.2-7. 100% |  14.6 MiB/s | 567.7 KiB |  00m00s
[182/189] Installing ffmpeg-0:9.0.2-13. 100% |  81.3 MiB/s |  18.0 MiB |  00m00s
[183/189] Installing kpipewire-0:6.8.2- 100% |   3.7 MiB/s | 560.2 KiB |  00m00s
[184/189] Upgrading glibc-locale-base-0 100% |   6.3 MiB/s |   6.2 MiB |  00m01s
[185/189] Removing systemd-libs-0:261.1 100% | 195.0   B/s |  16.0   B |  00m00s
[186/189] Removing xz-0:5.8.4-7.3.or.ri 100% | 557.0   B/s |  82.0   B |  00m00s
[187/189] Removing zlib-ng-compat-0:2.3 100% | 138.0   B/s |  10.0   B |  00m00s
[188/189] Removing glibc-locale-base-0: 100% | 392.0   B/s |  44.0   B |  00m00s
[189/189] Removing glibc-0:2.44+git2026 100% |   5.0   B/s | 125.0   B |  00m23s
>>> Running %triggerin scriptlet: systemd-0:262.2-29.2.or.riscv64
>>> Finished %triggerin scriptlet: systemd-0:262.2-29.2.or.riscv64
>>> Scriptlet output:
>>> Creating group 'pulse-access' with GID 991.
>>> Creating group 'pulse-rt' with GID 990.
>>> Creating group 'pipewire' with GID 989.
>>> Creating user 'pipewire' (PipeWire System Daemon) with UID 989 and GID 989.
>>> Creating group 'pulse' with GID 171.
>>> Creating user 'pulse' (PulseAudio System Daemon) with UID 171 and GID 171.
>>> 
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' kpipewire
```

Exit: 0.

```text
kpipewire-6.8.2-6.1.nor.it20261201off.riscv64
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
openssl 0:4.1.0-22.1.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
libxcb 0:1.17.0-6.13.or.riscv64
libX11 0:1.8.13-9.5.or.riscv64
libXrender 0:0.9.12-8.4.or.riscv64
libXi 0:1.8.3-5.4.or.riscv64
libglvnd 0:1.7.0-9.2.or.riscv64
libXfixes 0:6.0.2-8.2.or.riscv64
libglvnd-egl 0:1.7.0-9.2.or.riscv64
libXtst 0:1.2.5-5.4.or.riscv64
libxkbcommon-x11 0:1.13.0-5.37.or.riscv64
xcb-util-renderutil 0:0.3.10-4.2.or.riscv64
xcb-util 0:0.4.1-5.18.or.riscv64
xcb-util-image 0:0.4.1-4.2.or.riscv64
tdb 0:1.4.15-7.3.or.riscv64
systemd-pam 0:262.2-29.2.or.riscv64
libverto 0:0.3.2-5.2.or.riscv64
duktape 0:2.7.0-6.4.or.riscv64
libevdev 0:1.13.5-3.26.or.riscv64
libcap-ng 0:0.8.5-4.26.or.riscv64
libproxy 0:0.5.12-7.17.or.riscv64
xcb-util-cursor 0:0.1.6-5.2.or.riscv64
libXcursor 0:1.2.3-4.2.or.riscv64
… 189 output lines omitted here; the complete original log is linked below …
cracklib 0:2.10.3-5.2.or.riscv64
openruyi-authselect-profiles 0:1.6.1-13.6.or.noarch
pam 0:1.7.1-11.12.or.riscv64
libpwquality 0:1.4.5-10.11.or.riscv64
polkit 0:126-8.1.or.riscv64
rtkit 0:0.14-6.1.or.riscv64
kbd 0:2.9.0-8.11.or.riscv64
systemd-udev 0:262.2-29.2.or.riscv64
libgudev 0:238-6.2.or.riscv64
libusb 0:1.0.29-5.2.or.riscv64
cmake-filesystem 0:4.4.5-19.3.or.riscv64
linux-headers 0:7.3.5-14.2.or.riscv64
pkgconf-m4 0:3.0.11-9.1.or.noarch
pkgconf-pkg-config 0:3.0.11-9.1.or.riscv64
hwdata 0:0.407-9.11.or.noarch
libpciaccess 0:0.18-5.32.or.riscv64
libdrm 0:2.4.134-12.1.or.riscv64
libgbm 0:26.3.1-31.1.or.riscv64
libva 0:2.23.0-7.14.or.riscv64
hicolor-icon-theme 0:0.18-5.2.or.noarch
gtk3 0:3.24.51-10.13.or.riscv64
avahi 0:0.9~rc5-9.2.or.riscv64
cups 0:2.4.20-17.2.or.riscv64
xorgproto 0:2025.1-7.4.or.noarch
libXau-devel 0:1.0.12-8.4.or.riscv64
libxcb-devel 0:1.17.0-6.13.or.riscv64
xcb-util-devel 0:0.4.1-5.18.or.riscv64
xz-devel 0:5.8.4-7.4.or.riscv64
zlib-ng-compat-devel 0:2.3.3-10.11.or.riscv64
libxcrypt-devel 0:4.5.2-7.11.or.riscv64
glibc-devel 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
libxml2-devel 0:2.14.5-8.14.or.riscv64
libxkbcommon-devel 0:1.13.0-5.37.or.riscv64
libxkbcommon-x11-devel 0:1.13.0-5.37.or.riscv64
libwacom-data 0:2.17.0-7.16.or.noarch
libwacom 0:2.17.0-7.16.or.riscv64
libinput 0:1.32.0-13.2.or.riscv64
qt6-qtbase-gui 0:6.12.1-14.1.or.riscv64
qt6-qtsvg 0:6.12.1-9.2.or.riscv64
qt6-qtdeclarative 0:6.12.1-15.2.or.riscv64
kf6-kcoreaddons 0:6.32.0-20.1.or.riscv64
kf6-ki18n 0:6.32.0-17.1.or.riscv64
iso-codes 0:4.18.0-7.12.or.noarch
gstreamer-plugins-base 0:1.27.50-8.11.or.riscv64
pulseaudio 0:17.0-11.9.or.riscv64
libcanberra 0:0.30-3.39.or.riscv64
pipewire 0:1.5.84-12.12.or.riscv64
pipewire-jack 0:1.5.84-12.12.or.riscv64
```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libKPipeWire.so.6'"'"'); print("library load OK")'
```

Exit: 0.

```text
library load OK
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/kpipewire/riscv64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/kpipewire-6.8.2-6.1.nor.it20261201on.riscv64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.5 MiB/s |  23.3 MiB |  00m02s
Repositories loaded.
Package                          Arch    Version                                 Repository        Size
Upgrading:
 bzip2                           riscv64 0:1.0.8-3.33.or                         Base         137.7 KiB
   replacing bzip2               riscv64 0:1.0.8-3.28.or                         Base         137.7 KiB
 glib                            riscv64 0:2.87.1-17.5.or                        Base           5.5 MiB
   replacing glib                riscv64 0:2.87.1-17.1.or                        Base           5.5 MiB
 glibc                           riscv64 0:2.44+git20261107.c5c6fc6f449d-26.4.or Base           4.0 MiB
   replacing glibc               riscv64 0:2.44+git20261107.c5c6fc6f449d-26.3.or Base           4.0 MiB
 glibc-locale-base               riscv64 0:2.44+git20261107.c5c6fc6f449d-26.4.or Base           6.2 MiB
   replacing glibc-locale-base   riscv64 0:2.44+git20261107.c5c6fc6f449d-26.3.or Base           6.2 MiB
 gmp                             riscv64 0:6.3.0-3.37.or                         Base         777.0 KiB
   replacing gmp                 riscv64 0:6.3.0-3.36.or                         Base         777.0 KiB
 libblkid                        riscv64 0:2.42.4-17.5.or                        Base         238.7 KiB
   replacing libblkid            riscv64 0:2.42.4-17.2.or                        Base         238.7 KiB
 libmount                        riscv64 0:2.42.4-17.5.or                        Base         342.5 KiB
   replacing libmount            riscv64 0:2.42.4-17.2.or                        Base         342.5 KiB
 libselinux                      riscv64 0:3.10-8.22.or                          Base         183.1 KiB
   replacing libselinux          riscv64 0:3.10-8.14.or                          Base         183.1 KiB
 libsmartcols                    riscv64 0:2.42.4-17.5.or                        Base         141.9 KiB
   replacing libsmartcols        riscv64 0:2.42.4-17.2.or                        Base         141.9 KiB
 libstdc++                       riscv64 0:16.2.0-16.6.or                        Base           2.4 MiB
… 1504 output lines omitted here; the complete original log is linked below …
[458/491] Installing qt6-qtmultimedia-0 100% |  31.6 MiB/s |   4.4 MiB |  00m00s
[459/491] Installing qt6-qtspeech-0:6.1 100% |   4.1 MiB/s | 539.4 KiB |  00m00s
[460/491] Installing kf6-ktextwidgets-0 100% |   4.0 MiB/s | 373.0 KiB |  00m00s
[461/491] Installing kdialog-0:26.08.1- 100% |   1.8 MiB/s | 196.5 KiB |  00m00s
[462/491] Installing kwin-0:6.8.2-19.5. 100% |  27.5 MiB/s |  29.8 MiB |  00m01s
[463/491] Installing kf6-ktexteditor-0: 100% |  32.2 MiB/s |   4.0 MiB |  00m00s
[464/491] Installing kf6-kfilemetadata- 100% |   4.9 MiB/s | 729.4 KiB |  00m00s
[465/491] Installing kf6-baloo-0:6.32.0 100% |   6.1 MiB/s | 706.5 KiB |  00m00s
[466/491] Installing kio-extras-0:26.08 100% |  10.9 MiB/s |   2.8 MiB |  00m00s
[467/491] Installing kpipewire-0:6.8.2- 100% |   5.9 MiB/s | 848.6 KiB |  00m00s
[468/491] Installing xdg-desktop-portal 100% |  17.0 MiB/s |   2.2 MiB |  00m00s
[469/491] Installing plasma-integration 100% |   5.8 MiB/s | 487.2 KiB |  00m00s
[470/491] Installing kf6-frameworkinteg 100% |   2.4 MiB/s | 185.5 KiB |  00m00s
[471/491] Installing plasma-workspace-0 100% |  39.7 MiB/s |  35.4 MiB |  00m01s
>>> Running %post scriptlet: plasma-workspace-0:6.8.2-20.2.or.riscv64
>>> Finished %post scriptlet: plasma-workspace-0:6.8.2-20.2.or.riscv64
>>> Scriptlet output:
>>> Created symlink '/etc/systemd/user/plasma-core.target.wants/plasma-ksmserver.service' → '/usr/lib/systemd/user/plasma-ksmserver.service'.
>>> Created symlink '/etc/systemd/user/plasma-core.target.wants/plasma-plasmashell.service' → '/usr/lib/systemd/user/plasma-plasmashell.service'.
>>> 
>>> Running %pre scriptlet: plasma-login-manager-0:6.8.2-14.2.or.riscv64
>>> Finished %pre scriptlet: plasma-login-manager-0:6.8.2-14.2.or.riscv64
>>> Scriptlet output:
>>> Creating group 'plasmalogin' with GID 984.
>>> Creating user 'plasmalogin' (PLASMALOGIN Greeter Account) with UID 984 and GID 984.
>>> 
[472/491] Installing plasma-login-manag 100% |  10.3 MiB/s |   1.6 MiB |  00m00s
[473/491] Upgrading glibc-locale-base-0 100% |   9.2 MiB/s |   6.2 MiB |  00m01s
[474/491] Removing glib-0:2.87.1-17.1.o 100% | 943.0   B/s |  67.0   B |  00m00s
[475/491] Removing libmount-0:2.42.4-17 100% | 105.0   B/s |   4.0   B |  00m00s
[476/491] Removing gmp-0:6.3.0-3.36.or. 100% | 404.0   B/s |  17.0   B |  00m00s
[477/491] Removing sqlite-0:3.54.1-11.2 100% | 318.0   B/s |  14.0   B |  00m00s
[478/491] Removing libstdc++-0:16.2.0-1 100% | 400.0   B/s |  20.0   B |  00m00s
[479/491] Removing libselinux-0:3.10-8. 100% |  93.0   B/s |   4.0   B |  00m00s
[480/491] Removing pcre2-0:10.49-15.2.o 100% | 622.0   B/s |  33.0   B |  00m00s
[481/491] Removing systemd-libs-0:261.1 100% | 333.0   B/s |  16.0   B |  00m00s
[482/491] Removing p11-kit-0:0.26.5-10. 100% | 711.0   B/s |  37.0   B |  00m00s
[483/491] Removing libblkid-0:2.42.4-17 100% | 121.0   B/s |   5.0   B |  00m00s
[484/491] Removing libuuid-0:2.42.4-17. 100% | 153.0   B/s |   6.0   B |  00m00s
[485/491] Removing zstd-0:1.5.7-5.5.or. 100% | 480.0   B/s |  24.0   B |  00m00s
[486/491] Removing xz-0:5.8.4-7.3.or.ri 100% |   2.1 KiB/s |  82.0   B |  00m00s
[487/491] Removing libsmartcols-0:2.42. 100% | 190.0   B/s |   4.0   B |  00m00s
[488/491] Removing glibc-locale-base-0: 100% |   2.4 KiB/s |  44.0   B |  00m00s
[489/491] Removing bzip2-0:1.0.8-3.28.o 100% |   1.8 KiB/s |  37.0   B |  00m00s
[490/491] Removing zlib-ng-compat-0:2.3 100% |   1.0 KiB/s |  10.0   B |  00m00s
[491/491] Removing glibc-0:2.44+git2026 100% |   6.0   B/s | 125.0   B |  00m18s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' kpipewire
```

Exit: 0.

```text
kpipewire-6.8.2-6.1.nor.it20261201on.riscv64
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
kf6-kpty 0:6.32.0-17.1.or.riscv64
openssl 0:4.1.0-22.1.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
libxcb 0:1.17.0-6.13.or.riscv64
libX11 0:1.8.13-9.5.or.riscv64
libXrender 0:0.9.12-8.4.or.riscv64
libglvnd-egl 0:1.7.0-9.2.or.riscv64
libXi 0:1.8.3-5.4.or.riscv64
libXfixes 0:6.0.2-8.2.or.riscv64
mpfr 0:4.2.2-3.25.or.riscv64
opus 0:1.5.2-4.22.or.riscv64
libogg 0:1.3.6-6.2.or.riscv64
libvorbis 0:1.3.7-9.8.or.riscv64
libcom_err 0:1.47.4-9.17.or.riscv64
libuuid 0:2.42.4-17.5.or.riscv64
libSM 0:1.2.6-5.4.or.riscv64
libblkid 0:2.42.4-17.5.or.riscv64
libmount 0:2.42.4-17.5.or.riscv64
glib 0:2.87.1-17.5.or.riscv64
shared-mime-info 0:2.4-5.21.or.riscv64
gdk-pixbuf 0:2.44.6-14.4.or.riscv64
libXcursor 0:1.2.3-4.2.or.riscv64
libXtst 0:1.2.5-5.4.or.riscv64
libXft 0:2.3.8-3.30.or.riscv64
… 465 output lines omitted here; the complete original log is linked below …
kscreenlocker 0:6.8.2-18.5.or.riscv64
plasma-workspace-libs 0:6.8.2-20.2.or.riscv64
milou 0:6.8.2-18.5.or.riscv64
kirigami-addons 0:1.12.1-7.11.or.riscv64
kf6-kquickcharts 0:6.32.0-15.1.or.riscv64
union 0:6.8.2-2.5.or.riscv64
qqc2-breeze-style 0:6.8.2-13.6.or.riscv64
libkscreen-devel 0:6.8.2-18.3.or.riscv64
libkscreen-plugin 0:6.8.2-18.3.or.riscv64
gpgme 0:2.3.1-8.1.or.riscv64
qt6-qtbase-private-devel 0:6.12.1-14.1.or.riscv64
kf6-kdesu 0:6.32.0-17.1.or.riscv64
kf6-kuserfeedback 0:6.32.0-17.1.or.riscv64
qt6-qtquicktimeline 0:6.12.1-8.2.or.riscv64
qt6-qtquick3d 0:6.12.1-9.1.or.riscv64
qt6-qtwayland 0:6.12.1-9.2.or.riscv64
kf6-kdbusaddons-tools 0:6.32.0-17.1.or.riscv64
kde-cli-tools 0:6.8.2-18.4.or.riscv64
polkit-qt 0:0.200.0-2.38.or.riscv64
kf6-kauth 0:6.32.0-20.1.or.riscv64
libksysguard-plugins 0:6.8.2-16.5.or.riscv64
libksysguard 0:6.8.2-16.5.or.riscv64
ksystemstats 0:6.8.2-18.3.or.riscv64
libqaccessibilityclient 0:0.6.0-3.38.or.riscv64
poppler 0:25.11.0-9.7.or.riscv64
qt6-qtimageformats 0:6.12.1-8.2.or.riscv64
kf6-kimageformats 0:6.32.0-16.1.or.riscv64
kscreen 0:6.8.2-18.5.or.riscv64
xkeyboard-config 0:2.46-3.40.or.riscv64
Xwayland 0:24.1.11-13.8.or.riscv64
kf6-kholidays 0:6.32.0-17.1.or.riscv64
kf6-kholidays-devel 0:6.32.0-17.1.or.riscv64
knighttime 0:6.8.2-16.4.or.riscv64
breeze-cursors 0:6.8.2-18.3.or.noarch
breeze 0:6.8.2-18.3.or.riscv64
libssh-config 0:0.12.2-7.3.or.noarch
libssh 0:0.12.2-7.3.or.riscv64
ffmpeg 0:9.0.2-13.1.or.riscv64
qt6-qtmultimedia 0:6.12.1-8.1.or.riscv64
qt6-qtspeech 0:6.12.1-6.2.or.riscv64
kf6-ktextwidgets 0:6.32.0-20.1.or.riscv64
kdialog 0:26.08.1-9.4.or.riscv64
kwin 0:6.8.2-19.5.or.riscv64
kf6-ktexteditor 0:6.32.0-17.1.or.riscv64
kf6-kfilemetadata 0:6.32.0-19.1.or.riscv64
kf6-baloo 0:6.32.0-19.1.or.riscv64
kio-extras 0:26.08.1-9.5.or.riscv64
plasma-workspace 0:6.8.2-20.2.or.riscv64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/bin/kpipewireheadlesstest /usr/bin/recordme /usr/bin/xdp-recordme /usr/share/applications/org.kde.kpipewireheadlesstest.desktop /usr/share/applications/org.kde.recordme.desktop
```

Exit: 0.

```text
kpipewire
kpipewire
kpipewire
kpipewire
kpipewire
```

#### rpm-verify

```sh
rpm -V kpipewire
```

Exit: 0.

```text

```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libKPipeWire.so.6'"'"'); print("library load OK")'
```

Exit: 0.

```text
library load OK
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/bin/kpipewireheadlesstest /usr/bin/recordme /usr/bin/xdp-recordme /usr/share/applications/org.kde.kpipewireheadlesstest.desktop /usr/share/applications/org.kde.recordme.desktop
```

Exit: 0.

```text
kpipewire
kpipewire
kpipewire
kpipewire
kpipewire
```

#### inventory-rpm-integrity

```sh
rpm -V kpipewire
```

Exit: 0.

```text

```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/kpipewire/riscv64-tests-on/manifest.json).

## tests ON — skipped, prerequisite-limited and failed entries

<details open>
<summary>/usr/bin/kpipewireheadlesstest — Environment prerequisites missing</summary>

Live recording entry requires an active Wayland desktop session; --help is not counted as test execution.

Prerequisites: Wayland compositor with screencast protocol; PipeWire daemon and session manager; xdg-desktop-portal screencast backend; portal source selection/permission and recording output verification.

**Candidate command and known arguments (not executed):**

```sh
/usr/bin/kpipewireheadlesstest
```

Exit: not applicable. No process output exists because the entry was not executed.

</details>

<details open>
<summary>/usr/bin/recordme — Environment prerequisites missing</summary>

Live recording entry requires an active Wayland desktop session; --help is not counted as test execution.

Prerequisites: Wayland compositor with screencast protocol; PipeWire daemon and session manager; xdg-desktop-portal screencast backend; portal source selection/permission and recording output verification.

**Candidate command and known arguments (not executed):**

```sh
/usr/bin/recordme
```

Exit: not applicable. No process output exists because the entry was not executed.

</details>

<details open>
<summary>/usr/bin/xdp-recordme — Environment prerequisites missing</summary>

Live recording entry requires an active Wayland desktop session; --help is not counted as test execution.

Prerequisites: Wayland compositor with screencast protocol; PipeWire daemon and session manager; xdg-desktop-portal screencast backend; portal source selection/permission and recording output verification.

**Candidate command and known arguments (not executed):**

```sh
/usr/bin/xdp-recordme
```

Exit: not applicable. No process output exists because the entry was not executed.

</details>

