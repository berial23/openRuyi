# opencv — riscv64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 11 | 11 | 0 |
| Failed | 5 | 5 | 0 |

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/opencv-5.1.0-3.1.nor.it20261201off.riscv64.rpm /bundle/rpms/libtiff-4.7.2-8.2.or.riscv64.rpm xorg-server-xvfb
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.6 MiB/s |  23.4 MiB |  00m01s
Repositories loaded.
Package                       Arch    Version                       Repository        Size
Installing:
 libtiff                      riscv64 0:4.7.2-8.2.or                @commandline   1.7 MiB
 opencv                       riscv64 0:5.1.0-3.1.nor.it20261201off @commandline  22.7 MiB
 xorg-server-xvfb             riscv64 0:21.1.21-5.6.or              Base           1.7 MiB
Installing dependencies:
 SDL2                         riscv64 0:2.32.10-8.3.or              Base           1.6 MiB
 abseil-cpp                   riscv64 0:20260817.0-15.1.or          Base           2.0 MiB
 alsa-lib                     riscv64 0:1.2.15.3-9.11.or            Base           1.4 MiB
 at-spi2-core                 riscv64 0:2.58.2-5.13.or              Base         984.0 KiB
 audit                        riscv64 0:4.2.1-9.2.or                Base         923.9 KiB
 authselect                   riscv64 0:1.6.1-13.6.or               Base         203.4 KiB
 boost                        riscv64 0:1.89.0-5.50.or              Base          14.7 MiB
 brotli                       riscv64 0:1.2.1-13.2.or               Base         786.8 KiB
 cairo                        riscv64 0:1.18.4-3.42.or              Base           1.6 MiB
 cairo-gobject                riscv64 0:1.18.4-3.42.or              Base          37.7 KiB
 cracklib                     riscv64 0:2.10.3-5.2.or               Base           9.0 MiB
 dav1d                        riscv64 0:1.5.3-4.29.or               Base         585.3 KiB
 dbus                         riscv64 0:1.16.2-18.1.or              Base         571.8 KiB
 dbus-broker                  riscv64 0:37-7.2.or                   Base         208.7 KiB
 dbus-common                  noarch  0:1.16.2-18.1.or              Base          16.0 KiB
… 424 output lines omitted here; the complete original log is linked below …
[121/152] Installing zimg-0:3.0.6-4.23. 100% |  13.1 MiB/s | 214.5 KiB |  00m00s
[122/152] Installing xeve-0:0.5.1-4.16. 100% |  57.3 MiB/s |   1.4 MiB |  00m00s
[123/152] Installing xevd-0:0.5.0-6.16. 100% |  12.4 MiB/s | 254.5 KiB |  00m00s
[124/152] Installing vmaf-0:3.0.0-2.35. 100% |  59.5 MiB/s |   5.7 MiB |  00m00s
[125/152] Installing vid.stab-0:1.1.1-2 100% |   2.4 MiB/s |  82.4 KiB |  00m00s
[126/152] Installing srt-0:1.5.4-5.30.o 100% |  46.7 MiB/s |   2.8 MiB |  00m00s
[127/152] Installing soxr-0:0.1.3-5.2.o 100% |   5.6 MiB/s | 132.4 KiB |  00m00s
[128/152] Installing snappy-0:1.2.2-8.7 100% |   2.6 MiB/s |  45.8 KiB |  00m00s
[129/152] Installing libvpx-0:1.15.2-9. 100% |  47.2 MiB/s |   1.5 MiB |  00m00s
[130/152] Installing liblc3-0:1.1.3-6.2 100% |   7.1 MiB/s | 182.6 KiB |  00m00s
[131/152] Installing fdk-aac-0:2.0.3-6. 100% |  39.1 MiB/s |   1.1 MiB |  00m00s
[132/152] Installing dav1d-0:1.5.3-4.29 100% |  23.9 MiB/s | 587.6 KiB |  00m00s
[133/152] Installing SDL2-0:2.32.10-8.3 100% |  43.1 MiB/s |   1.6 MiB |  00m00s
[134/152] Installing lzo-0:2.10-4.3.or. 100% |   9.6 MiB/s | 186.7 KiB |  00m00s
[135/152] Installing cairo-0:1.18.4-3.4 100% |  42.6 MiB/s |   1.6 MiB |  00m00s
[136/152] Installing harfbuzz-0:15.1.0- 100% |  55.1 MiB/s |   3.3 MiB |  00m00s
[137/152] Installing pango-0:1.57.0-6.1 100% |  26.5 MiB/s | 949.5 KiB |  00m00s
[138/152] Installing gstreamer-plugins- 100% |  43.2 MiB/s |   5.9 MiB |  00m00s
[139/152] Installing pulseaudio-0:17.0- 100% |  21.2 MiB/s |   4.4 MiB |  00m00s
>>> Running %post scriptlet: pulseaudio-0:17.0-11.9.or.riscv64
>>> Finished %post scriptlet: pulseaudio-0:17.0-11.9.or.riscv64
>>> Scriptlet output:
>>> Created symlink '/etc/systemd/user/sockets.target.wants/pulseaudio.socket' → '/usr/lib/systemd/user/pulseaudio.socket'.
>>> Created symlink '/etc/systemd/user/default.target.wants/pulseaudio.service' → '/usr/lib/systemd/user/pulseaudio.service'.
>>> 
[140/152] Installing libass-0:0.17.5-6. 100% |  10.8 MiB/s | 187.9 KiB |  00m00s
[141/152] Installing ffmpeg-0:9.0.2-13. 100% | 144.4 MiB/s |  18.0 MiB |  00m00s
[142/152] Installing cairo-gobject-0:1. 100% |   3.4 MiB/s |  38.6 KiB |  00m00s
[143/152] Installing gtk3-0:3.24.51-10. 100% | 121.6 MiB/s |  14.1 MiB |  00m00s
[144/152] Installing libfontenc-0:1.1.8 100% |   1.4 MiB/s |  30.0 KiB |  00m00s
[145/152] Installing libXfont2-0:2.0.7- 100% |   9.4 MiB/s | 211.3 KiB |  00m00s
[146/152] Installing tbb-0:2022.3.0-9.1 100% |  10.6 MiB/s | 260.1 KiB |  00m00s
[147/152] Installing openblas-0:0.3.31- 100% | 153.8 MiB/s |  19.2 MiB |  00m00s
[148/152] Installing xkeyboard-config-0 100% |  24.2 MiB/s |   3.3 MiB |  00m00s
[149/152] Installing libmd-0:1.1.0-4.23 100% |   2.0 MiB/s |  54.9 KiB |  00m00s
[150/152] Installing libXdmcp-0:1.1.5-3 100% |   1.1 MiB/s |  22.6 KiB |  00m00s
[151/152] Installing xorg-server-xvfb-0 100% |  69.4 MiB/s |   1.7 MiB |  00m00s
[152/152] Installing opencv-0:5.1.0-3.1 100% | 604.8 KiB/s |  22.7 MiB |  00m38s
>>> Running %triggerin scriptlet: systemd-0:262.2-29.2.or.riscv64
>>> Finished %triggerin scriptlet: systemd-0:262.2-29.2.or.riscv64
>>> Scriptlet output:
>>> Creating group 'pulse-access' with GID 991.
>>> Creating group 'pulse-rt' with GID 990.
>>> Creating group 'pulse' with GID 171.
>>> Creating user 'pulse' (PulseAudio System Daemon) with UID 171 and GID 171.
>>> 
Warning: skipped OpenPGP checks for 2 packages from repository: @commandline
Complete!
```

#### test-prerequisites-nevra

```sh
rpm -q --whatprovides --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' xorg-server-xvfb
```

Exit: 0.

```text
xorg-server-xvfb-21.1.21-5.6.or.riscv64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' opencv libtiff
```

Exit: 0.

```text
opencv-5.1.0-3.1.nor.it20261201off.riscv64
libtiff-4.7.2-8.2.or.riscv64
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
wayland-egl 0:1.26.0-10.2.or.riscv64
gpgme 0:2.3.1-8.1.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
opus 0:1.5.2-4.22.or.riscv64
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
libSM 0:1.2.6-5.4.or.riscv64
systemd-sysusers 0:262.2-29.2.or.riscv64
libgudev 0:238-6.2.or.riscv64
boost 0:1.89.0-5.50.or.riscv64
imath 0:3.2.2-6.13.or.riscv64
… 162 output lines omitted here; the complete original log is linked below …
twolame 0:0.4.0-4.2.or.riscv64
keyutils 0:1.6.3-6.3.or.riscv64
krb5 0:1.22.3-17.1.or.riscv64
libtirpc 0:1.3.7-4.39.or.riscv64
libsoup 0:3.7.1-9.13.or.riscv64
tinysparql 0:3.10.1-8.12.or.riscv64
abseil-cpp 0:20260817.0-15.1.or.riscv64
protobuf 0:36.2-12.2.or.riscv64
graphite2 0:1.3.15-6.1.or.riscv64
libxkbcommon 0:1.13.0-5.37.or.riscv64
libepoxy 0:1.5.10-5.2.or.riscv64
iso-codes 0:4.18.0-7.12.or.noarch
graphene 0:1.10.8-6.2.or.riscv64
libunwind 0:1.8.3-11.2.or.riscv64
gstreamer 0:1.27.50-8.15.or.riscv64
shared-mime-info 0:2.4-5.21.or.riscv64
gdk-pixbuf 0:2.44.6-14.4.or.riscv64
zimg 0:3.0.6-4.23.or.riscv64
xeve 0:0.5.1-4.16.or.riscv64
xevd 0:0.5.0-6.16.or.riscv64
vmaf 0:3.0.0-2.35.or.riscv64
vid.stab 0:1.1.1-2.21.or.riscv64
srt 0:1.5.4-5.30.or.riscv64
soxr 0:0.1.3-5.2.or.riscv64
snappy 0:1.2.2-8.7.or.riscv64
libvpx 0:1.15.2-9.9.or.riscv64
liblc3 0:1.1.3-6.2.or.riscv64
fdk-aac 0:2.0.3-6.3.or.riscv64
dav1d 0:1.5.3-4.29.or.riscv64
SDL2 0:2.32.10-8.3.or.riscv64
lzo 0:2.10-4.3.or.riscv64
cairo 0:1.18.4-3.42.or.riscv64
harfbuzz 0:15.1.0-7.3.or.riscv64
pango 0:1.57.0-6.17.or.riscv64
gstreamer-plugins-base 0:1.27.50-8.11.or.riscv64
pulseaudio 0:17.0-11.9.or.riscv64
libass 0:0.17.5-6.3.or.riscv64
ffmpeg 0:9.0.2-13.1.or.riscv64
gtk3 0:3.24.51-10.13.or.riscv64
libfontenc 0:1.1.8-3.23.or.riscv64
libXfont2 0:2.0.7-3.27.or.riscv64
tbb 0:2022.3.0-9.15.or.riscv64
openblas 0:0.3.31-12.6.or.riscv64
xkeyboard-config 0:2.46-3.40.or.riscv64
libmd 0:1.1.0-4.23.or.riscv64
libXdmcp 0:1.1.5-3.22.or.riscv64
xorg-server-xvfb 0:21.1.21-5.6.or.riscv64
opencv 0:5.1.0-3.1.nor.it20261201off.riscv64
```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libopencv_core.so.501'"'"'); print("OpenCV core load OK")'
```

Exit: 0.

```text
OpenCV core load OK
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/opencv/riscv64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/opencv-5.1.0-3.1.nor.it20261201on.riscv64.rpm /bundle/rpms/libtiff-4.7.2-8.2.or.riscv64.rpm xorg-server-xvfb
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |   3.5 MiB/s |  43.3 MiB |  00m12s
Repositories loaded.
Package                       Arch    Version                      Repository        Size
Installing:
 libtiff                      riscv64 0:4.7.2-8.2.or               @commandline   1.7 MiB
 opencv                       riscv64 0:5.1.0-3.1.nor.it20261201on @commandline  51.5 MiB
 xorg-server-xvfb             riscv64 0:21.1.21-5.6.or             Base           1.7 MiB
Installing dependencies:
 SDL2                         riscv64 0:2.32.10-8.3.or             Base           1.6 MiB
 abseil-cpp                   riscv64 0:20260817.0-15.1.or         Base           2.0 MiB
 alsa-lib                     riscv64 0:1.2.15.3-9.11.or           Base           1.4 MiB
 at-spi2-core                 riscv64 0:2.58.2-5.13.or             Base         984.0 KiB
 audit                        riscv64 0:4.2.1-9.2.or               Base         923.9 KiB
 authselect                   riscv64 0:1.6.1-13.6.or              Base         203.4 KiB
 boost                        riscv64 0:1.89.0-5.50.or             Base          14.7 MiB
 brotli                       riscv64 0:1.2.1-13.2.or              Base         786.8 KiB
 cairo                        riscv64 0:1.18.4-3.42.or             Base           1.6 MiB
 cairo-gobject                riscv64 0:1.18.4-3.42.or             Base          37.7 KiB
 cracklib                     riscv64 0:2.10.3-5.2.or              Base           9.0 MiB
 dav1d                        riscv64 0:1.5.3-4.29.or              Base         585.3 KiB
 dbus                         riscv64 0:1.16.2-18.1.or             Base         571.8 KiB
 dbus-broker                  riscv64 0:37-7.2.or                  Base         208.7 KiB
 dbus-common                  noarch  0:1.16.2-18.1.or             Base          16.0 KiB
… 424 output lines omitted here; the complete original log is linked below …
[121/152] Installing zimg-0:3.0.6-4.23. 100% |  14.0 MiB/s | 214.5 KiB |  00m00s
[122/152] Installing xeve-0:0.5.1-4.16. 100% |  68.8 MiB/s |   1.4 MiB |  00m00s
[123/152] Installing xevd-0:0.5.0-6.16. 100% |  15.5 MiB/s | 254.5 KiB |  00m00s
[124/152] Installing vmaf-0:3.0.0-2.35. 100% |  63.5 MiB/s |   5.7 MiB |  00m00s
[125/152] Installing vid.stab-0:1.1.1-2 100% |   5.0 MiB/s |  82.4 KiB |  00m00s
[126/152] Installing srt-0:1.5.4-5.30.o 100% |  54.0 MiB/s |   2.8 MiB |  00m00s
[127/152] Installing soxr-0:0.1.3-5.2.o 100% |   6.2 MiB/s | 132.4 KiB |  00m00s
[128/152] Installing snappy-0:1.2.2-8.7 100% |   2.4 MiB/s |  45.8 KiB |  00m00s
[129/152] Installing libvpx-0:1.15.2-9. 100% |  47.2 MiB/s |   1.5 MiB |  00m00s
[130/152] Installing liblc3-0:1.1.3-6.2 100% |   9.4 MiB/s | 182.6 KiB |  00m00s
[131/152] Installing fdk-aac-0:2.0.3-6. 100% |  47.6 MiB/s |   1.1 MiB |  00m00s
[132/152] Installing dav1d-0:1.5.3-4.29 100% |  11.5 MiB/s | 587.6 KiB |  00m00s
[133/152] Installing SDL2-0:2.32.10-8.3 100% |  33.9 MiB/s |   1.6 MiB |  00m00s
[134/152] Installing lzo-0:2.10-4.3.or. 100% |   9.1 MiB/s | 186.7 KiB |  00m00s
[135/152] Installing cairo-0:1.18.4-3.4 100% |  50.9 MiB/s |   1.6 MiB |  00m00s
[136/152] Installing harfbuzz-0:15.1.0- 100% |  70.4 MiB/s |   3.3 MiB |  00m00s
[137/152] Installing pango-0:1.57.0-6.1 100% |  29.0 MiB/s | 949.5 KiB |  00m00s
[138/152] Installing gstreamer-plugins- 100% |  52.5 MiB/s |   5.9 MiB |  00m00s
[139/152] Installing pulseaudio-0:17.0- 100% |  23.4 MiB/s |   4.4 MiB |  00m00s
>>> Running %post scriptlet: pulseaudio-0:17.0-11.9.or.riscv64
>>> Finished %post scriptlet: pulseaudio-0:17.0-11.9.or.riscv64
>>> Scriptlet output:
>>> Created symlink '/etc/systemd/user/sockets.target.wants/pulseaudio.socket' → '/usr/lib/systemd/user/pulseaudio.socket'.
>>> Created symlink '/etc/systemd/user/default.target.wants/pulseaudio.service' → '/usr/lib/systemd/user/pulseaudio.service'.
>>> 
[140/152] Installing libass-0:0.17.5-6. 100% |  10.8 MiB/s | 187.9 KiB |  00m00s
[141/152] Installing ffmpeg-0:9.0.2-13. 100% | 144.4 MiB/s |  18.0 MiB |  00m00s
[142/152] Installing cairo-gobject-0:1. 100% |   3.1 MiB/s |  38.6 KiB |  00m00s
[143/152] Installing gtk3-0:3.24.51-10. 100% | 121.6 MiB/s |  14.1 MiB |  00m00s
[144/152] Installing libfontenc-0:1.1.8 100% |   2.1 MiB/s |  30.0 KiB |  00m00s
[145/152] Installing libXfont2-0:2.0.7- 100% |  12.9 MiB/s | 211.3 KiB |  00m00s
[146/152] Installing tbb-0:2022.3.0-9.1 100% |  11.0 MiB/s | 260.1 KiB |  00m00s
[147/152] Installing openblas-0:0.3.31- 100% | 165.8 MiB/s |  19.2 MiB |  00m00s
[148/152] Installing xkeyboard-config-0 100% |  29.9 MiB/s |   3.3 MiB |  00m00s
[149/152] Installing libmd-0:1.1.0-4.23 100% |   2.1 MiB/s |  54.9 KiB |  00m00s
[150/152] Installing libXdmcp-0:1.1.5-3 100% | 940.9 KiB/s |  22.6 KiB |  00m00s
[151/152] Installing xorg-server-xvfb-0 100% |  45.0 MiB/s |   1.7 MiB |  00m00s
[152/152] Installing opencv-0:5.1.0-3.1 100% |   5.7 MiB/s |  51.5 MiB |  00m09s
>>> Running %triggerin scriptlet: systemd-0:262.2-29.2.or.riscv64
>>> Finished %triggerin scriptlet: systemd-0:262.2-29.2.or.riscv64
>>> Scriptlet output:
>>> Creating group 'pulse-access' with GID 991.
>>> Creating group 'pulse-rt' with GID 990.
>>> Creating group 'pulse' with GID 171.
>>> Creating user 'pulse' (PulseAudio System Daemon) with UID 171 and GID 171.
>>> 
Warning: skipped OpenPGP checks for 2 packages from repository: @commandline
Complete!
```

#### test-prerequisites-nevra

```sh
rpm -q --whatprovides --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' xorg-server-xvfb
```

Exit: 0.

```text
xorg-server-xvfb-21.1.21-5.6.or.riscv64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' opencv libtiff
```

Exit: 0.

