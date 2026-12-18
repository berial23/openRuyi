# opencv — x86_64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 14 | 14 | 0 |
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/opencv-5.1.0-3.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |   1.1 MiB/s |  23.8 MiB |  00m22s
Repositories loaded.
Package                       Arch   Version                       Repository        Size
Installing:
 opencv                       x86_64 0:5.1.0-3.1.nor.it20261201off @commandline  38.3 MiB
Installing dependencies:
 SDL2                         x86_64 0:2.32.10-8.6.or              Base           1.8 MiB
 abseil-cpp                   x86_64 0:20260817.0-15.3.or          Base           2.7 MiB
 alsa-lib                     x86_64 0:1.2.15.3-9.20.or            Base           1.5 MiB
 at-spi2-core                 x86_64 0:2.58.2-5.18.or              Base           1.0 MiB
 audit                        x86_64 0:4.2.1-9.3.or                Base           1.0 MiB
 authselect                   x86_64 0:1.6.1-13.12.or              Base         226.4 KiB
 avahi                        x86_64 0:0.9~rc5-9.3.or              Base           1.4 MiB
 boost                        x86_64 0:1.89.0-5.117.or             Base          14.5 MiB
 brotli                       x86_64 0:1.2.1-13.3.or               Base         915.7 KiB
 cairo                        x86_64 0:1.18.6-5.1.or               Base           1.8 MiB
 cairo-gobject                x86_64 0:1.18.6-5.1.or               Base          41.9 KiB
 color-rpm-macros             noarch 0:1-2.27.or                   Base         151.0   B
 colord                       x86_64 0:1.4.8-10.23.or              Base           2.5 MiB
 cracklib                     x86_64 0:2.10.3-5.3.or               Base           9.0 MiB
 cups                         x86_64 0:2.4.20-17.3.or              Base          13.2 MiB
 dav1d                        x86_64 0:1.5.3-4.45.or               Base           1.8 MiB
 dbus                         x86_64 0:1.16.6-20.2.or              Base         618.2 KiB
… 483 output lines omitted here; the complete original log is linked below …
[130/153] Installing srt-0:1.5.4-5.42.o 100% |  69.0 MiB/s |   3.0 MiB |  00m00s
[131/153] Installing soxr-0:0.1.3-5.3.o 100% |  13.2 MiB/s | 189.1 KiB |  00m00s
[132/153] Installing snappy-0:1.2.2-8.1 100% |   4.7 MiB/s |  58.1 KiB |  00m00s
[133/153] Installing libvpx-0:1.15.2-9. 100% | 107.0 MiB/s |   2.7 MiB |  00m00s
[134/153] Installing liblc3-0:1.1.3-6.3 100% |  16.9 MiB/s | 207.1 KiB |  00m00s
[135/153] Installing fdk-aac-0:2.0.3-6. 100% |  60.9 MiB/s |   1.3 MiB |  00m00s
[136/153] Installing dav1d-0:1.5.3-4.45 100% |  89.4 MiB/s |   1.8 MiB |  00m00s
[137/153] Installing SDL2-0:2.32.10-8.6 100% |  78.9 MiB/s |   1.8 MiB |  00m00s
[138/153] Installing pixman-0:0.46.4-10 100% |  54.5 MiB/s | 725.3 KiB |  00m00s
[139/153] Installing lzo-0:2.10-4.4.or. 100% |  20.5 MiB/s | 230.9 KiB |  00m00s
[140/153] Installing cairo-0:1.18.6-5.1 100% |  72.2 MiB/s |   1.8 MiB |  00m00s
[141/153] Installing harfbuzz-0:15.1.0- 100% | 113.3 MiB/s |   4.0 MiB |  00m00s
[142/153] Installing pango-0:1.58.2-8.1 100% |  48.7 MiB/s |   1.0 MiB |  00m00s
[143/153] Installing gstreamer-plugins- 100% | 103.6 MiB/s |   6.6 MiB |  00m00s
[144/153] Installing cairo-gobject-0:1. 100% | 638.5 KiB/s |  42.8 KiB |  00m00s
>>> Running %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Finished %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Scriptlet output:
>>> Creating group 'avahi' with GID 70.
>>> Creating user 'avahi' (Avahi mDNS/DNS-SD Stack) with UID 70 and GID 70.
>>> Creating group 'avahi-autoipd' with GID 170.
>>> Creating user 'avahi-autoipd' (Avahi IPv4LL Stack) with UID 170 and GID 170.
>>> 
[145/153] Installing avahi-0:0.9~rc5-9. 100% |  18.4 MiB/s |   1.4 MiB |  00m00s
[146/153] Installing cups-0:2.4.20-17.3 100% |  54.7 MiB/s |  13.3 MiB |  00m00s
[147/153] Installing gtk3-0:3.24.52-12. 100% | 120.1 MiB/s |  14.8 MiB |  00m00s
[148/153] Installing pulseaudio-0:17.0- 100% |  39.5 MiB/s |   5.1 MiB |  00m00s
>>> Running %post scriptlet: pulseaudio-0:17.0-11.21.or.x86_64
>>> Finished %post scriptlet: pulseaudio-0:17.0-11.21.or.x86_64
>>> Scriptlet output:
>>> Created symlink '/etc/systemd/user/sockets.target.wants/pulseaudio.socket' → '/usr/lib/systemd/user/pulseaudio.socket'.
>>> Created symlink '/etc/systemd/user/default.target.wants/pulseaudio.service' → '/usr/lib/systemd/user/pulseaudio.service'.
>>> 
[149/153] Installing libass-0:0.17.5-6. 100% |  18.4 MiB/s | 264.1 KiB |  00m00s
[150/153] Installing ffmpeg-0:9.0.2-13. 100% | 136.2 MiB/s |  22.2 MiB |  00m00s
[151/153] Installing tbb-0:2022.3.0-9.2 100% |  18.3 MiB/s | 448.8 KiB |  00m00s
[152/153] Installing openblas-0:0.3.31- 100% | 156.4 MiB/s |  71.2 MiB |  00m00s
[153/153] Installing opencv-0:5.1.0-3.1 100% |  10.7 MiB/s |  38.4 MiB |  00m04s
>>> Running %triggerin scriptlet: systemd-0:262.2-29.10.or.x86_64
>>> Finished %triggerin scriptlet: systemd-0:262.2-29.10.or.x86_64
>>> Scriptlet output:
>>> Creating group 'pulse-access' with GID 990.
>>> Creating group 'pulse-rt' with GID 989.
>>> Creating group 'pulse' with GID 171.
>>> Creating user 'pulse' (PulseAudio System Daemon) with UID 171 and GID 171.
>>> 
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' opencv
```

Exit: 0.

```text
opencv-5.1.0-3.1.nor.it20261201off.x86_64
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
libjpeg-turbo 0:3.2.1-10.4.or.x86_64
p11-kit 0:0.26.5-10.81.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
kbd 0:2.9.0-8.21.or.x86_64
libdatrie 0:0.2.13-3.26.or.x86_64
libthai 0:0.1.29-6.18.or.x86_64
libquadmath 0:16.2.0-16.23.or.x86_64
fftw 0:3.3.11-12.2.or.x86_64
update-alternatives 0:1.33-12.18.or.x86_64
dbus-tools 0:1.16.6-20.2.or.x86_64
systemd 0:262.2-29.10.or.x86_64
dbus 0:1.16.6-20.2.or.x86_64
dbus-common 0:1.16.6-20.2.or.noarch
systemd-udev 0:262.2-29.10.or.x86_64
libgudev 0:238-6.3.or.x86_64
libusb 0:1.0.29-5.3.or.x86_64
polkit 0:126-8.3.or.x86_64
rtkit 0:0.14-6.2.or.x86_64
libgusb 0:0.4.9-4.26.or.x86_64
krb5 0:1.22.3-17.2.or.x86_64
… 160 output lines omitted here; the complete original log is linked below …
libva 0:2.23.0-7.24.or.x86_64
libXcursor 0:1.2.3-4.3.or.x86_64
libglvnd-egl 0:1.7.0-9.3.or.x86_64
libXrandr 0:1.5.4-3.32.or.x86_64
libXft 0:2.3.8-3.46.or.x86_64
libvdpau 0:1.5-7.21.or.x86_64
libXinerama 0:1.1.6-8.14.or.x86_64
libXcomposite 0:0.4.7-5.18.or.x86_64
abseil-cpp 0:20260817.0-15.3.or.x86_64
protobuf 0:36.2-12.3.or.x86_64
graphite2 0:1.3.15-6.2.or.x86_64
libxkbcommon 0:1.13.0-5.58.or.x86_64
libepoxy 0:1.5.10-5.3.or.x86_64
iso-codes 0:4.18.0-7.21.or.noarch
graphene 0:1.10.8-6.3.or.x86_64
libunwind 0:1.8.3-11.3.or.x86_64
gstreamer 0:1.27.50-8.25.or.x86_64
shared-mime-info 0:2.4-5.32.or.x86_64
gdk-pixbuf 0:2.44.8-16.1.or.x86_64
zimg 0:3.0.6-4.37.or.x86_64
xeve 0:0.5.1-4.27.or.x86_64
xevd 0:0.5.0-6.27.or.x86_64
vmaf 0:3.0.0-2.52.or.x86_64
vid.stab 0:1.1.1-2.35.or.x86_64
srt 0:1.5.4-5.42.or.x86_64
soxr 0:0.1.3-5.3.or.x86_64
snappy 0:1.2.2-8.16.or.x86_64
libvpx 0:1.15.2-9.18.or.x86_64
liblc3 0:1.1.3-6.3.or.x86_64
fdk-aac 0:2.0.3-6.9.or.x86_64
dav1d 0:1.5.3-4.45.or.x86_64
SDL2 0:2.32.10-8.6.or.x86_64
pixman 0:0.46.4-10.3.or.x86_64
lzo 0:2.10-4.4.or.x86_64
cairo 0:1.18.6-5.1.or.x86_64
harfbuzz 0:15.1.0-7.4.or.x86_64
pango 0:1.58.2-8.1.or.x86_64
gstreamer-plugins-base 0:1.27.50-8.21.or.x86_64
cairo-gobject 0:1.18.6-5.1.or.x86_64
avahi 0:0.9~rc5-9.3.or.x86_64
cups 0:2.4.20-17.3.or.x86_64
gtk3 0:3.24.52-12.1.or.x86_64
pulseaudio 0:17.0-11.21.or.x86_64
libass 0:0.17.5-6.4.or.x86_64
ffmpeg 0:9.0.2-13.2.or.x86_64
tbb 0:2022.3.0-9.26.or.x86_64
openblas 0:0.3.31-12.11.or.x86_64
opencv 0:5.1.0-3.1.nor.it20261201off.x86_64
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

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/opencv/x86_64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/opencv-5.1.0-3.1.nor.it20261201on.x86_64.rpm xorg-server-xvfb
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.0 MiB/s |  23.8 MiB |  00m01s
Repositories loaded.
Package                       Arch   Version                      Repository        Size
Installing:
 opencv                       x86_64 0:5.1.0-3.1.nor.it20261201on @commandline  83.8 MiB
 xorg-server-xvfb             x86_64 0:21.1.21-5.7.or             Base           1.9 MiB
Installing dependencies:
 SDL2                         x86_64 0:2.32.10-8.6.or             Base           1.8 MiB
 abseil-cpp                   x86_64 0:20260817.0-15.3.or         Base           2.7 MiB
 alsa-lib                     x86_64 0:1.2.15.3-9.20.or           Base           1.5 MiB
 at-spi2-core                 x86_64 0:2.58.2-5.18.or             Base           1.0 MiB
 audit                        x86_64 0:4.2.1-9.3.or               Base           1.0 MiB
 authselect                   x86_64 0:1.6.1-13.12.or             Base         226.4 KiB
 avahi                        x86_64 0:0.9~rc5-9.3.or             Base           1.4 MiB
 boost                        x86_64 0:1.89.0-5.117.or            Base          14.5 MiB
 brotli                       x86_64 0:1.2.1-13.3.or              Base         915.7 KiB
 cairo                        x86_64 0:1.18.6-5.1.or              Base           1.8 MiB
 cairo-gobject                x86_64 0:1.18.6-5.1.or              Base          41.9 KiB
 color-rpm-macros             noarch 0:1-2.27.or                  Base         151.0   B
 colord                       x86_64 0:1.4.8-10.23.or             Base           2.5 MiB
 cracklib                     x86_64 0:2.10.3-5.3.or              Base           9.0 MiB
 cups                         x86_64 0:2.4.20-17.3.or             Base          13.2 MiB
 dav1d                        x86_64 0:1.5.3-4.45.or              Base           1.8 MiB
