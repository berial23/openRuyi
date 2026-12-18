# kpipewire — x86_64 commands and output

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/kpipewire-6.8.2-6.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  13.6 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package                       Arch   Version                                  Repository              Size
Upgrading:
 glibc                        x86_64 0:2.44+git20261107.c5c6fc6f449d-26.20.or Base                 6.4 MiB
   replacing glibc            x86_64 0:2.44+git20261107.c5c6fc6f449d-26.3.or  openruyi-bootstrap   6.5 MiB
 libxml2                      x86_64 0:2.14.5-8.71.or                         Base                 1.5 MiB
   replacing libxml2          x86_64 0:2.14.5-8.70.or                         openruyi-bootstrap   1.5 MiB
 python3                      x86_64 0:3.15.2-18.10.or                        Base                31.5 KiB
   replacing python3          x86_64 0:3.14.9-16.1.or                         openruyi-bootstrap  31.5 KiB
 python3-libs                 x86_64 0:3.15.2-18.10.or                        Base                47.6 MiB
   replacing python3-libs     x86_64 0:3.14.9-16.1.or                         openruyi-bootstrap  44.1 MiB
 systemd-libs                 x86_64 0:262.2-29.10.or                         Base                 2.4 MiB
   replacing systemd-libs     x86_64 0:262.2-29.1.or                          openruyi-bootstrap   2.4 MiB
 xz                           x86_64 0:5.8.4-7.5.or                           Base               679.9 KiB
   replacing xz               x86_64 0:5.8.4-7.3.or                           openruyi-bootstrap 692.2 KiB
 zlib-ng-compat               x86_64 0:2.3.3-10.61.or                         Base               178.6 KiB
   replacing zlib-ng-compat   x86_64 0:2.3.3-10.57.or                         openruyi-bootstrap 178.7 KiB
Installing:
 kpipewire                    x86_64 0:6.8.2-6.1.nor.it20261201off            @commandline       631.4 KiB
Installing dependencies:
 SDL2                         x86_64 0:2.32.10-8.6.or                         Base                 1.8 MiB
 alsa-lib                     x86_64 0:1.2.15.3-9.20.or                       Base                 1.5 MiB