```text
opencv-5.1.0-3.1.nor.it20261201on.riscv64
libtiff-4.7.2-8.2.or.riscv64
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
wayland-egl 0:1.26.0-10.2.or.riscv64
gpgme 0:2.3.1-8.1.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
opus 0:1.5.2-4.22.or.riscv64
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
libSM 0:1.2.6-5.4.or.riscv64
systemd-sysusers 0:262.2-29.2.or.riscv64
libgudev 0:238-6.2.or.riscv64
boost 0:1.89.0-5.50.or.riscv64
imath 0:3.2.2-6.13.or.riscv64
… 162 output lines omitted here; the complete original log is linked below …
twolame 0:0.4.0-4.2.or.riscv64
keyutils 0:1.6.3-6.3.or.riscv64
krb5 0:1.22.3-17.1.or.riscv64
libtirpc 0:1.3.7-4.39.or.riscv64
libsoup 0:3.7.1-9.13.or.riscv64
tinysparql 0:3.10.1-8.12.or.riscv64
abseil-cpp 0:20260817.0-15.1.or.riscv64
protobuf 0:36.2-12.2.or.riscv64
graphite2 0:1.3.15-6.1.or.riscv64
libxkbcommon 0:1.13.0-5.37.or.riscv64
libepoxy 0:1.5.10-5.2.or.riscv64
iso-codes 0:4.18.0-7.12.or.noarch
graphene 0:1.10.8-6.2.or.riscv64
libunwind 0:1.8.3-11.2.or.riscv64
gstreamer 0:1.27.50-8.15.or.riscv64
shared-mime-info 0:2.4-5.21.or.riscv64
gdk-pixbuf 0:2.44.6-14.4.or.riscv64
zimg 0:3.0.6-4.23.or.riscv64
xeve 0:0.5.1-4.16.or.riscv64
xevd 0:0.5.0-6.16.or.riscv64
vmaf 0:3.0.0-2.35.or.riscv64
vid.stab 0:1.1.1-2.21.or.riscv64
srt 0:1.5.4-5.30.or.riscv64
soxr 0:0.1.3-5.2.or.riscv64
snappy 0:1.2.2-8.7.or.riscv64
libvpx 0:1.15.2-9.9.or.riscv64
liblc3 0:1.1.3-6.2.or.riscv64
fdk-aac 0:2.0.3-6.3.or.riscv64
dav1d 0:1.5.3-4.29.or.riscv64
SDL2 0:2.32.10-8.3.or.riscv64
lzo 0:2.10-4.3.or.riscv64
cairo 0:1.18.4-3.42.or.riscv64
harfbuzz 0:15.1.0-7.3.or.riscv64
pango 0:1.57.0-6.17.or.riscv64
gstreamer-plugins-base 0:1.27.50-8.11.or.riscv64
pulseaudio 0:17.0-11.9.or.riscv64
libass 0:0.17.5-6.3.or.riscv64
ffmpeg 0:9.0.2-13.1.or.riscv64
gtk3 0:3.24.51-10.13.or.riscv64
libfontenc 0:1.1.8-3.23.or.riscv64
libXfont2 0:2.0.7-3.27.or.riscv64
tbb 0:2022.3.0-9.15.or.riscv64
openblas 0:0.3.31-12.6.or.riscv64
xkeyboard-config 0:2.46-3.40.or.riscv64
libmd 0:1.1.0-4.23.or.riscv64
libXdmcp 0:1.1.5-3.22.or.riscv64
xorg-server-xvfb 0:21.1.21-5.6.or.riscv64
opencv 0:5.1.0-3.1.nor.it20261201on.riscv64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/bin/opencv_test_calib /usr/bin/opencv_test_core /usr/bin/opencv_test_dnn /usr/bin/opencv_test_features /usr/bin/opencv_test_flann /usr/bin/opencv_test_geometry /usr/bin/opencv_test_highgui /usr/bin/opencv_test_imgcodecs /usr/bin/opencv_test_imgproc /usr/bin/opencv_test_objdetect /usr/bin/opencv_test_photo /usr/bin/opencv_test_ptcloud /usr/bin/opencv_test_stereo /usr/bin/opencv_test_stitching /usr/bin/opencv_test_video /usr/bin/opencv_test_videoio
```

Exit: 0.

```text
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
```

#### rpm-verify

```sh
rpm -V opencv libtiff
```

Exit: 0.

```text

```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libopencv_core.so.501'"'"'); print("OpenCV core load OK")'
```

Exit: 0.

```text
OpenCV core load OK
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/bin/opencv_test_calib /usr/bin/opencv_test_core /usr/bin/opencv_test_dnn /usr/bin/opencv_test_features /usr/bin/opencv_test_flann /usr/bin/opencv_test_geometry /usr/bin/opencv_test_highgui /usr/bin/opencv_test_imgcodecs /usr/bin/opencv_test_imgproc /usr/bin/opencv_test_objdetect /usr/bin/opencv_test_photo /usr/bin/opencv_test_ptcloud /usr/bin/opencv_test_stereo /usr/bin/opencv_test_stitching /usr/bin/opencv_test_video /usr/bin/opencv_test_videoio
```

Exit: 0.

```text
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
opencv
```

#### inventory-rpm-integrity

```sh
rpm -V opencv libtiff
```

Exit: 0.

```text

```

#### entry-00000

```sh
/usr/bin/opencv_test_calib
```

Exit: 0.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 51 tests from 19 test cases.
[----------] Global test environment set-up.
[----------] 1 test from multiview_calibration
[ RUN      ] multiview_calibration.accuracy
[       OK ] multiview_calibration.accuracy (3454 ms)
[----------] 1 test from multiview_calibration (3454 ms total)

[----------] 4 tests from MultiViewTest
[ RUN      ] MultiViewTest.OneLine
[       OK ] MultiViewTest.OneLine (11003 ms)
[ RUN      ] MultiViewTest.OneLineInitialGuess
[       OK ] MultiViewTest.OneLineInitialGuess (16526 ms)
[ RUN      ] MultiViewTest.CamsToFloor
… 173 output lines omitted here; the complete original log is linked below …
Method (noise) Park:
Max rvec error: 0.0107451, Mean rvec error: 0.00343434, Std rvec error: 0.00164697
Max tvec error: 0.0572677, Mean tvec error: 0.0165802, Std tvec error: 0.00998904

Method Horaud:
Max rvec error: 1.67692e-15, Mean rvec error: 4.71609e-16, Std rvec error: 2.87215e-16
Max tvec error: 9.91026e-15, Mean tvec error: 2.28821e-15, Std tvec error: 1.56255e-15
Method (noise) Horaud:
Max rvec error: 0.0107447, Mean rvec error: 0.00343451, Std rvec error: 0.00164983
Max tvec error: 0.0572277, Mean tvec error: 0.0165813, Std tvec error: 0.0099992

Method Andreff:
Max rvec error: 2.11762e-15, Mean rvec error: 7.35604e-16, Std rvec error: 3.85707e-16
Max tvec error: 1.02526e-14, Mean tvec error: 3.14915e-15, Std tvec error: 1.96965e-15
Method (noise) Andreff:
Max rvec error: 0.00613841, Mean rvec error: 0.00277172, Std rvec error: 0.00119752
Max tvec error: 0.0546187, Mean tvec error: 0.0186135, Std tvec error: 0.00957502

Method Daniilidis:
Max rvec error: 1.70562e-15, Mean rvec error: 3.99176e-16, Std rvec error: 3.03172e-16
Max tvec error: 5.9952e-15, Mean tvec error: 1.87046e-15, Std tvec error: 1.07724e-15
Method (noise) Daniilidis:
Max rvec error: 0.00513476, Mean rvec error: 0.00239134, Std rvec error: 0.00100505
Max tvec error: 0.0351865, Mean tvec error: 0.0121831, Std tvec error: 0.00647153
[       OK ] Calib3d_CalibrateHandEye.regression_eye_to_hand (7550 ms)
[ RUN      ] Calib3d_CalibrateHandEye.regression_17986
[       OK ] Calib3d_CalibrateHandEye.regression_17986 (2923 ms)
[ RUN      ] Calib3d_CalibrateHandEye.regression_24871
[       OK ] Calib3d_CalibrateHandEye.regression_24871 (6 ms)
[----------] 4 tests from Calib3d_CalibrateHandEye (18060 ms total)

[----------] 1 test from Calib3d_CalibrateRobotWorldHandEye
[ RUN      ] Calib3d_CalibrateRobotWorldHandEye.regression
[       OK ] Calib3d_CalibrateRobotWorldHandEye.regression (57 ms)
[----------] 1 test from Calib3d_CalibrateRobotWorldHandEye (57 ms total)

[----------] 3 tests from Fisheye/FisheyeExtrinsicRefinementScaleTest
[ RUN      ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/0, where GetParam() = 1
[       OK ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/0 (17 ms)
[ RUN      ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/1, where GetParam() = 1e-07
[       OK ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/1 (17 ms)
[ RUN      ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/2, where GetParam() = 2.22507e-308
[       OK ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/2 (16 ms)
[----------] 3 tests from Fisheye/FisheyeExtrinsicRefinementScaleTest (50 ms total)

[----------] Global test environment tear-down
[==========] 51 tests from 19 test cases ran. (384785 ms total)
[  PASSED  ] 51 tests.
```

#### entry-00001

```sh
/usr/bin/opencv_test_core
```

Exit: -9 (timeout).

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 25634 tests from 382 test cases.
[----------] Global test environment set-up.
[----------] 3 tests from Core_TLS
[ RUN      ] Core_TLS.HandleThreadTermination
[       OK ] Core_TLS.HandleThreadTermination (2 ms)
[ RUN      ] Core_TLS.AccumulatorHoldData_detachData
[       OK ] Core_TLS.AccumulatorHoldData_detachData (1 ms)
[ RUN      ] Core_TLS.AccumulatorHoldData_gather
[       OK ] Core_TLS.AccumulatorHoldData_gather (0 ms)
[----------] 3 tests from Core_TLS (3 ms total)

[----------] 18 tests from CommandLineParser
[ RUN      ] CommandLineParser.testFailure
… 1730 output lines omitted here; the complete original log is linked below …
test_loadstore_fp16_f32 ...
SKIP: CV_SIMD_FP16 || CV_SIMD_SCALABLE_FP16 is not available
[       OK ] hal_intrin128.float16x8_FP16 (0 ms)
… 30923 output lines omitted here; the complete original log is linked below …
[       OK ] Core_AddScalarMixed/ArithmMixedTest.accuracy/3 (5512 ms)
[ RUN      ] Core_AddScalarMixed/ArithmMixedTest.accuracy/4, where GetParam() = (16-byte object <B0-82 46-FA 2A-00 00-00 70-96 46-FA 2A-00 00-00>, (CV_8S, CV_16S), 3)
[       OK ] Core_AddScalarMixed/ArithmMixedTest.accuracy/4 (6155 ms)
[ RUN      ] Core_AddScalarMixed/ArithmMixedTest.accuracy/5, where GetParam() = (16-byte object <B0-82 46-FA 2A-00 00-00 70-96 46-FA 2A-00 00-00>, (CV_8S, CV_16S), 4)
[       OK ] Core_AddScalarMixed/ArithmMixedTest.accuracy/5 (6949 ms)
[ RUN      ] Core_AddScalarMixed/ArithmMixedTest.accuracy/6, where GetParam() = (16-byte object <B0-82 46-FA 2A-00 00-00 70-96 46-FA 2A-00 00-00>, (CV_8U, CV_32F), 1)
[       OK ] Core_AddScalarMixed/ArithmMixedTest.accuracy/6 (5430 ms)
[ RUN      ] Core_AddScalarMixed/ArithmMixedTest.accuracy/7, where GetParam() = (16-byte object <B0-82 46-FA 2A-00 00-00 70-96 46-FA 2A-00 00-00>, (CV_8U, CV_32F), 3)
[       OK ] Core_AddScalarMixed/ArithmMixedTest.accuracy/7 (5951 ms)
[ RUN      ] Core_AddScalarMixed/ArithmMixedTest.accuracy/8, where GetParam() = (16-byte object <B0-82 46-FA 2A-00 00-00 70-96 46-FA 2A-00 00-00>, (CV_8U, CV_32F), 4)
[       OK ] Core_AddScalarMixed/ArithmMixedTest.accuracy/8 (6658 ms)
[ RUN      ] Core_AddScalarMixed/ArithmMixedTest.accuracy/9, where GetParam() = (16-byte object <B0-82 46-FA 2A-00 00-00 70-96 46-FA 2A-00 00-00>, (CV_8S, CV_32F), 1)
[       OK ] Core_AddScalarMixed/ArithmMixedTest.accuracy/9 (5421 ms)
[ RUN      ] Core_AddScalarMixed/ArithmMixedTest.accuracy/10, where GetParam() = (16-byte object <B0-82 46-FA 2A-00 00-00 70-96 46-FA 2A-00 00-00>, (CV_8S, CV_32F), 3)
[       OK ] Core_AddScalarMixed/ArithmMixedTest.accuracy/10 (5961 ms)
[ RUN      ] Core_AddScalarMixed/ArithmMixedTest.accuracy/11, where GetParam() = (16-byte object <B0-82 46-FA 2A-00 00-00 70-96 46-FA 2A-00 00-00>, (CV_8S, CV_32F), 4)
[       OK ] Core_AddScalarMixed/ArithmMixedTest.accuracy/11 (6674 ms)
[----------] 12 tests from Core_AddScalarMixed/ArithmMixedTest (73078 ms total)