… 510 output lines omitted here; the complete original log is linked below …
[139/162] Installing fdk-aac-0:2.0.3-6. 100% |  98.4 MiB/s |   1.3 MiB |  00m00s
[140/162] Installing dav1d-0:1.5.3-4.45 100% |  89.4 MiB/s |   1.8 MiB |  00m00s
[141/162] Installing SDL2-0:2.32.10-8.6 100% | 106.8 MiB/s |   1.8 MiB |  00m00s
[142/162] Installing lzo-0:2.10-4.4.or. 100% |  16.1 MiB/s | 230.9 KiB |  00m00s
[143/162] Installing cairo-0:1.18.6-5.1 100% |  69.4 MiB/s |   1.8 MiB |  00m00s
[144/162] Installing harfbuzz-0:15.1.0- 100% |  88.1 MiB/s |   4.0 MiB |  00m00s
[145/162] Installing pango-0:1.58.2-8.1 100% |  26.9 MiB/s |   1.0 MiB |  00m00s
[146/162] Installing gstreamer-plugins- 100% |  77.1 MiB/s |   6.6 MiB |  00m00s
[147/162] Installing cairo-gobject-0:1. 100% | 353.6 KiB/s |  42.8 KiB |  00m00s
>>> Running %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Finished %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Scriptlet output:
>>> Creating group 'avahi' with GID 70.
>>> Creating user 'avahi' (Avahi mDNS/DNS-SD Stack) with UID 70 and GID 70.
>>> Creating group 'avahi-autoipd' with GID 170.
>>> Creating user 'avahi-autoipd' (Avahi IPv4LL Stack) with UID 170 and GID 170.
>>> 
[148/162] Installing avahi-0:0.9~rc5-9. 100% |  15.0 MiB/s |   1.4 MiB |  00m00s
[149/162] Installing cups-0:2.4.20-17.3 100% |  37.7 MiB/s |  13.3 MiB |  00m00s
[150/162] Installing gtk3-0:3.24.52-12. 100% |  69.0 MiB/s |  14.8 MiB |  00m00s
[151/162] Installing pulseaudio-0:17.0- 100% |  30.3 MiB/s |   5.1 MiB |  00m00s
>>> Running %post scriptlet: pulseaudio-0:17.0-11.21.or.x86_64
>>> Finished %post scriptlet: pulseaudio-0:17.0-11.21.or.x86_64
>>> Scriptlet output:
>>> Created symlink '/etc/systemd/user/sockets.target.wants/pulseaudio.socket' → '/usr/lib/systemd/user/pulseaudio.socket'.
>>> Created symlink '/etc/systemd/user/default.target.wants/pulseaudio.service' → '/usr/lib/systemd/user/pulseaudio.service'.
>>> 
[152/162] Installing libass-0:0.17.5-6. 100% |  18.4 MiB/s | 264.1 KiB |  00m00s
[153/162] Installing ffmpeg-0:9.0.2-13. 100% | 141.4 MiB/s |  22.2 MiB |  00m00s
[154/162] Installing libfontenc-0:1.1.8 100% |   2.8 MiB/s |  34.5 KiB |  00m00s
[155/162] Installing libXfont2-0:2.0.7- 100% |  12.7 MiB/s | 247.7 KiB |  00m00s
[156/162] Installing tbb-0:2022.3.0-9.2 100% |  20.9 MiB/s | 448.8 KiB |  00m00s
[157/162] Installing openblas-0:0.3.31- 100% | 190.3 MiB/s |  71.2 MiB |  00m00s
[158/162] Installing xkeyboard-config-0 100% |  42.0 MiB/s |   3.3 MiB |  00m00s
[159/162] Installing libmd-0:1.1.0-4.30 100% |   1.6 MiB/s |  67.1 KiB |  00m00s
[160/162] Installing libXdmcp-0:1.1.5-3 100% | 470.2 KiB/s |  26.8 KiB |  00m00s
[161/162] Installing xorg-server-xvfb-0 100% |  91.0 MiB/s |   1.9 MiB |  00m00s
[162/162] Installing opencv-0:5.1.0-3.1 100% |  24.4 MiB/s |  83.8 MiB |  00m03s
>>> Running %triggerin scriptlet: systemd-0:262.2-29.10.or.x86_64
>>> Finished %triggerin scriptlet: systemd-0:262.2-29.10.or.x86_64
>>> Scriptlet output:
>>> Creating group 'pulse-access' with GID 990.
>>> Creating group 'pulse-rt' with GID 989.
>>> Creating group 'pulse' with GID 171.
>>> Creating user 'pulse' (PulseAudio System Daemon) with UID 171 and GID 171.
>>> 
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### test-prerequisites-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' xorg-server-xvfb
```

Exit: 0.

```text
xorg-server-xvfb-21.1.21-5.7.or.x86_64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' opencv
```

Exit: 0.

```text
opencv-5.1.0-3.1.nor.it20261201on.x86_64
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
libjpeg-turbo 0:3.2.1-10.4.or.x86_64
p11-kit 0:0.26.5-10.81.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
kbd 0:2.9.0-8.21.or.x86_64
pkgconf-m4 0:3.0.11-9.2.or.noarch
pkgconf-pkg-config 0:3.0.11-9.2.or.x86_64
hicolor-icon-theme 0:0.18-5.3.or.noarch
hwdata 0:0.407-9.18.or.noarch
libpciaccess 0:0.18-5.50.or.x86_64
libdrm 0:2.4.134-12.2.or.x86_64
libva 0:2.23.0-7.24.or.x86_64
libgbm 0:26.3.1-31.3.or.x86_64
libevent 0:2.1.12-3.111.or.x86_64
libdaemon 0:0.14-9.3.or.x86_64
duktape 0:2.7.0-6.3.or.x86_64
libdatrie 0:0.2.13-3.26.or.x86_64
libthai 0:0.1.29-6.18.or.x86_64
libquadmath 0:16.2.0-16.23.or.x86_64
fftw 0:3.3.11-12.2.or.x86_64
update-alternatives 0:1.33-12.18.or.x86_64
… 169 output lines omitted here; the complete original log is linked below …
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
openjpeg 0:2.5.4-4.4.or.x86_64
libtasn1 0:4.21.0-6.87.or.x86_64
krb5 0:1.22.3-17.2.or.x86_64
iso-codes 0:4.18.0-7.21.or.noarch
vmaf 0:3.0.0-2.52.or.x86_64
libvpx 0:1.15.2-9.18.or.x86_64
liblc3 0:1.1.3-6.3.or.x86_64
fdk-aac 0:2.0.3-6.9.or.x86_64
dav1d 0:1.5.3-4.45.or.x86_64
SDL2 0:2.32.10-8.6.or.x86_64
lzo 0:2.10-4.4.or.x86_64
cairo 0:1.18.6-5.1.or.x86_64
harfbuzz 0:15.1.0-7.4.or.x86_64
pango 0:1.58.2-8.1.or.x86_64
gstreamer-plugins-base 0:1.27.50-8.21.or.x86_64
cairo-gobject 0:1.18.6-5.1.or.x86_64
avahi 0:0.9~rc5-9.3.or.x86_64
cups 0:2.4.20-17.3.or.x86_64
gtk3 0:3.24.52-12.1.or.x86_64
pulseaudio 0:17.0-11.21.or.x86_64
libass 0:0.17.5-6.4.or.x86_64
ffmpeg 0:9.0.2-13.2.or.x86_64
libfontenc 0:1.1.8-3.34.or.x86_64
libXfont2 0:2.0.7-3.37.or.x86_64
tbb 0:2022.3.0-9.26.or.x86_64
openblas 0:0.3.31-12.11.or.x86_64
xkeyboard-config 0:2.46-3.58.or.x86_64
libmd 0:1.1.0-4.30.or.x86_64
libXdmcp 0:1.1.5-3.32.or.x86_64
xorg-server-xvfb 0:21.1.21-5.7.or.x86_64
opencv 0:5.1.0-3.1.nor.it20261201on.x86_64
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
rpm -V opencv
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
rpm -V opencv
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 51 tests from 19 test cases.
[----------] Global test environment set-up.
[----------] 1 test from multiview_calibration
[ RUN      ] multiview_calibration.accuracy
[       OK ] multiview_calibration.accuracy (291 ms)
[----------] 1 test from multiview_calibration (291 ms total)

[----------] 4 tests from MultiViewTest
[ RUN      ] MultiViewTest.OneLine
[       OK ] MultiViewTest.OneLine (996 ms)
[ RUN      ] MultiViewTest.OneLineInitialGuess
[       OK ] MultiViewTest.OneLineInitialGuess (1482 ms)
[ RUN      ] MultiViewTest.CamsToFloor
… 173 output lines omitted here; the complete original log is linked below …
Method (noise) Park:
Max rvec error: 0.0107451, Mean rvec error: 0.00343434, Std rvec error: 0.00164697
Max tvec error: 0.0572677, Mean tvec error: 0.0165802, Std tvec error: 0.00998904

Method Horaud:
Max rvec error: 1.69728e-15, Mean rvec error: 5.10215e-16, Std rvec error: 3.33577e-16
Max tvec error: 2.78257e-14, Mean tvec error: 3.05509e-15, Std tvec error: 3.68773e-15
Method (noise) Horaud:
Max rvec error: 0.0107447, Mean rvec error: 0.00343451, Std rvec error: 0.00164983
Max tvec error: 0.0572277, Mean tvec error: 0.0165813, Std tvec error: 0.0099992

Method Andreff:
Max rvec error: 1.01683e-14, Mean rvec error: 1.37783e-15, Std rvec error: 1.47546e-15
Max tvec error: 5.10084e-14, Mean tvec error: 5.25129e-15, Std tvec error: 6.45321e-15
Method (noise) Andreff:
Max rvec error: 0.00613841, Mean rvec error: 0.00277172, Std rvec error: 0.00119752
Max tvec error: 0.0546187, Mean tvec error: 0.0186135, Std tvec error: 0.00957502

Method Daniilidis:
Max rvec error: 2.9894e-15, Mean rvec error: 1.08652e-15, Std rvec error: 5.41631e-16
Max tvec error: 8.8261e-15, Mean tvec error: 2.76171e-15, Std tvec error: 1.53207e-15
Method (noise) Daniilidis:
Max rvec error: 0.00513476, Mean rvec error: 0.00239134, Std rvec error: 0.00100505
Max tvec error: 0.0351865, Mean tvec error: 0.0121831, Std tvec error: 0.00647153
[       OK ] Calib3d_CalibrateHandEye.regression_eye_to_hand (1096 ms)
[ RUN      ] Calib3d_CalibrateHandEye.regression_17986
[       OK ] Calib3d_CalibrateHandEye.regression_17986 (406 ms)
[ RUN      ] Calib3d_CalibrateHandEye.regression_24871
[       OK ] Calib3d_CalibrateHandEye.regression_24871 (1 ms)
[----------] 4 tests from Calib3d_CalibrateHandEye (2591 ms total)

[----------] 1 test from Calib3d_CalibrateRobotWorldHandEye
[ RUN      ] Calib3d_CalibrateRobotWorldHandEye.regression
[       OK ] Calib3d_CalibrateRobotWorldHandEye.regression (10 ms)
[----------] 1 test from Calib3d_CalibrateRobotWorldHandEye (10 ms total)