… 621 output lines omitted here; the complete original log is linked below …
[176/197] Installing qt6-qtbase-gui-0:6 100% |  70.8 MiB/s |  26.3 MiB |  00m00s
[177/197] Installing qt6-qtsvg-0:6.12.1 100% |  12.3 MiB/s | 918.8 KiB |  00m00s
[178/197] Installing qt6-qtdeclarative- 100% |  62.9 MiB/s |  70.6 MiB |  00m01s
[179/197] Installing kf6-kcoreaddons-0: 100% |  13.7 MiB/s |   2.3 MiB |  00m00s
[180/197] Installing kf6-ki18n-0:6.32.0 100% |  86.5 MiB/s |  17.7 MiB |  00m00s
[181/197] Installing iso-codes-0:4.18.0 100% |  42.4 MiB/s |  21.6 MiB |  00m01s
[182/197] Installing gstreamer-plugins- 100% |  49.1 MiB/s |   6.6 MiB |  00m00s
[183/197] Installing pulseaudio-0:17.0- 100% |  29.9 MiB/s |   5.1 MiB |  00m00s
>>> Running %post scriptlet: pulseaudio-0:17.0-11.21.or.x86_64
>>> Finished %post scriptlet: pulseaudio-0:17.0-11.21.or.x86_64
>>> Scriptlet output:
>>> Created symlink '/etc/systemd/user/sockets.target.wants/pulseaudio.socket' → '/usr/lib/systemd/user/pulseaudio.socket'.
>>> Created symlink '/etc/systemd/user/default.target.wants/pulseaudio.service' → '/usr/lib/systemd/user/pulseaudio.service'.
>>> 
[184/197] Installing libcanberra-0:0.30 100% |   3.9 MiB/s | 244.6 KiB |  00m00s
[185/197] Installing pipewire-0:1.5.84- 100% |  41.0 MiB/s |  44.1 MiB |  00m01s
>>> Running %post scriptlet: pipewire-0:1.5.84-12.27.or.x86_64
>>> Finished %post scriptlet: pipewire-0:1.5.84-12.27.or.x86_64
>>> Scriptlet output:
>>> Created symlink '/etc/systemd/user/default.target.wants/pipewire.service' → '/usr/lib/systemd/user/pipewire.service'.
>>> Created symlink '/etc/systemd/user/sockets.target.wants/pipewire.socket' → '/usr/lib/systemd/user/pipewire.socket'.
>>> Created symlink '/etc/systemd/user/default.target.wants/pipewire-pulse.service' → '/usr/lib/systemd/user/pipewire-pulse.service'.
>>> Created symlink '/etc/systemd/user/sockets.target.wants/pipewire-pulse.socket' → '/usr/lib/systemd/user/pipewire-pulse.socket'.
>>> 
[186/197] Installing pipewire-jack-0:1. 100% |  15.5 MiB/s | 523.0 KiB |  00m00s
[187/197] Installing libssh-config-0:0. 100% |  56.9 KiB/s | 816.0   B |  00m00s
[188/197] Installing libssh-0:0.12.2-7. 100% |  18.9 MiB/s | 640.1 KiB |  00m00s
[189/197] Installing ffmpeg-0:9.0.2-13. 100% | 151.0 MiB/s |  22.2 MiB |  00m00s
[190/197] Installing kpipewire-0:6.8.2- 100% |  14.2 MiB/s | 639.1 KiB |  00m00s
[191/197] Removing systemd-libs-0:262.2 100% | 636.0   B/s |  14.0   B |  00m00s
[192/197] Removing libxml2-0:2.14.5-8.7 100% |   1.3 KiB/s |  18.0   B |  00m00s
[193/197] Removing python3-0:3.14.9-16. 100% | 521.0   B/s |  12.0   B |  00m00s
[194/197] Removing python3-libs-0:3.14. 100% |   8.5 KiB/s |   2.3 KiB |  00m00s
[195/197] Removing xz-0:5.8.4-7.3.or.x8 100% |   2.2 KiB/s |  82.0   B |  00m00s
[196/197] Removing zlib-ng-compat-0:2.3 100% | 666.0   B/s |  10.0   B |  00m00s
[197/197] Removing glibc-0:2.44+git2026 100% |  18.0   B/s | 126.0   B |  00m07s
>>> Running %triggerin scriptlet: systemd-0:262.2-29.10.or.x86_64
>>> Finished %triggerin scriptlet: systemd-0:262.2-29.10.or.x86_64
>>> Scriptlet output:
>>> Creating group 'pulse-access' with GID 990.
>>> Creating group 'pulse-rt' with GID 989.
>>> Creating group 'pipewire' with GID 988.
>>> Creating user 'pipewire' (PipeWire System Daemon) with UID 988 and GID 988.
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
kpipewire-6.8.2-6.1.nor.it20261201off.x86_64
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
gpg-pubkey 0:0ecf7bb14ffa0e0f280c91833db57260939a6f60-6a59e7fe.(none)
publicsuffix-list 0:20260701-6.9.or.x86_64
openruyi-release 0:2-11.9.or.x86_64
setup 0:2.15-11.30.or.noarch
filesystem 0:3.18-16.18.or.x86_64
pipewire-jack 0:1.5.84-12.27.or.x86_64
libgcc-s 0:16.2.0-16.4.or.x86_64
libstdc++ 0:16.2.0-16.4.or.x86_64
libgpg-error 0:1.61-6.2.or.x86_64
ncurses 0:6.5-9.46.or.x86_64
bash 0:5.3.3-9.3.or.x86_64
bzip2 0:1.0.8-3.107.or.x86_64
zstd 0:1.5.7-5.7.or.x86_64
readline 0:8.3-5.72.or.x86_64
libssh 0:0.12.2-7.4.or.x86_64
libssh-config 0:0.12.2-7.4.or.noarch
sqlite 0:3.54.1-11.2.or.x86_64
pcre2 0:10.49-15.2.or.x86_64
libselinux 0:3.10-8.84.or.x86_64
libassuan 0:3.0.2-6.2.or.x86_64
gmp 0:6.3.0-3.105.or.x86_64
fmt 0:12.1.0-7.18.or.x86_64
libffi 0:3.8.0-8.10.or.x86_64
libunistring 0:1.4.2-6.10.or.x86_64
… 190 output lines omitted here; the complete original log is linked below …
libpwquality 0:1.4.5-10.84.or.x86_64
polkit 0:126-8.3.or.x86_64
rtkit 0:0.14-6.2.or.x86_64
kbd 0:2.9.0-8.21.or.x86_64
systemd-udev 0:262.2-29.10.or.x86_64
libgudev 0:238-6.3.or.x86_64
libusb 0:1.0.29-5.3.or.x86_64
libgusb 0:0.4.9-4.26.or.x86_64
cmake-filesystem 0:4.4.5-19.4.or.x86_64
linux-headers 0:7.3.5-14.2.or.x86_64
pkgconf-m4 0:3.0.11-9.2.or.noarch
pkgconf-pkg-config 0:3.0.11-9.2.or.x86_64
hwdata 0:0.407-9.18.or.noarch
libpciaccess 0:0.18-5.50.or.x86_64
libdrm 0:2.4.134-12.2.or.x86_64
libgbm 0:26.3.1-31.3.or.x86_64
libva 0:2.23.0-7.24.or.x86_64
hicolor-icon-theme 0:0.18-5.3.or.noarch
xorgproto 0:2025.1-7.6.or.noarch
libXau-devel 0:1.0.12-8.6.or.x86_64
libxcb-devel 0:1.17.0-6.20.or.x86_64
xcb-util-devel 0:0.4.1-5.27.or.x86_64
xz-devel 0:5.8.4-7.5.or.x86_64
zlib-ng-compat-devel 0:2.3.3-10.61.or.x86_64
libxcrypt-devel 0:4.5.2-7.24.or.x86_64
glibc-devel 0:2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
libxml2-devel 0:2.14.5-8.71.or.x86_64
libxkbcommon-devel 0:1.13.0-5.58.or.x86_64
libxkbcommon-x11-devel 0:1.13.0-5.58.or.x86_64
libwacom-data 0:2.17.0-7.26.or.noarch
libwacom 0:2.17.0-7.26.or.x86_64
libinput 0:1.32.0-13.3.or.x86_64
color-rpm-macros 0:1-2.27.or.noarch
colord 0:1.4.8-10.23.or.x86_64
gtk3 0:3.24.52-12.1.or.x86_64
avahi 0:0.9~rc5-9.3.or.x86_64
cups 0:2.4.20-17.3.or.x86_64
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
qt6-qtbase-gui 0:6.12.1-14.6.or.x86_64
qt6-qtsvg 0:6.12.1-9.5.or.x86_64
qt6-qtdeclarative 0:6.12.1-15.5.or.x86_64
kf6-kcoreaddons 0:6.32.0-20.3.or.x86_64
kf6-ki18n 0:6.32.0-17.4.or.x86_64
iso-codes 0:4.18.0-7.21.or.noarch
gstreamer-plugins-base 0:1.27.50-8.21.or.x86_64
pulseaudio 0:17.0-11.21.or.x86_64
libcanberra 0:0.30-3.80.or.x86_64
pipewire 0:1.5.84-12.27.or.x86_64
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

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/kpipewire/x86_64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/kpipewire-6.8.2-6.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.7 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package                          Arch   Version                                  Repository              Size
Upgrading:
 bzip2                           x86_64 0:1.0.8-3.126.or                         Base               166.3 KiB
   replacing bzip2               x86_64 0:1.0.8-3.107.or                         openruyi-bootstrap 166.5 KiB
 glib                            x86_64 0:2.90.2-19.4.or                         Base                 5.8 MiB
   replacing glib                x86_64 0:2.87.1-17.1.or                         openruyi-bootstrap   5.8 MiB
 glibc                           x86_64 0:2.44+git20261107.c5c6fc6f449d-26.20.or Base                 6.4 MiB
   replacing glibc               x86_64 0:2.44+git20261107.c5c6fc6f449d-26.3.or  openruyi-bootstrap   6.5 MiB
 gmp                             x86_64 0:6.3.0-3.109.or                         Base               797.5 KiB
   replacing gmp                 x86_64 0:6.3.0-3.105.or                         openruyi-bootstrap 801.6 KiB
 gnutls-libs                     x86_64 0:3.8.13-11.57.or                        Base                 2.3 MiB
   replacing gnutls-libs         x86_64 0:3.8.13-11.56.or                        openruyi-bootstrap   2.3 MiB
 libblkid                        x86_64 0:2.42.4-17.11.or                        Base               263.0 KiB
   replacing libblkid            x86_64 0:2.42.4-17.2.or                         openruyi-bootstrap 263.0 KiB
 libffi                          x86_64 0:3.8.0-8.11.or                          Base                51.3 KiB
   replacing libffi              x86_64 0:3.8.0-8.10.or                          openruyi-bootstrap  55.4 KiB
 libidn2                         x86_64 0:2.3.8-6.9.or                           Base               261.2 KiB
   replacing libidn2             x86_64 0:2.3.8-6.8.or                           openruyi-bootstrap 261.3 KiB
 libmount                        x86_64 0:2.42.4-17.11.or                        Base               374.7 KiB
   replacing libmount            x86_64 0:2.42.4-17.2.or                         openruyi-bootstrap 378.8 KiB
 libselinux                      x86_64 0:3.10-8.94.or                           Base               195.4 KiB