[----------] 12 tests from Core_AddWeightedMixed/ArithmMixedTest
[ RUN      ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/0, where GetParam() = (16-byte object <D0-AC 46-FA 2A-00 00-00 30-AF 46-FA 2A-00 00-00>, (CV_8U, CV_16U), 1)
[       OK ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/0 (12976 ms)
[ RUN      ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/1, where GetParam() = (16-byte object <D0-AC 46-FA 2A-00 00-00 30-AF 46-FA 2A-00 00-00>, (CV_8U, CV_16U), 3)
[       OK ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/1 (11783 ms)
[ RUN      ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/2, where GetParam() = (16-byte object <D0-AC 46-FA 2A-00 00-00 30-AF 46-FA 2A-00 00-00>, (CV_8U, CV_16U), 4)
[       OK ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/2 (12197 ms)
[ RUN      ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/3, where GetParam() = (16-byte object <D0-AC 46-FA 2A-00 00-00 30-AF 46-FA 2A-00 00-00>, (CV_8S, CV_16S), 1)
[       OK ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/3 (13054 ms)
[ RUN      ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/4, where GetParam() = (16-byte object <D0-AC 46-FA 2A-00 00-00 30-AF 46-FA 2A-00 00-00>, (CV_8S, CV_16S), 3)
[       OK ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/4 (12010 ms)
[ RUN      ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/5, where GetParam() = (16-byte object <D0-AC 46-FA 2A-00 00-00 30-AF 46-FA 2A-00 00-00>, (CV_8S, CV_16S), 4)
[       OK ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/5 (12396 ms)
[ RUN      ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/6, where GetParam() = (16-byte object <D0-AC 46-FA 2A-00 00-00 30-AF 46-FA 2A-00 00-00>, (CV_8U, CV_32F), 1)
[       OK ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/6 (12966 ms)
[ RUN      ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/7, where GetParam() = (16-byte object <D0-AC 46-FA 2A-00 00-00 30-AF 46-FA 2A-00 00-00>, (CV_8U, CV_32F), 3)
[       OK ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/7 (11816 ms)
[ RUN      ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/8, where GetParam() = (16-byte object <D0-AC 46-FA 2A-00 00-00 30-AF 46-FA 2A-00 00-00>, (CV_8U, CV_32F), 4)
[       OK ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/8 (12221 ms)
[ RUN      ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/9, where GetParam() = (16-byte object <D0-AC 46-FA 2A-00 00-00 30-AF 46-FA 2A-00 00-00>, (CV_8S, CV_32F), 1)
[       OK ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/9 (13028 ms)
[ RUN      ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/10, where GetParam() = (16-byte object <D0-AC 46-FA 2A-00 00-00 30-AF 46-FA 2A-00 00-00>, (CV_8S, CV_32F), 3)
[       OK ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/10 (11912 ms)
[ RUN      ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/11, where GetParam() = (16-byte object <D0-AC 46-FA 2A-00 00-00 30-AF 46-FA 2A-00 00-00>, (CV_8S, CV_32F), 4)
[       OK ] Core_AddWeightedMixed/ArithmMixedTest.accuracy/11 (12305 ms)
[----------] 12 tests from Core_AddWeightedMixed/ArithmMixedTest (148665 ms total)

[----------] 12 tests from Core_SubMixed/ArithmMixedTest
[ RUN      ] Core_SubMixed/ArithmMixedTest.accuracy/0, where GetParam() = (16-byte object <F0-98 46-FA 2A-00 00-00 60-CB 46-FA 2A-00 00-00>, (CV_8U, CV_16U), 1)
```

#### entry-00002

```sh
/usr/bin/opencv_test_dnn
```

Exit: 1.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong', 'dnn_skip_opencv_backend', 'dnn_skip_cpu', 'dnn_skip_cpu_fp16', 'dnn_skip_ocl', 'dnn_skip_ocl_fp16', 'dnn_skip_onnx_conformance', 'dnn_skip_parser'
[==========] Running 5642 tests from 176 test cases.
[----------] Global test environment set-up.
[----------] 17 tests from Tokenizer_BPE
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT2_Tokens
[       OK ] Tokenizer_BPE.Tokenizer_GPT2_Tokens (510 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_LoadFromDirectory
[       OK ] Tokenizer_BPE.Tokenizer_LoadFromDirectory (961 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT4
[       OK ] Tokenizer_BPE.Tokenizer_GPT4 (1136 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT4_WhitespaceSplit
[       OK ] Tokenizer_BPE.Tokenizer_GPT4_WhitespaceSplit (1072 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT2
31373 995 
… 6316 output lines omitted here; the complete original log is linked below …
  |ref| = 57344
[  FAILED  ] Test_ONNX_conformance.Layer_Test/test_cast_FLOAT8E5M2FNUZ_to_FLOAT_OCV_CPU, where GetParam() = (test_cast_FLOAT8E5M2FNUZ_to_FLOAT, OCV/CPU) (1 ms)
[ RUN      ] Test_ONNX_conformance.Layer_Test/test_cast_FLOAT8E5M2FNUZ_to_FLOAT16_OCV_CPU, where GetParam() = (test_cast_FLOAT8E5M2FNUZ_to_FLOAT16, OCV/CPU)
… 219 output lines omitted here; the complete original log is linked below …
  |ref| = 57344
[  FAILED  ] Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT8E5M2FNUZ_to_FLOAT_OCV_CPU, where GetParam() = (test_castlike_FLOAT8E5M2FNUZ_to_FLOAT, OCV/CPU) (1 ms)
[ RUN      ] Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT8E5M2FNUZ_to_FLOAT16_OCV_CPU, where GetParam() = (test_castlike_FLOAT8E5M2FNUZ_to_FLOAT16, OCV/CPU)
… 11 output lines omitted here; the complete original log is linked below …
  |ref| = 57344
[  FAILED  ] Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT8E5M2FNUZ_to_FLOAT_expanded_OCV_CPU, where GetParam() = (test_castlike_FLOAT8E5M2FNUZ_to_FLOAT_expanded, OCV/CPU) (1 ms)
[ RUN      ] Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT8E5M2_to_FLOAT_OCV_CPU, where GetParam() = (test_castlike_FLOAT8E5M2_to_FLOAT, OCV/CPU)
… 9525 output lines omitted here; the complete original log is linked below …

[----------] 1 test from Layer_Test_Backends/NaryEltwiseConcat
[ RUN      ] Layer_Test_Backends/NaryEltwiseConcat.Accuracy/0, where GetParam() = ({ 1, 4, 84 }, OCV/CPU)
[       OK ] Layer_Test_Backends/NaryEltwiseConcat.Accuracy/0 (0 ms)
[----------] 1 test from Layer_Test_Backends/NaryEltwiseConcat (0 ms total)

[----------] 8 tests from Layer_AttentionWorkspace
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/0, where GetParam() = (false, false, false)
[       OK ] Layer_AttentionWorkspace.memoryPlan/0 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/1, where GetParam() = (false, false, true)
[       OK ] Layer_AttentionWorkspace.memoryPlan/1 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/2, where GetParam() = (false, true, false)
[       OK ] Layer_AttentionWorkspace.memoryPlan/2 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/3, where GetParam() = (false, true, true)
[       OK ] Layer_AttentionWorkspace.memoryPlan/3 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/4, where GetParam() = (true, false, false)
[       OK ] Layer_AttentionWorkspace.memoryPlan/4 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/5, where GetParam() = (true, false, true)
[       OK ] Layer_AttentionWorkspace.memoryPlan/5 (1 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/6, where GetParam() = (true, true, false)
[       OK ] Layer_AttentionWorkspace.memoryPlan/6 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/7, where GetParam() = (true, true, true)
[       OK ] Layer_AttentionWorkspace.memoryPlan/7 (0 ms)
[----------] 8 tests from Layer_AttentionWorkspace (1 ms total)

[----------] 2 tests from Layer_AttentionWorkspaceShapes
[ RUN      ] Layer_AttentionWorkspaceShapes.changingInputShape/0, where GetParam() = false
[       OK ] Layer_AttentionWorkspaceShapes.changingInputShape/0 (7 ms)
[ RUN      ] Layer_AttentionWorkspaceShapes.changingInputShape/1, where GetParam() = true
[       OK ] Layer_AttentionWorkspaceShapes.changingInputShape/1 (7 ms)
[----------] 2 tests from Layer_AttentionWorkspaceShapes (14 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 522 tests skipped
[ SKIPSTAT ] TAG='verylong' skip 1 tests
[ SKIPSTAT ] TAG='dnn_skip_onnx_conformance' skip 6 tests (163 times in extra skip list)
[ SKIPSTAT ] TAG='dnn_skip_parser' skip 163 tests
[ SKIPSTAT ] TAG='skip_other' skip 352 tests
[==========] 5642 tests from 176 test cases ran. (95671 ms total)
[  PASSED  ] 5639 tests.
[  FAILED  ] 3 tests, listed below:
[  FAILED  ] Test_ONNX_conformance.Layer_Test/test_cast_FLOAT8E5M2FNUZ_to_FLOAT_OCV_CPU, where GetParam() = (test_cast_FLOAT8E5M2FNUZ_to_FLOAT, OCV/CPU)
[  FAILED  ] Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT8E5M2FNUZ_to_FLOAT_OCV_CPU, where GetParam() = (test_castlike_FLOAT8E5M2FNUZ_to_FLOAT, OCV/CPU)
[  FAILED  ] Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT8E5M2FNUZ_to_FLOAT_expanded_OCV_CPU, where GetParam() = (test_castlike_FLOAT8E5M2FNUZ_to_FLOAT_expanded, OCV/CPU)

 3 FAILED TESTS
  YOU HAVE 1 DISABLED TEST
```

#### entry-00003

```sh
/usr/bin/opencv_test_features
```

Exit: 0.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 163 tests from 58 test cases.
[----------] Global test environment set-up.
[----------] 7 tests from Features2d_XFeat
[ RUN      ] Features2d_XFeat.regression_box
[ WARN:0@0.126] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.regression_box (457 ms)
[ RUN      ] Features2d_XFeat.regression_box_in_scene
[ WARN:0@0.573] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.regression_box_in_scene (412 ms)
[ RUN      ] Features2d_XFeat.Basic
[ WARN:0@0.983] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.Basic (414 ms)
[ RUN      ] Features2d_XFeat.ParametersAndMask
… 650 output lines omitted here; the complete original log is linked below …
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/9, where GetParam() = (4, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/9 (13 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/10, where GetParam() = (4, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/10 (16 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/11, where GetParam() = (4, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/11 (20 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/12, where GetParam() = (4, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/12 (28 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/13, where GetParam() = (4, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/13 (33 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/0, where GetParam() = (2, 57)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/0 (16 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/1, where GetParam() = (2, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/1 (20 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/2, where GetParam() = (2, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/2 (23 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/3, where GetParam() = (2, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/3 (35 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/4, where GetParam() = (2, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/4 (49 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/5, where GetParam() = (2, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/5 (69 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/6, where GetParam() = (2, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/6 (82 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/7, where GetParam() = (4, 57)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/7 (11 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/8, where GetParam() = (4, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/8 (10 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/9, where GetParam() = (4, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/9 (13 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/10, where GetParam() = (4, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/10 (16 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/11, where GetParam() = (4, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/11 (20 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/12, where GetParam() = (4, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/12 (29 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/13, where GetParam() = (4, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/13 (33 ms)
[----------] 42 tests from OCL_Matcher/BruteForceMatcher (1287 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 14 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 14 tests
[==========] 163 tests from 58 test cases ran. (82046 ms total)
[  PASSED  ] 163 tests.

  YOU HAVE 1 DISABLED TEST
```

#### entry-00004

```sh
/usr/bin/opencv_test_flann
```

Exit: 0.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 11 tests from 5 test cases.
[----------] Global test environment set-up.
[----------] 2 tests from Flann_Index
[ RUN      ] Flann_Index.radiusSearch_output_size_matches_returned_count
[       OK ] Flann_Index.radiusSearch_output_size_matches_returned_count (2 ms)
[ RUN      ] Flann_Index.empty_data_build_and_search
[       OK ] Flann_Index.empty_data_build_and_search (0 ms)
[----------] 2 tests from Flann_Index (2 ms total)

[----------] 1 test from Flann_GenericIndex
[ RUN      ] Flann_GenericIndex.empty_data_kdtree
[       OK ] Flann_GenericIndex.empty_data_kdtree (0 ms)
[----------] 1 test from Flann_GenericIndex (0 ms total)

[----------] 2 tests from Flann_LshTable
[ RUN      ] Flann_LshTable.badarg
[       OK ] Flann_LshTable.badarg (0 ms)
[ RUN      ] Flann_LshTable.bad_any_cast
[       OK ] Flann_LshTable.bad_any_cast (2 ms)
[----------] 2 tests from Flann_LshTable (2 ms total)

[----------] 3 tests from Flann_KMeansIndex
[ RUN      ] Flann_KMeansIndex.load_more_trees_than_default
[       OK ] Flann_KMeansIndex.load_more_trees_than_default (2 ms)
[ RUN      ] Flann_KMeansIndex.load_rejects_bad_branching_and_trees
[       OK ] Flann_KMeansIndex.load_rejects_bad_branching_and_trees (1 ms)
[ RUN      ] Flann_KMeansIndex.destroy_after_truncated_load
[       OK ] Flann_KMeansIndex.destroy_after_truncated_load (588 ms)
[----------] 3 tests from Flann_KMeansIndex (591 ms total)

[----------] 3 tests from Flann_Heap
[ RUN      ] Flann_Heap.popMin_returns_sorted
[       OK ] Flann_Heap.popMin_returns_sorted (0 ms)
[ RUN      ] Flann_Heap.insert_respects_capacity
[       OK ] Flann_Heap.insert_respects_capacity (0 ms)
[ RUN      ] Flann_Heap.getPooledInstance_concurrent_usage
[       OK ] Flann_Heap.getPooledInstance_concurrent_usage (2 ms)
[----------] 3 tests from Flann_Heap (2 ms total)

[----------] Global test environment tear-down
[==========] 11 tests from 5 test cases ran. (597 ms total)
[  PASSED  ] 11 tests.
```

#### entry-00005

```sh
/usr/bin/opencv_test_geometry
```

Exit: 0.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 331 tests from 108 test cases.
[----------] Global test environment set-up.
[----------] 1 test from usac_Homography
[ RUN      ] usac_Homography.accuracy
[       OK ] usac_Homography.accuracy (826 ms)
[----------] 1 test from usac_Homography (826 ms total)

[----------] 2 tests from usac_Fundamental
[ RUN      ] usac_Fundamental.accuracy
[       OK ] usac_Fundamental.accuracy (4737 ms)
[ RUN      ] usac_Fundamental.regression_19639
[       OK ] usac_Fundamental.regression_19639 (4 ms)
[----------] 2 tests from usac_Fundamental (4741 ms total)
… 1257 output lines omitted here; the complete original log is linked below …
[ RUN      ] Imgproc_BoundingRect_Types.alignment/1, where GetParam() = 5
[       OK ] Imgproc_BoundingRect_Types.alignment/1 (1 ms)
[----------] 4 tests from Imgproc_BoundingRect_Types (145 ms total)

[----------] 4 tests from Geometry/Geometry_ArcLength
[ RUN      ] Geometry/Geometry_ArcLength.accuracy_float/0, where GetParam() = false
[       OK ] Geometry/Geometry_ArcLength.accuracy_float/0 (0 ms)
[ RUN      ] Geometry/Geometry_ArcLength.accuracy_float/1, where GetParam() = true
[       OK ] Geometry/Geometry_ArcLength.accuracy_float/1 (0 ms)
[ RUN      ] Geometry/Geometry_ArcLength.accuracy_int/0, where GetParam() = false
[       OK ] Geometry/Geometry_ArcLength.accuracy_int/0 (0 ms)
[ RUN      ] Geometry/Geometry_ArcLength.accuracy_int/1, where GetParam() = true
[       OK ] Geometry/Geometry_ArcLength.accuracy_int/1 (0 ms)
[----------] 4 tests from Geometry/Geometry_ArcLength (0 ms total)

[----------] 6 tests from Calib3d/EstimateAffinePartial2D
[ RUN      ] Calib3d/EstimateAffinePartial2D.test2Points/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffinePartial2D.test2Points/0 (10 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.test2Points/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffinePartial2D.test2Points/1 (10 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testNPoints/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffinePartial2D.testNPoints/0 (142 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testNPoints/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffinePartial2D.testNPoints/1 (134 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testConversion/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffinePartial2D.testConversion/0 (0 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testConversion/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffinePartial2D.testConversion/1 (1 ms)
[----------] 6 tests from Calib3d/EstimateAffinePartial2D (297 ms total)

[----------] 6 tests from Calib3d/EstimateAffine2D
[ RUN      ] Calib3d/EstimateAffine2D.test3Points/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffine2D.test3Points/0 (10 ms)
[ RUN      ] Calib3d/EstimateAffine2D.test3Points/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffine2D.test3Points/1 (11 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testNPoints/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffine2D.testNPoints/0 (203 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testNPoints/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffine2D.testNPoints/1 (157 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testConversion/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffine2D.testConversion/0 (0 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testConversion/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffine2D.testConversion/1 (0 ms)
[----------] 6 tests from Calib3d/EstimateAffine2D (382 ms total)

[----------] Global test environment tear-down
[==========] 331 tests from 108 test cases ran. (175671 ms total)
[  PASSED  ] 331 tests.
```

#### entry-00006

```sh
/usr/bin/opencv_test_highgui
```

Exit: 0.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 7 tests from 3 test cases.
[----------] Global test environment set-up.
[----------] 1 test from OpenGL_Buffer
[ RUN      ] OpenGL_Buffer.resize_keeps_id
[     SKIP ] OpenGL/display not available
[       OK ] OpenGL_Buffer.resize_keeps_id (77 ms)
[----------] 1 test from OpenGL_Buffer (77 ms total)

[----------] 1 test from OpenGL_Shader
[ RUN      ] OpenGL_Shader.compile_and_type
[     SKIP ] OpenGL/display not available
[       OK ] OpenGL_Shader.compile_and_type (0 ms)
[----------] 1 test from OpenGL_Shader (0 ms total)

[----------] 5 tests from Highgui_GUI
[ RUN      ] Highgui_GUI.regression
[       OK ] Highgui_GUI.regression (7442 ms)
[ RUN      ] Highgui_GUI.trackbar_unsafe
[ WARN:0@7.526] global window.cpp:679 createTrackbar UI/Trackbar(trackbar@trackbar_test_window): Using 'value' pointer is unsafe and deprecated. Use NULL as value pointer. To fetch trackbar value setup callback.
[       OK ] Highgui_GUI.trackbar_unsafe (6 ms)
[ RUN      ] Highgui_GUI.trackbar
[       OK ] Highgui_GUI.trackbar (5 ms)
[ RUN      ] Highgui_GUI.small_width_image
[       OK ] Highgui_GUI.small_width_image (13 ms)
[ RUN      ] Highgui_GUI.currentUIFramework
UI framework: "GTK3"
[       OK ] Highgui_GUI.currentUIFramework (0 ms)
[----------] 5 tests from Highgui_GUI (7467 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 2 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 2 tests
[==========] 7 tests from 3 test cases ran. (7544 ms total)
[  PASSED  ] 7 tests.
```

#### entry-00007

```sh
/usr/bin/opencv_test_imgcodecs
```

Exit: 1.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 790 tests from 51 test cases.
[----------] Global test environment set-up.
[----------] 10 tests from Imgcodecs_WebP
[ RUN      ] Imgcodecs_WebP.encode_decode_lossless_webp
[       OK ] Imgcodecs_WebP.encode_decode_lossless_webp (485 ms)
[ RUN      ] Imgcodecs_WebP.encode_decode_lossy_webp
[       OK ] Imgcodecs_WebP.encode_decode_lossy_webp (1323 ms)
[ RUN      ] Imgcodecs_WebP.encode_decode_with_alpha_webp
[       OK ] Imgcodecs_WebP.encode_decode_with_alpha_webp (499 ms)
[ RUN      ] Imgcodecs_WebP.encode_decode_LOSSLESS_MODE
[       OK ] Imgcodecs_WebP.encode_decode_LOSSLESS_MODE (1 ms)
[ RUN      ] Imgcodecs_WebP.Read_Write_With_Exif_Xmp_Iccp
[       OK ] Imgcodecs_WebP.Read_Write_With_Exif_Xmp_Iccp (122 ms)
… 634 output lines omitted here; the complete original log is linked below …
Expected: (bufDef.size()) <= (bufMin.size()), actual: 6530 vs 6290
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/0, where GetParam() = (32946, 1, 9) (34 ms)
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/1, where GetParam() = (8, 1, 9)
… 1 output lines omitted here; the complete original log is linked below …
Expected: (bufDef.size()) <= (bufMin.size()), actual: 6530 vs 6290
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/1, where GetParam() = (8, 1, 9) (34 ms)
[----------] 2 tests from Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level (68 ms total)
… 600 output lines omitted here; the complete original log is linked below …
    Which is: 319
[  FAILED  ] Imgcodecs_Png_Encode.params/0, where GetParam() = ("f00n0g08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6) (1 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/1, where GetParam() = ("f00n2c08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 2475
[  FAILED  ] Imgcodecs_Png_Encode.params/1, where GetParam() = ("f00n2c08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6) (0 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/2, where GetParam() = ("f01n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_SUB, 6)
… 13 output lines omitted here; the complete original log is linked below …
    Which is: 389
[  FAILED  ] Imgcodecs_Png_Encode.params/6, where GetParam() = ("f03n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_AVG, 6) (0 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/7, where GetParam() = ("f03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_AVG, 6)
… 11 output lines omitted here; the complete original log is linked below …
    Which is: 232
[  FAILED  ] Imgcodecs_Png_Encode.params/10, where GetParam() = ("z03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 3) (0 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/11, where GetParam() = ("z06n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 6)
… 14 output lines omitted here; the complete original log is linked below …
    Which is: 179503
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/1, where GetParam() = ("../perf/512x512.png", 1, 179503) (28 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/2, where GetParam() = ("../perf/512x512.png", 2, 176007)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 176007
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/2, where GetParam() = ("../perf/512x512.png", 2, 176007) (28 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/3, where GetParam() = ("../perf/512x512.png", 3, 170497)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 170497
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/3, where GetParam() = ("../perf/512x512.png", 3, 170497) (30 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/4, where GetParam() = ("../perf/512x512.png", 4, 163357)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 163357
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/4, where GetParam() = ("../perf/512x512.png", 4, 163357) (33 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/5, where GetParam() = ("../perf/512x512.png", 5, 159190)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 159190
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/5, where GetParam() = ("../perf/512x512.png", 5, 159190) (36 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/6, where GetParam() = ("../perf/512x512.png", 6, 156621)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 156621
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/6, where GetParam() = ("../perf/512x512.png", 6, 156621) (41 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/7, where GetParam() = ("../perf/512x512.png", 7, 155696)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 155696
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/7, where GetParam() = ("../perf/512x512.png", 7, 155696) (46 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/8, where GetParam() = ("../perf/512x512.png", 8, 153708)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 153708
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/8, where GetParam() = ("../perf/512x512.png", 8, 153708) (74 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/9, where GetParam() = ("../perf/512x512.png", 9, 152181)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 152181
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/9, where GetParam() = ("../perf/512x512.png", 9, 152181) (103 ms)
[----------] 10 tests from Imgcodecs_Png_ImwriteFlags (439 ms total)
… 713 output lines omitted here; the complete original log is linked below …
[       OK ] Imgcodecs/Exif.exif_orientation/23 (1 ms)
[----------] 24 tests from Imgcodecs/Exif (4 ms total)

[----------] 2 tests from Imgcodecs/ReadExif_Sanity
[ RUN      ] Imgcodecs/ReadExif_Sanity.Check/0, where GetParam() = ("readwrite/testExifOrientation_3.jpg", 916, "Photoshop", 120, 3597, 940)
[       OK ] Imgcodecs/ReadExif_Sanity.Check/0 (0 ms)
[ RUN      ] Imgcodecs/ReadExif_Sanity.Check/1, where GetParam() = ("readwrite/testExifOrientation_5.png", 112, "ExifTool", 102, 505, 0)
[       OK ] Imgcodecs/ReadExif_Sanity.Check/1 (0 ms)
[----------] 2 tests from Imgcodecs/ReadExif_Sanity (0 ms total)

[----------] 4 tests from Imgcodecs_ImageCollection
[ RUN      ] Imgcodecs_ImageCollection.animations/0, where GetParam() = ".gif"
[       OK ] Imgcodecs_ImageCollection.animations/0 (11 ms)
[ RUN      ] Imgcodecs_ImageCollection.animations/1, where GetParam() = ".png"
[       OK ] Imgcodecs_ImageCollection.animations/1 (9 ms)
[ RUN      ] Imgcodecs_ImageCollection.animations/2, where GetParam() = ".tiff"
[       OK ] Imgcodecs_ImageCollection.animations/2 (7 ms)
[ RUN      ] Imgcodecs_ImageCollection.animations/3, where GetParam() = ".webp"
[       OK ] Imgcodecs_ImageCollection.animations/3 (10 ms)
[----------] 4 tests from Imgcodecs_ImageCollection (37 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 7 tests skipped
[ SKIPSTAT ] TAG='mem_6gb' skip 3 tests
[ SKIPSTAT ] TAG='verylong' skip 1 tests (2 times in extra skip list)
[ SKIPSTAT ] TAG='skip_other' skip 3 tests
[==========] 790 tests from 51 test cases ran. (101322 ms total)
[  PASSED  ] 775 tests.
[  FAILED  ] 15 tests, listed below:
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/0, where GetParam() = (32946, 1, 9)
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/1, where GetParam() = (8, 1, 9)
[  FAILED  ] Imgcodecs_Png_Encode.params/0, where GetParam() = ("f00n0g08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6)
[  FAILED  ] Imgcodecs_Png_Encode.params/1, where GetParam() = ("f00n2c08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6)
[  FAILED  ] Imgcodecs_Png_Encode.params/6, where GetParam() = ("f03n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_AVG, 6)
[  FAILED  ] Imgcodecs_Png_Encode.params/10, where GetParam() = ("z03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 3)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/1, where GetParam() = ("../perf/512x512.png", 1, 179503)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/2, where GetParam() = ("../perf/512x512.png", 2, 176007)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/3, where GetParam() = ("../perf/512x512.png", 3, 170497)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/4, where GetParam() = ("../perf/512x512.png", 4, 163357)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/5, where GetParam() = ("../perf/512x512.png", 5, 159190)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/6, where GetParam() = ("../perf/512x512.png", 6, 156621)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/7, where GetParam() = ("../perf/512x512.png", 7, 155696)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/8, where GetParam() = ("../perf/512x512.png", 8, 153708)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/9, where GetParam() = ("../perf/512x512.png", 9, 152181)

15 FAILED TESTS
  YOU HAVE 216 DISABLED TESTS
```

#### entry-00008

```sh
/usr/bin/opencv_test_imgproc
```

Exit: -6.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 12375 tests from 209 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Imgproc_Watershed
[ RUN      ] Imgproc_Watershed.regression
[       OK ] Imgproc_Watershed.regression (480 ms)
[----------] 1 test from Imgproc_Watershed (480 ms total)

[----------] 5 tests from Imgproc_Threshold
[ RUN      ] Imgproc_Threshold.threshold_dryrun
[       OK ] Imgproc_Threshold.threshold_dryrun (0 ms)
[ RUN      ] Imgproc_Threshold.regression_THRESH_TOZERO_IPP_16085
[       OK ] Imgproc_Threshold.regression_THRESH_TOZERO_IPP_16085 (0 ms)
[ RUN      ] Imgproc_Threshold.regression_THRESH_TOZERO_IPP_21258
… 128 output lines omitted here; the complete original log is linked below …
[----------] 6 tests from Imgproc_LSD_Common (3733 ms total)

[----------] 1 test from Imgproc_fitLine_vector_3d
[ RUN      ] Imgproc_fitLine_vector_3d.regression
[       OK ] Imgproc_fitLine_vector_3d.regression (0 ms)
[----------] 1 test from Imgproc_fitLine_vector_3d (0 ms total)

[----------] 1 test from Imgproc_fitLine_vector_2d
[ RUN      ] Imgproc_fitLine_vector_2d.regression
[       OK ] Imgproc_fitLine_vector_2d.regression (0 ms)
[----------] 1 test from Imgproc_fitLine_vector_2d (0 ms total)

[----------] 1 test from Imgproc_fitLine_Mat_2dC2
[ RUN      ] Imgproc_fitLine_Mat_2dC2.regression
[       OK ] Imgproc_fitLine_Mat_2dC2.regression (0 ms)
[----------] 1 test from Imgproc_fitLine_Mat_2dC2 (0 ms total)

[----------] 1 test from Imgproc_fitLine_Mat_2dC1
[ RUN      ] Imgproc_fitLine_Mat_2dC1.regression
[       OK ] Imgproc_fitLine_Mat_2dC1.regression (0 ms)
[----------] 1 test from Imgproc_fitLine_Mat_2dC1 (0 ms total)

[----------] 1 test from Imgproc_fitLine_Mat_3dC3
[ RUN      ] Imgproc_fitLine_Mat_3dC3.regression
[       OK ] Imgproc_fitLine_Mat_3dC3.regression (0 ms)
[----------] 1 test from Imgproc_fitLine_Mat_3dC3 (0 ms total)

[----------] 1 test from Imgproc_fitLine_Mat_3dC1
[ RUN      ] Imgproc_fitLine_Mat_3dC1.regression
[       OK ] Imgproc_fitLine_Mat_3dC1.regression (0 ms)
[----------] 1 test from Imgproc_fitLine_Mat_3dC1 (0 ms total)

[----------] 7 tests from Imgproc_PhaseCorrelationIterative
[ RUN      ] Imgproc_PhaseCorrelationIterative.256x128_accuracy
[       OK ] Imgproc_PhaseCorrelationIterative.256x128_accuracy (798 ms)
[ RUN      ] Imgproc_PhaseCorrelationIterative.64x64_accuracy_shift_1
[       OK ] Imgproc_PhaseCorrelationIterative.64x64_accuracy_shift_1 (188 ms)
[ RUN      ] Imgproc_PhaseCorrelationIterative.64x64_accuracy_shift_16
[       OK ] Imgproc_PhaseCorrelationIterative.64x64_accuracy_shift_16 (190 ms)
[ RUN      ] Imgproc_PhaseCorrelationIterative.64x64_float32_accuracy
[       OK ] Imgproc_PhaseCorrelationIterative.64x64_float32_accuracy (1 ms)
[ RUN      ] Imgproc_PhaseCorrelationIterative.0x0_image
[       OK ] Imgproc_PhaseCorrelationIterative.0x0_image (0 ms)
[ RUN      ] Imgproc_PhaseCorrelationIterative.1x1_image
terminate called after throwing an instance of 'cv::Exception'
  what():  OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgproc/src/phasecorr.cpp:413: error: (-215:Assertion failed) winSize.width > 1 && winSize.height > 1 in function 'createHanningWindow'

*** longjmp causes uninitialized stack frame ***: terminated
```

#### entry-00009

```sh
/usr/bin/opencv_test_objdetect
```

Exit: 0.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 230 tests from 77 test cases.
[----------] Global test environment set-up.
[----------] 3 tests from Objdetect_QRCode_Encode_Decode
[ RUN      ] Objdetect_QRCode_Encode_Decode.regression
[       OK ] Objdetect_QRCode_Encode_Decode.regression (6659 ms)
[ RUN      ] Objdetect_QRCode_Encode_Decode.regression_issue22029
[       OK ] Objdetect_QRCode_Encode_Decode.regression_issue22029 (79601 ms)
[ RUN      ] Objdetect_QRCode_Encode_Decode.auto_version_pick
[       OK ] Objdetect_QRCode_Encode_Decode.auto_version_pick (788 ms)
[----------] 3 tests from Objdetect_QRCode_Encode_Decode (87443 ms total)

[----------] 1 test from Objdetect_QRCode_Encode_Kanji
[ RUN      ] Objdetect_QRCode_Encode_Kanji.regression
… 712 output lines omitted here; the complete original log is linked below …
[----------] 4 tests from BarcodeDetector_main
[ RUN      ] BarcodeDetector_main.interface/0, where GetParam() = "multiple/4_barcodes.jpg"
[       OK ] BarcodeDetector_main.interface/0 (144 ms)
[ RUN      ] BarcodeDetector_main.interface/1, where GetParam() = "single/book.jpg"
[       OK ] BarcodeDetector_main.interface/1 (52 ms)
[ RUN      ] BarcodeDetector_main.interface/2, where GetParam() = "single/bottle_1.jpg"
[       OK ] BarcodeDetector_main.interface/2 (54 ms)
[ RUN      ] BarcodeDetector_main.interface/3, where GetParam() = "single/bottle_2.jpg"
[       OK ] BarcodeDetector_main.interface/3 (69 ms)
[----------] 4 tests from BarcodeDetector_main (320 ms total)

[----------] 9 tests from BarcodeDetector_parameters_tune
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/0, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/0 (44 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/1, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 1024)
[       OK ] BarcodeDetector_parameters_tune.accuracy/1 (52 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/2, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 2048)
[       OK ] BarcodeDetector_parameters_tune.accuracy/2 (42 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/3, where GetParam() = (128, 0.01, 0.03, 0.06, 0.08, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/3 (46 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/4, where GetParam() = (64, 0.01, 0.03, 0.06, 0.08, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/4 (38 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/5, where GetParam() = (128, 1e-07, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/5 (50 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/6, where GetParam() = (128, 1e-07, 0.0001, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/6 (46 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/7, where GetParam() = (128, 1e-07, 0.1, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/7 (40 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/8, where GetParam() = (512, 0.1, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/8 (53 ms)
[----------] 9 tests from BarcodeDetector_parameters_tune (411 ms total)

[----------] 4 tests from CV_ArucoDetectMarkers/ArucoThreading
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/0, where GetParam() = 0
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/0 (3 ms)
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/1, where GetParam() = 1
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/1 (3 ms)
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/2, where GetParam() = 2
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/2 (3 ms)
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/3, where GetParam() = 3
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/3 (2 ms)
[----------] 4 tests from CV_ArucoDetectMarkers/ArucoThreading (11 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 4 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 4 tests
[==========] 230 tests from 77 test cases ran. (156692 ms total)
[  PASSED  ] 230 tests.
```

#### entry-00010

```sh
/usr/bin/opencv_test_photo
```

Exit: 0.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 109 tests from 37 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Photo_NPR_EdgePreserveSmoothing_RecursiveFilter
[ RUN      ] Photo_NPR_EdgePreserveSmoothing_RecursiveFilter.regression
[       OK ] Photo_NPR_EdgePreserveSmoothing_RecursiveFilter.regression (256 ms)
[----------] 1 test from Photo_NPR_EdgePreserveSmoothing_RecursiveFilter (256 ms total)

[----------] 2 tests from Photo_NPR_EdgePreserveSmoothing_NormConvFilter
[ RUN      ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.regression
[       OK ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.regression (565 ms)
[ RUN      ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.degenerate_dimension_29614
[       OK ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.degenerate_dimension_29614 (2 ms)
[----------] 2 tests from Photo_NPR_EdgePreserveSmoothing_NormConvFilter (567 ms total)
… 286 output lines omitted here; the complete original log is linked below …
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/0, where GetParam() = (Channels(1), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/0 (685 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/1, where GetParam() = (Channels(1), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/1 (686 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/2, where GetParam() = (Channels(1), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/2 (785 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/3, where GetParam() = (Channels(1), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/3 (782 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/4, where GetParam() = (Channels(2), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/4 (1151 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/5, where GetParam() = (Channels(2), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/5 (1172 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/6, where GetParam() = (Channels(2), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/6 (1029 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/7, where GetParam() = (Channels(2), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/7 (1030 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/8, where GetParam() = (Channels(3), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/8 (1998 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/9, where GetParam() = (Channels(3), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/9 (1970 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/10, where GetParam() = (Channels(3), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/10 (1369 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/11, where GetParam() = (Channels(3), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/11 (1371 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/12, where GetParam() = (Channels(4), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/12 (2711 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/13, where GetParam() = (Channels(4), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/13 (2718 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/14, where GetParam() = (Channels(4), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/14 (1936 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/15, where GetParam() = (Channels(4), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/15 (1933 ms)
[----------] 16 tests from OCL_Photo/FastNlMeansDenoising_hsep (23327 ms total)

[----------] 4 tests from OCL_Photo/FastNlMeansDenoisingColored
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/0, where GetParam() = (Channels(3), 4, false, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/0 (17 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/1, where GetParam() = (Channels(3), 4, true, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/1 (17 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/2, where GetParam() = (Channels(4), 4, false, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/2 (16 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/3, where GetParam() = (Channels(4), 4, true, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/3 (17 ms)
[----------] 4 tests from OCL_Photo/FastNlMeansDenoisingColored (67 ms total)

[----------] Global test environment tear-down
[==========] 109 tests from 37 test cases ran. (103570 ms total)
[  PASSED  ] 109 tests.
```

#### entry-00011

```sh
/usr/bin/opencv_test_ptcloud
```

Exit: 0.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 675 tests from 33 test cases.
[----------] Global test environment set-up.
[----------] 4 tests from Viz3D
[ RUN      ] Viz3D.grid_tick_step
[       OK ] Viz3D.grid_tick_step (2 ms)
[ RUN      ] Viz3D.render_scene_smoke
[     SKIP ] viz3d/OpenGL not available (no GL context)
[       OK ] Viz3D.render_scene_smoke (0 ms)
[ RUN      ] Viz3D.render_splats_smoke
[     SKIP ] viz3d/OpenGL not available (no GL context)
[       OK ] Viz3D.render_splats_smoke (0 ms)
[ RUN      ] Viz3D.render_single_splat
[     SKIP ] viz3d/OpenGL not available (no GL context)
… 1556 output lines omitted here; the complete original log is linked below …
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/19 (407 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/20, where GetParam() = (5, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/20 (110 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/21, where GetParam() = (5, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/21 (114 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/22, where GetParam() = (5, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/22 (411 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/23, where GetParam() = (5, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/23 (409 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/24, where GetParam() = (6, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/24 (113 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/25, where GetParam() = (6, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/25 (110 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/26, where GetParam() = (6, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/26 (404 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/27, where GetParam() = (6, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/27 (406 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/28, where GetParam() = (7, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/28 (110 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/29, where GetParam() = (7, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/29 (108 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/30, where GetParam() = (7, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/30 (405 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/31, where GetParam() = (7, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/31 (407 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/32, where GetParam() = (8, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/32 (107 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/33, where GetParam() = (8, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/33 (111 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/34, where GetParam() = (8, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/34 (403 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/35, where GetParam() = (8, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/35 (404 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/36, where GetParam() = (9, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/36 (110 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/37, where GetParam() = (9, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/37 (111 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/38, where GetParam() = (9, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/38 (406 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/39, where GetParam() = (9, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/39 (407 ms)
[----------] 40 tests from RGBD_Plane/RgbdPlaneGenerate (10350 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 143 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 143 tests
[==========] 675 tests from 33 test cases ran. (303565 ms total)
[  PASSED  ] 675 tests.
```

#### entry-00012

```sh
/usr/bin/opencv_test_stereo
```

Exit: -6.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 24 tests from 9 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Calib3d_StereoBM
[ RUN      ] Calib3d_StereoBM.regression
progress: 0%
progress: 3%
progress: 7%
progress: 10%
progress: 14%
progress: 17%
progress: 21%
progress: 24%
progress: 28%
… 10 output lines omitted here; the complete original log is linked below …
[----------] 2 tests from Calib3d_StereoSGBM
[ RUN      ] Calib3d_StereoSGBM.regression
progress: 0%
progress: 2%
progress: 3%
progress: 5%
progress: 6%
progress: 8%
progress: 9%
progress: 11%
progress: 12%
progress: 14%
progress: 16%
progress: 17%
progress: 19%
progress: 20%
progress: 22%
progress: 23%
progress: 25%
progress: 27%
progress: 28%
progress: 30%
progress: 31%
progress: 33%
progress: 34%
progress: 36%
progress: 38%
[ WARN:0@4.851] global loadsave.cpp:279 findDecoder imread_('/tmp/opencv-fixtures/opencv-extra/testdata/cv/stereomatching/datasets/tsukuba/disp6.png'): can't open/read file: check file path/integrity
progress: 39%
[ WARN:0@4.951] global loadsave.cpp:279 findDecoder imread_('/tmp/opencv-fixtures/opencv-extra/testdata/cv/stereomatching/datasets/tsukuba/disp6.png'): can't open/read file: check file path/integrity
progress: 41%
[ WARN:0@5.065] global loadsave.cpp:279 findDecoder imread_('/tmp/opencv-fixtures/opencv-extra/testdata/cv/stereomatching/datasets/tsukuba/disp6.png'): can't open/read file: check file path/integrity
progress: 42%
[ WARN:0@5.136] global loadsave.cpp:279 findDecoder imread_('/tmp/opencv-fixtures/opencv-extra/testdata/cv/stereomatching/datasets/tsukuba/disp6.png'): can't open/read file: check file path/integrity
progress: 44%
progress: 45%
progress: 47%
progress: 48%
[       OK ] Calib3d_StereoSGBM.regression (4158 ms)
[ RUN      ] Calib3d_StereoSGBM.deterministic
terminate called after throwing an instance of 'cv::Exception'
  what():  OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/stereo/src/stereosgbm.cpp:510: error: (-2:Unspecified error) in function 'void cv::computeDisparitySGBM(const Mat&, const Mat&, Mat&, const StereoSGBMParams&)'
> Your input images are too small for your window size and max disparity, and will result in non-deterministic SGBM results (expected: 'width - (params.minDisparity + params.numDisparities) > params.calcSADWindowSize().width/2'), where
>     'width - (params.minDisparity + params.numDisparities)' is 1
> must be greater than
>     'params.calcSADWindowSize().width/2' is 1

*** longjmp causes uninitialized stack frame ***: terminated
```

#### entry-00013

```sh
/usr/bin/opencv_test_stitching
```

Exit: 0.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 22 tests from 11 test cases.
[----------] Global test environment set-up.
[----------] 1 test from WaveCorrection
[ RUN      ] WaveCorrection.AutoWaveCorrection
[       OK ] WaveCorrection.AutoWaveCorrection (714 ms)
[----------] 1 test from WaveCorrection (715 ms total)

[----------] 1 test from ImageStitcher
[ RUN      ] ImageStitcher.setTransform
[       OK ] ImageStitcher.setTransform (1679 ms)
[----------] 1 test from ImageStitcher (1679 ms total)

[----------] 12 tests from ReprojectionTest
… 21 output lines omitted here; the complete original log is linked below …
[       OK ] ReprojectionTest.MercatorWarper (1 ms)
[ RUN      ] ReprojectionTest.TransverseMercatorWarper
[       OK ] ReprojectionTest.TransverseMercatorWarper (1 ms)
[----------] 12 tests from ReprojectionTest (11 ms total)

[----------] 1 test from ParallelFeaturesFinder
[ RUN      ] ParallelFeaturesFinder.IsSameWithSerial
[       OK ] ParallelFeaturesFinder.IsSameWithSerial (1012 ms)
[----------] 1 test from ParallelFeaturesFinder (1012 ms total)

[----------] 1 test from RangeMatcher
[ RUN      ] RangeMatcher.MatchesRangeOnly
[       OK ] RangeMatcher.MatchesRangeOnly (119 ms)
[----------] 1 test from RangeMatcher (119 ms total)

[----------] 1 test from ExposureCompensate
[ RUN      ] ExposureCompensate.SimilarityThreshold
[       OK ] ExposureCompensate.SimilarityThreshold (4340 ms)
[----------] 1 test from ExposureCompensate (4340 ms total)

[----------] 1 test from MultiBandBlender
[ RUN      ] MultiBandBlender.CanBlendTwoImages
[       OK ] MultiBandBlender.CanBlendTwoImages (47 ms)
[----------] 1 test from MultiBandBlender (47 ms total)

[----------] 1 test from OCL_SphericalWarperTest
[ RUN      ] OCL_SphericalWarperTest.Mat
[       OK ] OCL_SphericalWarperTest.Mat (1 ms)
[----------] 1 test from OCL_SphericalWarperTest (1 ms total)

[----------] 1 test from OCL_CylindricalWarperTest
[ RUN      ] OCL_CylindricalWarperTest.Mat
[       OK ] OCL_CylindricalWarperTest.Mat (0 ms)
[----------] 1 test from OCL_CylindricalWarperTest (0 ms total)

[----------] 1 test from OCL_PlaneWarperTest
[ RUN      ] OCL_PlaneWarperTest.Mat
[       OK ] OCL_PlaneWarperTest.Mat (0 ms)
[----------] 1 test from OCL_PlaneWarperTest (0 ms total)

[----------] 1 test from OCL_AffineWarperTest
[ RUN      ] OCL_AffineWarperTest.Mat
[       OK ] OCL_AffineWarperTest.Mat (1 ms)
[----------] 1 test from OCL_AffineWarperTest (1 ms total)

[----------] Global test environment tear-down
[==========] 22 tests from 11 test cases ran. (7926 ms total)
[  PASSED  ] 22 tests.
```

#### entry-00014

```sh
/usr/bin/opencv_test_video
```

Exit: 0.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 167 tests from 29 test cases.
[----------] Global test environment set-up.
[----------] 1 test from DaSiamRPN
[ RUN      ] DaSiamRPN.accuracy
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/dasiamrpn_model.onnx
[       OK ] DaSiamRPN.accuracy (3 ms)
[----------] 1 test from DaSiamRPN (3 ms total)

[----------] 2 tests from NanoTrack
[ RUN      ] NanoTrack.accuracy_NanoTrack_V1
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/nanotrack_backbone_sim.onnx
[       OK ] NanoTrack.accuracy_NanoTrack_V1 (0 ms)
[ RUN      ] NanoTrack.accuracy_NanoTrack_V2
… 529 output lines omitted here; the complete original log is linked below …
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_Update.Accuracy/7 (8 ms)
[----------] 8 tests from OCL_OCL_Video/Mog2_Update (186 ms total)

[----------] 4 tests from OCL_OCL_Video/Mog2_getBackgroundImage
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/0, where GetParam() = (DetectShadow(true), UseFloat(false))
[ERROR:0@182.256] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@182.256] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@182.261] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@182.261] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin8 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@182.262] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@182.262] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/0 (8 ms)
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/1, where GetParam() = (DetectShadow(true), UseFloat(true))
[ERROR:0@182.264] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@182.264] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@182.269] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@182.269] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin9 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@182.270] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@182.270] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/1 (8 ms)
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/2, where GetParam() = (DetectShadow(false), UseFloat(false))
[ERROR:0@182.272] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@182.272] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@182.277] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@182.277] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin10 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@182.278] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@182.278] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/2 (8 ms)
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/3, where GetParam() = (DetectShadow(false), UseFloat(true))
[ERROR:0@182.280] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@182.280] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@182.285] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@182.285] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin11 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@182.286] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@182.286] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/3 (8 ms)
[----------] 4 tests from OCL_OCL_Video/Mog2_getBackgroundImage (32 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 15 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 15 tests
[==========] 167 tests from 29 test cases ran. (182283 ms total)
[  PASSED  ] 167 tests.
```

#### entry-00015

```sh
/usr/bin/opencv_test_videoio
```

Exit: 1.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 596 tests from 42 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Videoio
[ RUN      ] Videoio.exceptions
[ WARN:0@0.013] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
[ WARN:0@0.013] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
[       OK ] Videoio.exceptions (2 ms)
[----------] 1 test from Videoio (2 ms total)

[----------] 1 test from Videoio_MJPEG
[ RUN      ] Videoio_MJPEG.put_bits_no_heap_overflow
[       OK ] Videoio_MJPEG.put_bits_no_heap_overflow (1 ms)
[----------] 1 test from Videoio_MJPEG (1 ms total)
… 124 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_gstreamer_encoder_props.fourcc_path_encodes (5 ms)
[----------] 6 tests from videoio_gstreamer_encoder_props (23 ms total)
… 66 output lines omitted here; the complete original log is linked below …
Expected: (size) > (0), actual: -1 vs 0
[  FAILED  ] videoio_ffmpeg_encoder_props.no_regression_without_properties (24 ms)
[----------] 6 tests from videoio_ffmpeg_encoder_props (115 ms total)
… 5 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_images.cpp:423: error: (-215:Assertion failed) !filename_pattern.empty() in function 'CvVideoWriter_Images'

… 14 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_gstreamer.cpp:2543: error: (-215:Assertion failed) !filename.empty() in function 'open'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_gstreamer.cpp:2543: error: (-215:Assertion failed) !filename.empty() in function 'open'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_gstreamer.cpp:2544: error: (-215:Assertion failed) fps > 0 in function 'open'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_images.cpp:204: error: (-215:Assertion failed) !filename.empty() in function 'icvExtractPattern'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_images.cpp:204: error: (-215:Assertion failed) !filename.empty() in function 'icvExtractPattern'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_gstreamer.cpp:2543: error: (-215:Assertion failed) !filename.empty() in function 'open'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_images.cpp:204: error: (-215:Assertion failed) !filename.empty() in function 'icvExtractPattern'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_gstreamer.cpp:2543: error: (-215:Assertion failed) !filename.empty() in function 'open'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_images.cpp:204: error: (-215:Assertion failed) !filename.empty() in function 'icvExtractPattern'

… 37 output lines omitted here; the complete original log is linked below …
[ WARN:0@28.758] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.read_position/wmv_GSTREAMER (6 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@28.910] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.read_position/wmv_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@28.916] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.read_position/mov_GSTREAMER (5 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@29.198] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.read_position/mov_CV_MJPEG (1 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@29.204] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.read_position/mp4_GSTREAMER (5 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@29.486] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.read_position/mp4_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@29.492] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.read_position/mpg_GSTREAMER (6 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@29.657] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.read_position/mpg_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@29.662] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.read_position/avi_GSTREAMER (6 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.439] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.read_position/avi_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.449] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.read_position/h264_GSTREAMER (9 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.450] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.read_position/h264_FFMPEG (2 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.451] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.read_position/h264_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.458] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.read_position/h265_GSTREAMER (8 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.460] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.read_position/h265_FFMPEG (1 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.460] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.read_position/h265_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.465] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mjpg.avi
[       OK ] videoio/videoio_bunny.read_position/mjpg_avi_GSTREAMER (5 ms)
… 9 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.445] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.frame_count/wmv_GSTREAMER (5 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.599] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.frame_count/wmv_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.605] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.frame_count/mov_GSTREAMER (6 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.699] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.frame_count/mov_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.704] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.frame_count/mp4_GSTREAMER (6 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.804] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.frame_count/mp4_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.809] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.frame_count/mpg_GSTREAMER (6 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.940] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.frame_count/mpg_CV_MJPEG (1 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.946] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.frame_count/avi_GSTREAMER (5 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.236] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.frame_count/avi_CV_MJPEG (1 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.244] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.frame_count/h264_GSTREAMER (7 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.246] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.frame_count/h264_FFMPEG (2 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.246] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.frame_count/h264_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.253] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.frame_count/h265_GSTREAMER (8 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.254] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.frame_count/h265_FFMPEG (1 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.255] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.frame_count/h265_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.260] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mjpg.avi
[       OK ] videoio/videoio_bunny.frame_count/mjpg_avi_GSTREAMER (5 ms)
… 130 output lines omitted here; the complete original log is linked below …
[ WARN:0@49.751] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.aTcWRo.MPEG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .avi, GSTREAMER, 28dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@49.752] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.MF7cC2.MJPG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .avi, GSTREAMER, 30dB) (2 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_avi_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@49.753] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.qtgUm7.H264.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .avi, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_mkv_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@49.754] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.HaxZ1g.MPEG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .mkv, GSTREAMER, 28dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_mkv_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@49.755] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.0FgqPl.MJPG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .mkv, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_mkv_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@49.756] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.vryZyw.H264.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .mkv, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_CV_MJPEG, where GetParam() = (640x480, FOURCC(MJPG), .avi, CV_MJPEG, 30dB)
… 27 output lines omitted here; the complete original log is linked below …
[ WARN:0@82.725] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.hUUgJZ.MPEG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .avi, GSTREAMER, 28dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@82.726] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.AY963a.MJPG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .avi, GSTREAMER, 30dB) (2 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_avi_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@82.727] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.DU18sz.H264.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .avi, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_mkv_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@82.728] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.tbzWZK.MPEG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .mkv, GSTREAMER, 28dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_mkv_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@82.729] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.20KqNc.MJPG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .mkv, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_mkv_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@82.730] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.tC1da0.H264.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .mkv, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_CV_MJPEG, where GetParam() = (976x768, FOURCC(MJPG), .avi, CV_MJPEG, 30dB)
… 27 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "avi", GSTREAMER) (2 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/avi_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "avi", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "avi", GSTREAMER) (1 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/avi_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "avi", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "avi", GSTREAMER) (1 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/mkv_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "mkv", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "mkv", GSTREAMER) (1 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/mkv_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "mkv", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "mkv", GSTREAMER) (1 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/mkv_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "mkv", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "mkv", GSTREAMER) (0 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/avi_MJPG_CV_MJPEG, where GetParam() = (FOURCC(MJPG), "avi", CV_MJPEG)
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_NONE_GSTREAMER, where GetParam() = (FOURCC(), "appsrc ! videoconvert ! video/x-raw, format=(string)I420 ! matroskamux ! filesink location=test.mkv", GSTREAMER) (4 ms)
[----------] 18 tests from videoio/Videoio_Writer (27 ms total)
… 28 output lines omitted here; the complete original log is linked below …
[ WARN:0@84.913] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/safe_capture.frames_independency/GSTREAMER (6 ms)
… 1264 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture.read/h264_FFMPEG, where GetParam() = ("h264", FFMPEG) (2 ms)
[ RUN      ] videoio/stream_capture.read/h264_CV_MJPEG, where GetParam() = ("h264", CV_MJPEG)
… 12 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture.read/h265_FFMPEG, where GetParam() = ("h265", FFMPEG) (1 ms)
[ RUN      ] videoio/stream_capture.read/h265_CV_MJPEG, where GetParam() = ("h265", CV_MJPEG)
… 26 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture_ffmpeg.raw/h264, where GetParam() = "h264" (13 ms)
[ RUN      ] videoio/stream_capture_ffmpeg.raw/h265, where GetParam() = "h265"
… 12 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture_ffmpeg.raw/h265, where GetParam() = "h265" (12 ms)
[ RUN      ] videoio/stream_capture_ffmpeg.raw/mjpg_avi, where GetParam() = "mjpg.avi"
… 12 output lines omitted here; the complete original log is linked below …
AVFoundation could not open /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/sample_23976fps.mp4
[  FAILED  ] videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/FFMPEG, where GetParam() = FFMPEG (2 ms)
[ RUN      ] videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/BACKEND_1400, where GetParam() = UnknownVideoAPI(1400)
… 80 output lines omitted here; the complete original log is linked below …

[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_default_auto/FFMPEG, where GetParam() = FFMPEG (0 ms)
[ RUN      ] videoio/VideoCaptureAPITests.mp4_orientation_forced/FFMPEG, where GetParam() = FFMPEG
… 8 output lines omitted here; the complete original log is linked below …

[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_forced/FFMPEG, where GetParam() = FFMPEG (1 ms)
[ RUN      ] videoio/VideoCaptureAPITests.mp4_orientation_switch/FFMPEG, where GetParam() = FFMPEG
… 8 output lines omitted here; the complete original log is linked below …

[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_switch/FFMPEG, where GetParam() = FFMPEG (1 ms)
[----------] 3 tests from videoio/VideoCaptureAPITests (2 ms total)
… 187 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/videoio_gstreamer.read_check/14, where GetParam() = ("jpegenc ! image/jpeg", 640x480, 640x480, 4) (2 ms)
[ RUN      ] videoio/videoio_gstreamer.read_check/15, where GetParam() = ("video/x-raw, format=BGR", 322x242, 322x242, 4)
… 43 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mov, where GetParam() = "mov" (10 ms)
[ RUN      ] videoio/gstreamer_bunny.manual_seek/mp4, where GetParam() = "mp4"
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mp4, where GetParam() = "mp4" (10 ms)
[ RUN      ] videoio/gstreamer_bunny.manual_seek/avi, where GetParam() = "avi"
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/avi, where GetParam() = "avi" (9 ms)
[ RUN      ] videoio/gstreamer_bunny.manual_seek/mjpg_avi, where GetParam() = "mjpg.avi"
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mjpg_avi, where GetParam() = "mjpg.avi" (10 ms)
[----------] 4 tests from videoio/gstreamer_bunny (39 ms total)
… 155 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/0, where GetParam() = ("video/big_buck_bunny.h264", "avi", 125, 125, false, false) (21 ms)
[ RUN      ] videoio_encapsulate.write/1, where GetParam() = ("video/big_buck_bunny.h265", "mp4", 125, 125, false, false)
… 18 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/1, where GetParam() = ("video/big_buck_bunny.h265", "mp4", 125, 125, false, false) (19 ms)
[ RUN      ] videoio_encapsulate.write/2, where GetParam() = ("video/big_buck_bunny.wmv", "wmv", 12, 13, false, true)
… 82 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/16, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libx264.mp4", "ts", 15, 15, true, true) (16 ms)
[ RUN      ] videoio_encapsulate.write/17, where GetParam() = ("../cv/tracking/faceocc2/data/faceocc2.webm", "webm", 128, 129, false, true)
… 25 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/19, where GetParam() = ("../cv/video/768x576.avi", "avi", 15, 16, false, true) (19 ms)
[----------] 20 tests from videoio_encapsulate (2007 ms total)
… 288 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] Audio.audio/wav_1CN_GSTREAMER, where GetParam() = ("test_audio.wav", 1, 132300, 0.0001, GSTREAMER) (5 ms)
[ RUN      ] Audio.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 132522, 0.15, GSTREAMER)
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] Audio.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 132522, 0.15, GSTREAMER) (3 ms)
[----------] 2 tests from Audio (8 ms total)
… 11 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] Media.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 0.15, 64, 240, 320, 90, 132299, 30, 30, GSTREAMER) (6 ms)
[----------] 1 test from Media (6 ms total)
… 4 output lines omitted here; the complete original log is linked below …
[==========] 596 tests from 42 test cases ran. (177432 ms total)
[  PASSED  ] 555 tests.
[  FAILED  ] 41 tests, listed below:
[  FAILED  ] videoio_gstreamer_encoder_props.fourcc_path_encodes
[  FAILED  ] videoio_ffmpeg_encoder_props.no_regression_without_properties
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .avi, GSTREAMER, 28dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .avi, GSTREAMER, 30dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .avi, GSTREAMER, 30dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .mkv, GSTREAMER, 30dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .avi, GSTREAMER, 28dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .avi, GSTREAMER, 30dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .avi, GSTREAMER, 30dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .mkv, GSTREAMER, 30dB)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "avi", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "avi", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "avi", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "mkv", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "mkv", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "mkv", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_NONE_GSTREAMER, where GetParam() = (FOURCC(), "appsrc ! videoconvert ! video/x-raw, format=(string)I420 ! matroskamux ! filesink location=test.mkv", GSTREAMER)
[  FAILED  ] videoio/stream_capture.read/h264_FFMPEG, where GetParam() = ("h264", FFMPEG)
[  FAILED  ] videoio/stream_capture.read/h265_FFMPEG, where GetParam() = ("h265", FFMPEG)
[  FAILED  ] videoio/stream_capture_ffmpeg.raw/h264, where GetParam() = "h264"
[  FAILED  ] videoio/stream_capture_ffmpeg.raw/h265, where GetParam() = "h265"
[  FAILED  ] videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/FFMPEG, where GetParam() = FFMPEG
[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_default_auto/FFMPEG, where GetParam() = FFMPEG
[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_forced/FFMPEG, where GetParam() = FFMPEG
[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_switch/FFMPEG, where GetParam() = FFMPEG
[  FAILED  ] videoio/videoio_gstreamer.read_check/14, where GetParam() = ("jpegenc ! image/jpeg", 640x480, 640x480, 4)
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mov, where GetParam() = "mov"
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mp4, where GetParam() = "mp4"
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/avi, where GetParam() = "avi"
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mjpg_avi, where GetParam() = "mjpg.avi"
[  FAILED  ] videoio_encapsulate.write/0, where GetParam() = ("video/big_buck_bunny.h264", "avi", 125, 125, false, false)
[  FAILED  ] videoio_encapsulate.write/1, where GetParam() = ("video/big_buck_bunny.h265", "mp4", 125, 125, false, false)
[  FAILED  ] videoio_encapsulate.write/16, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libx264.mp4", "ts", 15, 15, true, true)
[  FAILED  ] videoio_encapsulate.write/19, where GetParam() = ("../cv/video/768x576.avi", "avi", 15, 16, false, true)
[  FAILED  ] Audio.audio/wav_1CN_GSTREAMER, where GetParam() = ("test_audio.wav", 1, 132300, 0.0001, GSTREAMER)
[  FAILED  ] Audio.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 132522, 0.15, GSTREAMER)
[  FAILED  ] Media.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 0.15, 64, 240, 320, 90, 132299, 30, 30, GSTREAMER)

41 FAILED TESTS
  YOU HAVE 15 DISABLED TESTS
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/opencv/riscv64-tests-on/manifest.json).

## tests ON — skipped, prerequisite-limited and failed entries

<details open>
<summary>/usr/bin/opencv_test_dnn — Failed (exit 1)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_dnn
```

Exit: 1.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong', 'dnn_skip_opencv_backend', 'dnn_skip_cpu', 'dnn_skip_cpu_fp16', 'dnn_skip_ocl', 'dnn_skip_ocl_fp16', 'dnn_skip_onnx_conformance', 'dnn_skip_parser'
[==========] Running 5642 tests from 176 test cases.
[----------] Global test environment set-up.
[----------] 17 tests from Tokenizer_BPE
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT2_Tokens
[       OK ] Tokenizer_BPE.Tokenizer_GPT2_Tokens (510 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_LoadFromDirectory
[       OK ] Tokenizer_BPE.Tokenizer_LoadFromDirectory (961 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT4
[       OK ] Tokenizer_BPE.Tokenizer_GPT4 (1136 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT4_WhitespaceSplit
[       OK ] Tokenizer_BPE.Tokenizer_GPT4_WhitespaceSplit (1072 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT2
31373 995 
… 6316 output lines omitted here; the complete original log is linked below …
  |ref| = 57344
[  FAILED  ] Test_ONNX_conformance.Layer_Test/test_cast_FLOAT8E5M2FNUZ_to_FLOAT_OCV_CPU, where GetParam() = (test_cast_FLOAT8E5M2FNUZ_to_FLOAT, OCV/CPU) (1 ms)
[ RUN      ] Test_ONNX_conformance.Layer_Test/test_cast_FLOAT8E5M2FNUZ_to_FLOAT16_OCV_CPU, where GetParam() = (test_cast_FLOAT8E5M2FNUZ_to_FLOAT16, OCV/CPU)
… 219 output lines omitted here; the complete original log is linked below …
  |ref| = 57344
[  FAILED  ] Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT8E5M2FNUZ_to_FLOAT_OCV_CPU, where GetParam() = (test_castlike_FLOAT8E5M2FNUZ_to_FLOAT, OCV/CPU) (1 ms)
[ RUN      ] Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT8E5M2FNUZ_to_FLOAT16_OCV_CPU, where GetParam() = (test_castlike_FLOAT8E5M2FNUZ_to_FLOAT16, OCV/CPU)
… 11 output lines omitted here; the complete original log is linked below …
  |ref| = 57344
[  FAILED  ] Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT8E5M2FNUZ_to_FLOAT_expanded_OCV_CPU, where GetParam() = (test_castlike_FLOAT8E5M2FNUZ_to_FLOAT_expanded, OCV/CPU) (1 ms)
[ RUN      ] Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT8E5M2_to_FLOAT_OCV_CPU, where GetParam() = (test_castlike_FLOAT8E5M2_to_FLOAT, OCV/CPU)
… 9525 output lines omitted here; the complete original log is linked below …

[----------] 1 test from Layer_Test_Backends/NaryEltwiseConcat
[ RUN      ] Layer_Test_Backends/NaryEltwiseConcat.Accuracy/0, where GetParam() = ({ 1, 4, 84 }, OCV/CPU)
[       OK ] Layer_Test_Backends/NaryEltwiseConcat.Accuracy/0 (0 ms)
[----------] 1 test from Layer_Test_Backends/NaryEltwiseConcat (0 ms total)

[----------] 8 tests from Layer_AttentionWorkspace
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/0, where GetParam() = (false, false, false)
[       OK ] Layer_AttentionWorkspace.memoryPlan/0 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/1, where GetParam() = (false, false, true)
[       OK ] Layer_AttentionWorkspace.memoryPlan/1 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/2, where GetParam() = (false, true, false)
[       OK ] Layer_AttentionWorkspace.memoryPlan/2 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/3, where GetParam() = (false, true, true)
[       OK ] Layer_AttentionWorkspace.memoryPlan/3 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/4, where GetParam() = (true, false, false)
[       OK ] Layer_AttentionWorkspace.memoryPlan/4 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/5, where GetParam() = (true, false, true)
[       OK ] Layer_AttentionWorkspace.memoryPlan/5 (1 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/6, where GetParam() = (true, true, false)
[       OK ] Layer_AttentionWorkspace.memoryPlan/6 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/7, where GetParam() = (true, true, true)
[       OK ] Layer_AttentionWorkspace.memoryPlan/7 (0 ms)
[----------] 8 tests from Layer_AttentionWorkspace (1 ms total)

[----------] 2 tests from Layer_AttentionWorkspaceShapes
[ RUN      ] Layer_AttentionWorkspaceShapes.changingInputShape/0, where GetParam() = false
[       OK ] Layer_AttentionWorkspaceShapes.changingInputShape/0 (7 ms)
[ RUN      ] Layer_AttentionWorkspaceShapes.changingInputShape/1, where GetParam() = true
[       OK ] Layer_AttentionWorkspaceShapes.changingInputShape/1 (7 ms)
[----------] 2 tests from Layer_AttentionWorkspaceShapes (14 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 522 tests skipped
[ SKIPSTAT ] TAG='verylong' skip 1 tests
[ SKIPSTAT ] TAG='dnn_skip_onnx_conformance' skip 6 tests (163 times in extra skip list)
[ SKIPSTAT ] TAG='dnn_skip_parser' skip 163 tests
[ SKIPSTAT ] TAG='skip_other' skip 352 tests
[==========] 5642 tests from 176 test cases ran. (95671 ms total)
[  PASSED  ] 5639 tests.
[  FAILED  ] 3 tests, listed below:
[  FAILED  ] Test_ONNX_conformance.Layer_Test/test_cast_FLOAT8E5M2FNUZ_to_FLOAT_OCV_CPU, where GetParam() = (test_cast_FLOAT8E5M2FNUZ_to_FLOAT, OCV/CPU)
[  FAILED  ] Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT8E5M2FNUZ_to_FLOAT_OCV_CPU, where GetParam() = (test_castlike_FLOAT8E5M2FNUZ_to_FLOAT, OCV/CPU)
[  FAILED  ] Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT8E5M2FNUZ_to_FLOAT_expanded_OCV_CPU, where GetParam() = (test_castlike_FLOAT8E5M2FNUZ_to_FLOAT_expanded, OCV/CPU)

 3 FAILED TESTS
  YOU HAVE 1 DISABLED TEST
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details open>
<summary>/usr/bin/opencv_test_imgcodecs — Failed (exit 1)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_imgcodecs
```

Exit: 1.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 790 tests from 51 test cases.
[----------] Global test environment set-up.
[----------] 10 tests from Imgcodecs_WebP
[ RUN      ] Imgcodecs_WebP.encode_decode_lossless_webp
[       OK ] Imgcodecs_WebP.encode_decode_lossless_webp (485 ms)
[ RUN      ] Imgcodecs_WebP.encode_decode_lossy_webp
[       OK ] Imgcodecs_WebP.encode_decode_lossy_webp (1323 ms)
[ RUN      ] Imgcodecs_WebP.encode_decode_with_alpha_webp
[       OK ] Imgcodecs_WebP.encode_decode_with_alpha_webp (499 ms)
[ RUN      ] Imgcodecs_WebP.encode_decode_LOSSLESS_MODE
[       OK ] Imgcodecs_WebP.encode_decode_LOSSLESS_MODE (1 ms)
[ RUN      ] Imgcodecs_WebP.Read_Write_With_Exif_Xmp_Iccp
[       OK ] Imgcodecs_WebP.Read_Write_With_Exif_Xmp_Iccp (122 ms)
… 634 output lines omitted here; the complete original log is linked below …
Expected: (bufDef.size()) <= (bufMin.size()), actual: 6530 vs 6290
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/0, where GetParam() = (32946, 1, 9) (34 ms)
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/1, where GetParam() = (8, 1, 9)
… 1 output lines omitted here; the complete original log is linked below …
Expected: (bufDef.size()) <= (bufMin.size()), actual: 6530 vs 6290
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/1, where GetParam() = (8, 1, 9) (34 ms)
[----------] 2 tests from Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level (68 ms total)
… 600 output lines omitted here; the complete original log is linked below …
    Which is: 319
[  FAILED  ] Imgcodecs_Png_Encode.params/0, where GetParam() = ("f00n0g08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6) (1 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/1, where GetParam() = ("f00n2c08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 2475
[  FAILED  ] Imgcodecs_Png_Encode.params/1, where GetParam() = ("f00n2c08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6) (0 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/2, where GetParam() = ("f01n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_SUB, 6)
… 13 output lines omitted here; the complete original log is linked below …
    Which is: 389
[  FAILED  ] Imgcodecs_Png_Encode.params/6, where GetParam() = ("f03n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_AVG, 6) (0 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/7, where GetParam() = ("f03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_AVG, 6)
… 11 output lines omitted here; the complete original log is linked below …
    Which is: 232
[  FAILED  ] Imgcodecs_Png_Encode.params/10, where GetParam() = ("z03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 3) (0 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/11, where GetParam() = ("z06n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 6)
… 14 output lines omitted here; the complete original log is linked below …
    Which is: 179503
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/1, where GetParam() = ("../perf/512x512.png", 1, 179503) (28 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/2, where GetParam() = ("../perf/512x512.png", 2, 176007)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 176007
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/2, where GetParam() = ("../perf/512x512.png", 2, 176007) (28 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/3, where GetParam() = ("../perf/512x512.png", 3, 170497)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 170497
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/3, where GetParam() = ("../perf/512x512.png", 3, 170497) (30 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/4, where GetParam() = ("../perf/512x512.png", 4, 163357)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 163357
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/4, where GetParam() = ("../perf/512x512.png", 4, 163357) (33 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/5, where GetParam() = ("../perf/512x512.png", 5, 159190)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 159190
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/5, where GetParam() = ("../perf/512x512.png", 5, 159190) (36 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/6, where GetParam() = ("../perf/512x512.png", 6, 156621)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 156621
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/6, where GetParam() = ("../perf/512x512.png", 6, 156621) (41 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/7, where GetParam() = ("../perf/512x512.png", 7, 155696)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 155696
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/7, where GetParam() = ("../perf/512x512.png", 7, 155696) (46 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/8, where GetParam() = ("../perf/512x512.png", 8, 153708)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 153708
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/8, where GetParam() = ("../perf/512x512.png", 8, 153708) (74 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/9, where GetParam() = ("../perf/512x512.png", 9, 152181)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 152181
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/9, where GetParam() = ("../perf/512x512.png", 9, 152181) (103 ms)
[----------] 10 tests from Imgcodecs_Png_ImwriteFlags (439 ms total)
… 713 output lines omitted here; the complete original log is linked below …
[       OK ] Imgcodecs/Exif.exif_orientation/23 (1 ms)
[----------] 24 tests from Imgcodecs/Exif (4 ms total)

[----------] 2 tests from Imgcodecs/ReadExif_Sanity
[ RUN      ] Imgcodecs/ReadExif_Sanity.Check/0, where GetParam() = ("readwrite/testExifOrientation_3.jpg", 916, "Photoshop", 120, 3597, 940)
[       OK ] Imgcodecs/ReadExif_Sanity.Check/0 (0 ms)
[ RUN      ] Imgcodecs/ReadExif_Sanity.Check/1, where GetParam() = ("readwrite/testExifOrientation_5.png", 112, "ExifTool", 102, 505, 0)
[       OK ] Imgcodecs/ReadExif_Sanity.Check/1 (0 ms)
[----------] 2 tests from Imgcodecs/ReadExif_Sanity (0 ms total)

[----------] 4 tests from Imgcodecs_ImageCollection
[ RUN      ] Imgcodecs_ImageCollection.animations/0, where GetParam() = ".gif"
[       OK ] Imgcodecs_ImageCollection.animations/0 (11 ms)
[ RUN      ] Imgcodecs_ImageCollection.animations/1, where GetParam() = ".png"
[       OK ] Imgcodecs_ImageCollection.animations/1 (9 ms)
[ RUN      ] Imgcodecs_ImageCollection.animations/2, where GetParam() = ".tiff"
[       OK ] Imgcodecs_ImageCollection.animations/2 (7 ms)
[ RUN      ] Imgcodecs_ImageCollection.animations/3, where GetParam() = ".webp"
[       OK ] Imgcodecs_ImageCollection.animations/3 (10 ms)
[----------] 4 tests from Imgcodecs_ImageCollection (37 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 7 tests skipped
[ SKIPSTAT ] TAG='mem_6gb' skip 3 tests
[ SKIPSTAT ] TAG='verylong' skip 1 tests (2 times in extra skip list)
[ SKIPSTAT ] TAG='skip_other' skip 3 tests
[==========] 790 tests from 51 test cases ran. (101322 ms total)
[  PASSED  ] 775 tests.
[  FAILED  ] 15 tests, listed below:
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/0, where GetParam() = (32946, 1, 9)
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/1, where GetParam() = (8, 1, 9)
[  FAILED  ] Imgcodecs_Png_Encode.params/0, where GetParam() = ("f00n0g08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6)
[  FAILED  ] Imgcodecs_Png_Encode.params/1, where GetParam() = ("f00n2c08.png", IMWRITE_PNG_STRATEGY_DEFAULT, IMWRITE_PNG_FILTER_NONE, 6)
[  FAILED  ] Imgcodecs_Png_Encode.params/6, where GetParam() = ("f03n0g08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_FILTER_AVG, 6)
[  FAILED  ] Imgcodecs_Png_Encode.params/10, where GetParam() = ("z03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 3)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/1, where GetParam() = ("../perf/512x512.png", 1, 179503)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/2, where GetParam() = ("../perf/512x512.png", 2, 176007)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/3, where GetParam() = ("../perf/512x512.png", 3, 170497)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/4, where GetParam() = ("../perf/512x512.png", 4, 163357)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/5, where GetParam() = ("../perf/512x512.png", 5, 159190)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/6, where GetParam() = ("../perf/512x512.png", 6, 156621)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/7, where GetParam() = ("../perf/512x512.png", 7, 155696)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/8, where GetParam() = ("../perf/512x512.png", 8, 153708)
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/9, where GetParam() = ("../perf/512x512.png", 9, 152181)

15 FAILED TESTS
  YOU HAVE 216 DISABLED TESTS
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details open>
<summary>/usr/bin/opencv_test_imgproc — Failed (exit -6)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_imgproc
```

Exit: -6.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 12375 tests from 209 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Imgproc_Watershed
[ RUN      ] Imgproc_Watershed.regression
[       OK ] Imgproc_Watershed.regression (480 ms)
[----------] 1 test from Imgproc_Watershed (480 ms total)

[----------] 5 tests from Imgproc_Threshold
[ RUN      ] Imgproc_Threshold.threshold_dryrun
[       OK ] Imgproc_Threshold.threshold_dryrun (0 ms)
[ RUN      ] Imgproc_Threshold.regression_THRESH_TOZERO_IPP_16085
[       OK ] Imgproc_Threshold.regression_THRESH_TOZERO_IPP_16085 (0 ms)
[ RUN      ] Imgproc_Threshold.regression_THRESH_TOZERO_IPP_21258
… 128 output lines omitted here; the complete original log is linked below …
[----------] 6 tests from Imgproc_LSD_Common (3733 ms total)

[----------] 1 test from Imgproc_fitLine_vector_3d
[ RUN      ] Imgproc_fitLine_vector_3d.regression
[       OK ] Imgproc_fitLine_vector_3d.regression (0 ms)
[----------] 1 test from Imgproc_fitLine_vector_3d (0 ms total)

[----------] 1 test from Imgproc_fitLine_vector_2d
[ RUN      ] Imgproc_fitLine_vector_2d.regression
[       OK ] Imgproc_fitLine_vector_2d.regression (0 ms)
[----------] 1 test from Imgproc_fitLine_vector_2d (0 ms total)

[----------] 1 test from Imgproc_fitLine_Mat_2dC2
[ RUN      ] Imgproc_fitLine_Mat_2dC2.regression
[       OK ] Imgproc_fitLine_Mat_2dC2.regression (0 ms)
[----------] 1 test from Imgproc_fitLine_Mat_2dC2 (0 ms total)

[----------] 1 test from Imgproc_fitLine_Mat_2dC1
[ RUN      ] Imgproc_fitLine_Mat_2dC1.regression
[       OK ] Imgproc_fitLine_Mat_2dC1.regression (0 ms)
[----------] 1 test from Imgproc_fitLine_Mat_2dC1 (0 ms total)

[----------] 1 test from Imgproc_fitLine_Mat_3dC3
[ RUN      ] Imgproc_fitLine_Mat_3dC3.regression
[       OK ] Imgproc_fitLine_Mat_3dC3.regression (0 ms)
[----------] 1 test from Imgproc_fitLine_Mat_3dC3 (0 ms total)

[----------] 1 test from Imgproc_fitLine_Mat_3dC1
[ RUN      ] Imgproc_fitLine_Mat_3dC1.regression
[       OK ] Imgproc_fitLine_Mat_3dC1.regression (0 ms)
[----------] 1 test from Imgproc_fitLine_Mat_3dC1 (0 ms total)

[----------] 7 tests from Imgproc_PhaseCorrelationIterative
[ RUN      ] Imgproc_PhaseCorrelationIterative.256x128_accuracy
[       OK ] Imgproc_PhaseCorrelationIterative.256x128_accuracy (798 ms)
[ RUN      ] Imgproc_PhaseCorrelationIterative.64x64_accuracy_shift_1
[       OK ] Imgproc_PhaseCorrelationIterative.64x64_accuracy_shift_1 (188 ms)
[ RUN      ] Imgproc_PhaseCorrelationIterative.64x64_accuracy_shift_16
[       OK ] Imgproc_PhaseCorrelationIterative.64x64_accuracy_shift_16 (190 ms)
[ RUN      ] Imgproc_PhaseCorrelationIterative.64x64_float32_accuracy
[       OK ] Imgproc_PhaseCorrelationIterative.64x64_float32_accuracy (1 ms)
[ RUN      ] Imgproc_PhaseCorrelationIterative.0x0_image
[       OK ] Imgproc_PhaseCorrelationIterative.0x0_image (0 ms)
[ RUN      ] Imgproc_PhaseCorrelationIterative.1x1_image
terminate called after throwing an instance of 'cv::Exception'
  what():  OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/imgproc/src/phasecorr.cpp:413: error: (-215:Assertion failed) winSize.width > 1 && winSize.height > 1 in function 'createHanningWindow'

*** longjmp causes uninitialized stack frame ***: terminated
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details open>
<summary>/usr/bin/opencv_test_stereo — Failed (exit -6)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_stereo
```

Exit: -6.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 24 tests from 9 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Calib3d_StereoBM
[ RUN      ] Calib3d_StereoBM.regression
progress: 0%
progress: 3%
progress: 7%
progress: 10%
progress: 14%
progress: 17%
progress: 21%
progress: 24%
progress: 28%
… 10 output lines omitted here; the complete original log is linked below …
[----------] 2 tests from Calib3d_StereoSGBM
[ RUN      ] Calib3d_StereoSGBM.regression
progress: 0%
progress: 2%
progress: 3%
progress: 5%
progress: 6%
progress: 8%
progress: 9%
progress: 11%
progress: 12%
progress: 14%
progress: 16%
progress: 17%
progress: 19%
progress: 20%
progress: 22%
progress: 23%
progress: 25%
progress: 27%
progress: 28%
progress: 30%
progress: 31%
progress: 33%
progress: 34%
progress: 36%
progress: 38%
[ WARN:0@4.851] global loadsave.cpp:279 findDecoder imread_('/tmp/opencv-fixtures/opencv-extra/testdata/cv/stereomatching/datasets/tsukuba/disp6.png'): can't open/read file: check file path/integrity
progress: 39%
[ WARN:0@4.951] global loadsave.cpp:279 findDecoder imread_('/tmp/opencv-fixtures/opencv-extra/testdata/cv/stereomatching/datasets/tsukuba/disp6.png'): can't open/read file: check file path/integrity
progress: 41%
[ WARN:0@5.065] global loadsave.cpp:279 findDecoder imread_('/tmp/opencv-fixtures/opencv-extra/testdata/cv/stereomatching/datasets/tsukuba/disp6.png'): can't open/read file: check file path/integrity
progress: 42%
[ WARN:0@5.136] global loadsave.cpp:279 findDecoder imread_('/tmp/opencv-fixtures/opencv-extra/testdata/cv/stereomatching/datasets/tsukuba/disp6.png'): can't open/read file: check file path/integrity
progress: 44%
progress: 45%
progress: 47%
progress: 48%
[       OK ] Calib3d_StereoSGBM.regression (4158 ms)
[ RUN      ] Calib3d_StereoSGBM.deterministic
terminate called after throwing an instance of 'cv::Exception'
  what():  OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/stereo/src/stereosgbm.cpp:510: error: (-2:Unspecified error) in function 'void cv::computeDisparitySGBM(const Mat&, const Mat&, Mat&, const StereoSGBMParams&)'
> Your input images are too small for your window size and max disparity, and will result in non-deterministic SGBM results (expected: 'width - (params.minDisparity + params.numDisparities) > params.calcSADWindowSize().width/2'), where
>     'width - (params.minDisparity + params.numDisparities)' is 1
> must be greater than
>     'params.calcSADWindowSize().width/2' is 1

*** longjmp causes uninitialized stack frame ***: terminated
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details open>
<summary>/usr/bin/opencv_test_videoio — Failed (exit 1)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_videoio
```

Exit: 1.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 596 tests from 42 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Videoio
[ RUN      ] Videoio.exceptions
[ WARN:0@0.013] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
[ WARN:0@0.013] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
[       OK ] Videoio.exceptions (2 ms)
[----------] 1 test from Videoio (2 ms total)

[----------] 1 test from Videoio_MJPEG
[ RUN      ] Videoio_MJPEG.put_bits_no_heap_overflow
[       OK ] Videoio_MJPEG.put_bits_no_heap_overflow (1 ms)
[----------] 1 test from Videoio_MJPEG (1 ms total)
… 124 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_gstreamer_encoder_props.fourcc_path_encodes (5 ms)
[----------] 6 tests from videoio_gstreamer_encoder_props (23 ms total)
… 66 output lines omitted here; the complete original log is linked below …
Expected: (size) > (0), actual: -1 vs 0
[  FAILED  ] videoio_ffmpeg_encoder_props.no_regression_without_properties (24 ms)
[----------] 6 tests from videoio_ffmpeg_encoder_props (115 ms total)
… 5 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_images.cpp:423: error: (-215:Assertion failed) !filename_pattern.empty() in function 'CvVideoWriter_Images'

… 14 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_gstreamer.cpp:2543: error: (-215:Assertion failed) !filename.empty() in function 'open'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_gstreamer.cpp:2543: error: (-215:Assertion failed) !filename.empty() in function 'open'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_gstreamer.cpp:2544: error: (-215:Assertion failed) fps > 0 in function 'open'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_images.cpp:204: error: (-215:Assertion failed) !filename.empty() in function 'icvExtractPattern'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_images.cpp:204: error: (-215:Assertion failed) !filename.empty() in function 'icvExtractPattern'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_gstreamer.cpp:2543: error: (-215:Assertion failed) !filename.empty() in function 'open'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_images.cpp:204: error: (-215:Assertion failed) !filename.empty() in function 'icvExtractPattern'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_gstreamer.cpp:2543: error: (-215:Assertion failed) !filename.empty() in function 'open'

… 2 output lines omitted here; the complete original log is linked below …

OpenCV(5.1.0) /home/abuild/rpmbuild/BUILD/opencv-5.1.0-build/opencv-5.1.0/modules/videoio/src/cap_images.cpp:204: error: (-215:Assertion failed) !filename.empty() in function 'icvExtractPattern'

… 37 output lines omitted here; the complete original log is linked below …
[ WARN:0@28.758] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.read_position/wmv_GSTREAMER (6 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@28.910] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.read_position/wmv_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@28.916] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.read_position/mov_GSTREAMER (5 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@29.198] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.read_position/mov_CV_MJPEG (1 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@29.204] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.read_position/mp4_GSTREAMER (5 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@29.486] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.read_position/mp4_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@29.492] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.read_position/mpg_GSTREAMER (6 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@29.657] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.read_position/mpg_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@29.662] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.read_position/avi_GSTREAMER (6 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.439] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.read_position/avi_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.449] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.read_position/h264_GSTREAMER (9 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.450] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.read_position/h264_FFMPEG (2 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.451] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.read_position/h264_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.458] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.read_position/h265_GSTREAMER (8 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.460] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.read_position/h265_FFMPEG (1 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.460] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.read_position/h265_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.465] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mjpg.avi
[       OK ] videoio/videoio_bunny.read_position/mjpg_avi_GSTREAMER (5 ms)
… 9 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.445] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.frame_count/wmv_GSTREAMER (5 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.599] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.frame_count/wmv_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.605] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.frame_count/mov_GSTREAMER (6 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.699] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.frame_count/mov_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.704] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.frame_count/mp4_GSTREAMER (6 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.804] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.frame_count/mp4_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.809] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.frame_count/mpg_GSTREAMER (6 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.940] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.frame_count/mpg_CV_MJPEG (1 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.946] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.frame_count/avi_GSTREAMER (5 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.236] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.frame_count/avi_CV_MJPEG (1 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.244] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.frame_count/h264_GSTREAMER (7 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.246] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.frame_count/h264_FFMPEG (2 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.246] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.frame_count/h264_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.253] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.frame_count/h265_GSTREAMER (8 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.254] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.frame_count/h265_FFMPEG (1 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.255] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.frame_count/h265_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@34.260] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mjpg.avi
[       OK ] videoio/videoio_bunny.frame_count/mjpg_avi_GSTREAMER (5 ms)
… 130 output lines omitted here; the complete original log is linked below …
[ WARN:0@49.751] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.aTcWRo.MPEG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .avi, GSTREAMER, 28dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@49.752] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.MF7cC2.MJPG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .avi, GSTREAMER, 30dB) (2 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_avi_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@49.753] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.qtgUm7.H264.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .avi, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_mkv_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@49.754] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.HaxZ1g.MPEG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .mkv, GSTREAMER, 28dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_mkv_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@49.755] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.0FgqPl.MJPG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .mkv, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_mkv_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@49.756] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.vryZyw.H264.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .mkv, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_CV_MJPEG, where GetParam() = (640x480, FOURCC(MJPG), .avi, CV_MJPEG, 30dB)
… 27 output lines omitted here; the complete original log is linked below …
[ WARN:0@82.725] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.hUUgJZ.MPEG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .avi, GSTREAMER, 28dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@82.726] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.AY963a.MJPG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .avi, GSTREAMER, 30dB) (2 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_avi_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@82.727] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.DU18sz.H264.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .avi, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_mkv_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@82.728] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.tbzWZK.MPEG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .mkv, GSTREAMER, 28dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_mkv_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@82.729] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.20KqNc.MJPG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .mkv, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_mkv_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@82.730] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.tC1da0.H264.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .mkv, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_CV_MJPEG, where GetParam() = (976x768, FOURCC(MJPG), .avi, CV_MJPEG, 30dB)
… 27 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "avi", GSTREAMER) (2 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/avi_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "avi", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "avi", GSTREAMER) (1 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/avi_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "avi", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "avi", GSTREAMER) (1 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/mkv_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "mkv", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "mkv", GSTREAMER) (1 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/mkv_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "mkv", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "mkv", GSTREAMER) (1 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/mkv_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "mkv", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "mkv", GSTREAMER) (0 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/avi_MJPG_CV_MJPEG, where GetParam() = (FOURCC(MJPG), "avi", CV_MJPEG)
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_NONE_GSTREAMER, where GetParam() = (FOURCC(), "appsrc ! videoconvert ! video/x-raw, format=(string)I420 ! matroskamux ! filesink location=test.mkv", GSTREAMER) (4 ms)
[----------] 18 tests from videoio/Videoio_Writer (27 ms total)
… 28 output lines omitted here; the complete original log is linked below …
[ WARN:0@84.913] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/safe_capture.frames_independency/GSTREAMER (6 ms)
… 1264 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture.read/h264_FFMPEG, where GetParam() = ("h264", FFMPEG) (2 ms)
[ RUN      ] videoio/stream_capture.read/h264_CV_MJPEG, where GetParam() = ("h264", CV_MJPEG)
… 12 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture.read/h265_FFMPEG, where GetParam() = ("h265", FFMPEG) (1 ms)
[ RUN      ] videoio/stream_capture.read/h265_CV_MJPEG, where GetParam() = ("h265", CV_MJPEG)
… 26 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture_ffmpeg.raw/h264, where GetParam() = "h264" (13 ms)
[ RUN      ] videoio/stream_capture_ffmpeg.raw/h265, where GetParam() = "h265"
… 12 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture_ffmpeg.raw/h265, where GetParam() = "h265" (12 ms)
[ RUN      ] videoio/stream_capture_ffmpeg.raw/mjpg_avi, where GetParam() = "mjpg.avi"
… 12 output lines omitted here; the complete original log is linked below …
AVFoundation could not open /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/sample_23976fps.mp4
[  FAILED  ] videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/FFMPEG, where GetParam() = FFMPEG (2 ms)
[ RUN      ] videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/BACKEND_1400, where GetParam() = UnknownVideoAPI(1400)
… 80 output lines omitted here; the complete original log is linked below …

[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_default_auto/FFMPEG, where GetParam() = FFMPEG (0 ms)
[ RUN      ] videoio/VideoCaptureAPITests.mp4_orientation_forced/FFMPEG, where GetParam() = FFMPEG
… 8 output lines omitted here; the complete original log is linked below …

[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_forced/FFMPEG, where GetParam() = FFMPEG (1 ms)
[ RUN      ] videoio/VideoCaptureAPITests.mp4_orientation_switch/FFMPEG, where GetParam() = FFMPEG
… 8 output lines omitted here; the complete original log is linked below …

[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_switch/FFMPEG, where GetParam() = FFMPEG (1 ms)
[----------] 3 tests from videoio/VideoCaptureAPITests (2 ms total)
… 187 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/videoio_gstreamer.read_check/14, where GetParam() = ("jpegenc ! image/jpeg", 640x480, 640x480, 4) (2 ms)
[ RUN      ] videoio/videoio_gstreamer.read_check/15, where GetParam() = ("video/x-raw, format=BGR", 322x242, 322x242, 4)
… 43 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mov, where GetParam() = "mov" (10 ms)
[ RUN      ] videoio/gstreamer_bunny.manual_seek/mp4, where GetParam() = "mp4"
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mp4, where GetParam() = "mp4" (10 ms)
[ RUN      ] videoio/gstreamer_bunny.manual_seek/avi, where GetParam() = "avi"
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/avi, where GetParam() = "avi" (9 ms)
[ RUN      ] videoio/gstreamer_bunny.manual_seek/mjpg_avi, where GetParam() = "mjpg.avi"
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mjpg_avi, where GetParam() = "mjpg.avi" (10 ms)
[----------] 4 tests from videoio/gstreamer_bunny (39 ms total)
… 155 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/0, where GetParam() = ("video/big_buck_bunny.h264", "avi", 125, 125, false, false) (21 ms)
[ RUN      ] videoio_encapsulate.write/1, where GetParam() = ("video/big_buck_bunny.h265", "mp4", 125, 125, false, false)
… 18 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/1, where GetParam() = ("video/big_buck_bunny.h265", "mp4", 125, 125, false, false) (19 ms)
[ RUN      ] videoio_encapsulate.write/2, where GetParam() = ("video/big_buck_bunny.wmv", "wmv", 12, 13, false, true)
… 82 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/16, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libx264.mp4", "ts", 15, 15, true, true) (16 ms)
[ RUN      ] videoio_encapsulate.write/17, where GetParam() = ("../cv/tracking/faceocc2/data/faceocc2.webm", "webm", 128, 129, false, true)
… 25 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/19, where GetParam() = ("../cv/video/768x576.avi", "avi", 15, 16, false, true) (19 ms)
[----------] 20 tests from videoio_encapsulate (2007 ms total)
… 288 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] Audio.audio/wav_1CN_GSTREAMER, where GetParam() = ("test_audio.wav", 1, 132300, 0.0001, GSTREAMER) (5 ms)
[ RUN      ] Audio.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 132522, 0.15, GSTREAMER)
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] Audio.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 132522, 0.15, GSTREAMER) (3 ms)
[----------] 2 tests from Audio (8 ms total)
… 11 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] Media.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 0.15, 64, 240, 320, 90, 132299, 30, 30, GSTREAMER) (6 ms)
[----------] 1 test from Media (6 ms total)
… 4 output lines omitted here; the complete original log is linked below …
[==========] 596 tests from 42 test cases ran. (177432 ms total)
[  PASSED  ] 555 tests.
[  FAILED  ] 41 tests, listed below:
[  FAILED  ] videoio_gstreamer_encoder_props.fourcc_path_encodes
[  FAILED  ] videoio_ffmpeg_encoder_props.no_regression_without_properties
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .avi, GSTREAMER, 28dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .avi, GSTREAMER, 30dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .avi, GSTREAMER, 30dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .mkv, GSTREAMER, 30dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .avi, GSTREAMER, 28dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .avi, GSTREAMER, 30dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .avi, GSTREAMER, 30dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .mkv, GSTREAMER, 30dB)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "avi", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "avi", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "avi", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "mkv", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "mkv", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "mkv", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_NONE_GSTREAMER, where GetParam() = (FOURCC(), "appsrc ! videoconvert ! video/x-raw, format=(string)I420 ! matroskamux ! filesink location=test.mkv", GSTREAMER)
[  FAILED  ] videoio/stream_capture.read/h264_FFMPEG, where GetParam() = ("h264", FFMPEG)
[  FAILED  ] videoio/stream_capture.read/h265_FFMPEG, where GetParam() = ("h265", FFMPEG)
[  FAILED  ] videoio/stream_capture_ffmpeg.raw/h264, where GetParam() = "h264"
[  FAILED  ] videoio/stream_capture_ffmpeg.raw/h265, where GetParam() = "h265"
[  FAILED  ] videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/FFMPEG, where GetParam() = FFMPEG
[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_default_auto/FFMPEG, where GetParam() = FFMPEG
[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_forced/FFMPEG, where GetParam() = FFMPEG
[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_switch/FFMPEG, where GetParam() = FFMPEG
[  FAILED  ] videoio/videoio_gstreamer.read_check/14, where GetParam() = ("jpegenc ! image/jpeg", 640x480, 640x480, 4)
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mov, where GetParam() = "mov"
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mp4, where GetParam() = "mp4"
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/avi, where GetParam() = "avi"
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mjpg_avi, where GetParam() = "mjpg.avi"
[  FAILED  ] videoio_encapsulate.write/0, where GetParam() = ("video/big_buck_bunny.h264", "avi", 125, 125, false, false)
[  FAILED  ] videoio_encapsulate.write/1, where GetParam() = ("video/big_buck_bunny.h265", "mp4", 125, 125, false, false)
[  FAILED  ] videoio_encapsulate.write/16, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libx264.mp4", "ts", 15, 15, true, true)
[  FAILED  ] videoio_encapsulate.write/19, where GetParam() = ("../cv/video/768x576.avi", "avi", 15, 16, false, true)
[  FAILED  ] Audio.audio/wav_1CN_GSTREAMER, where GetParam() = ("test_audio.wav", 1, 132300, 0.0001, GSTREAMER)
[  FAILED  ] Audio.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 132522, 0.15, GSTREAMER)
[  FAILED  ] Media.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 0.15, 64, 240, 320, 90, 132299, 30, 30, GSTREAMER)

41 FAILED TESTS
  YOU HAVE 15 DISABLED TESTS
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

## tests ON — passed entries

<details>
<summary>/usr/bin/opencv_test_calib — Passed (exit 0)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_calib
```

Exit: 0.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 51 tests from 19 test cases.
[----------] Global test environment set-up.
[----------] 1 test from multiview_calibration
[ RUN      ] multiview_calibration.accuracy
[       OK ] multiview_calibration.accuracy (3454 ms)
[----------] 1 test from multiview_calibration (3454 ms total)

[----------] 4 tests from MultiViewTest
[ RUN      ] MultiViewTest.OneLine
[       OK ] MultiViewTest.OneLine (11003 ms)
[ RUN      ] MultiViewTest.OneLineInitialGuess
[       OK ] MultiViewTest.OneLineInitialGuess (16526 ms)
[ RUN      ] MultiViewTest.CamsToFloor
… 173 output lines omitted here; the complete original log is linked below …
Method (noise) Park:
Max rvec error: 0.0107451, Mean rvec error: 0.00343434, Std rvec error: 0.00164697
Max tvec error: 0.0572677, Mean tvec error: 0.0165802, Std tvec error: 0.00998904

Method Horaud:
Max rvec error: 1.67692e-15, Mean rvec error: 4.71609e-16, Std rvec error: 2.87215e-16
Max tvec error: 9.91026e-15, Mean tvec error: 2.28821e-15, Std tvec error: 1.56255e-15
Method (noise) Horaud:
Max rvec error: 0.0107447, Mean rvec error: 0.00343451, Std rvec error: 0.00164983
Max tvec error: 0.0572277, Mean tvec error: 0.0165813, Std tvec error: 0.0099992

Method Andreff:
Max rvec error: 2.11762e-15, Mean rvec error: 7.35604e-16, Std rvec error: 3.85707e-16
Max tvec error: 1.02526e-14, Mean tvec error: 3.14915e-15, Std tvec error: 1.96965e-15
Method (noise) Andreff:
Max rvec error: 0.00613841, Mean rvec error: 0.00277172, Std rvec error: 0.00119752
Max tvec error: 0.0546187, Mean tvec error: 0.0186135, Std tvec error: 0.00957502

Method Daniilidis:
Max rvec error: 1.70562e-15, Mean rvec error: 3.99176e-16, Std rvec error: 3.03172e-16
Max tvec error: 5.9952e-15, Mean tvec error: 1.87046e-15, Std tvec error: 1.07724e-15
Method (noise) Daniilidis:
Max rvec error: 0.00513476, Mean rvec error: 0.00239134, Std rvec error: 0.00100505
Max tvec error: 0.0351865, Mean tvec error: 0.0121831, Std tvec error: 0.00647153
[       OK ] Calib3d_CalibrateHandEye.regression_eye_to_hand (7550 ms)
[ RUN      ] Calib3d_CalibrateHandEye.regression_17986
[       OK ] Calib3d_CalibrateHandEye.regression_17986 (2923 ms)
[ RUN      ] Calib3d_CalibrateHandEye.regression_24871
[       OK ] Calib3d_CalibrateHandEye.regression_24871 (6 ms)
[----------] 4 tests from Calib3d_CalibrateHandEye (18060 ms total)

[----------] 1 test from Calib3d_CalibrateRobotWorldHandEye
[ RUN      ] Calib3d_CalibrateRobotWorldHandEye.regression
[       OK ] Calib3d_CalibrateRobotWorldHandEye.regression (57 ms)
[----------] 1 test from Calib3d_CalibrateRobotWorldHandEye (57 ms total)

[----------] 3 tests from Fisheye/FisheyeExtrinsicRefinementScaleTest
[ RUN      ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/0, where GetParam() = 1
[       OK ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/0 (17 ms)
[ RUN      ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/1, where GetParam() = 1e-07
[       OK ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/1 (17 ms)
[ RUN      ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/2, where GetParam() = 2.22507e-308
[       OK ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/2 (16 ms)
[----------] 3 tests from Fisheye/FisheyeExtrinsicRefinementScaleTest (50 ms total)

[----------] Global test environment tear-down
[==========] 51 tests from 19 test cases ran. (384785 ms total)
[  PASSED  ] 51 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/opencv_test_core — Passed (exit 0)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_core
```

Exit: 0.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 25634 tests from 382 test cases.
[----------] Global test environment set-up.
[----------] 3 tests from Core_TLS
[ RUN      ] Core_TLS.HandleThreadTermination
[       OK ] Core_TLS.HandleThreadTermination (2 ms)
[ RUN      ] Core_TLS.AccumulatorHoldData_detachData
[       OK ] Core_TLS.AccumulatorHoldData_detachData (0 ms)
[ RUN      ] Core_TLS.AccumulatorHoldData_gather
[       OK ] Core_TLS.AccumulatorHoldData_gather (1 ms)
[----------] 3 tests from Core_TLS (3 ms total)

[----------] 18 tests from CommandLineParser
[ RUN      ] CommandLineParser.testFailure
… 1730 output lines omitted here; the complete original log is linked below …
test_loadstore_fp16_f32 ...
SKIP: CV_SIMD_FP16 || CV_SIMD_SCALABLE_FP16 is not available
[       OK ] hal_intrin128.float16x8_FP16 (0 ms)
… 51010 output lines omitted here; the complete original log is linked below …
[----------] 4 tests from OCL_Arithm/BitwiseNoOclType
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/0, where GetParam() = (CV_16BF)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/0 (0 ms)
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/1, where GetParam() = (CV_Bool)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/1 (1 ms)
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/2, where GetParam() = (CV_8F_E4M3FN)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/2 (0 ms)
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/3, where GetParam() = (CV_8F_E4M3FNUZ)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/3 (0 ms)
[----------] 4 tests from OCL_Arithm/BitwiseNoOclType (1 ms total)

[----------] 12 tests from OCL_Arithm/CompareScalarNewIntDepths
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/0, where GetParam() = (CV_32U, 2.5)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/0 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/1, where GetParam() = (CV_32U, -1)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/1 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/2, where GetParam() = (CV_32U, 1e+12)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/2 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/3, where GetParam() = (CV_32U, 3)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/3 (1 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/4, where GetParam() = (CV_64U, 2.5)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/4 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/5, where GetParam() = (CV_64U, -1)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/5 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/6, where GetParam() = (CV_64U, 1e+12)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/6 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/7, where GetParam() = (CV_64U, 3)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/7 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/8, where GetParam() = (CV_64S, 2.5)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/8 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/9, where GetParam() = (CV_64S, -1)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/9 (1 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/10, where GetParam() = (CV_64S, 1e+12)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/10 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/11, where GetParam() = (CV_64S, 3)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/11 (0 ms)
[----------] 12 tests from OCL_Arithm/CompareScalarNewIntDepths (2 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 124 tests skipped
[ SKIPSTAT ] TAG='mem_6gb' skip 2 tests
[ SKIPSTAT ] TAG='verylong' skip 2 tests
[ SKIPSTAT ] TAG='skip_other' skip 120 tests
[==========] 25634 tests from 382 test cases ran. (928333 ms total)
[  PASSED  ] 25634 tests.

  YOU HAVE 15 DISABLED TESTS
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/opencv_test_features — Passed (exit 0)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_features
```

Exit: 0.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 163 tests from 58 test cases.
[----------] Global test environment set-up.
[----------] 7 tests from Features2d_XFeat
[ RUN      ] Features2d_XFeat.regression_box
[ WARN:0@0.126] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.regression_box (457 ms)
[ RUN      ] Features2d_XFeat.regression_box_in_scene
[ WARN:0@0.573] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.regression_box_in_scene (412 ms)
[ RUN      ] Features2d_XFeat.Basic
[ WARN:0@0.983] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.Basic (414 ms)
[ RUN      ] Features2d_XFeat.ParametersAndMask
… 650 output lines omitted here; the complete original log is linked below …
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/9, where GetParam() = (4, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/9 (13 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/10, where GetParam() = (4, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/10 (16 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/11, where GetParam() = (4, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/11 (20 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/12, where GetParam() = (4, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/12 (28 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/13, where GetParam() = (4, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/13 (33 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/0, where GetParam() = (2, 57)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/0 (16 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/1, where GetParam() = (2, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/1 (20 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/2, where GetParam() = (2, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/2 (23 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/3, where GetParam() = (2, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/3 (35 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/4, where GetParam() = (2, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/4 (49 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/5, where GetParam() = (2, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/5 (69 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/6, where GetParam() = (2, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/6 (82 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/7, where GetParam() = (4, 57)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/7 (11 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/8, where GetParam() = (4, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/8 (10 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/9, where GetParam() = (4, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/9 (13 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/10, where GetParam() = (4, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/10 (16 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/11, where GetParam() = (4, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/11 (20 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/12, where GetParam() = (4, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/12 (29 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/13, where GetParam() = (4, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/13 (33 ms)
[----------] 42 tests from OCL_Matcher/BruteForceMatcher (1287 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 14 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 14 tests
[==========] 163 tests from 58 test cases ran. (82046 ms total)
[  PASSED  ] 163 tests.

  YOU HAVE 1 DISABLED TEST
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/opencv_test_flann — Passed (exit 0)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_flann
```

Exit: 0.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 11 tests from 5 test cases.
[----------] Global test environment set-up.
[----------] 2 tests from Flann_Index
[ RUN      ] Flann_Index.radiusSearch_output_size_matches_returned_count
[       OK ] Flann_Index.radiusSearch_output_size_matches_returned_count (2 ms)
[ RUN      ] Flann_Index.empty_data_build_and_search
[       OK ] Flann_Index.empty_data_build_and_search (0 ms)
[----------] 2 tests from Flann_Index (2 ms total)

[----------] 1 test from Flann_GenericIndex
[ RUN      ] Flann_GenericIndex.empty_data_kdtree
[       OK ] Flann_GenericIndex.empty_data_kdtree (0 ms)
[----------] 1 test from Flann_GenericIndex (0 ms total)

[----------] 2 tests from Flann_LshTable
[ RUN      ] Flann_LshTable.badarg
[       OK ] Flann_LshTable.badarg (0 ms)
[ RUN      ] Flann_LshTable.bad_any_cast
[       OK ] Flann_LshTable.bad_any_cast (2 ms)
[----------] 2 tests from Flann_LshTable (2 ms total)

[----------] 3 tests from Flann_KMeansIndex
[ RUN      ] Flann_KMeansIndex.load_more_trees_than_default
[       OK ] Flann_KMeansIndex.load_more_trees_than_default (2 ms)
[ RUN      ] Flann_KMeansIndex.load_rejects_bad_branching_and_trees
[       OK ] Flann_KMeansIndex.load_rejects_bad_branching_and_trees (1 ms)
[ RUN      ] Flann_KMeansIndex.destroy_after_truncated_load
[       OK ] Flann_KMeansIndex.destroy_after_truncated_load (588 ms)
[----------] 3 tests from Flann_KMeansIndex (591 ms total)

[----------] 3 tests from Flann_Heap
[ RUN      ] Flann_Heap.popMin_returns_sorted
[       OK ] Flann_Heap.popMin_returns_sorted (0 ms)
[ RUN      ] Flann_Heap.insert_respects_capacity
[       OK ] Flann_Heap.insert_respects_capacity (0 ms)
[ RUN      ] Flann_Heap.getPooledInstance_concurrent_usage
[       OK ] Flann_Heap.getPooledInstance_concurrent_usage (2 ms)
[----------] 3 tests from Flann_Heap (2 ms total)

[----------] Global test environment tear-down
[==========] 11 tests from 5 test cases ran. (597 ms total)
[  PASSED  ] 11 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/opencv_test_geometry — Passed (exit 0)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_geometry
```

Exit: 0.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 331 tests from 108 test cases.
[----------] Global test environment set-up.
[----------] 1 test from usac_Homography
[ RUN      ] usac_Homography.accuracy
[       OK ] usac_Homography.accuracy (826 ms)
[----------] 1 test from usac_Homography (826 ms total)

[----------] 2 tests from usac_Fundamental
[ RUN      ] usac_Fundamental.accuracy
[       OK ] usac_Fundamental.accuracy (4737 ms)
[ RUN      ] usac_Fundamental.regression_19639
[       OK ] usac_Fundamental.regression_19639 (4 ms)
[----------] 2 tests from usac_Fundamental (4741 ms total)
… 1257 output lines omitted here; the complete original log is linked below …
[ RUN      ] Imgproc_BoundingRect_Types.alignment/1, where GetParam() = 5
[       OK ] Imgproc_BoundingRect_Types.alignment/1 (1 ms)
[----------] 4 tests from Imgproc_BoundingRect_Types (145 ms total)

[----------] 4 tests from Geometry/Geometry_ArcLength
[ RUN      ] Geometry/Geometry_ArcLength.accuracy_float/0, where GetParam() = false
[       OK ] Geometry/Geometry_ArcLength.accuracy_float/0 (0 ms)
[ RUN      ] Geometry/Geometry_ArcLength.accuracy_float/1, where GetParam() = true
[       OK ] Geometry/Geometry_ArcLength.accuracy_float/1 (0 ms)
[ RUN      ] Geometry/Geometry_ArcLength.accuracy_int/0, where GetParam() = false
[       OK ] Geometry/Geometry_ArcLength.accuracy_int/0 (0 ms)
[ RUN      ] Geometry/Geometry_ArcLength.accuracy_int/1, where GetParam() = true
[       OK ] Geometry/Geometry_ArcLength.accuracy_int/1 (0 ms)
[----------] 4 tests from Geometry/Geometry_ArcLength (0 ms total)

[----------] 6 tests from Calib3d/EstimateAffinePartial2D
[ RUN      ] Calib3d/EstimateAffinePartial2D.test2Points/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffinePartial2D.test2Points/0 (10 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.test2Points/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffinePartial2D.test2Points/1 (10 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testNPoints/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffinePartial2D.testNPoints/0 (142 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testNPoints/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffinePartial2D.testNPoints/1 (134 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testConversion/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffinePartial2D.testConversion/0 (0 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testConversion/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffinePartial2D.testConversion/1 (1 ms)
[----------] 6 tests from Calib3d/EstimateAffinePartial2D (297 ms total)

[----------] 6 tests from Calib3d/EstimateAffine2D
[ RUN      ] Calib3d/EstimateAffine2D.test3Points/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffine2D.test3Points/0 (10 ms)
[ RUN      ] Calib3d/EstimateAffine2D.test3Points/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffine2D.test3Points/1 (11 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testNPoints/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffine2D.testNPoints/0 (203 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testNPoints/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffine2D.testNPoints/1 (157 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testConversion/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffine2D.testConversion/0 (0 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testConversion/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffine2D.testConversion/1 (0 ms)
[----------] 6 tests from Calib3d/EstimateAffine2D (382 ms total)

[----------] Global test environment tear-down
[==========] 331 tests from 108 test cases ran. (175671 ms total)
[  PASSED  ] 331 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/opencv_test_highgui — Passed (exit 0)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_highgui
```

Exit: 0.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 7 tests from 3 test cases.
[----------] Global test environment set-up.
[----------] 1 test from OpenGL_Buffer
[ RUN      ] OpenGL_Buffer.resize_keeps_id
[     SKIP ] OpenGL/display not available
[       OK ] OpenGL_Buffer.resize_keeps_id (77 ms)
[----------] 1 test from OpenGL_Buffer (77 ms total)

[----------] 1 test from OpenGL_Shader
[ RUN      ] OpenGL_Shader.compile_and_type
[     SKIP ] OpenGL/display not available
[       OK ] OpenGL_Shader.compile_and_type (0 ms)
[----------] 1 test from OpenGL_Shader (0 ms total)

[----------] 5 tests from Highgui_GUI
[ RUN      ] Highgui_GUI.regression
[       OK ] Highgui_GUI.regression (7442 ms)
[ RUN      ] Highgui_GUI.trackbar_unsafe
[ WARN:0@7.526] global window.cpp:679 createTrackbar UI/Trackbar(trackbar@trackbar_test_window): Using 'value' pointer is unsafe and deprecated. Use NULL as value pointer. To fetch trackbar value setup callback.
[       OK ] Highgui_GUI.trackbar_unsafe (6 ms)
[ RUN      ] Highgui_GUI.trackbar
[       OK ] Highgui_GUI.trackbar (5 ms)
[ RUN      ] Highgui_GUI.small_width_image
[       OK ] Highgui_GUI.small_width_image (13 ms)
[ RUN      ] Highgui_GUI.currentUIFramework
UI framework: "GTK3"
[       OK ] Highgui_GUI.currentUIFramework (0 ms)
[----------] 5 tests from Highgui_GUI (7467 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 2 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 2 tests
[==========] 7 tests from 3 test cases ran. (7544 ms total)
[  PASSED  ] 7 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/opencv_test_objdetect — Passed (exit 0)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_objdetect
```

Exit: 0.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 230 tests from 77 test cases.
[----------] Global test environment set-up.
[----------] 3 tests from Objdetect_QRCode_Encode_Decode
[ RUN      ] Objdetect_QRCode_Encode_Decode.regression
[       OK ] Objdetect_QRCode_Encode_Decode.regression (6659 ms)
[ RUN      ] Objdetect_QRCode_Encode_Decode.regression_issue22029
[       OK ] Objdetect_QRCode_Encode_Decode.regression_issue22029 (79601 ms)
[ RUN      ] Objdetect_QRCode_Encode_Decode.auto_version_pick
[       OK ] Objdetect_QRCode_Encode_Decode.auto_version_pick (788 ms)
[----------] 3 tests from Objdetect_QRCode_Encode_Decode (87443 ms total)

[----------] 1 test from Objdetect_QRCode_Encode_Kanji
[ RUN      ] Objdetect_QRCode_Encode_Kanji.regression
… 712 output lines omitted here; the complete original log is linked below …
[----------] 4 tests from BarcodeDetector_main
[ RUN      ] BarcodeDetector_main.interface/0, where GetParam() = "multiple/4_barcodes.jpg"
[       OK ] BarcodeDetector_main.interface/0 (144 ms)
[ RUN      ] BarcodeDetector_main.interface/1, where GetParam() = "single/book.jpg"
[       OK ] BarcodeDetector_main.interface/1 (52 ms)
[ RUN      ] BarcodeDetector_main.interface/2, where GetParam() = "single/bottle_1.jpg"
[       OK ] BarcodeDetector_main.interface/2 (54 ms)
[ RUN      ] BarcodeDetector_main.interface/3, where GetParam() = "single/bottle_2.jpg"
[       OK ] BarcodeDetector_main.interface/3 (69 ms)
[----------] 4 tests from BarcodeDetector_main (320 ms total)

[----------] 9 tests from BarcodeDetector_parameters_tune
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/0, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/0 (44 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/1, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 1024)
[       OK ] BarcodeDetector_parameters_tune.accuracy/1 (52 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/2, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 2048)
[       OK ] BarcodeDetector_parameters_tune.accuracy/2 (42 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/3, where GetParam() = (128, 0.01, 0.03, 0.06, 0.08, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/3 (46 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/4, where GetParam() = (64, 0.01, 0.03, 0.06, 0.08, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/4 (38 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/5, where GetParam() = (128, 1e-07, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/5 (50 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/6, where GetParam() = (128, 1e-07, 0.0001, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/6 (46 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/7, where GetParam() = (128, 1e-07, 0.1, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/7 (40 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/8, where GetParam() = (512, 0.1, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/8 (53 ms)
[----------] 9 tests from BarcodeDetector_parameters_tune (411 ms total)

[----------] 4 tests from CV_ArucoDetectMarkers/ArucoThreading
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/0, where GetParam() = 0
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/0 (3 ms)
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/1, where GetParam() = 1
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/1 (3 ms)
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/2, where GetParam() = 2
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/2 (3 ms)
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/3, where GetParam() = 3
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/3 (2 ms)
[----------] 4 tests from CV_ArucoDetectMarkers/ArucoThreading (11 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 4 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 4 tests
[==========] 230 tests from 77 test cases ran. (156692 ms total)
[  PASSED  ] 230 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/opencv_test_photo — Passed (exit 0)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_photo
```

Exit: 0.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 109 tests from 37 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Photo_NPR_EdgePreserveSmoothing_RecursiveFilter
[ RUN      ] Photo_NPR_EdgePreserveSmoothing_RecursiveFilter.regression
[       OK ] Photo_NPR_EdgePreserveSmoothing_RecursiveFilter.regression (256 ms)
[----------] 1 test from Photo_NPR_EdgePreserveSmoothing_RecursiveFilter (256 ms total)

[----------] 2 tests from Photo_NPR_EdgePreserveSmoothing_NormConvFilter
[ RUN      ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.regression
[       OK ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.regression (565 ms)
[ RUN      ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.degenerate_dimension_29614
[       OK ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.degenerate_dimension_29614 (2 ms)
[----------] 2 tests from Photo_NPR_EdgePreserveSmoothing_NormConvFilter (567 ms total)
… 286 output lines omitted here; the complete original log is linked below …
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/0, where GetParam() = (Channels(1), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/0 (685 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/1, where GetParam() = (Channels(1), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/1 (686 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/2, where GetParam() = (Channels(1), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/2 (785 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/3, where GetParam() = (Channels(1), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/3 (782 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/4, where GetParam() = (Channels(2), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/4 (1151 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/5, where GetParam() = (Channels(2), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/5 (1172 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/6, where GetParam() = (Channels(2), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/6 (1029 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/7, where GetParam() = (Channels(2), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/7 (1030 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/8, where GetParam() = (Channels(3), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/8 (1998 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/9, where GetParam() = (Channels(3), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/9 (1970 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/10, where GetParam() = (Channels(3), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/10 (1369 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/11, where GetParam() = (Channels(3), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/11 (1371 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/12, where GetParam() = (Channels(4), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/12 (2711 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/13, where GetParam() = (Channels(4), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/13 (2718 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/14, where GetParam() = (Channels(4), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/14 (1936 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/15, where GetParam() = (Channels(4), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/15 (1933 ms)
[----------] 16 tests from OCL_Photo/FastNlMeansDenoising_hsep (23327 ms total)

[----------] 4 tests from OCL_Photo/FastNlMeansDenoisingColored
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/0, where GetParam() = (Channels(3), 4, false, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/0 (17 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/1, where GetParam() = (Channels(3), 4, true, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/1 (17 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/2, where GetParam() = (Channels(4), 4, false, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/2 (16 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/3, where GetParam() = (Channels(4), 4, true, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/3 (17 ms)
[----------] 4 tests from OCL_Photo/FastNlMeansDenoisingColored (67 ms total)

[----------] Global test environment tear-down
[==========] 109 tests from 37 test cases ran. (103570 ms total)
[  PASSED  ] 109 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/opencv_test_ptcloud — Passed (exit 0)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_ptcloud
```

Exit: 0.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 675 tests from 33 test cases.
[----------] Global test environment set-up.
[----------] 4 tests from Viz3D
[ RUN      ] Viz3D.grid_tick_step
[       OK ] Viz3D.grid_tick_step (2 ms)
[ RUN      ] Viz3D.render_scene_smoke
[     SKIP ] viz3d/OpenGL not available (no GL context)
[       OK ] Viz3D.render_scene_smoke (0 ms)
[ RUN      ] Viz3D.render_splats_smoke
[     SKIP ] viz3d/OpenGL not available (no GL context)
[       OK ] Viz3D.render_splats_smoke (0 ms)
[ RUN      ] Viz3D.render_single_splat
[     SKIP ] viz3d/OpenGL not available (no GL context)
… 1556 output lines omitted here; the complete original log is linked below …
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/19 (407 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/20, where GetParam() = (5, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/20 (110 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/21, where GetParam() = (5, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/21 (114 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/22, where GetParam() = (5, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/22 (411 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/23, where GetParam() = (5, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/23 (409 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/24, where GetParam() = (6, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/24 (113 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/25, where GetParam() = (6, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/25 (110 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/26, where GetParam() = (6, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/26 (404 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/27, where GetParam() = (6, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/27 (406 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/28, where GetParam() = (7, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/28 (110 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/29, where GetParam() = (7, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/29 (108 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/30, where GetParam() = (7, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/30 (405 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/31, where GetParam() = (7, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/31 (407 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/32, where GetParam() = (8, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/32 (107 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/33, where GetParam() = (8, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/33 (111 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/34, where GetParam() = (8, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/34 (403 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/35, where GetParam() = (8, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/35 (404 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/36, where GetParam() = (9, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/36 (110 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/37, where GetParam() = (9, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/37 (111 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/38, where GetParam() = (9, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/38 (406 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/39, where GetParam() = (9, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/39 (407 ms)
[----------] 40 tests from RGBD_Plane/RgbdPlaneGenerate (10350 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 143 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 143 tests
[==========] 675 tests from 33 test cases ran. (303565 ms total)
[  PASSED  ] 675 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/opencv_test_stitching — Passed (exit 0)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_stitching
```

Exit: 0.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 22 tests from 11 test cases.
[----------] Global test environment set-up.
[----------] 1 test from WaveCorrection
[ RUN      ] WaveCorrection.AutoWaveCorrection
[       OK ] WaveCorrection.AutoWaveCorrection (714 ms)
[----------] 1 test from WaveCorrection (715 ms total)

[----------] 1 test from ImageStitcher
[ RUN      ] ImageStitcher.setTransform
[       OK ] ImageStitcher.setTransform (1679 ms)
[----------] 1 test from ImageStitcher (1679 ms total)

[----------] 12 tests from ReprojectionTest
… 21 output lines omitted here; the complete original log is linked below …
[       OK ] ReprojectionTest.MercatorWarper (1 ms)
[ RUN      ] ReprojectionTest.TransverseMercatorWarper
[       OK ] ReprojectionTest.TransverseMercatorWarper (1 ms)
[----------] 12 tests from ReprojectionTest (11 ms total)

[----------] 1 test from ParallelFeaturesFinder
[ RUN      ] ParallelFeaturesFinder.IsSameWithSerial
[       OK ] ParallelFeaturesFinder.IsSameWithSerial (1012 ms)
[----------] 1 test from ParallelFeaturesFinder (1012 ms total)

[----------] 1 test from RangeMatcher
[ RUN      ] RangeMatcher.MatchesRangeOnly
[       OK ] RangeMatcher.MatchesRangeOnly (119 ms)
[----------] 1 test from RangeMatcher (119 ms total)

[----------] 1 test from ExposureCompensate
[ RUN      ] ExposureCompensate.SimilarityThreshold
[       OK ] ExposureCompensate.SimilarityThreshold (4340 ms)
[----------] 1 test from ExposureCompensate (4340 ms total)

[----------] 1 test from MultiBandBlender
[ RUN      ] MultiBandBlender.CanBlendTwoImages
[       OK ] MultiBandBlender.CanBlendTwoImages (47 ms)
[----------] 1 test from MultiBandBlender (47 ms total)

[----------] 1 test from OCL_SphericalWarperTest
[ RUN      ] OCL_SphericalWarperTest.Mat
[       OK ] OCL_SphericalWarperTest.Mat (1 ms)
[----------] 1 test from OCL_SphericalWarperTest (1 ms total)

[----------] 1 test from OCL_CylindricalWarperTest
[ RUN      ] OCL_CylindricalWarperTest.Mat
[       OK ] OCL_CylindricalWarperTest.Mat (0 ms)
[----------] 1 test from OCL_CylindricalWarperTest (0 ms total)

[----------] 1 test from OCL_PlaneWarperTest
[ RUN      ] OCL_PlaneWarperTest.Mat
[       OK ] OCL_PlaneWarperTest.Mat (0 ms)
[----------] 1 test from OCL_PlaneWarperTest (0 ms total)

[----------] 1 test from OCL_AffineWarperTest
[ RUN      ] OCL_AffineWarperTest.Mat
[       OK ] OCL_AffineWarperTest.Mat (1 ms)
[----------] 1 test from OCL_AffineWarperTest (1 ms total)

[----------] Global test environment tear-down
[==========] 22 tests from 11 test cases ran. (7926 ms total)
[  PASSED  ] 22 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/opencv_test_video — Passed (exit 0)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
}
```

**Command and arguments:**

```sh
/usr/bin/opencv_test_video
```

Exit: 0.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: YES (RVV HAL (ver 0.0.1))
Parallel framework: tbb (nthreads=2)
CPU features: RVV FP16
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 167 tests from 29 test cases.
[----------] Global test environment set-up.
[----------] 1 test from DaSiamRPN
[ RUN      ] DaSiamRPN.accuracy
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/dasiamrpn_model.onnx
[       OK ] DaSiamRPN.accuracy (3 ms)
[----------] 1 test from DaSiamRPN (3 ms total)

[----------] 2 tests from NanoTrack
[ RUN      ] NanoTrack.accuracy_NanoTrack_V1
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/nanotrack_backbone_sim.onnx
[       OK ] NanoTrack.accuracy_NanoTrack_V1 (0 ms)
[ RUN      ] NanoTrack.accuracy_NanoTrack_V2
… 529 output lines omitted here; the complete original log is linked below …
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_Update.Accuracy/7 (8 ms)
[----------] 8 tests from OCL_OCL_Video/Mog2_Update (186 ms total)

[----------] 4 tests from OCL_OCL_Video/Mog2_getBackgroundImage
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/0, where GetParam() = (DetectShadow(true), UseFloat(false))
[ERROR:0@182.256] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@182.256] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@182.261] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@182.261] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin8 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@182.262] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@182.262] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/0 (8 ms)
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/1, where GetParam() = (DetectShadow(true), UseFloat(true))
[ERROR:0@182.264] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@182.264] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@182.269] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@182.269] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin9 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@182.270] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@182.270] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/1 (8 ms)
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/2, where GetParam() = (DetectShadow(false), UseFloat(false))
[ERROR:0@182.272] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@182.272] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@182.277] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@182.277] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin10 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@182.278] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@182.278] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/2 (8 ms)
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/3, where GetParam() = (DetectShadow(false), UseFloat(true))
[ERROR:0@182.280] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@182.280] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@182.285] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@182.285] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin11 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@182.286] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@182.286] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/3 (8 ms)
[----------] 4 tests from OCL_OCL_Video/Mog2_getBackgroundImage (32 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 15 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 15 tests
[==========] 167 tests from 29 test cases ran. (182283 ms total)
[  PASSED  ] 167 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