[----------] 3 tests from Fisheye/FisheyeExtrinsicRefinementScaleTest
[ RUN      ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/0, where GetParam() = 1
[       OK ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/0 (3 ms)
[ RUN      ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/1, where GetParam() = 1e-07
[       OK ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/1 (3 ms)
[ RUN      ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/2, where GetParam() = 2.22507e-308
[       OK ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/2 (2 ms)
[----------] 3 tests from Fisheye/FisheyeExtrinsicRefinementScaleTest (8 ms total)

[----------] Global test environment tear-down
[==========] 51 tests from 19 test cases ran. (75177 ms total)
[  PASSED  ] 51 tests.
```

#### entry-00001

```sh
/usr/bin/opencv_test_core
```

Exit: 0.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 25735 tests from 383 test cases.
[----------] Global test environment set-up.
[----------] 3 tests from Core_TLS
[ RUN      ] Core_TLS.HandleThreadTermination
[       OK ] Core_TLS.HandleThreadTermination (1 ms)
[ RUN      ] Core_TLS.AccumulatorHoldData_detachData
[       OK ] Core_TLS.AccumulatorHoldData_detachData (1 ms)
[ RUN      ] Core_TLS.AccumulatorHoldData_gather
[       OK ] Core_TLS.AccumulatorHoldData_gather (1 ms)
[----------] 3 tests from Core_TLS (3 ms total)

[----------] 18 tests from CommandLineParser
[ RUN      ] CommandLineParser.testFailure
… 1946 output lines omitted here; the complete original log is linked below …
test_loadstore_fp16_f32 ...
SKIP: CV_SIMD_FP16 || CV_SIMD_SCALABLE_FP16 is not available
[       OK ] hal_intrin128.float16x8_FP16 (0 ms)
… 65 output lines omitted here; the complete original log is linked below …
test_loadstore_fp16_f32 ...
SKIP: CV_SIMD_FP16 || CV_SIMD_SCALABLE_FP16 is not available
[       OK ] hal_intrin256.float16x16_FP16 (0 ms)
… 35 output lines omitted here; the complete original log is linked below …
test_loadstore_fp16_f32 ...
SKIP: CV_SIMD_FP16 || CV_SIMD_SCALABLE_FP16 is not available
[       OK ] hal_intrin512.float16x32_FP16 (0 ms)
… 50998 output lines omitted here; the complete original log is linked below …
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/0, where GetParam() = (CV_16BF)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/0 (0 ms)
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/1, where GetParam() = (CV_Bool)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/1 (0 ms)
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/2, where GetParam() = (CV_8F_E4M3FN)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/2 (0 ms)
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/3, where GetParam() = (CV_8F_E4M3FNUZ)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/3 (1 ms)
[----------] 4 tests from OCL_Arithm/BitwiseNoOclType (1 ms total)

[----------] 12 tests from OCL_Arithm/CompareScalarNewIntDepths
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/0, where GetParam() = (CV_32U, 2.5)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/0 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/1, where GetParam() = (CV_32U, -1)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/1 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/2, where GetParam() = (CV_32U, 1e+12)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/2 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/3, where GetParam() = (CV_32U, 3)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/3 (0 ms)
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
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/9 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/10, where GetParam() = (CV_64S, 1e+12)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/10 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/11, where GetParam() = (CV_64S, 3)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/11 (0 ms)
[----------] 12 tests from OCL_Arithm/CompareScalarNewIntDepths (1 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 123 tests skipped
[ SKIPSTAT ] TAG='mem_6gb' skip 2 tests
[ SKIPSTAT ] TAG='verylong' skip 2 tests
[ SKIPSTAT ] TAG='skip_bigdata' skip 1 tests
[ SKIPSTAT ] TAG='skip_other' skip 118 tests
[==========] 25735 tests from 383 test cases ran. (245029 ms total)
[  PASSED  ] 25735 tests.

  YOU HAVE 14 DISABLED TESTS
```

#### entry-00002

```sh
/usr/bin/opencv_test_dnn
```

Exit: 0.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong', 'dnn_skip_opencv_backend', 'dnn_skip_cpu', 'dnn_skip_cpu_fp16', 'dnn_skip_ocl', 'dnn_skip_ocl_fp16', 'dnn_skip_onnx_conformance', 'dnn_skip_parser'
[==========] Running 5642 tests from 176 test cases.
[----------] Global test environment set-up.
[----------] 17 tests from Tokenizer_BPE
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT2_Tokens
[       OK ] Tokenizer_BPE.Tokenizer_GPT2_Tokens (230 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_LoadFromDirectory
[       OK ] Tokenizer_BPE.Tokenizer_LoadFromDirectory (262 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT4
[       OK ] Tokenizer_BPE.Tokenizer_GPT4 (403 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT4_WhitespaceSplit
[       OK ] Tokenizer_BPE.Tokenizer_GPT4_WhitespaceSplit (339 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT2
31373 995 
… 16069 output lines omitted here; the complete original log is linked below …
[ RUN      ] Layer_Test_Backends/Eltwise.Accuracy/58, where GetParam() = ([2, 8, 6], "min", 3, false, OCV/CPU)
[       OK ] Layer_Test_Backends/Eltwise.Accuracy/58 (0 ms)
[ RUN      ] Layer_Test_Backends/Eltwise.Accuracy/59, where GetParam() = ([2, 8, 6], "min", 3, true, OCV/CPU)
[       OK ] Layer_Test_Backends/Eltwise.Accuracy/59 (0 ms)
[----------] 60 tests from Layer_Test_Backends/Eltwise (7 ms total)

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
[       OK ] Layer_AttentionWorkspace.memoryPlan/5 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/6, where GetParam() = (true, true, false)
[       OK ] Layer_AttentionWorkspace.memoryPlan/6 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/7, where GetParam() = (true, true, true)
[       OK ] Layer_AttentionWorkspace.memoryPlan/7 (0 ms)
[----------] 8 tests from Layer_AttentionWorkspace (0 ms total)

[----------] 2 tests from Layer_AttentionWorkspaceShapes
[ RUN      ] Layer_AttentionWorkspaceShapes.changingInputShape/0, where GetParam() = false
[       OK ] Layer_AttentionWorkspaceShapes.changingInputShape/0 (1 ms)
[ RUN      ] Layer_AttentionWorkspaceShapes.changingInputShape/1, where GetParam() = true
[       OK ] Layer_AttentionWorkspaceShapes.changingInputShape/1 (1 ms)
[----------] 2 tests from Layer_AttentionWorkspaceShapes (2 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 522 tests skipped
[ SKIPSTAT ] TAG='verylong' skip 1 tests
[ SKIPSTAT ] TAG='dnn_skip_onnx_conformance' skip 6 tests (163 times in extra skip list)
[ SKIPSTAT ] TAG='dnn_skip_parser' skip 163 tests
[ SKIPSTAT ] TAG='skip_other' skip 352 tests
[==========] 5642 tests from 176 test cases ran. (36452 ms total)
[  PASSED  ] 5642 tests.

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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 164 tests from 59 test cases.
[----------] Global test environment set-up.
[----------] 7 tests from Features2d_XFeat
[ RUN      ] Features2d_XFeat.regression_box
[ WARN:0@0.051] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.regression_box (153 ms)
[ RUN      ] Features2d_XFeat.regression_box_in_scene
[ WARN:0@0.182] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.regression_box_in_scene (82 ms)
[ RUN      ] Features2d_XFeat.Basic
[ WARN:0@0.264] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.Basic (79 ms)
[ RUN      ] Features2d_XFeat.ParametersAndMask
… 654 output lines omitted here; the complete original log is linked below …
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/8, where GetParam() = (4, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/8 (2 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/9, where GetParam() = (4, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/9 (2 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/10, where GetParam() = (4, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/10 (3 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/11, where GetParam() = (4, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/11 (6 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/12, where GetParam() = (4, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/12 (5 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/13, where GetParam() = (4, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/13 (8 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/0, where GetParam() = (2, 57)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/0 (4 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/1, where GetParam() = (2, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/1 (6 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/2, where GetParam() = (2, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/2 (8 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/3, where GetParam() = (2, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/3 (14 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/4, where GetParam() = (2, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/4 (21 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/5, where GetParam() = (2, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/5 (30 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/6, where GetParam() = (2, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/6 (34 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/7, where GetParam() = (4, 57)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/7 (2 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/8, where GetParam() = (4, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/8 (1 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/9, where GetParam() = (4, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/9 (2 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/10, where GetParam() = (4, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/10 (3 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/11, where GetParam() = (4, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/11 (3 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/12, where GetParam() = (4, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/12 (6 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/13, where GetParam() = (4, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/13 (6 ms)
[----------] 42 tests from OCL_Matcher/BruteForceMatcher (416 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 15 tests skipped
[ SKIPSTAT ] TAG='skip_bigdata' skip 1 tests
[ SKIPSTAT ] TAG='skip_other' skip 14 tests
[==========] 164 tests from 59 test cases ran. (62209 ms total)
[  PASSED  ] 164 tests.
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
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
[       OK ] Flann_KMeansIndex.load_more_trees_than_default (1 ms)
[ RUN      ] Flann_KMeansIndex.load_rejects_bad_branching_and_trees
[       OK ] Flann_KMeansIndex.load_rejects_bad_branching_and_trees (0 ms)
[ RUN      ] Flann_KMeansIndex.destroy_after_truncated_load
[       OK ] Flann_KMeansIndex.destroy_after_truncated_load (406 ms)
[----------] 3 tests from Flann_KMeansIndex (408 ms total)

[----------] 3 tests from Flann_Heap
[ RUN      ] Flann_Heap.popMin_returns_sorted
[       OK ] Flann_Heap.popMin_returns_sorted (0 ms)
[ RUN      ] Flann_Heap.insert_respects_capacity
[       OK ] Flann_Heap.insert_respects_capacity (0 ms)
[ RUN      ] Flann_Heap.getPooledInstance_concurrent_usage
[       OK ] Flann_Heap.getPooledInstance_concurrent_usage (2 ms)
[----------] 3 tests from Flann_Heap (2 ms total)

[----------] Global test environment tear-down
[==========] 11 tests from 5 test cases ran. (414 ms total)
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 331 tests from 108 test cases.
[----------] Global test environment set-up.
[----------] 1 test from usac_Homography
[ RUN      ] usac_Homography.accuracy
[       OK ] usac_Homography.accuracy (213 ms)
[----------] 1 test from usac_Homography (213 ms total)

[----------] 2 tests from usac_Fundamental
[ RUN      ] usac_Fundamental.accuracy
[       OK ] usac_Fundamental.accuracy (1181 ms)
[ RUN      ] usac_Fundamental.regression_19639
[       OK ] usac_Fundamental.regression_19639 (1 ms)
[----------] 2 tests from usac_Fundamental (1182 ms total)
… 1257 output lines omitted here; the complete original log is linked below …
[ RUN      ] Imgproc_BoundingRect_Types.alignment/1, where GetParam() = 5
[       OK ] Imgproc_BoundingRect_Types.alignment/1 (0 ms)
[----------] 4 tests from Imgproc_BoundingRect_Types (87 ms total)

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
[       OK ] Calib3d/EstimateAffinePartial2D.test2Points/0 (2 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.test2Points/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffinePartial2D.test2Points/1 (2 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testNPoints/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffinePartial2D.testNPoints/0 (40 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testNPoints/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffinePartial2D.testNPoints/1 (34 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testConversion/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffinePartial2D.testConversion/0 (0 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testConversion/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffinePartial2D.testConversion/1 (0 ms)
[----------] 6 tests from Calib3d/EstimateAffinePartial2D (78 ms total)

[----------] 6 tests from Calib3d/EstimateAffine2D
[ RUN      ] Calib3d/EstimateAffine2D.test3Points/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffine2D.test3Points/0 (2 ms)
[ RUN      ] Calib3d/EstimateAffine2D.test3Points/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffine2D.test3Points/1 (2 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testNPoints/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffine2D.testNPoints/0 (44 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testNPoints/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffine2D.testNPoints/1 (45 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testConversion/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffine2D.testConversion/0 (0 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testConversion/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffine2D.testConversion/1 (0 ms)
[----------] 6 tests from Calib3d/EstimateAffine2D (93 ms total)

[----------] Global test environment tear-down
[==========] 331 tests from 108 test cases ran. (35587 ms total)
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 7 tests from 3 test cases.
[----------] Global test environment set-up.
[----------] 1 test from OpenGL_Buffer
[ RUN      ] OpenGL_Buffer.resize_keeps_id

(process:182): Gtk-WARNING **: 17:29:10.602: Locale not supported by C library.
	Using the fallback 'C' locale.
[     SKIP ] OpenGL/display not available
[       OK ] OpenGL_Buffer.resize_keeps_id (70 ms)
[----------] 1 test from OpenGL_Buffer (70 ms total)

[----------] 1 test from OpenGL_Shader
[ RUN      ] OpenGL_Shader.compile_and_type
[     SKIP ] OpenGL/display not available
[       OK ] OpenGL_Shader.compile_and_type (1 ms)
[----------] 1 test from OpenGL_Shader (1 ms total)

[----------] 5 tests from Highgui_GUI
[ RUN      ] Highgui_GUI.regression
[       OK ] Highgui_GUI.regression (7508 ms)
[ RUN      ] Highgui_GUI.trackbar_unsafe
[ WARN:0@7.587] global window.cpp:679 createTrackbar UI/Trackbar(trackbar@trackbar_test_window): Using 'value' pointer is unsafe and deprecated. Use NULL as value pointer. To fetch trackbar value setup callback.
[       OK ] Highgui_GUI.trackbar_unsafe (6 ms)
[ RUN      ] Highgui_GUI.trackbar
[       OK ] Highgui_GUI.trackbar (7 ms)
[ RUN      ] Highgui_GUI.small_width_image
[       OK ] Highgui_GUI.small_width_image (14 ms)
[ RUN      ] Highgui_GUI.currentUIFramework
UI framework: "GTK3"
[       OK ] Highgui_GUI.currentUIFramework (0 ms)
[----------] 5 tests from Highgui_GUI (7535 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 2 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 2 tests
[==========] 7 tests from 3 test cases ran. (7607 ms total)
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 790 tests from 51 test cases.
[----------] Global test environment set-up.
[----------] 10 tests from Imgcodecs_WebP
[ RUN      ] Imgcodecs_WebP.encode_decode_lossless_webp
[       OK ] Imgcodecs_WebP.encode_decode_lossless_webp (227 ms)
[ RUN      ] Imgcodecs_WebP.encode_decode_lossy_webp
[       OK ] Imgcodecs_WebP.encode_decode_lossy_webp (219 ms)
[ RUN      ] Imgcodecs_WebP.encode_decode_with_alpha_webp
[       OK ] Imgcodecs_WebP.encode_decode_with_alpha_webp (217 ms)
[ RUN      ] Imgcodecs_WebP.encode_decode_LOSSLESS_MODE
[       OK ] Imgcodecs_WebP.encode_decode_LOSSLESS_MODE (0 ms)
[ RUN      ] Imgcodecs_WebP.Read_Write_With_Exif_Xmp_Iccp
[       OK ] Imgcodecs_WebP.Read_Write_With_Exif_Xmp_Iccp (59 ms)
… 632 output lines omitted here; the complete original log is linked below …
Expected: (bufDef.size()) <= (bufMin.size()), actual: 6530 vs 6290
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/0, where GetParam() = (32946, 1, 9) (15 ms)
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/1, where GetParam() = (8, 1, 9)
… 1 output lines omitted here; the complete original log is linked below …
Expected: (bufDef.size()) <= (bufMin.size()), actual: 6530 vs 6290
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/1, where GetParam() = (8, 1, 9) (14 ms)
[----------] 2 tests from Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level (29 ms total)
… 586 output lines omitted here; the complete original log is linked below …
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
[  FAILED  ] Imgcodecs_Png_Encode.params/10, where GetParam() = ("z03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 3) (1 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/11, where GetParam() = ("z06n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 6)
… 14 output lines omitted here; the complete original log is linked below …
    Which is: 179503
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/1, where GetParam() = ("../perf/512x512.png", 1, 179503) (13 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/2, where GetParam() = ("../perf/512x512.png", 2, 176007)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 176007
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/2, where GetParam() = ("../perf/512x512.png", 2, 176007) (14 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/3, where GetParam() = ("../perf/512x512.png", 3, 170497)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 170497
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/3, where GetParam() = ("../perf/512x512.png", 3, 170497) (17 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/4, where GetParam() = ("../perf/512x512.png", 4, 163357)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 163357
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/4, where GetParam() = ("../perf/512x512.png", 4, 163357) (17 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/5, where GetParam() = ("../perf/512x512.png", 5, 159190)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 159190
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/5, where GetParam() = ("../perf/512x512.png", 5, 159190) (17 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/6, where GetParam() = ("../perf/512x512.png", 6, 156621)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 156621
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/6, where GetParam() = ("../perf/512x512.png", 6, 156621) (22 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/7, where GetParam() = ("../perf/512x512.png", 7, 155696)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 155696
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/7, where GetParam() = ("../perf/512x512.png", 7, 155696) (27 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/8, where GetParam() = ("../perf/512x512.png", 8, 153708)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 153708
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/8, where GetParam() = ("../perf/512x512.png", 8, 153708) (49 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/9, where GetParam() = ("../perf/512x512.png", 9, 152181)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 152181
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/9, where GetParam() = ("../perf/512x512.png", 9, 152181) (67 ms)
[----------] 10 tests from Imgcodecs_Png_ImwriteFlags (252 ms total)
… 712 output lines omitted here; the complete original log is linked below …
[       OK ] Imgcodecs/Exif.exif_orientation/23 (0 ms)
[----------] 24 tests from Imgcodecs/Exif (4 ms total)

[----------] 2 tests from Imgcodecs/ReadExif_Sanity
[ RUN      ] Imgcodecs/ReadExif_Sanity.Check/0, where GetParam() = ("readwrite/testExifOrientation_3.jpg", 916, "Photoshop", 120, 3597, 940)
[       OK ] Imgcodecs/ReadExif_Sanity.Check/0 (0 ms)
[ RUN      ] Imgcodecs/ReadExif_Sanity.Check/1, where GetParam() = ("readwrite/testExifOrientation_5.png", 112, "ExifTool", 102, 505, 0)
[       OK ] Imgcodecs/ReadExif_Sanity.Check/1 (0 ms)
[----------] 2 tests from Imgcodecs/ReadExif_Sanity (0 ms total)

[----------] 4 tests from Imgcodecs_ImageCollection
[ RUN      ] Imgcodecs_ImageCollection.animations/0, where GetParam() = ".gif"
[       OK ] Imgcodecs_ImageCollection.animations/0 (7 ms)
[ RUN      ] Imgcodecs_ImageCollection.animations/1, where GetParam() = ".png"
[       OK ] Imgcodecs_ImageCollection.animations/1 (4 ms)
[ RUN      ] Imgcodecs_ImageCollection.animations/2, where GetParam() = ".tiff"
[       OK ] Imgcodecs_ImageCollection.animations/2 (3 ms)
[ RUN      ] Imgcodecs_ImageCollection.animations/3, where GetParam() = ".webp"
[       OK ] Imgcodecs_ImageCollection.animations/3 (4 ms)
[----------] 4 tests from Imgcodecs_ImageCollection (20 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 7 tests skipped
[ SKIPSTAT ] TAG='mem_6gb' skip 3 tests
[ SKIPSTAT ] TAG='verylong' skip 1 tests (2 times in extra skip list)
[ SKIPSTAT ] TAG='skip_other' skip 3 tests
[==========] 790 tests from 51 test cases ran. (56217 ms total)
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

Exit: 0.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 12380 tests from 211 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Imgproc_Watershed
[ RUN      ] Imgproc_Watershed.regression
[       OK ] Imgproc_Watershed.regression (489 ms)
[----------] 1 test from Imgproc_Watershed (489 ms total)

[----------] 1 test from BigData_Imgproc_Threshold
[ RUN      ] BigData_Imgproc_Threshold.huge
[     SKIP ] BigData tests are disabled
[       OK ] BigData_Imgproc_Threshold.huge (0 ms)
[----------] 1 test from BigData_Imgproc_Threshold (0 ms total)

… 25364 output lines omitted here; the complete original log is linked below …
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/38 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/39, where GetParam() = ((CV_16U, CV_64F), Channels(4), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/39 (1 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/40, where GetParam() = ((CV_32F, CV_64F), Channels(1), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/40 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/41, where GetParam() = ((CV_32F, CV_64F), Channels(1), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/41 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/42, where GetParam() = ((CV_32F, CV_64F), Channels(2), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/42 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/43, where GetParam() = ((CV_32F, CV_64F), Channels(2), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/43 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/44, where GetParam() = ((CV_32F, CV_64F), Channels(3), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/44 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/45, where GetParam() = ((CV_32F, CV_64F), Channels(3), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/45 (1 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/46, where GetParam() = ((CV_32F, CV_64F), Channels(4), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/46 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/47, where GetParam() = ((CV_32F, CV_64F), Channels(4), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/47 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/48, where GetParam() = ((CV_64F, CV_64F), Channels(1), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/48 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/49, where GetParam() = ((CV_64F, CV_64F), Channels(1), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/49 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/50, where GetParam() = ((CV_64F, CV_64F), Channels(2), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/50 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/51, where GetParam() = ((CV_64F, CV_64F), Channels(2), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/51 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/52, where GetParam() = ((CV_64F, CV_64F), Channels(3), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/52 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/53, where GetParam() = ((CV_64F, CV_64F), Channels(3), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/53 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/54, where GetParam() = ((CV_64F, CV_64F), Channels(4), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/54 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/55, where GetParam() = ((CV_64F, CV_64F), Channels(4), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/55 (1 ms)
[----------] 112 tests from OCL_ImgProc/AccumulateWeighted (13 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 18 tests skipped
[ SKIPSTAT ] TAG='mem_6gb' skip 1 tests
[ SKIPSTAT ] TAG='verylong' skip 1 tests
[ SKIPSTAT ] TAG='skip_bigdata' skip 5 tests
[ SKIPSTAT ] TAG='skip_other' skip 11 tests
[==========] 12380 tests from 211 test cases ran. (89774 ms total)
[  PASSED  ] 12380 tests.

  YOU HAVE 3 DISABLED TESTS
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 230 tests from 77 test cases.
[----------] Global test environment set-up.
[----------] 3 tests from Objdetect_QRCode_Encode_Decode
[ RUN      ] Objdetect_QRCode_Encode_Decode.regression
[       OK ] Objdetect_QRCode_Encode_Decode.regression (1149 ms)
[ RUN      ] Objdetect_QRCode_Encode_Decode.regression_issue22029
[       OK ] Objdetect_QRCode_Encode_Decode.regression_issue22029 (12443 ms)
[ RUN      ] Objdetect_QRCode_Encode_Decode.auto_version_pick
[       OK ] Objdetect_QRCode_Encode_Decode.auto_version_pick (122 ms)
[----------] 3 tests from Objdetect_QRCode_Encode_Decode (13714 ms total)

[----------] 1 test from Objdetect_QRCode_Encode_Kanji
[ RUN      ] Objdetect_QRCode_Encode_Kanji.regression
… 712 output lines omitted here; the complete original log is linked below …
[----------] 4 tests from BarcodeDetector_main
[ RUN      ] BarcodeDetector_main.interface/0, where GetParam() = "multiple/4_barcodes.jpg"
[       OK ] BarcodeDetector_main.interface/0 (76 ms)
[ RUN      ] BarcodeDetector_main.interface/1, where GetParam() = "single/book.jpg"
[       OK ] BarcodeDetector_main.interface/1 (25 ms)
[ RUN      ] BarcodeDetector_main.interface/2, where GetParam() = "single/bottle_1.jpg"
[       OK ] BarcodeDetector_main.interface/2 (32 ms)
[ RUN      ] BarcodeDetector_main.interface/3, where GetParam() = "single/bottle_2.jpg"
[       OK ] BarcodeDetector_main.interface/3 (32 ms)
[----------] 4 tests from BarcodeDetector_main (166 ms total)

[----------] 9 tests from BarcodeDetector_parameters_tune
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/0, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/0 (39 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/1, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 1024)
[       OK ] BarcodeDetector_parameters_tune.accuracy/1 (33 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/2, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 2048)
[       OK ] BarcodeDetector_parameters_tune.accuracy/2 (35 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/3, where GetParam() = (128, 0.01, 0.03, 0.06, 0.08, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/3 (35 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/4, where GetParam() = (64, 0.01, 0.03, 0.06, 0.08, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/4 (33 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/5, where GetParam() = (128, 1e-07, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/5 (34 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/6, where GetParam() = (128, 1e-07, 0.0001, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/6 (35 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/7, where GetParam() = (128, 1e-07, 0.1, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/7 (34 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/8, where GetParam() = (512, 0.1, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/8 (34 ms)
[----------] 9 tests from BarcodeDetector_parameters_tune (313 ms total)

[----------] 4 tests from CV_ArucoDetectMarkers/ArucoThreading
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/0, where GetParam() = 0
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/0 (2 ms)
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/1, where GetParam() = 1
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/1 (1 ms)
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/2, where GetParam() = 2
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/2 (1 ms)
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/3, where GetParam() = 3
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/3 (1 ms)
[----------] 4 tests from CV_ArucoDetectMarkers/ArucoThreading (5 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 4 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 4 tests
[==========] 230 tests from 77 test cases ran. (32721 ms total)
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 109 tests from 37 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Photo_NPR_EdgePreserveSmoothing_RecursiveFilter
[ RUN      ] Photo_NPR_EdgePreserveSmoothing_RecursiveFilter.regression
[       OK ] Photo_NPR_EdgePreserveSmoothing_RecursiveFilter.regression (143 ms)
[----------] 1 test from Photo_NPR_EdgePreserveSmoothing_RecursiveFilter (143 ms total)

[----------] 2 tests from Photo_NPR_EdgePreserveSmoothing_NormConvFilter
[ RUN      ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.regression
[       OK ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.regression (360 ms)
[ RUN      ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.degenerate_dimension_29614
[       OK ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.degenerate_dimension_29614 (0 ms)
[----------] 2 tests from Photo_NPR_EdgePreserveSmoothing_NormConvFilter (360 ms total)
… 286 output lines omitted here; the complete original log is linked below …
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/0, where GetParam() = (Channels(1), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/0 (413 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/1, where GetParam() = (Channels(1), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/1 (412 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/2, where GetParam() = (Channels(1), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/2 (514 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/3, where GetParam() = (Channels(1), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/3 (517 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/4, where GetParam() = (Channels(2), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/4 (451 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/5, where GetParam() = (Channels(2), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/5 (457 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/6, where GetParam() = (Channels(2), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/6 (737 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/7, where GetParam() = (Channels(2), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/7 (734 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/8, where GetParam() = (Channels(3), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/8 (972 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/9, where GetParam() = (Channels(3), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/9 (980 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/10, where GetParam() = (Channels(3), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/10 (998 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/11, where GetParam() = (Channels(3), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/11 (1007 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/12, where GetParam() = (Channels(4), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/12 (1326 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/13, where GetParam() = (Channels(4), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/13 (1312 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/14, where GetParam() = (Channels(4), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/14 (1317 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/15, where GetParam() = (Channels(4), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/15 (1314 ms)
[----------] 16 tests from OCL_Photo/FastNlMeansDenoising_hsep (13464 ms total)

[----------] 4 tests from OCL_Photo/FastNlMeansDenoisingColored
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/0, where GetParam() = (Channels(3), 4, false, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/0 (7 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/1, where GetParam() = (Channels(3), 4, true, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/1 (7 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/2, where GetParam() = (Channels(4), 4, false, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/2 (8 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/3, where GetParam() = (Channels(4), 4, true, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/3 (7 ms)
[----------] 4 tests from OCL_Photo/FastNlMeansDenoisingColored (29 ms total)

[----------] Global test environment tear-down
[==========] 109 tests from 37 test cases ran. (39651 ms total)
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 675 tests from 33 test cases.
[----------] Global test environment set-up.
[----------] 4 tests from Viz3D
[ RUN      ] Viz3D.grid_tick_step
[       OK ] Viz3D.grid_tick_step (1 ms)
[ RUN      ] Viz3D.render_scene_smoke
[     SKIP ] viz3d/OpenGL not available (no GL context)
[       OK ] Viz3D.render_scene_smoke (2 ms)
[ RUN      ] Viz3D.render_splats_smoke
[     SKIP ] viz3d/OpenGL not available (no GL context)
[       OK ] Viz3D.render_splats_smoke (0 ms)
[ RUN      ] Viz3D.render_single_splat
[     SKIP ] viz3d/OpenGL not available (no GL context)
… 1556 output lines omitted here; the complete original log is linked below …
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/19 (103 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/20, where GetParam() = (5, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/20 (39 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/21, where GetParam() = (5, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/21 (40 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/22, where GetParam() = (5, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/22 (104 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/23, where GetParam() = (5, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/23 (104 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/24, where GetParam() = (6, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/24 (38 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/25, where GetParam() = (6, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/25 (42 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/26, where GetParam() = (6, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/26 (104 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/27, where GetParam() = (6, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/27 (105 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/28, where GetParam() = (7, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/28 (42 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/29, where GetParam() = (7, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/29 (39 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/30, where GetParam() = (7, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/30 (105 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/31, where GetParam() = (7, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/31 (120 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/32, where GetParam() = (8, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/32 (40 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/33, where GetParam() = (8, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/33 (38 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/34, where GetParam() = (8, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/34 (104 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/35, where GetParam() = (8, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/35 (105 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/36, where GetParam() = (9, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/36 (37 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/37, where GetParam() = (9, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/37 (40 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/38, where GetParam() = (9, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/38 (106 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/39, where GetParam() = (9, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/39 (101 ms)
[----------] 40 tests from RGBD_Plane/RgbdPlaneGenerate (2896 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 143 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 143 tests
[==========] 675 tests from 33 test cases ran. (116575 ms total)
[  PASSED  ] 675 tests.
```

#### entry-00012

```sh
/usr/bin/opencv_test_stereo
```

Exit: 0.

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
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
… 71 output lines omitted here; the complete original log is linked below …
[       OK ] StereoGeometry.regression_23305 (0 ms)
[----------] 4 tests from StereoGeometry (3 ms total)

[----------] 1 test from fisheyeTest
[ RUN      ] fisheyeTest.stereoRectify
[       OK ] fisheyeTest.stereoRectify (0 ms)
[----------] 1 test from fisheyeTest (0 ms total)

[----------] 4 tests from Calib3d_StereoBM_BufferBM
[ RUN      ] Calib3d_StereoBM_BufferBM.memAllocsTest/0, where GetParam() = (0, (30, 19))
[       OK ] Calib3d_StereoBM_BufferBM.memAllocsTest/0 (15 ms)
[ RUN      ] Calib3d_StereoBM_BufferBM.memAllocsTest/1, where GetParam() = (0, (32, 23))
[       OK ] Calib3d_StereoBM_BufferBM.memAllocsTest/1 (10 ms)
[ RUN      ] Calib3d_StereoBM_BufferBM.memAllocsTest/2, where GetParam() = (1, (30, 19))
[       OK ] Calib3d_StereoBM_BufferBM.memAllocsTest/2 (11 ms)
[ RUN      ] Calib3d_StereoBM_BufferBM.memAllocsTest/3, where GetParam() = (1, (32, 23))
[       OK ] Calib3d_StereoBM_BufferBM.memAllocsTest/3 (10 ms)
[----------] 4 tests from Calib3d_StereoBM_BufferBM (46 ms total)

[----------] 4 tests from Calib3d_ValidateDisparity
[ RUN      ] Calib3d_ValidateDisparity.out_of_range_disparity/0, where GetParam() = (3, false)
[       OK ] Calib3d_ValidateDisparity.out_of_range_disparity/0 (0 ms)
[ RUN      ] Calib3d_ValidateDisparity.out_of_range_disparity/1, where GetParam() = (3, true)
[       OK ] Calib3d_ValidateDisparity.out_of_range_disparity/1 (1 ms)
[ RUN      ] Calib3d_ValidateDisparity.out_of_range_disparity/2, where GetParam() = (4, false)
[       OK ] Calib3d_ValidateDisparity.out_of_range_disparity/2 (0 ms)
[ RUN      ] Calib3d_ValidateDisparity.out_of_range_disparity/3, where GetParam() = (4, true)
[       OK ] Calib3d_ValidateDisparity.out_of_range_disparity/3 (0 ms)
[----------] 4 tests from Calib3d_ValidateDisparity (1 ms total)

[----------] 6 tests from OCL_StereoMatcher/StereoBMFixture
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/0, where GetParam() = (32, 11)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/0 (33 ms)
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/1, where GetParam() = (32, 21)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/1 (31 ms)
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/2, where GetParam() = (64, 11)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/2 (31 ms)
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/3, where GetParam() = (64, 21)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/3 (30 ms)
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/4, where GetParam() = (128, 11)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/4 (35 ms)
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/5, where GetParam() = (128, 21)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/5 (43 ms)
[----------] 6 tests from OCL_StereoMatcher/StereoBMFixture (204 ms total)

[----------] Global test environment tear-down
[==========] 24 tests from 9 test cases ran. (3769 ms total)
[  PASSED  ] 24 tests.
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 22 tests from 11 test cases.
[----------] Global test environment set-up.
[----------] 1 test from WaveCorrection
[ RUN      ] WaveCorrection.AutoWaveCorrection
[       OK ] WaveCorrection.AutoWaveCorrection (408 ms)
[----------] 1 test from WaveCorrection (408 ms total)

[----------] 1 test from ImageStitcher
[ RUN      ] ImageStitcher.setTransform
[       OK ] ImageStitcher.setTransform (776 ms)
[----------] 1 test from ImageStitcher (776 ms total)

[----------] 12 tests from ReprojectionTest
… 21 output lines omitted here; the complete original log is linked below …
[       OK ] ReprojectionTest.MercatorWarper (0 ms)
[ RUN      ] ReprojectionTest.TransverseMercatorWarper
[       OK ] ReprojectionTest.TransverseMercatorWarper (0 ms)
[----------] 12 tests from ReprojectionTest (2 ms total)

[----------] 1 test from ParallelFeaturesFinder
[ RUN      ] ParallelFeaturesFinder.IsSameWithSerial
[       OK ] ParallelFeaturesFinder.IsSameWithSerial (552 ms)
[----------] 1 test from ParallelFeaturesFinder (552 ms total)

[----------] 1 test from RangeMatcher
[ RUN      ] RangeMatcher.MatchesRangeOnly
[       OK ] RangeMatcher.MatchesRangeOnly (77 ms)
[----------] 1 test from RangeMatcher (77 ms total)

[----------] 1 test from ExposureCompensate
[ RUN      ] ExposureCompensate.SimilarityThreshold
[       OK ] ExposureCompensate.SimilarityThreshold (1237 ms)
[----------] 1 test from ExposureCompensate (1237 ms total)

[----------] 1 test from MultiBandBlender
[ RUN      ] MultiBandBlender.CanBlendTwoImages
[       OK ] MultiBandBlender.CanBlendTwoImages (33 ms)
[----------] 1 test from MultiBandBlender (34 ms total)

[----------] 1 test from OCL_SphericalWarperTest
[ RUN      ] OCL_SphericalWarperTest.Mat
[       OK ] OCL_SphericalWarperTest.Mat (0 ms)
[----------] 1 test from OCL_SphericalWarperTest (0 ms total)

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
[       OK ] OCL_AffineWarperTest.Mat (0 ms)
[----------] 1 test from OCL_AffineWarperTest (0 ms total)

[----------] Global test environment tear-down
[==========] 22 tests from 11 test cases ran. (3086 ms total)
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 167 tests from 29 test cases.
[----------] Global test environment set-up.
[----------] 1 test from DaSiamRPN
[ RUN      ] DaSiamRPN.accuracy
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/dasiamrpn_model.onnx
[       OK ] DaSiamRPN.accuracy (2 ms)
[----------] 1 test from DaSiamRPN (2 ms total)

[----------] 2 tests from NanoTrack
[ RUN      ] NanoTrack.accuracy_NanoTrack_V1
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/nanotrack_backbone_sim.onnx
[       OK ] NanoTrack.accuracy_NanoTrack_V1 (0 ms)
[ RUN      ] NanoTrack.accuracy_NanoTrack_V2
… 529 output lines omitted here; the complete original log is linked below …
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_Update.Accuracy/7 (5 ms)
[----------] 8 tests from OCL_OCL_Video/Mog2_Update (235 ms total)

[----------] 4 tests from OCL_OCL_Video/Mog2_getBackgroundImage
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/0, where GetParam() = (DetectShadow(true), UseFloat(false))
[ERROR:0@59.263] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.263] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.267] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.267] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin8 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.268] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.268] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/0 (7 ms)
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/1, where GetParam() = (DetectShadow(true), UseFloat(true))
[ERROR:0@59.269] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.269] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.272] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.273] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin9 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.273] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.274] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/1 (6 ms)
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/2, where GetParam() = (DetectShadow(false), UseFloat(false))
[ERROR:0@59.275] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.275] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.277] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.277] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin10 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.278] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.279] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/2 (5 ms)
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/3, where GetParam() = (DetectShadow(false), UseFloat(true))
[ERROR:0@59.282] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.282] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.287] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.287] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin11 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.288] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.288] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/3 (9 ms)
[----------] 4 tests from OCL_OCL_Video/Mog2_getBackgroundImage (28 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 15 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 15 tests
[==========] 167 tests from 29 test cases ran. (59284 ms total)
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 596 tests from 42 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Videoio
[ RUN      ] Videoio.exceptions
[ WARN:0@0.014] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
[ WARN:0@0.015] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
[       OK ] Videoio.exceptions (3 ms)
[----------] 1 test from Videoio (3 ms total)

[----------] 1 test from Videoio_MJPEG
[ RUN      ] Videoio_MJPEG.put_bits_no_heap_overflow
[       OK ] Videoio_MJPEG.put_bits_no_heap_overflow (1 ms)
[----------] 1 test from Videoio_MJPEG (1 ms total)
… 124 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_gstreamer_encoder_props.fourcc_path_encodes (2 ms)
[----------] 6 tests from videoio_gstreamer_encoder_props (10 ms total)
… 66 output lines omitted here; the complete original log is linked below …
Expected: (size) > (0), actual: -1 vs 0
[  FAILED  ] videoio_ffmpeg_encoder_props.no_regression_without_properties (19 ms)
[----------] 6 tests from videoio_ffmpeg_encoder_props (87 ms total)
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
[ WARN:0@6.641] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.read_position/wmv_GSTREAMER (3 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@6.708] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.read_position/wmv_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@6.711] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.read_position/mov_GSTREAMER (4 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@6.832] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.read_position/mov_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@6.835] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.read_position/mp4_GSTREAMER (2 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@6.952] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.read_position/mp4_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@6.955] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.read_position/mpg_GSTREAMER (2 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@7.025] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.read_position/mpg_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@7.027] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.read_position/avi_GSTREAMER (2 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.141] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.read_position/avi_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.158] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.read_position/h264_GSTREAMER (17 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.160] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.read_position/h264_FFMPEG (2 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.160] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.read_position/h264_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.166] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.read_position/h265_GSTREAMER (5 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.167] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.read_position/h265_FFMPEG (1 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.167] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.read_position/h265_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.169] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mjpg.avi
[       OK ] videoio/videoio_bunny.read_position/mjpg_avi_GSTREAMER (3 ms)
… 8 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.685] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.frame_count/wmv_GSTREAMER (3 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.744] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.frame_count/wmv_CV_MJPEG (0 ms)
… 4 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.747] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.frame_count/mov_GSTREAMER (2 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.795] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.frame_count/mov_CV_MJPEG (1 ms)
… 4 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.798] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.frame_count/mp4_GSTREAMER (2 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.840] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.frame_count/mp4_CV_MJPEG (0 ms)
… 4 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.842] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.frame_count/mpg_GSTREAMER (2 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.897] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.frame_count/mpg_CV_MJPEG (1 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.900] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.frame_count/avi_GSTREAMER (3 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.028] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.frame_count/avi_CV_MJPEG (0 ms)
… 4 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.032] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.frame_count/h264_GSTREAMER (3 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.032] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.frame_count/h264_FFMPEG (1 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.032] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.frame_count/h264_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.036] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.frame_count/h265_GSTREAMER (4 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.037] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.frame_count/h265_FFMPEG (1 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.037] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.frame_count/h265_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.040] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mjpg.avi
[       OK ] videoio/videoio_bunny.frame_count/mjpg_avi_GSTREAMER (2 ms)
… 130 output lines omitted here; the complete original log is linked below …
[ WARN:0@16.695] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.rymiYs.MPEG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .avi, GSTREAMER, 28dB) (0 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@16.695] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.6jHGVd.MJPG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .avi, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_avi_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@16.696] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.b18Nk9.H264.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .avi, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_mkv_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@16.697] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.ccIU8H.MPEG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .mkv, GSTREAMER, 28dB) (0 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_mkv_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@16.697] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.EFu8cS.MJPG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .mkv, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_mkv_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@16.698] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.hrfnSi.H264.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .mkv, GSTREAMER, 30dB) (0 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_CV_MJPEG, where GetParam() = (640x480, FOURCC(MJPG), .avi, CV_MJPEG, 30dB)
… 27 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.146] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.zIsA6K.MPEG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .avi, GSTREAMER, 28dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.147] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.FVBKAI.MJPG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .avi, GSTREAMER, 30dB) (0 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_avi_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.148] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.dGbuQw.H264.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .avi, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_mkv_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.150] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.oCKqtg.MPEG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .mkv, GSTREAMER, 28dB) (2 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_mkv_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.151] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.VueO3P.MJPG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .mkv, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_mkv_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.152] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.Jb3xgk.H264.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .mkv, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_CV_MJPEG, where GetParam() = (976x768, FOURCC(MJPG), .avi, CV_MJPEG, 30dB)
… 27 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "avi", GSTREAMER) (1 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/avi_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "avi", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "avi", GSTREAMER) (1 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/avi_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "avi", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "avi", GSTREAMER) (0 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/mkv_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "mkv", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "mkv", GSTREAMER) (2 ms)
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
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_NONE_GSTREAMER, where GetParam() = (FOURCC(), "appsrc ! videoconvert ! video/x-raw, format=(string)I420 ! matroskamux ! filesink location=test.mkv", GSTREAMER) (1 ms)
[----------] 18 tests from videoio/Videoio_Writer (23 ms total)
… 28 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.421] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/safe_capture.frames_independency/GSTREAMER (3 ms)
… 1264 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture.read/h264_FFMPEG, where GetParam() = ("h264", FFMPEG) (1 ms)
[ RUN      ] videoio/stream_capture.read/h264_CV_MJPEG, where GetParam() = ("h264", CV_MJPEG)
… 12 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture.read/h265_FFMPEG, where GetParam() = ("h265", FFMPEG) (1 ms)
[ RUN      ] videoio/stream_capture.read/h265_CV_MJPEG, where GetParam() = ("h265", CV_MJPEG)
… 26 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture_ffmpeg.raw/h264, where GetParam() = "h264" (10 ms)
[ RUN      ] videoio/stream_capture_ffmpeg.raw/h265, where GetParam() = "h265"
… 12 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture_ffmpeg.raw/h265, where GetParam() = "h265" (6 ms)
[ RUN      ] videoio/stream_capture_ffmpeg.raw/mjpg_avi, where GetParam() = "mjpg.avi"
… 12 output lines omitted here; the complete original log is linked below …
AVFoundation could not open /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/sample_23976fps.mp4
[  FAILED  ] videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/FFMPEG, where GetParam() = FFMPEG (0 ms)
[ RUN      ] videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/BACKEND_1400, where GetParam() = UnknownVideoAPI(1400)
… 80 output lines omitted here; the complete original log is linked below …

[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_default_auto/FFMPEG, where GetParam() = FFMPEG (0 ms)
[ RUN      ] videoio/VideoCaptureAPITests.mp4_orientation_forced/FFMPEG, where GetParam() = FFMPEG
… 8 output lines omitted here; the complete original log is linked below …

[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_forced/FFMPEG, where GetParam() = FFMPEG (1 ms)
[ RUN      ] videoio/VideoCaptureAPITests.mp4_orientation_switch/FFMPEG, where GetParam() = FFMPEG
… 8 output lines omitted here; the complete original log is linked below …

[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_switch/FFMPEG, where GetParam() = FFMPEG (0 ms)
[----------] 3 tests from videoio/VideoCaptureAPITests (1 ms total)
… 187 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/videoio_gstreamer.read_check/14, where GetParam() = ("jpegenc ! image/jpeg", 640x480, 640x480, 4) (7 ms)
[ RUN      ] videoio/videoio_gstreamer.read_check/15, where GetParam() = ("video/x-raw, format=BGR", 322x242, 322x242, 4)
… 43 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mov, where GetParam() = "mov" (7 ms)
[ RUN      ] videoio/gstreamer_bunny.manual_seek/mp4, where GetParam() = "mp4"
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mp4, where GetParam() = "mp4" (8 ms)
[ RUN      ] videoio/gstreamer_bunny.manual_seek/avi, where GetParam() = "avi"
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/avi, where GetParam() = "avi" (5 ms)
[ RUN      ] videoio/gstreamer_bunny.manual_seek/mjpg_avi, where GetParam() = "mjpg.avi"
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mjpg_avi, where GetParam() = "mjpg.avi" (4 ms)
[----------] 4 tests from videoio/gstreamer_bunny (24 ms total)
… 155 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/0, where GetParam() = ("video/big_buck_bunny.h264", "avi", 125, 125, false, false) (10 ms)
[ RUN      ] videoio_encapsulate.write/1, where GetParam() = ("video/big_buck_bunny.h265", "mp4", 125, 125, false, false)
… 18 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/1, where GetParam() = ("video/big_buck_bunny.h265", "mp4", 125, 125, false, false) (10 ms)
[ RUN      ] videoio_encapsulate.write/2, where GetParam() = ("video/big_buck_bunny.wmv", "wmv", 12, 13, false, true)
… 82 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/16, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libx264.mp4", "ts", 15, 15, true, true) (11 ms)
[ RUN      ] videoio_encapsulate.write/17, where GetParam() = ("../cv/tracking/faceocc2/data/faceocc2.webm", "webm", 128, 129, false, true)
… 25 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/19, where GetParam() = ("../cv/video/768x576.avi", "avi", 15, 16, false, true) (10 ms)
[----------] 20 tests from videoio_encapsulate (1105 ms total)
… 288 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] Audio.audio/wav_1CN_GSTREAMER, where GetParam() = ("test_audio.wav", 1, 132300, 0.0001, GSTREAMER) (5 ms)
[ RUN      ] Audio.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 132522, 0.15, GSTREAMER)
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] Audio.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 132522, 0.15, GSTREAMER) (4 ms)
[----------] 2 tests from Audio (9 ms total)
… 11 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] Media.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 0.15, 64, 240, 320, 90, 132299, 30, 30, GSTREAMER) (4 ms)
[----------] 1 test from Media (4 ms total)
… 4 output lines omitted here; the complete original log is linked below …
[==========] 596 tests from 42 test cases ran. (78922 ms total)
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

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/opencv/x86_64-tests-on/manifest.json).

## tests ON — skipped, prerequisite-limited and failed entries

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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 790 tests from 51 test cases.
[----------] Global test environment set-up.
[----------] 10 tests from Imgcodecs_WebP
[ RUN      ] Imgcodecs_WebP.encode_decode_lossless_webp
[       OK ] Imgcodecs_WebP.encode_decode_lossless_webp (227 ms)
[ RUN      ] Imgcodecs_WebP.encode_decode_lossy_webp
[       OK ] Imgcodecs_WebP.encode_decode_lossy_webp (219 ms)
[ RUN      ] Imgcodecs_WebP.encode_decode_with_alpha_webp
[       OK ] Imgcodecs_WebP.encode_decode_with_alpha_webp (217 ms)
[ RUN      ] Imgcodecs_WebP.encode_decode_LOSSLESS_MODE
[       OK ] Imgcodecs_WebP.encode_decode_LOSSLESS_MODE (0 ms)
[ RUN      ] Imgcodecs_WebP.Read_Write_With_Exif_Xmp_Iccp
[       OK ] Imgcodecs_WebP.Read_Write_With_Exif_Xmp_Iccp (59 ms)
… 632 output lines omitted here; the complete original log is linked below …
Expected: (bufDef.size()) <= (bufMin.size()), actual: 6530 vs 6290
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/0, where GetParam() = (32946, 1, 9) (15 ms)
[ RUN      ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/1, where GetParam() = (8, 1, 9)
… 1 output lines omitted here; the complete original log is linked below …
Expected: (bufDef.size()) <= (bufMin.size()), actual: 6530 vs 6290
[  FAILED  ] Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level.normal/1, where GetParam() = (8, 1, 9) (14 ms)
[----------] 2 tests from Imgcodecs_Tiff/Imgcodecs_Tiff_compress_level (29 ms total)
… 586 output lines omitted here; the complete original log is linked below …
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
[  FAILED  ] Imgcodecs_Png_Encode.params/10, where GetParam() = ("z03n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 3) (1 ms)
[ RUN      ] Imgcodecs_Png_Encode.params/11, where GetParam() = ("z06n2c08.png", IMWRITE_PNG_STRATEGY_FILTERED, IMWRITE_PNG_ALL_FILTERS, 6)
… 14 output lines omitted here; the complete original log is linked below …
    Which is: 179503
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/1, where GetParam() = ("../perf/512x512.png", 1, 179503) (13 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/2, where GetParam() = ("../perf/512x512.png", 2, 176007)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 176007
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/2, where GetParam() = ("../perf/512x512.png", 2, 176007) (14 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/3, where GetParam() = ("../perf/512x512.png", 3, 170497)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 170497
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/3, where GetParam() = ("../perf/512x512.png", 3, 170497) (17 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/4, where GetParam() = ("../perf/512x512.png", 4, 163357)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 163357
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/4, where GetParam() = ("../perf/512x512.png", 4, 163357) (17 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/5, where GetParam() = ("../perf/512x512.png", 5, 159190)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 159190
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/5, where GetParam() = ("../perf/512x512.png", 5, 159190) (17 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/6, where GetParam() = ("../perf/512x512.png", 6, 156621)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 156621
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/6, where GetParam() = ("../perf/512x512.png", 6, 156621) (22 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/7, where GetParam() = ("../perf/512x512.png", 7, 155696)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 155696
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/7, where GetParam() = ("../perf/512x512.png", 7, 155696) (27 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/8, where GetParam() = ("../perf/512x512.png", 8, 153708)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 153708
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/8, where GetParam() = ("../perf/512x512.png", 8, 153708) (49 ms)
[ RUN      ] Imgcodecs_Png_ImwriteFlags.compression_level/9, where GetParam() = ("../perf/512x512.png", 9, 152181)
… 5 output lines omitted here; the complete original log is linked below …
    Which is: 152181
[  FAILED  ] Imgcodecs_Png_ImwriteFlags.compression_level/9, where GetParam() = ("../perf/512x512.png", 9, 152181) (67 ms)
[----------] 10 tests from Imgcodecs_Png_ImwriteFlags (252 ms total)
… 712 output lines omitted here; the complete original log is linked below …
[       OK ] Imgcodecs/Exif.exif_orientation/23 (0 ms)
[----------] 24 tests from Imgcodecs/Exif (4 ms total)

[----------] 2 tests from Imgcodecs/ReadExif_Sanity
[ RUN      ] Imgcodecs/ReadExif_Sanity.Check/0, where GetParam() = ("readwrite/testExifOrientation_3.jpg", 916, "Photoshop", 120, 3597, 940)
[       OK ] Imgcodecs/ReadExif_Sanity.Check/0 (0 ms)
[ RUN      ] Imgcodecs/ReadExif_Sanity.Check/1, where GetParam() = ("readwrite/testExifOrientation_5.png", 112, "ExifTool", 102, 505, 0)
[       OK ] Imgcodecs/ReadExif_Sanity.Check/1 (0 ms)
[----------] 2 tests from Imgcodecs/ReadExif_Sanity (0 ms total)

[----------] 4 tests from Imgcodecs_ImageCollection
[ RUN      ] Imgcodecs_ImageCollection.animations/0, where GetParam() = ".gif"
[       OK ] Imgcodecs_ImageCollection.animations/0 (7 ms)
[ RUN      ] Imgcodecs_ImageCollection.animations/1, where GetParam() = ".png"
[       OK ] Imgcodecs_ImageCollection.animations/1 (4 ms)
[ RUN      ] Imgcodecs_ImageCollection.animations/2, where GetParam() = ".tiff"
[       OK ] Imgcodecs_ImageCollection.animations/2 (3 ms)
[ RUN      ] Imgcodecs_ImageCollection.animations/3, where GetParam() = ".webp"
[       OK ] Imgcodecs_ImageCollection.animations/3 (4 ms)
[----------] 4 tests from Imgcodecs_ImageCollection (20 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 7 tests skipped
[ SKIPSTAT ] TAG='mem_6gb' skip 3 tests
[ SKIPSTAT ] TAG='verylong' skip 1 tests (2 times in extra skip list)
[ SKIPSTAT ] TAG='skip_other' skip 3 tests
[==========] 790 tests from 51 test cases ran. (56217 ms total)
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 596 tests from 42 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Videoio
[ RUN      ] Videoio.exceptions
[ WARN:0@0.014] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
[ WARN:0@0.015] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
[       OK ] Videoio.exceptions (3 ms)
[----------] 1 test from Videoio (3 ms total)

[----------] 1 test from Videoio_MJPEG
[ RUN      ] Videoio_MJPEG.put_bits_no_heap_overflow
[       OK ] Videoio_MJPEG.put_bits_no_heap_overflow (1 ms)
[----------] 1 test from Videoio_MJPEG (1 ms total)
… 124 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_gstreamer_encoder_props.fourcc_path_encodes (2 ms)
[----------] 6 tests from videoio_gstreamer_encoder_props (10 ms total)
… 66 output lines omitted here; the complete original log is linked below …
Expected: (size) > (0), actual: -1 vs 0
[  FAILED  ] videoio_ffmpeg_encoder_props.no_regression_without_properties (19 ms)
[----------] 6 tests from videoio_ffmpeg_encoder_props (87 ms total)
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
[ WARN:0@6.641] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.read_position/wmv_GSTREAMER (3 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@6.708] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.read_position/wmv_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@6.711] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.read_position/mov_GSTREAMER (4 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@6.832] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.read_position/mov_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@6.835] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.read_position/mp4_GSTREAMER (2 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@6.952] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.read_position/mp4_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@6.955] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.read_position/mpg_GSTREAMER (2 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@7.025] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.read_position/mpg_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@7.027] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.read_position/avi_GSTREAMER (2 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.141] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.read_position/avi_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.158] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.read_position/h264_GSTREAMER (17 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.160] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.read_position/h264_FFMPEG (2 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.160] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.read_position/h264_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.166] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.read_position/h265_GSTREAMER (5 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.167] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.read_position/h265_FFMPEG (1 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.167] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.read_position/h265_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.169] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mjpg.avi
[       OK ] videoio/videoio_bunny.read_position/mjpg_avi_GSTREAMER (3 ms)
… 8 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.685] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.frame_count/wmv_GSTREAMER (3 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.744] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.wmv
[       OK ] videoio/videoio_bunny.frame_count/wmv_CV_MJPEG (0 ms)
… 4 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.747] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.frame_count/mov_GSTREAMER (2 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.795] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mov
[       OK ] videoio/videoio_bunny.frame_count/mov_CV_MJPEG (1 ms)
… 4 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.798] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.frame_count/mp4_GSTREAMER (2 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.840] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mp4
[       OK ] videoio/videoio_bunny.frame_count/mp4_CV_MJPEG (0 ms)
… 4 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.842] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.frame_count/mpg_GSTREAMER (2 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.897] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mpg
[       OK ] videoio/videoio_bunny.frame_count/mpg_CV_MJPEG (1 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@8.900] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.frame_count/avi_GSTREAMER (3 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.028] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/videoio_bunny.frame_count/avi_CV_MJPEG (0 ms)
… 4 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.032] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.frame_count/h264_GSTREAMER (3 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.032] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.frame_count/h264_FFMPEG (1 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.032] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h264
[       OK ] videoio/videoio_bunny.frame_count/h264_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.036] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.frame_count/h265_GSTREAMER (4 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.037] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
SKIP test: backend FFMPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.frame_count/h265_FFMPEG (1 ms)
… 1 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.037] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
SKIP test: backend CV_MJPEG can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.h265
[       OK ] videoio/videoio_bunny.frame_count/h265_CV_MJPEG (0 ms)
… 5 output lines omitted here; the complete original log is linked below …
[ WARN:0@9.040] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.mjpg.avi
[       OK ] videoio/videoio_bunny.frame_count/mjpg_avi_GSTREAMER (2 ms)
… 130 output lines omitted here; the complete original log is linked below …
[ WARN:0@16.695] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.rymiYs.MPEG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .avi, GSTREAMER, 28dB) (0 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@16.695] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.6jHGVd.MJPG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .avi, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_avi_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@16.696] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.b18Nk9.H264.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_avi_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .avi, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_mkv_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@16.697] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.ccIU8H.MPEG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .mkv, GSTREAMER, 28dB) (0 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_mkv_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@16.697] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.EFu8cS.MJPG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .mkv, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_mkv_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@16.698] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.hrfnSi.H264.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/480p_mkv_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .mkv, GSTREAMER, 30dB) (0 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_CV_MJPEG, where GetParam() = (640x480, FOURCC(MJPG), .avi, CV_MJPEG, 30dB)
… 27 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.146] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.zIsA6K.MPEG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .avi, GSTREAMER, 28dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.147] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.FVBKAI.MJPG.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .avi, GSTREAMER, 30dB) (0 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_avi_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .avi, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.148] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.dGbuQw.H264.avi
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_avi_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .avi, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_mkv_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.150] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.oCKqtg.MPEG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .mkv, GSTREAMER, 28dB) (2 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_mkv_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.151] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.VueO3P.MJPG.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .mkv, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_mkv_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .mkv, GSTREAMER, 30dB)
… 7 output lines omitted here; the complete original log is linked below …
[ WARN:0@32.152] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/__opencv_temp.Jb3xgk.H264.mkv
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .mkv, GSTREAMER, 30dB) (1 ms)
[ RUN      ] videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_CV_MJPEG, where GetParam() = (976x768, FOURCC(MJPG), .avi, CV_MJPEG, 30dB)
… 27 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "avi", GSTREAMER) (1 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/avi_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "avi", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "avi", GSTREAMER) (1 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/avi_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "avi", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "avi", GSTREAMER) (0 ms)
[ RUN      ] videoio/Videoio_Writer.write_nothing/mkv_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "mkv", GSTREAMER)
… 4 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "mkv", GSTREAMER) (2 ms)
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
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_NONE_GSTREAMER, where GetParam() = (FOURCC(), "appsrc ! videoconvert ! video/x-raw, format=(string)I420 ! matroskamux ! filesink location=test.mkv", GSTREAMER) (1 ms)
[----------] 18 tests from videoio/Videoio_Writer (23 ms total)
… 28 output lines omitted here; the complete original log is linked below …
[ WARN:0@33.421] global cap.cpp:212 open VIDEOIO(GSTREAMER): backend is generally available but can't be used to capture by name
SKIP test: backend GSTREAMER can't open the video: /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/big_buck_bunny.avi
[       OK ] videoio/safe_capture.frames_independency/GSTREAMER (3 ms)
… 1264 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture.read/h264_FFMPEG, where GetParam() = ("h264", FFMPEG) (1 ms)
[ RUN      ] videoio/stream_capture.read/h264_CV_MJPEG, where GetParam() = ("h264", CV_MJPEG)
… 12 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture.read/h265_FFMPEG, where GetParam() = ("h265", FFMPEG) (1 ms)
[ RUN      ] videoio/stream_capture.read/h265_CV_MJPEG, where GetParam() = ("h265", CV_MJPEG)
… 26 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture_ffmpeg.raw/h264, where GetParam() = "h264" (10 ms)
[ RUN      ] videoio/stream_capture_ffmpeg.raw/h265, where GetParam() = "h265"
… 12 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/stream_capture_ffmpeg.raw/h265, where GetParam() = "h265" (6 ms)
[ RUN      ] videoio/stream_capture_ffmpeg.raw/mjpg_avi, where GetParam() = "mjpg.avi"
… 12 output lines omitted here; the complete original log is linked below …
AVFoundation could not open /tmp/opencv-fixtures/opencv-extra/testdata/highgui/video/sample_23976fps.mp4
[  FAILED  ] videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/FFMPEG, where GetParam() = FFMPEG (0 ms)
[ RUN      ] videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/BACKEND_1400, where GetParam() = UnknownVideoAPI(1400)
… 80 output lines omitted here; the complete original log is linked below …

[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_default_auto/FFMPEG, where GetParam() = FFMPEG (0 ms)
[ RUN      ] videoio/VideoCaptureAPITests.mp4_orientation_forced/FFMPEG, where GetParam() = FFMPEG
… 8 output lines omitted here; the complete original log is linked below …

[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_forced/FFMPEG, where GetParam() = FFMPEG (1 ms)
[ RUN      ] videoio/VideoCaptureAPITests.mp4_orientation_switch/FFMPEG, where GetParam() = FFMPEG
… 8 output lines omitted here; the complete original log is linked below …

[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_switch/FFMPEG, where GetParam() = FFMPEG (0 ms)
[----------] 3 tests from videoio/VideoCaptureAPITests (1 ms total)
… 187 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/videoio_gstreamer.read_check/14, where GetParam() = ("jpegenc ! image/jpeg", 640x480, 640x480, 4) (7 ms)
[ RUN      ] videoio/videoio_gstreamer.read_check/15, where GetParam() = ("video/x-raw, format=BGR", 322x242, 322x242, 4)
… 43 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mov, where GetParam() = "mov" (7 ms)
[ RUN      ] videoio/gstreamer_bunny.manual_seek/mp4, where GetParam() = "mp4"
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mp4, where GetParam() = "mp4" (8 ms)
[ RUN      ] videoio/gstreamer_bunny.manual_seek/avi, where GetParam() = "avi"
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/avi, where GetParam() = "avi" (5 ms)
[ RUN      ] videoio/gstreamer_bunny.manual_seek/mjpg_avi, where GetParam() = "mjpg.avi"
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mjpg_avi, where GetParam() = "mjpg.avi" (4 ms)
[----------] 4 tests from videoio/gstreamer_bunny (24 ms total)
… 155 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/0, where GetParam() = ("video/big_buck_bunny.h264", "avi", 125, 125, false, false) (10 ms)
[ RUN      ] videoio_encapsulate.write/1, where GetParam() = ("video/big_buck_bunny.h265", "mp4", 125, 125, false, false)
… 18 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/1, where GetParam() = ("video/big_buck_bunny.h265", "mp4", 125, 125, false, false) (10 ms)
[ RUN      ] videoio_encapsulate.write/2, where GetParam() = ("video/big_buck_bunny.wmv", "wmv", 12, 13, false, true)
… 82 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/16, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libx264.mp4", "ts", 15, 15, true, true) (11 ms)
[ RUN      ] videoio_encapsulate.write/17, where GetParam() = ("../cv/tracking/faceocc2/data/faceocc2.webm", "webm", 128, 129, false, true)
… 25 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] videoio_encapsulate.write/19, where GetParam() = ("../cv/video/768x576.avi", "avi", 15, 16, false, true) (10 ms)
[----------] 20 tests from videoio_encapsulate (1105 ms total)
… 288 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] Audio.audio/wav_1CN_GSTREAMER, where GetParam() = ("test_audio.wav", 1, 132300, 0.0001, GSTREAMER) (5 ms)
[ RUN      ] Audio.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 132522, 0.15, GSTREAMER)
… 8 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] Audio.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 132522, 0.15, GSTREAMER) (4 ms)
[----------] 2 tests from Audio (9 ms total)
… 11 output lines omitted here; the complete original log is linked below …
Expected: true
[  FAILED  ] Media.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 0.15, 64, 240, 320, 90, 132299, 30, 30, GSTREAMER) (4 ms)
[----------] 1 test from Media (4 ms total)
… 4 output lines omitted here; the complete original log is linked below …
[==========] 596 tests from 42 test cases ran. (78922 ms total)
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 51 tests from 19 test cases.
[----------] Global test environment set-up.
[----------] 1 test from multiview_calibration
[ RUN      ] multiview_calibration.accuracy
[       OK ] multiview_calibration.accuracy (291 ms)
[----------] 1 test from multiview_calibration (291 ms total)

[----------] 4 tests from MultiViewTest
[ RUN      ] MultiViewTest.OneLine
[       OK ] MultiViewTest.OneLine (996 ms)
[ RUN      ] MultiViewTest.OneLineInitialGuess
[       OK ] MultiViewTest.OneLineInitialGuess (1482 ms)
[ RUN      ] MultiViewTest.CamsToFloor
… 173 output lines omitted here; the complete original log is linked below …
Method (noise) Park:
Max rvec error: 0.0107451, Mean rvec error: 0.00343434, Std rvec error: 0.00164697
Max tvec error: 0.0572677, Mean tvec error: 0.0165802, Std tvec error: 0.00998904

Method Horaud:
Max rvec error: 1.69728e-15, Mean rvec error: 5.10215e-16, Std rvec error: 3.33577e-16
Max tvec error: 2.78257e-14, Mean tvec error: 3.05509e-15, Std tvec error: 3.68773e-15
Method (noise) Horaud:
Max rvec error: 0.0107447, Mean rvec error: 0.00343451, Std rvec error: 0.00164983
Max tvec error: 0.0572277, Mean tvec error: 0.0165813, Std tvec error: 0.0099992

Method Andreff:
Max rvec error: 1.01683e-14, Mean rvec error: 1.37783e-15, Std rvec error: 1.47546e-15
Max tvec error: 5.10084e-14, Mean tvec error: 5.25129e-15, Std tvec error: 6.45321e-15
Method (noise) Andreff:
Max rvec error: 0.00613841, Mean rvec error: 0.00277172, Std rvec error: 0.00119752
Max tvec error: 0.0546187, Mean tvec error: 0.0186135, Std tvec error: 0.00957502

Method Daniilidis:
Max rvec error: 2.9894e-15, Mean rvec error: 1.08652e-15, Std rvec error: 5.41631e-16
Max tvec error: 8.8261e-15, Mean tvec error: 2.76171e-15, Std tvec error: 1.53207e-15
Method (noise) Daniilidis:
Max rvec error: 0.00513476, Mean rvec error: 0.00239134, Std rvec error: 0.00100505
Max tvec error: 0.0351865, Mean tvec error: 0.0121831, Std tvec error: 0.00647153
[       OK ] Calib3d_CalibrateHandEye.regression_eye_to_hand (1096 ms)
[ RUN      ] Calib3d_CalibrateHandEye.regression_17986
[       OK ] Calib3d_CalibrateHandEye.regression_17986 (406 ms)
[ RUN      ] Calib3d_CalibrateHandEye.regression_24871
[       OK ] Calib3d_CalibrateHandEye.regression_24871 (1 ms)
[----------] 4 tests from Calib3d_CalibrateHandEye (2591 ms total)

[----------] 1 test from Calib3d_CalibrateRobotWorldHandEye
[ RUN      ] Calib3d_CalibrateRobotWorldHandEye.regression
[       OK ] Calib3d_CalibrateRobotWorldHandEye.regression (10 ms)
[----------] 1 test from Calib3d_CalibrateRobotWorldHandEye (10 ms total)

[----------] 3 tests from Fisheye/FisheyeExtrinsicRefinementScaleTest
[ RUN      ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/0, where GetParam() = 1
[       OK ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/0 (3 ms)
[ RUN      ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/1, where GetParam() = 1e-07
[       OK ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/1 (3 ms)
[ RUN      ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/2, where GetParam() = 2.22507e-308
[       OK ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/2 (2 ms)
[----------] 3 tests from Fisheye/FisheyeExtrinsicRefinementScaleTest (8 ms total)

[----------] Global test environment tear-down
[==========] 51 tests from 19 test cases ran. (75177 ms total)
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 25735 tests from 383 test cases.
[----------] Global test environment set-up.
[----------] 3 tests from Core_TLS
[ RUN      ] Core_TLS.HandleThreadTermination
[       OK ] Core_TLS.HandleThreadTermination (1 ms)
[ RUN      ] Core_TLS.AccumulatorHoldData_detachData
[       OK ] Core_TLS.AccumulatorHoldData_detachData (1 ms)
[ RUN      ] Core_TLS.AccumulatorHoldData_gather
[       OK ] Core_TLS.AccumulatorHoldData_gather (1 ms)
[----------] 3 tests from Core_TLS (3 ms total)

[----------] 18 tests from CommandLineParser
[ RUN      ] CommandLineParser.testFailure
… 1946 output lines omitted here; the complete original log is linked below …
test_loadstore_fp16_f32 ...
SKIP: CV_SIMD_FP16 || CV_SIMD_SCALABLE_FP16 is not available
[       OK ] hal_intrin128.float16x8_FP16 (0 ms)
… 65 output lines omitted here; the complete original log is linked below …
test_loadstore_fp16_f32 ...
SKIP: CV_SIMD_FP16 || CV_SIMD_SCALABLE_FP16 is not available
[       OK ] hal_intrin256.float16x16_FP16 (0 ms)
… 35 output lines omitted here; the complete original log is linked below …
test_loadstore_fp16_f32 ...
SKIP: CV_SIMD_FP16 || CV_SIMD_SCALABLE_FP16 is not available
[       OK ] hal_intrin512.float16x32_FP16 (0 ms)
… 50998 output lines omitted here; the complete original log is linked below …
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/0, where GetParam() = (CV_16BF)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/0 (0 ms)
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/1, where GetParam() = (CV_Bool)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/1 (0 ms)
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/2, where GetParam() = (CV_8F_E4M3FN)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/2 (0 ms)
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/3, where GetParam() = (CV_8F_E4M3FNUZ)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/3 (1 ms)
[----------] 4 tests from OCL_Arithm/BitwiseNoOclType (1 ms total)

[----------] 12 tests from OCL_Arithm/CompareScalarNewIntDepths
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/0, where GetParam() = (CV_32U, 2.5)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/0 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/1, where GetParam() = (CV_32U, -1)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/1 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/2, where GetParam() = (CV_32U, 1e+12)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/2 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/3, where GetParam() = (CV_32U, 3)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/3 (0 ms)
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
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/9 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/10, where GetParam() = (CV_64S, 1e+12)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/10 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/11, where GetParam() = (CV_64S, 3)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/11 (0 ms)
[----------] 12 tests from OCL_Arithm/CompareScalarNewIntDepths (1 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 123 tests skipped
[ SKIPSTAT ] TAG='mem_6gb' skip 2 tests
[ SKIPSTAT ] TAG='verylong' skip 2 tests
[ SKIPSTAT ] TAG='skip_bigdata' skip 1 tests
[ SKIPSTAT ] TAG='skip_other' skip 118 tests
[==========] 25735 tests from 383 test cases ran. (245029 ms total)
[  PASSED  ] 25735 tests.

  YOU HAVE 14 DISABLED TESTS
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/opencv_test_dnn — Passed (exit 0)</summary>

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

Exit: 0.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong', 'dnn_skip_opencv_backend', 'dnn_skip_cpu', 'dnn_skip_cpu_fp16', 'dnn_skip_ocl', 'dnn_skip_ocl_fp16', 'dnn_skip_onnx_conformance', 'dnn_skip_parser'
[==========] Running 5642 tests from 176 test cases.
[----------] Global test environment set-up.
[----------] 17 tests from Tokenizer_BPE
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT2_Tokens
[       OK ] Tokenizer_BPE.Tokenizer_GPT2_Tokens (230 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_LoadFromDirectory
[       OK ] Tokenizer_BPE.Tokenizer_LoadFromDirectory (262 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT4
[       OK ] Tokenizer_BPE.Tokenizer_GPT4 (403 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT4_WhitespaceSplit
[       OK ] Tokenizer_BPE.Tokenizer_GPT4_WhitespaceSplit (339 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT2
31373 995 
… 16069 output lines omitted here; the complete original log is linked below …
[ RUN      ] Layer_Test_Backends/Eltwise.Accuracy/58, where GetParam() = ([2, 8, 6], "min", 3, false, OCV/CPU)
[       OK ] Layer_Test_Backends/Eltwise.Accuracy/58 (0 ms)
[ RUN      ] Layer_Test_Backends/Eltwise.Accuracy/59, where GetParam() = ([2, 8, 6], "min", 3, true, OCV/CPU)
[       OK ] Layer_Test_Backends/Eltwise.Accuracy/59 (0 ms)
[----------] 60 tests from Layer_Test_Backends/Eltwise (7 ms total)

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
[       OK ] Layer_AttentionWorkspace.memoryPlan/5 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/6, where GetParam() = (true, true, false)
[       OK ] Layer_AttentionWorkspace.memoryPlan/6 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/7, where GetParam() = (true, true, true)
[       OK ] Layer_AttentionWorkspace.memoryPlan/7 (0 ms)
[----------] 8 tests from Layer_AttentionWorkspace (0 ms total)

[----------] 2 tests from Layer_AttentionWorkspaceShapes
[ RUN      ] Layer_AttentionWorkspaceShapes.changingInputShape/0, where GetParam() = false
[       OK ] Layer_AttentionWorkspaceShapes.changingInputShape/0 (1 ms)
[ RUN      ] Layer_AttentionWorkspaceShapes.changingInputShape/1, where GetParam() = true
[       OK ] Layer_AttentionWorkspaceShapes.changingInputShape/1 (1 ms)
[----------] 2 tests from Layer_AttentionWorkspaceShapes (2 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 522 tests skipped
[ SKIPSTAT ] TAG='verylong' skip 1 tests
[ SKIPSTAT ] TAG='dnn_skip_onnx_conformance' skip 6 tests (163 times in extra skip list)
[ SKIPSTAT ] TAG='dnn_skip_parser' skip 163 tests
[ SKIPSTAT ] TAG='skip_other' skip 352 tests
[==========] 5642 tests from 176 test cases ran. (36452 ms total)
[  PASSED  ] 5642 tests.

  YOU HAVE 1 DISABLED TEST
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 164 tests from 59 test cases.
[----------] Global test environment set-up.
[----------] 7 tests from Features2d_XFeat
[ RUN      ] Features2d_XFeat.regression_box
[ WARN:0@0.051] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.regression_box (153 ms)
[ RUN      ] Features2d_XFeat.regression_box_in_scene
[ WARN:0@0.182] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.regression_box_in_scene (82 ms)
[ RUN      ] Features2d_XFeat.Basic
[ WARN:0@0.264] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.Basic (79 ms)
[ RUN      ] Features2d_XFeat.ParametersAndMask
… 654 output lines omitted here; the complete original log is linked below …
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/8, where GetParam() = (4, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/8 (2 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/9, where GetParam() = (4, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/9 (2 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/10, where GetParam() = (4, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/10 (3 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/11, where GetParam() = (4, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/11 (6 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/12, where GetParam() = (4, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/12 (5 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/13, where GetParam() = (4, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/13 (8 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/0, where GetParam() = (2, 57)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/0 (4 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/1, where GetParam() = (2, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/1 (6 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/2, where GetParam() = (2, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/2 (8 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/3, where GetParam() = (2, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/3 (14 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/4, where GetParam() = (2, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/4 (21 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/5, where GetParam() = (2, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/5 (30 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/6, where GetParam() = (2, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/6 (34 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/7, where GetParam() = (4, 57)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/7 (2 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/8, where GetParam() = (4, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/8 (1 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/9, where GetParam() = (4, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/9 (2 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/10, where GetParam() = (4, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/10 (3 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/11, where GetParam() = (4, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/11 (3 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/12, where GetParam() = (4, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/12 (6 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/13, where GetParam() = (4, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/13 (6 ms)
[----------] 42 tests from OCL_Matcher/BruteForceMatcher (416 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 15 tests skipped
[ SKIPSTAT ] TAG='skip_bigdata' skip 1 tests
[ SKIPSTAT ] TAG='skip_other' skip 14 tests
[==========] 164 tests from 59 test cases ran. (62209 ms total)
[  PASSED  ] 164 tests.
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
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
[       OK ] Flann_KMeansIndex.load_more_trees_than_default (1 ms)
[ RUN      ] Flann_KMeansIndex.load_rejects_bad_branching_and_trees
[       OK ] Flann_KMeansIndex.load_rejects_bad_branching_and_trees (0 ms)
[ RUN      ] Flann_KMeansIndex.destroy_after_truncated_load
[       OK ] Flann_KMeansIndex.destroy_after_truncated_load (406 ms)
[----------] 3 tests from Flann_KMeansIndex (408 ms total)

[----------] 3 tests from Flann_Heap
[ RUN      ] Flann_Heap.popMin_returns_sorted
[       OK ] Flann_Heap.popMin_returns_sorted (0 ms)
[ RUN      ] Flann_Heap.insert_respects_capacity
[       OK ] Flann_Heap.insert_respects_capacity (0 ms)
[ RUN      ] Flann_Heap.getPooledInstance_concurrent_usage
[       OK ] Flann_Heap.getPooledInstance_concurrent_usage (2 ms)
[----------] 3 tests from Flann_Heap (2 ms total)

[----------] Global test environment tear-down
[==========] 11 tests from 5 test cases ran. (414 ms total)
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 331 tests from 108 test cases.
[----------] Global test environment set-up.
[----------] 1 test from usac_Homography
[ RUN      ] usac_Homography.accuracy
[       OK ] usac_Homography.accuracy (213 ms)
[----------] 1 test from usac_Homography (213 ms total)

[----------] 2 tests from usac_Fundamental
[ RUN      ] usac_Fundamental.accuracy
[       OK ] usac_Fundamental.accuracy (1181 ms)
[ RUN      ] usac_Fundamental.regression_19639
[       OK ] usac_Fundamental.regression_19639 (1 ms)
[----------] 2 tests from usac_Fundamental (1182 ms total)
… 1257 output lines omitted here; the complete original log is linked below …
[ RUN      ] Imgproc_BoundingRect_Types.alignment/1, where GetParam() = 5
[       OK ] Imgproc_BoundingRect_Types.alignment/1 (0 ms)
[----------] 4 tests from Imgproc_BoundingRect_Types (87 ms total)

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
[       OK ] Calib3d/EstimateAffinePartial2D.test2Points/0 (2 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.test2Points/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffinePartial2D.test2Points/1 (2 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testNPoints/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffinePartial2D.testNPoints/0 (40 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testNPoints/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffinePartial2D.testNPoints/1 (34 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testConversion/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffinePartial2D.testConversion/0 (0 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testConversion/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffinePartial2D.testConversion/1 (0 ms)
[----------] 6 tests from Calib3d/EstimateAffinePartial2D (78 ms total)

[----------] 6 tests from Calib3d/EstimateAffine2D
[ RUN      ] Calib3d/EstimateAffine2D.test3Points/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffine2D.test3Points/0 (2 ms)
[ RUN      ] Calib3d/EstimateAffine2D.test3Points/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffine2D.test3Points/1 (2 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testNPoints/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffine2D.testNPoints/0 (44 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testNPoints/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffine2D.testNPoints/1 (45 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testConversion/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffine2D.testConversion/0 (0 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testConversion/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffine2D.testConversion/1 (0 ms)
[----------] 6 tests from Calib3d/EstimateAffine2D (93 ms total)

[----------] Global test environment tear-down
[==========] 331 tests from 108 test cases ran. (35587 ms total)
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 7 tests from 3 test cases.
[----------] Global test environment set-up.
[----------] 1 test from OpenGL_Buffer
[ RUN      ] OpenGL_Buffer.resize_keeps_id

(process:182): Gtk-WARNING **: 17:29:10.602: Locale not supported by C library.
	Using the fallback 'C' locale.
[     SKIP ] OpenGL/display not available
[       OK ] OpenGL_Buffer.resize_keeps_id (70 ms)
[----------] 1 test from OpenGL_Buffer (70 ms total)

[----------] 1 test from OpenGL_Shader
[ RUN      ] OpenGL_Shader.compile_and_type
[     SKIP ] OpenGL/display not available
[       OK ] OpenGL_Shader.compile_and_type (1 ms)
[----------] 1 test from OpenGL_Shader (1 ms total)

[----------] 5 tests from Highgui_GUI
[ RUN      ] Highgui_GUI.regression
[       OK ] Highgui_GUI.regression (7508 ms)
[ RUN      ] Highgui_GUI.trackbar_unsafe
[ WARN:0@7.587] global window.cpp:679 createTrackbar UI/Trackbar(trackbar@trackbar_test_window): Using 'value' pointer is unsafe and deprecated. Use NULL as value pointer. To fetch trackbar value setup callback.
[       OK ] Highgui_GUI.trackbar_unsafe (6 ms)
[ RUN      ] Highgui_GUI.trackbar
[       OK ] Highgui_GUI.trackbar (7 ms)
[ RUN      ] Highgui_GUI.small_width_image
[       OK ] Highgui_GUI.small_width_image (14 ms)
[ RUN      ] Highgui_GUI.currentUIFramework
UI framework: "GTK3"
[       OK ] Highgui_GUI.currentUIFramework (0 ms)
[----------] 5 tests from Highgui_GUI (7535 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 2 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 2 tests
[==========] 7 tests from 3 test cases ran. (7607 ms total)
[  PASSED  ] 7 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/opencv_test_imgproc — Passed (exit 0)</summary>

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

Exit: 0.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 12380 tests from 211 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Imgproc_Watershed
[ RUN      ] Imgproc_Watershed.regression
[       OK ] Imgproc_Watershed.regression (489 ms)
[----------] 1 test from Imgproc_Watershed (489 ms total)

[----------] 1 test from BigData_Imgproc_Threshold
[ RUN      ] BigData_Imgproc_Threshold.huge
[     SKIP ] BigData tests are disabled
[       OK ] BigData_Imgproc_Threshold.huge (0 ms)
[----------] 1 test from BigData_Imgproc_Threshold (0 ms total)

… 25364 output lines omitted here; the complete original log is linked below …
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/38 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/39, where GetParam() = ((CV_16U, CV_64F), Channels(4), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/39 (1 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/40, where GetParam() = ((CV_32F, CV_64F), Channels(1), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/40 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/41, where GetParam() = ((CV_32F, CV_64F), Channels(1), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/41 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/42, where GetParam() = ((CV_32F, CV_64F), Channels(2), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/42 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/43, where GetParam() = ((CV_32F, CV_64F), Channels(2), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/43 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/44, where GetParam() = ((CV_32F, CV_64F), Channels(3), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/44 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/45, where GetParam() = ((CV_32F, CV_64F), Channels(3), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/45 (1 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/46, where GetParam() = ((CV_32F, CV_64F), Channels(4), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/46 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/47, where GetParam() = ((CV_32F, CV_64F), Channels(4), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/47 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/48, where GetParam() = ((CV_64F, CV_64F), Channels(1), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/48 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/49, where GetParam() = ((CV_64F, CV_64F), Channels(1), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/49 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/50, where GetParam() = ((CV_64F, CV_64F), Channels(2), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/50 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/51, where GetParam() = ((CV_64F, CV_64F), Channels(2), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/51 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/52, where GetParam() = ((CV_64F, CV_64F), Channels(3), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/52 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/53, where GetParam() = ((CV_64F, CV_64F), Channels(3), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/53 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/54, where GetParam() = ((CV_64F, CV_64F), Channels(4), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/54 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/55, where GetParam() = ((CV_64F, CV_64F), Channels(4), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/55 (1 ms)
[----------] 112 tests from OCL_ImgProc/AccumulateWeighted (13 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 18 tests skipped
[ SKIPSTAT ] TAG='mem_6gb' skip 1 tests
[ SKIPSTAT ] TAG='verylong' skip 1 tests
[ SKIPSTAT ] TAG='skip_bigdata' skip 5 tests
[ SKIPSTAT ] TAG='skip_other' skip 11 tests
[==========] 12380 tests from 211 test cases ran. (89774 ms total)
[  PASSED  ] 12380 tests.

  YOU HAVE 3 DISABLED TESTS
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 230 tests from 77 test cases.
[----------] Global test environment set-up.
[----------] 3 tests from Objdetect_QRCode_Encode_Decode
[ RUN      ] Objdetect_QRCode_Encode_Decode.regression
[       OK ] Objdetect_QRCode_Encode_Decode.regression (1149 ms)
[ RUN      ] Objdetect_QRCode_Encode_Decode.regression_issue22029
[       OK ] Objdetect_QRCode_Encode_Decode.regression_issue22029 (12443 ms)
[ RUN      ] Objdetect_QRCode_Encode_Decode.auto_version_pick
[       OK ] Objdetect_QRCode_Encode_Decode.auto_version_pick (122 ms)
[----------] 3 tests from Objdetect_QRCode_Encode_Decode (13714 ms total)

[----------] 1 test from Objdetect_QRCode_Encode_Kanji
[ RUN      ] Objdetect_QRCode_Encode_Kanji.regression
… 712 output lines omitted here; the complete original log is linked below …
[----------] 4 tests from BarcodeDetector_main
[ RUN      ] BarcodeDetector_main.interface/0, where GetParam() = "multiple/4_barcodes.jpg"
[       OK ] BarcodeDetector_main.interface/0 (76 ms)
[ RUN      ] BarcodeDetector_main.interface/1, where GetParam() = "single/book.jpg"
[       OK ] BarcodeDetector_main.interface/1 (25 ms)
[ RUN      ] BarcodeDetector_main.interface/2, where GetParam() = "single/bottle_1.jpg"
[       OK ] BarcodeDetector_main.interface/2 (32 ms)
[ RUN      ] BarcodeDetector_main.interface/3, where GetParam() = "single/bottle_2.jpg"
[       OK ] BarcodeDetector_main.interface/3 (32 ms)
[----------] 4 tests from BarcodeDetector_main (166 ms total)

[----------] 9 tests from BarcodeDetector_parameters_tune
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/0, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/0 (39 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/1, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 1024)
[       OK ] BarcodeDetector_parameters_tune.accuracy/1 (33 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/2, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 2048)
[       OK ] BarcodeDetector_parameters_tune.accuracy/2 (35 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/3, where GetParam() = (128, 0.01, 0.03, 0.06, 0.08, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/3 (35 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/4, where GetParam() = (64, 0.01, 0.03, 0.06, 0.08, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/4 (33 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/5, where GetParam() = (128, 1e-07, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/5 (34 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/6, where GetParam() = (128, 1e-07, 0.0001, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/6 (35 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/7, where GetParam() = (128, 1e-07, 0.1, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/7 (34 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/8, where GetParam() = (512, 0.1, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/8 (34 ms)
[----------] 9 tests from BarcodeDetector_parameters_tune (313 ms total)

[----------] 4 tests from CV_ArucoDetectMarkers/ArucoThreading
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/0, where GetParam() = 0
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/0 (2 ms)
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/1, where GetParam() = 1
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/1 (1 ms)
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/2, where GetParam() = 2
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/2 (1 ms)
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/3, where GetParam() = 3
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/3 (1 ms)
[----------] 4 tests from CV_ArucoDetectMarkers/ArucoThreading (5 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 4 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 4 tests
[==========] 230 tests from 77 test cases ran. (32721 ms total)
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 109 tests from 37 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Photo_NPR_EdgePreserveSmoothing_RecursiveFilter
[ RUN      ] Photo_NPR_EdgePreserveSmoothing_RecursiveFilter.regression
[       OK ] Photo_NPR_EdgePreserveSmoothing_RecursiveFilter.regression (143 ms)
[----------] 1 test from Photo_NPR_EdgePreserveSmoothing_RecursiveFilter (143 ms total)

[----------] 2 tests from Photo_NPR_EdgePreserveSmoothing_NormConvFilter
[ RUN      ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.regression
[       OK ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.regression (360 ms)
[ RUN      ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.degenerate_dimension_29614
[       OK ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.degenerate_dimension_29614 (0 ms)
[----------] 2 tests from Photo_NPR_EdgePreserveSmoothing_NormConvFilter (360 ms total)
… 286 output lines omitted here; the complete original log is linked below …
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/0, where GetParam() = (Channels(1), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/0 (413 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/1, where GetParam() = (Channels(1), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/1 (412 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/2, where GetParam() = (Channels(1), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/2 (514 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/3, where GetParam() = (Channels(1), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/3 (517 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/4, where GetParam() = (Channels(2), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/4 (451 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/5, where GetParam() = (Channels(2), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/5 (457 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/6, where GetParam() = (Channels(2), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/6 (737 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/7, where GetParam() = (Channels(2), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/7 (734 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/8, where GetParam() = (Channels(3), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/8 (972 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/9, where GetParam() = (Channels(3), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/9 (980 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/10, where GetParam() = (Channels(3), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/10 (998 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/11, where GetParam() = (Channels(3), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/11 (1007 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/12, where GetParam() = (Channels(4), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/12 (1326 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/13, where GetParam() = (Channels(4), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/13 (1312 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/14, where GetParam() = (Channels(4), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/14 (1317 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/15, where GetParam() = (Channels(4), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/15 (1314 ms)
[----------] 16 tests from OCL_Photo/FastNlMeansDenoising_hsep (13464 ms total)

[----------] 4 tests from OCL_Photo/FastNlMeansDenoisingColored
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/0, where GetParam() = (Channels(3), 4, false, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/0 (7 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/1, where GetParam() = (Channels(3), 4, true, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/1 (7 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/2, where GetParam() = (Channels(4), 4, false, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/2 (8 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/3, where GetParam() = (Channels(4), 4, true, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/3 (7 ms)
[----------] 4 tests from OCL_Photo/FastNlMeansDenoisingColored (29 ms total)

[----------] Global test environment tear-down
[==========] 109 tests from 37 test cases ran. (39651 ms total)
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 675 tests from 33 test cases.
[----------] Global test environment set-up.
[----------] 4 tests from Viz3D
[ RUN      ] Viz3D.grid_tick_step
[       OK ] Viz3D.grid_tick_step (1 ms)
[ RUN      ] Viz3D.render_scene_smoke
[     SKIP ] viz3d/OpenGL not available (no GL context)
[       OK ] Viz3D.render_scene_smoke (2 ms)
[ RUN      ] Viz3D.render_splats_smoke
[     SKIP ] viz3d/OpenGL not available (no GL context)
[       OK ] Viz3D.render_splats_smoke (0 ms)
[ RUN      ] Viz3D.render_single_splat
[     SKIP ] viz3d/OpenGL not available (no GL context)
… 1556 output lines omitted here; the complete original log is linked below …
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/19 (103 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/20, where GetParam() = (5, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/20 (39 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/21, where GetParam() = (5, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/21 (40 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/22, where GetParam() = (5, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/22 (104 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/23, where GetParam() = (5, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/23 (104 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/24, where GetParam() = (6, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/24 (38 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/25, where GetParam() = (6, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/25 (42 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/26, where GetParam() = (6, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/26 (104 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/27, where GetParam() = (6, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/27 (105 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/28, where GetParam() = (7, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/28 (42 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/29, where GetParam() = (7, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/29 (39 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/30, where GetParam() = (7, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/30 (105 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/31, where GetParam() = (7, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/31 (120 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/32, where GetParam() = (8, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/32 (40 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/33, where GetParam() = (8, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/33 (38 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/34, where GetParam() = (8, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/34 (104 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/35, where GetParam() = (8, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/35 (105 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/36, where GetParam() = (9, false, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/36 (37 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/37, where GetParam() = (9, false, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/37 (40 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/38, where GetParam() = (9, true, 1)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/38 (106 ms)
[ RUN      ] RGBD_Plane/RgbdPlaneGenerate.compute/39, where GetParam() = (9, true, 3)
[       OK ] RGBD_Plane/RgbdPlaneGenerate.compute/39 (101 ms)
[----------] 40 tests from RGBD_Plane/RgbdPlaneGenerate (2896 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 143 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 143 tests
[==========] 675 tests from 33 test cases ran. (116575 ms total)
[  PASSED  ] 675 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/bin/opencv_test_stereo — Passed (exit 0)</summary>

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

Exit: 0.

**Output:**

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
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
… 71 output lines omitted here; the complete original log is linked below …
[       OK ] StereoGeometry.regression_23305 (0 ms)
[----------] 4 tests from StereoGeometry (3 ms total)

[----------] 1 test from fisheyeTest
[ RUN      ] fisheyeTest.stereoRectify
[       OK ] fisheyeTest.stereoRectify (0 ms)
[----------] 1 test from fisheyeTest (0 ms total)

[----------] 4 tests from Calib3d_StereoBM_BufferBM
[ RUN      ] Calib3d_StereoBM_BufferBM.memAllocsTest/0, where GetParam() = (0, (30, 19))
[       OK ] Calib3d_StereoBM_BufferBM.memAllocsTest/0 (15 ms)
[ RUN      ] Calib3d_StereoBM_BufferBM.memAllocsTest/1, where GetParam() = (0, (32, 23))
[       OK ] Calib3d_StereoBM_BufferBM.memAllocsTest/1 (10 ms)
[ RUN      ] Calib3d_StereoBM_BufferBM.memAllocsTest/2, where GetParam() = (1, (30, 19))
[       OK ] Calib3d_StereoBM_BufferBM.memAllocsTest/2 (11 ms)
[ RUN      ] Calib3d_StereoBM_BufferBM.memAllocsTest/3, where GetParam() = (1, (32, 23))
[       OK ] Calib3d_StereoBM_BufferBM.memAllocsTest/3 (10 ms)
[----------] 4 tests from Calib3d_StereoBM_BufferBM (46 ms total)

[----------] 4 tests from Calib3d_ValidateDisparity
[ RUN      ] Calib3d_ValidateDisparity.out_of_range_disparity/0, where GetParam() = (3, false)
[       OK ] Calib3d_ValidateDisparity.out_of_range_disparity/0 (0 ms)
[ RUN      ] Calib3d_ValidateDisparity.out_of_range_disparity/1, where GetParam() = (3, true)
[       OK ] Calib3d_ValidateDisparity.out_of_range_disparity/1 (1 ms)
[ RUN      ] Calib3d_ValidateDisparity.out_of_range_disparity/2, where GetParam() = (4, false)
[       OK ] Calib3d_ValidateDisparity.out_of_range_disparity/2 (0 ms)
[ RUN      ] Calib3d_ValidateDisparity.out_of_range_disparity/3, where GetParam() = (4, true)
[       OK ] Calib3d_ValidateDisparity.out_of_range_disparity/3 (0 ms)
[----------] 4 tests from Calib3d_ValidateDisparity (1 ms total)

[----------] 6 tests from OCL_StereoMatcher/StereoBMFixture
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/0, where GetParam() = (32, 11)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/0 (33 ms)
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/1, where GetParam() = (32, 21)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/1 (31 ms)
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/2, where GetParam() = (64, 11)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/2 (31 ms)
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/3, where GetParam() = (64, 21)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/3 (30 ms)
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/4, where GetParam() = (128, 11)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/4 (35 ms)
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/5, where GetParam() = (128, 21)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/5 (43 ms)
[----------] 6 tests from OCL_StereoMatcher/StereoBMFixture (204 ms total)

[----------] Global test environment tear-down
[==========] 24 tests from 9 test cases ran. (3769 ms total)
[  PASSED  ] 24 tests.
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 22 tests from 11 test cases.
[----------] Global test environment set-up.
[----------] 1 test from WaveCorrection
[ RUN      ] WaveCorrection.AutoWaveCorrection
[       OK ] WaveCorrection.AutoWaveCorrection (408 ms)
[----------] 1 test from WaveCorrection (408 ms total)

[----------] 1 test from ImageStitcher
[ RUN      ] ImageStitcher.setTransform
[       OK ] ImageStitcher.setTransform (776 ms)
[----------] 1 test from ImageStitcher (776 ms total)

[----------] 12 tests from ReprojectionTest
… 21 output lines omitted here; the complete original log is linked below …
[       OK ] ReprojectionTest.MercatorWarper (0 ms)
[ RUN      ] ReprojectionTest.TransverseMercatorWarper
[       OK ] ReprojectionTest.TransverseMercatorWarper (0 ms)
[----------] 12 tests from ReprojectionTest (2 ms total)

[----------] 1 test from ParallelFeaturesFinder
[ RUN      ] ParallelFeaturesFinder.IsSameWithSerial
[       OK ] ParallelFeaturesFinder.IsSameWithSerial (552 ms)
[----------] 1 test from ParallelFeaturesFinder (552 ms total)

[----------] 1 test from RangeMatcher
[ RUN      ] RangeMatcher.MatchesRangeOnly
[       OK ] RangeMatcher.MatchesRangeOnly (77 ms)
[----------] 1 test from RangeMatcher (77 ms total)

[----------] 1 test from ExposureCompensate
[ RUN      ] ExposureCompensate.SimilarityThreshold
[       OK ] ExposureCompensate.SimilarityThreshold (1237 ms)
[----------] 1 test from ExposureCompensate (1237 ms total)

[----------] 1 test from MultiBandBlender
[ RUN      ] MultiBandBlender.CanBlendTwoImages
[       OK ] MultiBandBlender.CanBlendTwoImages (33 ms)
[----------] 1 test from MultiBandBlender (34 ms total)

[----------] 1 test from OCL_SphericalWarperTest
[ RUN      ] OCL_SphericalWarperTest.Mat
[       OK ] OCL_SphericalWarperTest.Mat (0 ms)
[----------] 1 test from OCL_SphericalWarperTest (0 ms total)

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
[       OK ] OCL_AffineWarperTest.Mat (0 ms)
[----------] 1 test from OCL_AffineWarperTest (0 ms total)

[----------] Global test environment tear-down
[==========] 22 tests from 11 test cases ran. (3086 ms total)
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
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 167 tests from 29 test cases.
[----------] Global test environment set-up.
[----------] 1 test from DaSiamRPN
[ RUN      ] DaSiamRPN.accuracy
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/dasiamrpn_model.onnx
[       OK ] DaSiamRPN.accuracy (2 ms)
[----------] 1 test from DaSiamRPN (2 ms total)

[----------] 2 tests from NanoTrack
[ RUN      ] NanoTrack.accuracy_NanoTrack_V1
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/nanotrack_backbone_sim.onnx
[       OK ] NanoTrack.accuracy_NanoTrack_V1 (0 ms)
[ RUN      ] NanoTrack.accuracy_NanoTrack_V2
… 529 output lines omitted here; the complete original log is linked below …
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_Update.Accuracy/7 (5 ms)
[----------] 8 tests from OCL_OCL_Video/Mog2_Update (235 ms total)

[----------] 4 tests from OCL_OCL_Video/Mog2_getBackgroundImage
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/0, where GetParam() = (DetectShadow(true), UseFloat(false))
[ERROR:0@59.263] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.263] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.267] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.267] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin8 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.268] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.268] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/0 (7 ms)
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/1, where GetParam() = (DetectShadow(true), UseFloat(true))
[ERROR:0@59.269] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.269] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.272] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.273] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin9 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.273] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.274] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/1 (6 ms)
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/2, where GetParam() = (DetectShadow(false), UseFloat(false))
[ERROR:0@59.275] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.275] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.277] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.277] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin10 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.278] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.279] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/2 (5 ms)
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/3, where GetParam() = (DetectShadow(false), UseFloat(true))
[ERROR:0@59.282] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.282] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.287] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.287] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin11 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.288] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.288] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/3 (9 ms)
[----------] 4 tests from OCL_OCL_Video/Mog2_getBackgroundImage (28 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 15 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 15 tests
[==========] 167 tests from 29 test cases ran. (59284 ms total)
[  PASSED  ] 167 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