… 1570 output lines omitted here; the complete original log is linked below …
[478/509] Installing kio-extras-0:26.08 100% |  40.8 MiB/s |   3.2 MiB |  00m00s
[479/509] Installing kpipewire-0:6.8.2- 100% |  24.9 MiB/s | 968.5 KiB |  00m00s
[480/509] Installing xdg-desktop-portal 100% |  40.3 MiB/s |   2.4 MiB |  00m00s
[481/509] Installing plasma-integration 100% |  18.8 MiB/s | 520.0 KiB |  00m00s
[482/509] Installing kf6-frameworkinteg 100% |   7.3 MiB/s | 202.2 KiB |  00m00s
[483/509] Installing plasma-workspace-0 100% |  58.1 MiB/s |  38.0 MiB |  00m01s
>>> Running %post scriptlet: plasma-workspace-0:6.8.2-20.7.or.x86_64
>>> Finished %post scriptlet: plasma-workspace-0:6.8.2-20.7.or.x86_64
>>> Scriptlet output:
>>> Created symlink '/etc/systemd/user/plasma-core.target.wants/plasma-ksmserver.service' → '/usr/lib/systemd/user/plasma-ksmserver.service'.
>>> Created symlink '/etc/systemd/user/plasma-core.target.wants/plasma-plasmashell.service' → '/usr/lib/systemd/user/plasma-plasmashell.service'.
>>> 
>>> Running %pre scriptlet: plasma-login-manager-0:6.8.2-14.7.or.x86_64
>>> Finished %pre scriptlet: plasma-login-manager-0:6.8.2-14.7.or.x86_64
>>> Scriptlet output:
>>> Creating group 'pipewire' with GID 984.
>>> Creating user 'pipewire' (PipeWire System Daemon) with UID 984 and GID 984.
>>> Creating group 'plasmalogin' with GID 983.
>>> Creating user 'plasmalogin' (PLASMALOGIN Greeter Account) with UID 983 and GID 983.
>>> 
[484/509] Installing plasma-login-manag 100% |  58.8 KiB/s |   1.7 MiB |  00m30s
[485/509] Removing glib-0:2.87.1-17.1.o 100% |   2.5 KiB/s |  68.0   B |  00m00s
[486/509] Removing gnutls-libs-0:3.8.13 100% | 600.0   B/s |   9.0   B |  00m00s
[487/509] Removing libmount-0:2.42.4-17 100% | 555.0   B/s |   5.0   B |  00m00s
[488/509] Removing systemd-libs-0:262.2 100% | 636.0   B/s |  14.0   B |  00m00s
[489/509] Removing p11-kit-0:0.26.5-10. 100% |   2.7 KiB/s |  38.0   B |  00m00s
[490/509] Removing libselinux-0:3.10-8. 100% | 666.0   B/s |   4.0   B |  00m00s
[491/509] Removing libxml2-0:2.14.5-8.7 100% |   2.0 KiB/s |  18.0   B |  00m00s
[492/509] Removing libblkid-0:2.42.4-17 100% | 235.0   B/s |   4.0   B |  00m00s
[493/509] Removing pcre2-0:10.49-15.2.o 100% |   1.8 KiB/s |  32.0   B |  00m00s
[494/509] Removing libsmartcols-0:2.42. 100% | 500.0   B/s |   4.0   B |  00m00s
[495/509] Removing libtasn1-0:4.21.0-6. 100% |   5.5 KiB/s |  62.0   B |  00m00s
[496/509] Removing nettle-0:3.10.2-3.10 100% |   2.8 KiB/s |  31.0   B |  00m00s
[497/509] Removing gmp-0:6.3.0-3.105.or 100% |   1.8 KiB/s |  17.0   B |  00m00s
[498/509] Removing libstdc++-0:16.2.0-1 100% |   1.8 KiB/s |  20.0   B |  00m00s
[499/509] Removing libidn2-0:2.3.8-6.8. 100% |   2.0 KiB/s |  20.0   B |  00m00s
[500/509] Removing python3-0:3.14.9-16. 100% | 857.0   B/s |  12.0   B |  00m00s
[501/509] Removing python3-libs-0:3.14. 100% |   6.1 KiB/s |   2.3 KiB |  00m00s
[502/509] Removing sqlite-0:3.54.1-11.2 100% |   1.0 KiB/s |  14.0   B |  00m00s
[503/509] Removing xz-0:5.8.4-7.3.or.x8 100% |   3.1 KiB/s |  82.0   B |  00m00s
[504/509] Removing libuuid-0:2.42.4-17. 100% | 583.0   B/s |   7.0   B |  00m00s
[505/509] Removing zstd-0:1.5.7-5.7.or. 100% |   2.0 KiB/s |  24.0   B |  00m00s
[506/509] Removing bzip2-0:1.0.8-3.107. 100% |   1.8 KiB/s |  37.0   B |  00m00s
[507/509] Removing libffi-0:3.8.0-8.10. 100% | 411.0   B/s |   7.0   B |  00m00s
[508/509] Removing zlib-ng-compat-0:2.3 100% | 714.0   B/s |  10.0   B |  00m00s
[509/509] Removing glibc-0:2.44+git2026 100% |  23.0   B/s | 126.0   B |  00m05s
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
kpipewire-6.8.2-6.1.nor.it20261201on.x86_64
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
kf6-kdbusaddons-tools 0:6.32.0-17.2.or.x86_64
publicsuffix-list 0:20260701-6.9.or.x86_64
openruyi-release 0:2-11.9.or.x86_64
setup 0:2.15-11.30.or.noarch
filesystem 0:3.18-16.18.or.x86_64
kf6-ktexteditor 0:6.32.0-17.2.or.x86_64
libgcc-s 0:16.2.0-16.4.or.x86_64
libgpg-error 0:1.61-6.2.or.x86_64
ncurses 0:6.5-9.46.or.x86_64
bash 0:5.3.3-9.3.or.x86_64
kf6-baloo 0:6.32.0-19.4.or.x86_64
readline 0:8.3-5.72.or.x86_64
kf6-kfilemetadata 0:6.32.0-19.2.or.x86_64
kpipewire 0:6.8.2-6.1.nor.it20261201on.x86_64
libassuan 0:3.0.2-6.2.or.x86_64
fmt 0:12.1.0-7.18.or.x86_64
kf6-frameworkintegration-plugin 0:6.32.0-17.2.or.x86_64
libunistring 0:1.4.2-6.10.or.x86_64
libgcrypt 0:1.12.4-5.2.or.x86_64
attr 0:2.6.0-9.2.or.x86_64
acl 0:2.3.2-10.75.or.x86_64
libcap 0:2.76-5.123.or.x86_64
json-c 0:0.19-8.1.or.x86_64
plasma-integration 0:6.8.2-15.4.or.x86_64
… 466 output lines omitted here; the complete original log is linked below …
libplasma 0:6.8.2-20.10.or.x86_64
kscreenlocker 0:6.8.2-18.9.or.x86_64
plasma-workspace-libs 0:6.8.2-20.7.or.x86_64
milou 0:6.8.2-18.9.or.x86_64
kirigami-addons 0:1.12.1-7.32.or.x86_64
gpg-pubkey 0:0ecf7bb14ffa0e0f280c91833db57260939a6f60-6a59e7fe.(none)
kf6-kquickcharts 0:6.32.0-15.4.or.x86_64
union 0:6.8.2-2.10.or.x86_64
qqc2-breeze-style 0:6.8.2-13.10.or.x86_64
libkscreen-devel 0:6.8.2-18.4.or.x86_64
libkscreen-plugin 0:6.8.2-18.4.or.x86_64
xdg-desktop-portal 0:1.22.1-9.3.or.x86_64
kf6-kpty 0:6.32.0-17.2.or.x86_64
kf6-kdesu 0:6.32.0-17.2.or.x86_64
kf6-kuserfeedback 0:6.32.0-17.4.or.x86_64
qt6-qtquicktimeline 0:6.12.1-8.5.or.x86_64
qt6-qtquick3d 0:6.12.1-9.5.or.x86_64
qt6-qtwayland 0:6.12.1-9.5.or.x86_64
kde-cli-tools 0:6.8.2-18.5.or.x86_64
polkit-qt 0:0.200.0-2.78.or.x86_64
kf6-kauth 0:6.32.0-20.2.or.x86_64
libksysguard-plugins 0:6.8.2-16.10.or.x86_64
libksysguard 0:6.8.2-16.10.or.x86_64
ksystemstats 0:6.8.2-18.4.or.x86_64
libqaccessibilityclient 0:0.6.0-3.79.or.x86_64
poppler 0:25.11.0-9.25.or.x86_64
qt6-qtimageformats 0:6.12.1-8.5.or.x86_64
kf6-kimageformats 0:6.32.0-16.2.or.x86_64
kscreen 0:6.8.2-18.8.or.x86_64
gtk3-devel 0:3.24.52-12.1.or.x86_64
avahi-devel 0:0.9~rc5-9.3.or.x86_64
cups-devel 0:2.4.20-17.3.or.x86_64
qt6-qtbase-private-devel 0:6.12.1-14.6.or.x86_64
xkeyboard-config 0:2.46-3.58.or.x86_64
Xwayland 0:24.1.11-13.13.or.x86_64
kf6-kholidays 0:6.32.0-17.4.or.x86_64
kf6-kholidays-devel 0:6.32.0-17.4.or.x86_64
knighttime 0:6.8.2-16.4.or.x86_64
breeze-cursors 0:6.8.2-18.4.or.noarch
breeze 0:6.8.2-18.4.or.x86_64
libssh-config 0:0.12.2-7.4.or.noarch
libssh 0:0.12.2-7.4.or.x86_64
ffmpeg 0:9.0.2-13.2.or.x86_64
qt6-qtmultimedia 0:6.12.1-8.5.or.x86_64
qt6-qtspeech 0:6.12.1-6.4.or.x86_64
kf6-ktextwidgets 0:6.32.0-20.2.or.x86_64
kdialog 0:26.08.1-9.5.or.x86_64
kwin 0:6.8.2-19.9.or.x86_64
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

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/kpipewire/x86_64-tests-on/manifest.json).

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

