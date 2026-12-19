# gimp — x86_64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 4 | 4 | 0 |
| Failed | 3 | 3 | 0 |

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gimp-3.2.0-2.2.nor.it20261201off.x86_64.rpm xorg-server-xvfb
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |   1.1 MiB/s |  23.8 MiB |  00m22s
Repositories loaded.
Package                       Arch   Version                                  Repository        Size
Installing:
 gimp                         x86_64 0:3.2.0-2.2.nor.it20261201off            @commandline 112.9 MiB
 xorg-server-xvfb             x86_64 0:21.1.21-5.7.or                         Base           1.9 MiB
Installing dependencies:
 alsa-lib                     x86_64 0:1.2.15.3-9.20.or                       Base           1.5 MiB
 appstream                    x86_64 0:1.2.3-11.2.or                          Base           1.9 MiB
 at-spi2-core                 x86_64 0:2.58.2-5.18.or                         Base           1.0 MiB
 audit                        x86_64 0:4.2.1-9.3.or                           Base           1.0 MiB
 authselect                   x86_64 0:1.6.1-13.12.or                         Base         226.4 KiB
 avahi                        x86_64 0:0.9~rc5-9.3.or                         Base           1.4 MiB
 babl                         x86_64 0:0.1.128-4.1.or                         Base           2.3 MiB
 boost                        x86_64 0:1.89.0-5.117.or                        Base          14.5 MiB
 brotli                       x86_64 0:1.2.1-13.3.or                          Base         915.7 KiB
 cairo                        x86_64 0:1.18.6-5.1.or                          Base           1.8 MiB
 cairo-gobject                x86_64 0:1.18.6-5.1.or                          Base          41.9 KiB
 cmake-filesystem             x86_64 0:4.4.5-19.4.or                          Base           0.0   B
 color-rpm-macros             noarch 0:1-2.27.or                              Base         151.0   B
 colord                       x86_64 0:1.4.8-10.23.or                         Base           2.5 MiB
 cracklib                     x86_64 0:2.10.3-5.3.or                          Base           9.0 MiB
 cups                         x86_64 0:2.4.20-17.3.or                         Base          13.2 MiB
… 505 output lines omitted here; the complete original log is linked below …
[130/167] Installing krb5-0:1.22.3-17.2 100% |  25.5 MiB/s |  21.8 MiB |  00m01s
[131/167] Installing qt6-qtbase-0:6.12. 100% |  56.8 MiB/s |  13.5 MiB |  00m00s
[132/167] Installing libtirpc-0:1.3.7-4 100% |   7.5 MiB/s | 192.4 KiB |  00m00s
[133/167] Installing libsoup-0:3.7.1-9. 100% |  43.4 MiB/s | 889.0 KiB |  00m00s
[134/167] Installing tinysparql-0:3.10. 100% |  39.4 MiB/s |   3.2 MiB |  00m00s
[135/167] Installing highway-0:1.4.0-5. 100% | 127.2 MiB/s |   4.7 MiB |  00m00s
[136/167] Installing libjxl-0:0.11.2-5. 100% | 104.6 MiB/s |  27.5 MiB |  00m00s
[137/167] Installing graphite2-0:1.3.15 100% |   5.5 MiB/s | 191.7 KiB |  00m00s
[138/167] Installing libepoxy-0:1.5.10- 100% |  51.0 MiB/s |   1.1 MiB |  00m00s
[139/167] Installing poppler-data-0:0.4 100% |  85.1 MiB/s |  12.4 MiB |  00m00s
[140/167] Installing libpaper-0:2.2.6-3 100% |   6.1 MiB/s | 124.6 KiB |  00m00s
[141/167] Installing lzo-0:2.10-4.4.or. 100% |  11.9 MiB/s | 230.9 KiB |  00m00s
[142/167] Installing cairo-0:1.18.6-5.1 100% |  82.0 MiB/s |   1.8 MiB |  00m00s
[143/167] Installing harfbuzz-0:15.1.0- 100% |  57.5 MiB/s |   4.0 MiB |  00m00s
[144/167] Installing pango-0:1.58.2-8.1 100% |  21.8 MiB/s |   1.0 MiB |  00m00s
[145/167] Installing cairo-gobject-0:1. 100% | 359.5 KiB/s |  42.8 KiB |  00m00s
>>> Running %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Finished %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Scriptlet output:
>>> Creating group 'avahi' with GID 70.
>>> Creating user 'avahi' (Avahi mDNS/DNS-SD Stack) with UID 70 and GID 70.
>>> Creating group 'avahi-autoipd' with GID 170.
>>> Creating user 'avahi-autoipd' (Avahi IPv4LL Stack) with UID 170 and GID 170.
>>> 
[146/167] Installing avahi-0:0.9~rc5-9. 100% |  10.6 MiB/s |   1.4 MiB |  00m00s
[147/167] Installing cups-0:2.4.20-17.3 100% |  35.7 MiB/s |  13.3 MiB |  00m00s
[148/167] Installing gtk3-0:3.24.52-12. 100% |  65.9 MiB/s |  14.8 MiB |  00m00s
[149/167] Installing qt6-qtbase-gui-0:6 100% | 116.8 MiB/s |  26.3 MiB |  00m00s
[150/167] Installing poppler-0:25.11.0- 100% |  79.6 MiB/s |   6.0 MiB |  00m00s
[151/167] Installing ghostscript-0:10.0 100% | 123.2 MiB/s |  43.0 MiB |  00m00s
[152/167] Installing librsvg-0:2.63.4-6 100% |  51.6 MiB/s |  14.4 MiB |  00m00s
[153/167] Installing gegl-0:0.4.72-4.1. 100% |  77.6 MiB/s |   7.9 MiB |  00m00s
[154/167] Installing libfyaml-0:0.9.6-6 100% |  25.3 MiB/s | 930.9 KiB |  00m00s
[155/167] Installing appstream-0:1.2.3- 100% |  42.4 MiB/s |   1.9 MiB |  00m00s
[156/167] Installing libfontenc-0:1.1.8 100% |   3.1 MiB/s |  34.5 KiB |  00m00s
[157/167] Installing libXfont2-0:2.0.7- 100% |  17.3 MiB/s | 247.7 KiB |  00m00s
[158/167] Installing python-pygobject-0 100% |  27.9 MiB/s |   1.3 MiB |  00m00s
[159/167] Installing mypaint-brushes-0: 100% |  26.1 MiB/s |   2.9 MiB |  00m00s
[160/167] Installing libmypaint-0:1.6.1 100% |  10.6 MiB/s | 184.9 KiB |  00m00s
[161/167] Installing gobject-introspect 100% |  17.3 MiB/s | 353.8 KiB |  00m00s
[162/167] Installing alsa-lib-0:1.2.15. 100% |  23.2 MiB/s |   1.5 MiB |  00m00s
[163/167] Installing xkeyboard-config-0 100% |  31.3 MiB/s |   3.3 MiB |  00m00s
[164/167] Installing libmd-0:1.1.0-4.30 100% |   3.5 MiB/s |  67.1 KiB |  00m00s
[165/167] Installing libXdmcp-0:1.1.5-3 100% |   1.9 MiB/s |  26.8 KiB |  00m00s
[166/167] Installing xorg-server-xvfb-0 100% |  49.0 MiB/s |   1.9 MiB |  00m00s
[167/167] Installing gimp-0:3.2.0-2.2.n 100% |   3.6 MiB/s | 113.4 MiB |  00m31s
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
' gimp
```

Exit: 0.

```text
gimp-3.2.0-2.2.nor.it20261201off.x86_64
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
linux-headers 0:7.3.5-14.2.or.x86_64
audit 0:4.2.1-9.3.or.x86_64
dbus-broker 0:37-7.3.or.x86_64
authselect 0:1.6.1-13.12.or.x86_64
pam 0:1.7.1-11.89.or.x86_64
libpwquality 0:1.4.5-10.84.or.x86_64
openruyi-authselect-profiles 0:1.6.1-13.12.or.noarch
kbd 0:2.9.0-8.21.or.x86_64
libwacom-data 0:2.17.0-7.26.or.noarch
libpkgconf8 0:3.0.11-9.2.or.x86_64
pkgconf 0:3.0.11-9.2.or.x86_64
pkgconf-m4 0:3.0.11-9.2.or.noarch
pkgconf-pkg-config 0:3.0.11-9.2.or.x86_64
hicolor-icon-theme 0:0.18-5.3.or.noarch
nspr-devel 0:4.39.0-6.67.or.x86_64
nss 0:3.131.1-17.14.or.x86_64
xorgproto 0:2025.1-7.6.or.noarch
… 174 output lines omitted here; the complete original log is linked below …
polkit 0:126-8.3.or.x86_64
libverto-libev 0:0.3.2-5.3.or.x86_64
libdatrie 0:0.2.13-3.26.or.x86_64
libthai 0:0.1.29-6.18.or.x86_64
colord 0:1.4.8-10.23.or.x86_64
inih 0:62-7.21.or.x86_64
exiv2 0:0.28.9-11.5.or.x86_64
gexiv2 0:0.14.6-2.17.or.x86_64
lmdb-libs 0:0.9.36-12.25.or.x86_64
keyutils 0:1.6.3-6.5.or.x86_64
krb5 0:1.22.3-17.2.or.x86_64
qt6-qtbase 0:6.12.1-14.6.or.x86_64
libtirpc 0:1.3.7-4.137.or.x86_64
libsoup 0:3.7.1-9.20.or.x86_64
tinysparql 0:3.10.1-8.21.or.x86_64
highway 0:1.4.0-5.19.or.x86_64
libjxl 0:0.11.2-5.24.or.x86_64
graphite2 0:1.3.15-6.2.or.x86_64
libepoxy 0:1.5.10-5.3.or.x86_64
poppler-data 0:0.4.12-6.3.or.x86_64
libpaper 0:2.2.6-3.31.or.x86_64
lzo 0:2.10-4.4.or.x86_64
cairo 0:1.18.6-5.1.or.x86_64
harfbuzz 0:15.1.0-7.4.or.x86_64
pango 0:1.58.2-8.1.or.x86_64
cairo-gobject 0:1.18.6-5.1.or.x86_64
avahi 0:0.9~rc5-9.3.or.x86_64
cups 0:2.4.20-17.3.or.x86_64
gtk3 0:3.24.52-12.1.or.x86_64
qt6-qtbase-gui 0:6.12.1-14.6.or.x86_64
poppler 0:25.11.0-9.25.or.x86_64
ghostscript 0:10.07.1-2.19.or.x86_64
librsvg 0:2.63.4-6.6.or.x86_64
gegl 0:0.4.72-4.1.or.x86_64
libfyaml 0:0.9.6-6.3.or.x86_64
appstream 0:1.2.3-11.2.or.x86_64
libfontenc 0:1.1.8-3.34.or.x86_64
libXfont2 0:2.0.7-3.37.or.x86_64
python-pygobject 0:3.56.0-3.30.or.x86_64
mypaint-brushes 0:2.0.2-5.19.or.noarch
libmypaint 0:1.6.1-7.20.or.x86_64
gobject-introspection 0:1.86.0-8.84.or.x86_64
alsa-lib 0:1.2.15.3-9.20.or.x86_64
xkeyboard-config 0:2.46-3.58.or.x86_64
libmd 0:1.1.0-4.30.or.x86_64
libXdmcp 0:1.1.5-3.32.or.x86_64
xorg-server-xvfb 0:21.1.21-5.7.or.x86_64
gimp 0:3.2.0-2.2.nor.it20261201off.x86_64
```

#### smoke-0

```sh
gimp --version
```

Exit: 0.

```text

(process:109): LibGimpBase-WARNING **: 17:06:10.618: Failed to create the data directory '/root/.local/share': Permission denied
GNU Image Manipulation Program version 3.2.0
```

#### baseline-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/bin/gimp-test-clipboard /usr/bin/gimp-test-clipboard-3 /usr/bin/gimp-test-clipboard-3.2 /usr/lib64/gimp/3.0/plug-ins/test-sphere-v3/test-sphere-v3.scm
```

Exit: 0.

```text
gimp
gimp
gimp
gimp
```

#### baseline-rpm-verify

```sh
rpm -V gimp
```

Exit: 0.

```text

```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/bin/gimp-test-clipboard /usr/bin/gimp-test-clipboard-3 /usr/bin/gimp-test-clipboard-3.2 /usr/lib64/gimp/3.0/plug-ins/test-sphere-v3/test-sphere-v3.scm
```

Exit: 0.

```text
gimp
gimp
gimp
gimp
```

#### inventory-rpm-integrity

```sh
rpm -V gimp
```

Exit: 0.

```text

```

#### entry-00000

```sh
python3 -c 'import subprocess,sys,pathlib,time
p=sys.argv[1];root=pathlib.Path('"'"'/tmp/tester/clipboard-check'"'"');root.mkdir(exist_ok=True)
for selection in ['"'"'primary'"'"','"'"'secondary'"'"','"'"'clipboard'"'"']:
 for target,data in [('"'"'UTF8_STRING'"'"','"'"'clipboard UTF-8 验收\n'"'"'.encode()),('"'"'application/octet-stream'"'"',bytes(range(256)))]:
  src=root/'"'"'input'"'"';dst=root/'"'"'output'"'"';src.write_bytes(data)
  if dst.exists():dst.unlink()
  owner=subprocess.Popen([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-c'"'"',str(src)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  try:
   ready=False
   for attempt in range(50):
    listing=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-l'"'"'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if target in listing.stdout:ready=True;break
    time.sleep(.1)
   assert ready,listing.stdout
   r=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-p'"'"',str(dst)]);assert r.returncode==0 and dst.exists() and dst.read_bytes()==data
   print('"'"'PASS'"'"',selection,target,len(data),'"'"'bytes matched'"'"',flush=True)
  finally:
   owner.terminate();out=owner.communicate(timeout=5)[0];sys.stdout.buffer.write(out);sys.stdout.flush()
' /usr/bin/gimp-test-clipboard-3.2
```

Exit: 0.

```text

(process:121): Gtk-WARNING **: 17:06:11.568: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS primary UTF8_STRING 23 bytes matched

(process:117): Gtk-WARNING **: 17:06:11.492: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:128): Gtk-WARNING **: 17:06:11.696: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS primary application/octet-stream 256 bytes matched

(process:123): Gtk-WARNING **: 17:06:11.625: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:135): Gtk-WARNING **: 17:06:11.838: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS secondary UTF8_STRING 23 bytes matched

(process:130): Gtk-WARNING **: 17:06:11.762: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:144): Gtk-WARNING **: 17:06:12.152: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS secondary application/octet-stream 256 bytes matched

(process:137): Gtk-WARNING **: 17:06:11.899: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:151): Gtk-WARNING **: 17:06:12.326: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS clipboard UTF8_STRING 23 bytes matched

(process:146): Gtk-WARNING **: 17:06:12.249: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:158): Gtk-WARNING **: 17:06:12.466: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS clipboard application/octet-stream 256 bytes matched

(process:153): Gtk-WARNING **: 17:06:12.386: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/builds/gimp/x86_64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gimp-3.2.0-2.2.nor.it20261201on.x86_64.rpm xorg-server-xvfb
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% | 966.9 KiB/s |  23.8 MiB |  00m25s
Repositories loaded.
Package                       Arch   Version                                  Repository        Size
Installing:
 gimp                         x86_64 0:3.2.0-2.2.nor.it20261201on             @commandline 112.9 MiB
 xorg-server-xvfb             x86_64 0:21.1.21-5.7.or                         Base           1.9 MiB
Installing dependencies:
 alsa-lib                     x86_64 0:1.2.15.3-9.20.or                       Base           1.5 MiB
 appstream                    x86_64 0:1.2.3-11.2.or                          Base           1.9 MiB
 at-spi2-core                 x86_64 0:2.58.2-5.18.or                         Base           1.0 MiB
 audit                        x86_64 0:4.2.1-9.3.or                           Base           1.0 MiB
 authselect                   x86_64 0:1.6.1-13.12.or                         Base         226.4 KiB
 avahi                        x86_64 0:0.9~rc5-9.3.or                         Base           1.4 MiB
 babl                         x86_64 0:0.1.128-4.1.or                         Base           2.3 MiB
 boost                        x86_64 0:1.89.0-5.117.or                        Base          14.5 MiB
 brotli                       x86_64 0:1.2.1-13.3.or                          Base         915.7 KiB
 cairo                        x86_64 0:1.18.6-5.1.or                          Base           1.8 MiB
 cairo-gobject                x86_64 0:1.18.6-5.1.or                          Base          41.9 KiB
 cmake-filesystem             x86_64 0:4.4.5-19.4.or                          Base           0.0   B
 color-rpm-macros             noarch 0:1-2.27.or                              Base         151.0   B
 colord                       x86_64 0:1.4.8-10.23.or                         Base           2.5 MiB
 cracklib                     x86_64 0:2.10.3-5.3.or                          Base           9.0 MiB
 cups                         x86_64 0:2.4.20-17.3.or                         Base          13.2 MiB
… 505 output lines omitted here; the complete original log is linked below …
[130/167] Installing krb5-0:1.22.3-17.2 100% |  17.0 MiB/s |  21.8 MiB |  00m01s
[131/167] Installing qt6-qtbase-0:6.12. 100% |  46.1 MiB/s |  13.5 MiB |  00m00s
[132/167] Installing libtirpc-0:1.3.7-4 100% |   8.2 MiB/s | 192.4 KiB |  00m00s
[133/167] Installing libsoup-0:3.7.1-9. 100% |  32.2 MiB/s | 889.0 KiB |  00m00s
[134/167] Installing tinysparql-0:3.10. 100% |  44.3 MiB/s |   3.2 MiB |  00m00s
[135/167] Installing highway-0:1.4.0-5. 100% |  78.5 MiB/s |   4.7 MiB |  00m00s
[136/167] Installing libjxl-0:0.11.2-5. 100% |  96.2 MiB/s |  27.5 MiB |  00m00s
[137/167] Installing graphite2-0:1.3.15 100% |   8.9 MiB/s | 191.7 KiB |  00m00s
[138/167] Installing libepoxy-0:1.5.10- 100% |  53.4 MiB/s |   1.1 MiB |  00m00s
[139/167] Installing poppler-data-0:0.4 100% |  48.3 MiB/s |  12.4 MiB |  00m00s
[140/167] Installing libpaper-0:2.2.6-3 100% |   2.8 MiB/s | 124.6 KiB |  00m00s
[141/167] Installing lzo-0:2.10-4.4.or. 100% |   4.0 MiB/s | 230.9 KiB |  00m00s
[142/167] Installing cairo-0:1.18.6-5.1 100% |  35.4 MiB/s |   1.8 MiB |  00m00s
[143/167] Installing harfbuzz-0:15.1.0- 100% |  46.1 MiB/s |   4.0 MiB |  00m00s
[144/167] Installing pango-0:1.58.2-8.1 100% |  22.2 MiB/s |   1.0 MiB |  00m00s
[145/167] Installing cairo-gobject-0:1. 100% | 441.0 KiB/s |  42.8 KiB |  00m00s
>>> Running %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Finished %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Scriptlet output:
>>> Creating group 'avahi' with GID 70.
>>> Creating user 'avahi' (Avahi mDNS/DNS-SD Stack) with UID 70 and GID 70.
>>> Creating group 'avahi-autoipd' with GID 170.
>>> Creating user 'avahi-autoipd' (Avahi IPv4LL Stack) with UID 170 and GID 170.
>>> 
[146/167] Installing avahi-0:0.9~rc5-9. 100% |  15.0 MiB/s |   1.4 MiB |  00m00s
[147/167] Installing cups-0:2.4.20-17.3 100% |  24.1 MiB/s |  13.3 MiB |  00m01s
[148/167] Installing gtk3-0:3.24.52-12. 100% |  67.1 MiB/s |  14.8 MiB |  00m00s
[149/167] Installing qt6-qtbase-gui-0:6 100% |  62.6 MiB/s |  26.3 MiB |  00m00s
[150/167] Installing poppler-0:25.11.0- 100% |  58.1 MiB/s |   6.0 MiB |  00m00s
[151/167] Installing ghostscript-0:10.0 100% | 105.6 MiB/s |  43.0 MiB |  00m00s
[152/167] Installing librsvg-0:2.63.4-6 100% |  21.7 MiB/s |  14.4 MiB |  00m01s
[153/167] Installing gegl-0:0.4.72-4.1. 100% |  47.1 MiB/s |   7.9 MiB |  00m00s
[154/167] Installing libfyaml-0:0.9.6-6 100% |  28.4 MiB/s | 930.9 KiB |  00m00s
[155/167] Installing appstream-0:1.2.3- 100% |  37.5 MiB/s |   1.9 MiB |  00m00s
[156/167] Installing libfontenc-0:1.1.8 100% |   1.6 MiB/s |  34.5 KiB |  00m00s
[157/167] Installing libXfont2-0:2.0.7- 100% |   8.3 MiB/s | 247.7 KiB |  00m00s
[158/167] Installing python-pygobject-0 100% |  25.6 MiB/s |   1.3 MiB |  00m00s
[159/167] Installing mypaint-brushes-0: 100% |  10.1 MiB/s |   2.9 MiB |  00m00s
[160/167] Installing libmypaint-0:1.6.1 100% |   5.2 MiB/s | 184.9 KiB |  00m00s
[161/167] Installing gobject-introspect 100% |  14.4 MiB/s | 353.8 KiB |  00m00s
[162/167] Installing alsa-lib-0:1.2.15. 100% |  16.2 MiB/s |   1.5 MiB |  00m00s
[163/167] Installing xkeyboard-config-0 100% |  18.5 MiB/s |   3.3 MiB |  00m00s
[164/167] Installing libmd-0:1.1.0-4.30 100% |   3.1 MiB/s |  67.1 KiB |  00m00s
[165/167] Installing libXdmcp-0:1.1.5-3 100% |   2.6 MiB/s |  26.8 KiB |  00m00s
[166/167] Installing xorg-server-xvfb-0 100% |  53.1 MiB/s |   1.9 MiB |  00m00s
[167/167] Installing gimp-0:3.2.0-2.2.n 100% |   5.8 MiB/s | 113.4 MiB |  00m20s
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
' gimp
```

Exit: 0.

```text
gimp-3.2.0-2.2.nor.it20261201on.x86_64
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
linux-headers 0:7.3.5-14.2.or.x86_64
audit 0:4.2.1-9.3.or.x86_64
dbus-broker 0:37-7.3.or.x86_64
authselect 0:1.6.1-13.12.or.x86_64
pam 0:1.7.1-11.89.or.x86_64
libpwquality 0:1.4.5-10.84.or.x86_64
openruyi-authselect-profiles 0:1.6.1-13.12.or.noarch
kbd 0:2.9.0-8.21.or.x86_64
libwacom-data 0:2.17.0-7.26.or.noarch
libpkgconf8 0:3.0.11-9.2.or.x86_64
pkgconf 0:3.0.11-9.2.or.x86_64
pkgconf-m4 0:3.0.11-9.2.or.noarch
pkgconf-pkg-config 0:3.0.11-9.2.or.x86_64
hicolor-icon-theme 0:0.18-5.3.or.noarch
nspr-devel 0:4.39.0-6.67.or.x86_64
nss 0:3.131.1-17.14.or.x86_64
xorgproto 0:2025.1-7.6.or.noarch
… 174 output lines omitted here; the complete original log is linked below …
polkit 0:126-8.3.or.x86_64
libverto-libev 0:0.3.2-5.3.or.x86_64
libdatrie 0:0.2.13-3.26.or.x86_64
libthai 0:0.1.29-6.18.or.x86_64
colord 0:1.4.8-10.23.or.x86_64
inih 0:62-7.21.or.x86_64
exiv2 0:0.28.9-11.5.or.x86_64
gexiv2 0:0.14.6-2.17.or.x86_64
lmdb-libs 0:0.9.36-12.25.or.x86_64
keyutils 0:1.6.3-6.5.or.x86_64
krb5 0:1.22.3-17.2.or.x86_64
qt6-qtbase 0:6.12.1-14.6.or.x86_64
libtirpc 0:1.3.7-4.137.or.x86_64
libsoup 0:3.7.1-9.20.or.x86_64
tinysparql 0:3.10.1-8.21.or.x86_64
highway 0:1.4.0-5.19.or.x86_64
libjxl 0:0.11.2-5.24.or.x86_64
graphite2 0:1.3.15-6.2.or.x86_64
libepoxy 0:1.5.10-5.3.or.x86_64
poppler-data 0:0.4.12-6.3.or.x86_64
libpaper 0:2.2.6-3.31.or.x86_64
lzo 0:2.10-4.4.or.x86_64
cairo 0:1.18.6-5.1.or.x86_64
harfbuzz 0:15.1.0-7.4.or.x86_64
pango 0:1.58.2-8.1.or.x86_64
cairo-gobject 0:1.18.6-5.1.or.x86_64
avahi 0:0.9~rc5-9.3.or.x86_64
cups 0:2.4.20-17.3.or.x86_64
gtk3 0:3.24.52-12.1.or.x86_64
qt6-qtbase-gui 0:6.12.1-14.6.or.x86_64
poppler 0:25.11.0-9.25.or.x86_64
ghostscript 0:10.07.1-2.19.or.x86_64
librsvg 0:2.63.4-6.6.or.x86_64
gegl 0:0.4.72-4.1.or.x86_64
libfyaml 0:0.9.6-6.3.or.x86_64
appstream 0:1.2.3-11.2.or.x86_64
libfontenc 0:1.1.8-3.34.or.x86_64
libXfont2 0:2.0.7-3.37.or.x86_64
python-pygobject 0:3.56.0-3.30.or.x86_64
mypaint-brushes 0:2.0.2-5.19.or.noarch
libmypaint 0:1.6.1-7.20.or.x86_64
gobject-introspection 0:1.86.0-8.84.or.x86_64
alsa-lib 0:1.2.15.3-9.20.or.x86_64
xkeyboard-config 0:2.46-3.58.or.x86_64
libmd 0:1.1.0-4.30.or.x86_64
libXdmcp 0:1.1.5-3.32.or.x86_64
xorg-server-xvfb 0:21.1.21-5.7.or.x86_64
gimp 0:3.2.0-2.2.nor.it20261201on.x86_64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/bin/gimp-test-clipboard /usr/bin/gimp-test-clipboard-3 /usr/bin/gimp-test-clipboard-3.2 /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-import-tests.py /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpconfig.py /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimplogger.py /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/test-file-plug-ins.py /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/avif-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/batch-config.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/bmp-export-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/bmp-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/config.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/dcx-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/dds-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/eps-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/fits-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/fli-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/gif-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/heic-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/hej2-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/icns-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/ico-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/j2k-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/jp2-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/jpeg-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/jxl-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/pcx-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/png-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/pnm-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/psb-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/psd-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/psp-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/qoi-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/sgi-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/tga-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/tif-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/wbmp-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/webp-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/wmf-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/xcf-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-sphere-v3/test-sphere-v3.scm
```

Exit: 0.

```text
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
```

#### rpm-verify

```sh
rpm -V gimp
```

Exit: 0.

```text

```

#### smoke-0

```sh
gimp --version
```

Exit: 0.

```text

(process:111): LibGimpBase-WARNING **: 17:08:27.048: Failed to create the data directory '/root/.local/share': Permission denied
GNU Image Manipulation Program version 3.2.0
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/bin/gimp-test-clipboard /usr/bin/gimp-test-clipboard-3 /usr/bin/gimp-test-clipboard-3.2 /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-import-tests.py /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpconfig.py /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimplogger.py /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/test-file-plug-ins.py /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/avif-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/batch-config.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/bmp-export-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/bmp-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/config.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/dcx-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/dds-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/eps-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/fits-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/fli-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/gif-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/heic-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/hej2-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/icns-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/ico-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/j2k-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/jp2-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/jpeg-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/jxl-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/pcx-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/png-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/pnm-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/psb-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/psd-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/psp-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/qoi-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/sgi-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/tga-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/tif-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/wbmp-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/webp-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/wmf-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/xcf-tests.ini /usr/lib64/gimp/3.0/plug-ins/test-sphere-v3/test-sphere-v3.scm
```

Exit: 0.

```text
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
gimp
```

#### inventory-rpm-integrity

```sh
rpm -V gimp
```

Exit: 0.

```text

```

#### entry-00000

```sh
python3 -c 'import subprocess,sys,pathlib,time
p=sys.argv[1];root=pathlib.Path('"'"'/tmp/tester/clipboard-check'"'"');root.mkdir(exist_ok=True)
for selection in ['"'"'primary'"'"','"'"'secondary'"'"','"'"'clipboard'"'"']:
 for target,data in [('"'"'UTF8_STRING'"'"','"'"'clipboard UTF-8 验收\n'"'"'.encode()),('"'"'application/octet-stream'"'"',bytes(range(256)))]:
  src=root/'"'"'input'"'"';dst=root/'"'"'output'"'"';src.write_bytes(data)
  if dst.exists():dst.unlink()
  owner=subprocess.Popen([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-c'"'"',str(src)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  try:
   ready=False
   for attempt in range(50):
    listing=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-l'"'"'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if target in listing.stdout:ready=True;break
    time.sleep(.1)
   assert ready,listing.stdout
   r=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-p'"'"',str(dst)]);assert r.returncode==0 and dst.exists() and dst.read_bytes()==data
   print('"'"'PASS'"'"',selection,target,len(data),'"'"'bytes matched'"'"',flush=True)
  finally:
   owner.terminate();out=owner.communicate(timeout=5)[0];sys.stdout.buffer.write(out);sys.stdout.flush()
' /usr/bin/gimp-test-clipboard-3.2
```

Exit: 0.

```text

(process:123): Gtk-WARNING **: 17:08:39.006: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS primary UTF8_STRING 23 bytes matched

(process:117): Gtk-WARNING **: 17:08:38.731: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:130): Gtk-WARNING **: 17:08:39.229: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS primary application/octet-stream 256 bytes matched

(process:125): Gtk-WARNING **: 17:08:39.094: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:139): Gtk-WARNING **: 17:08:39.605: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS secondary UTF8_STRING 23 bytes matched

(process:132): Gtk-WARNING **: 17:08:39.315: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:146): Gtk-WARNING **: 17:08:39.790: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS secondary application/octet-stream 256 bytes matched

(process:141): Gtk-WARNING **: 17:08:39.700: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:155): Gtk-WARNING **: 17:08:40.144: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS clipboard UTF8_STRING 23 bytes matched

(process:148): Gtk-WARNING **: 17:08:39.857: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:164): Gtk-WARNING **: 17:08:40.474: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS clipboard application/octet-stream 256 bytes matched

(process:157): Gtk-WARNING **: 17:08:40.227: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
```

#### entry-00001

```sh
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'import sys;sys.path.insert(0,'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins'"'"');exec(compile(open('"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py'"'"').read(),'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py'"'"',"exec"))' --quit
```

Exit: 64.

```text

(gimp:167): GLib-CRITICAL **: 17:08:41.836: g_file_test: assertion 'filename != NULL' failed

(gimp:167): GLib-CRITICAL **: 17:08:41.836: g_file_test: assertion 'filename != NULL' failed

(test-sphere-v3.scm:183): scriptfu-WARNING **: 17:08:43.146: script_fu_add_resource_arg declared resource name is invalid 2. Hardness 100

(test-sphere-v3.scm:183): scriptfu-WARNING **: 17:08:43.146: script_fu_add_resource_arg declared resource name is invalid Maple Leaves

(test-sphere-v3.scm:183): scriptfu-WARNING **: 17:08:43.147: script_fu_add_resource_arg declared resource name is invalid Deep Sea

(test-sphere-v3.scm:183): scriptfu-WARNING **: 17:08:43.148: script_fu_add_resource_arg declared resource name is invalid Default

(spyro-plus.py:186): Gtk-WARNING **: 17:08:44.334: Locale not supported by C library.
	Using the fallback 'C' locale.

(python-console.py:199): Gtk-WARNING **: 17:08:46.769: Locale not supported by C library.
	Using the fallback 'C' locale.

(histogram-export.py:226): Gtk-WARNING **: 17:08:51.443: Locale not supported by C library.
	Using the fallback 'C' locale.
env: 'gjs': No such file or directory
/usr/sbin/gimp-console-3.2: LibGimpBase-WARNING: gimp: gimp_wire_read(): unexpected EOF

… 1 output lines omitted here; the complete original log is linked below …
	Using the fallback 'C' locale.

(script-fu:342): scriptfu-WARNING **: 17:09:13.549: script_fu_add_resource_arg declared resource name is invalid Default

(script-fu:342): scriptfu-WARNING **: 17:09:13.563: script_fu_add_resource_arg declared resource name is invalid Incandescent

(script-fu:342): scriptfu-WARNING **: 17:09:13.573: script_fu_add_resource_arg declared resource name is invalid Coffee
GIMP-Warning: Welcome to GIMP 3.2.0!

batch command experienced a calling error:
Traceback (most recent call last):
  File "/usr/lib64/gimp/3.0/plug-ins/python-eval/python-eval.py", line 42, in code_eval
    exec(code, globals())
    ~~~~^^^^^^^^^^^^^^^^^
  File "<string>", line 1, in <module>
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py", line 54, in <module>
    runner.run_tests()
    ~~~~~~~~~~~~~~~~^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py", line 622, in run_tests
    test.execute(test_config, self.test_cfg.data_folder)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py", line 578, in execute
    self.run_test(group_config)
    ~~~~~~~~~~~~~^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 137, in run_test
    self.bmp_1bpp_indexed('test1-exp1.bmp',   "    1. Using 1bpp indexed BMP...")
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 89, in bmp_1bpp_indexed
    self.export_bmp(img, "1bpp-norle-nospace.bmp", 0, 0, 0)
    ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 62, in export_bmp
    pdb_config.set_property('num-drawables', 1)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: object of type `GimpProcedureConfig-file-bmp-export' does not have property `num-drawables'


GIMP file plug-in tests version 0.5

--- Starting export test run ---
--------------------------------
Running tests for bmp
    1. Using 1bpp indexed BMP...
Stopping at failing batch command [0]: import sys;sys.path.insert(0,'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins');exec(compile(open('/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py').read(),'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py',"exec"))
INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"
(gimp:167): Gimp-Core-WARNING **: 17:09:16.367: gimp_finalize: list of contexts not empty upon exit (2 contexts left)

stale context: (null) (of type GimpStrokeOptions)
stale context: PDB Context (of type GimpPDBContext)
```

#### entry-00002

```sh
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'import sys;sys.path.insert(0,'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins'"'"');exec(compile(open('"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-import-tests.py'"'"').read(),'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-import-tests.py'"'"',"exec"))' --quit
```

Exit: 0.

```text
env: 'gjs': No such file or directory
/usr/sbin/gimp-console-3.2: LibGimpBase-WARNING: gimp: gimp_wire_read(): unexpected EOF

(script-fu:375): scriptfu-WARNING **: 17:09:17.223: script_fu_add_resource_arg declared resource name is invalid Default

(script-fu:375): scriptfu-WARNING **: 17:09:17.239: script_fu_add_resource_arg declared resource name is invalid Incandescent

(script-fu:375): scriptfu-WARNING **: 17:09:17.248: script_fu_add_resource_arg declared resource name is invalid Coffee
GIMP-Warning: Welcome to GIMP 3.2.0!


(file-bmp:661): LibGimp-WARNING **: 17:09:32.210: file-bmp: gimp_flush(): error: Broken pipe
GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/q/rgb24jpeg.bmp' is not a valid BMP file

GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/q/rgb24png.bmp' is not a valid BMP file

GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/b/badbitcount.bmp' is not a valid BMP file

GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/b/badplanes.bmp' is not a valid BMP file

… 146 output lines omitted here; the complete original log is linked below …
Failed to read frame 1. Possibly corrupt animation.
Error reading compressed data. Error reading from file.

… 19 output lines omitted here; the complete original log is linked below …
** (file-fli:1290): WARNING **: 17:10:22.360: Failed to read frame 2. Possibly corrupt animation.
Error reading compressed data. Error reading from file.
GIF: bogus character 0x00, ignoring.
… 48 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-gif-load':
Error reading compressed image data. Image may be corrupt!

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-gif-load':
Error reading screen descriptor. Image may be corrupt!

… 402 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xc1n0g08.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xc9n2c08.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xcrn0g04.png'. File corrupted?

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xcsn0g01.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xd0n2c08.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xd3n2c08.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xd9n2c08.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xdtn0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xhdn0g08.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xlfn0g04.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs1n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs2n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs4n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs7n0g01.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_crc.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_length.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_private_critical.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_type.png'. File corrupted?

… 8 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_16bit_palette.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_1bit_alpha.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_bit_depth.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_color_type.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_compression_method.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_filter_method.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_image_size.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_interlace_method.png'. File corrupted?

… 12 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/length_ihdr.png'. File corrupted?

… 10 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_idat.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_ihdr.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_plte.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_plte_2.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/multiple_ihdr.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/multiple_plte.png'. File corrupted?

… 12 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/plte_after_idat.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/plte_empty.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/plte_length_mod_three.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_compression_method.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_filter_method.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
(file-png:3510): LibGimp-WARNING **: 17:13:59.703: file-png: gimp_flush(): error: Broken pipe
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_filter_type.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_interlace_method.png'. File corrupted?

… 20 output lines omitted here; the complete original log is linked below …
libpng warning: tRNS: invalid
Error loading PNG file: Not enough image data
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_0.png'. File corrupted?

Error loading PNG file: Not enough image data
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_1.png'. File corrupted?

Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib.png'. File corrupted?

Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib_2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/unknown_filter_type.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/x00n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/xcrn0g04.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/xlfn0g04.png'. File corrupted?

… 9 output lines omitted here; the complete original log is linked below …
libpng warning: bKGD: duplicate
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/18288f761922f9b9b00e927eaeb9e707.png'. File corrupted?

… 10 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/463d3570f92a6b6ecba0cc4fd9a7a384.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/4aae896ba900c48c63cffc0cc9f8c4dc.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
libpng warning: bKGD: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/586914b5d01d3889fb7bb5c44fe29771.png'. File corrupted?

… 8 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/71dd006377602359ebd2cbe7b9eaab09.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/743b8442c69efbc457af7376af71b44c.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/7ce702ec69b7af26b3218d1278520bce.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/817f96555e2d683e7b12f778c4e38022.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: sCAL: bad width format
Error loading PNG file: IHDR: out of place
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/9032e447e32e09aef5b7de2fab42494d.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: sPLT: out of place
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/94e1bdbb03c42581d8407602634636ea.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/a1d1aafb5bca660229f8e9fc65291eab.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/b583e48e218193e4c287f033931a6314.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/bd927c8547634cdbdd22af0afe818a9b.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
libpng warning: gAMA: out of place
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c53911b0385c34a8204c30fdc14ea5cc.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/d3ffec5786387c590721e674d705f16e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/e585afb2ecf50c04eaf0dedb71602cb8.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/ea01d6c175bb25dc75757cf8a5793822.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f23a99688fa66359f6186678e6b2f14a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f427b6bee1acd1fea3ec953bc556a18a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f5e7b9db8e8d002a26304f5c81889ee1.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f85c09bb72db5a572d24b8d3a0d56542.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/fde6410fe7fb87f095bc855279d5beab.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

libpng warning: bKGD: invalid gray level
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-586914b5d01d3889fb7bb5c44fe29771.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-71dd006377602359ebd2cbe7b9eaab09.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-817f96555e2d683e7b12f778c4e38022.png'. File corrupted?

Error loading PNG file: IHDR: out of place
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-9032e447e32e09aef5b7de2fab42494d.png'. File corrupted?

libpng warning: sPLT: out of place
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-94e1bdbb03c42581d8407602634636ea.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-c53911b0385c34a8204c30fdc14ea5cc.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-d3ffec5786387c590721e674d705f16e.png'. File corrupted?

libpng warning: bKGD: invalid
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-e585afb2ecf50c04eaf0dedb71602cb8.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-ea01d6c175bb25dc75757cf8a5793822.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-f23a99688fa66359f6186678e6b2f14a.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-04c2707d63235dd5ab2c66ee98a36521.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-0699098e769a2d80e60f33dbb3332b61.png'. File corrupted?

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-19e0d1d0dfe97dca39e9d449c6b8b3d2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-1b5df699719c4a7cc8314ab9af139405.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: iTXt: CRC error
Error loading PNG file: IdND: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-1fc0c0de88608a9445d6f98a544b5abc.png'. File corrupted?

libpng warning: sRGd: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-272ae9468b7883e5cf61873a17271fb4.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-49e39033e275de9786d8c41f834c710b.png'. File corrupted?

libpng warning: Ignoring invalid time value
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-4bdd87fd0324f0a3d84d6905d17e1731.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-585dd0ac594e8226c49ae7986b8f47d3.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-58d30745083f25952342caafb6ee5f37.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-5ae377bebf643e2e53ba7038103e48c4.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-5e149c14dc7b7c16ff6bcedd1625ca31.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: Ignoring invalid time value
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-5efba06832cc674ae5d290ba7ebc2533.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-6593e140dba21ccb8c8724f8fe88fdb6.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-6e3914f26bcc8f9d004ffeac71656c01.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-7dc9db3d3e510156c619273f8f913cbe.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-814fcedc62fe4e43923c042ff1d6747f.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: wEND: CRC error
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-94f94e608d647b1b433f4d0ecc21e023.png'. File corrupted?

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: iCCP: bad compression method
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-9bec9d0461c0ef0f5faf16d0d4bdcc13.png'. File corrupted?

libpng warning: tRNS: invalid
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-9eb5b67f01da30f0e16062004c343e4a.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-a1f9d85a8243b884d40e74f656c55e75.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-aded9dc1dc9361363ad0b426c2ff1846.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: iCCP: profile 'icc': 'CMYK': invalid ICC profile color space
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-bfce28c0e44bc8d1824d48fbec5075e2.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: cHRM: CRC error
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-c5a372c145ce25ce712959cd3b6df35e.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-cb265e4ae8967567fca5b0ecd58b90cb.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: sBIT: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-d4b25a2b8b5fcec0a3e284579d539f35.png'. File corrupted?

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-d87a07bdc461bf81e43447ca0620d71d.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-e275d32a37943b0d5eeb86ffb04b7cf2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png'. File corrupted?

libpng warning: mkBT: CRC error
Error loading PNG file: IDAT: incorrect data check
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-19e0d1d0dfe97dca39e9d449c6b8b3d2.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

libpng warning: iTXt: bad keyword
Error loading PNG file: IdND: unhandled critical chunk
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-1fc0c0de88608a9445d6f98a544b5abc.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: IDAT: incorrect data check
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-49e39033e275de9786d8c41f834c710b.png'. File corrupted?

libpng warning: Ignoring invalid time value
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-4bdd87fd0324f0a3d84d6905d17e1731.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: IDAT: invalid distance code
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-585dd0ac594e8226c49ae7986b8f47d3.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-58d30745083f25952342caafb6ee5f37.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-5e149c14dc7b7c16ff6bcedd1625ca31.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6593e140dba21ccb8c8724f8fe88fdb6.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: PLTE: ignored in grayscale PNG
Error loading PNG file: Not enough image data
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

libpng warning: bKGD: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6e3914f26bcc8f9d004ffeac71656c01.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

libpng warning: wEND: CRC error
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: hIST: out of place
Error loading PNG file: IENc: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-aded9dc1dc9361363ad0b426c2ff1846.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: iCCP: profile 'icc': 'CMYK': invalid ICC profile color space
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-bfce28c0e44bc8d1824d48fbec5075e2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-c5a372c145ce25ce712959cd3b6df35e.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-d87a07bdc461bf81e43447ca0620d71d.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: pIST: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

libpng warning: pHYs: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-0699098e769a2d80e60f33dbb3332b61.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-272ae9468b7883e5cf61873a17271fb4.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

libpng warning: zTXt: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-66ac49ef3f48ac9482049e1ab57a53e9.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: vpAg: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-814fcedc62fe4e43923c042ff1d6747f.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-94f94e608d647b1b433f4d0ecc21e023.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-a1f9d85a8243b884d40e74f656c55e75.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
libpng warning: zTXt: CRC error
Error loading PNG file: IDAT: invalid code -- missing end-of-block
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-d87a07bdc461bf81e43447ca0620d71d.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-e275d32a37943b0d5eeb86ffb04b7cf2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-0699098e769a2d80e60f33dbb3332b61.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-272ae9468b7883e5cf61873a17271fb4.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: tEXt: CRC error
Error loading PNG file: IDAT: invalid distance too far back
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

libpng warning: zTXt: invalid distance too far back
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-66ac49ef3f48ac9482049e1ab57a53e9.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
libpng warning: tEXt: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a1f9d85a8243b884d40e74f656c55e75.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: zTXt: invalid distance too far back
Error loading PNG file: IDAT: invalid code -- missing end-of-block
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

libpng warning: iCCP: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m5-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m5-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m6-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m6-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

libpng warning: Ignoring invalid time value
Error loading PNG file: IDAT: missing LZ dictionary
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m7-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m7-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m8-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m8-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 37 output lines omitted here; the complete original log is linked below …

(file-psp:5706): LibGimp-CRITICAL **: 17:17:01.926: gimp_palette_set_colormap: assertion 'GIMP_IS_PALETTE (palette)' failed
Paint Shop Pro image-Warning: Unsupported layer type Group (Group - Raster 1)
… 28 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-psp-load':
Error: Unsupported palette size

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-psp-load':
Error reading creator keyword data

… 12784 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!

… 31 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!

… 97 output lines omitted here; the complete original log is linked below …

ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/pngsuite/xcsn0g01.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/private_filter_type.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_0.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib_2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/unknown_filter_type.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/18288f761922f9b9b00e927eaeb9e707.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/586914b5d01d3889fb7bb5c44fe29771.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/9032e447e32e09aef5b7de2fab42494d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/94e1bdbb03c42581d8407602634636ea.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/bd927c8547634cdbdd22af0afe818a9b.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c53911b0385c34a8204c30fdc14ea5cc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-586914b5d01d3889fb7bb5c44fe29771.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-9032e447e32e09aef5b7de2fab42494d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-94e1bdbb03c42581d8407602634636ea.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-c53911b0385c34a8204c30fdc14ea5cc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-d3ffec5786387c590721e674d705f16e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-e585afb2ecf50c04eaf0dedb71602cb8.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-04c2707d63235dd5ab2c66ee98a36521.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-1b5df699719c4a7cc8314ab9af139405.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-1fc0c0de88608a9445d6f98a544b5abc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-272ae9468b7883e5cf61873a17271fb4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-4bdd87fd0324f0a3d84d6905d17e1731.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-5ae377bebf643e2e53ba7038103e48c4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-5e149c14dc7b7c16ff6bcedd1625ca31.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-5efba06832cc674ae5d290ba7ebc2533.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-814fcedc62fe4e43923c042ff1d6747f.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-8f2b481b7fd9bd745e620b7c01a18df2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-94f94e608d647b1b433f4d0ecc21e023.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-9bec9d0461c0ef0f5faf16d0d4bdcc13.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-9eb5b67f01da30f0e16062004c343e4a.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-bfce28c0e44bc8d1824d48fbec5075e2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-c5a372c145ce25ce712959cd3b6df35e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-d4b25a2b8b5fcec0a3e284579d539f35.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-d87a07bdc461bf81e43447ca0620d71d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-19e0d1d0dfe97dca39e9d449c6b8b3d2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-1fc0c0de88608a9445d6f98a544b5abc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-49e39033e275de9786d8c41f834c710b.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-4bdd87fd0324f0a3d84d6905d17e1731.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-559dcf17d281e285b7f09f943b9706de.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-585dd0ac594e8226c49ae7986b8f47d3.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-5e149c14dc7b7c16ff6bcedd1625ca31.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6593e140dba21ccb8c8724f8fe88fdb6.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6bfb149151f58d124d6fa76eaad75520.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6e3914f26bcc8f9d004ffeac71656c01.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-8f2b481b7fd9bd745e620b7c01a18df2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-a4842373fc20cc42b8e023a329761915.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-aded9dc1dc9361363ad0b426c2ff1846.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-bfce28c0e44bc8d1824d48fbec5075e2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-c5a372c145ce25ce712959cd3b6df35e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-d87a07bdc461bf81e43447ca0620d71d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-fcac2d6a6a739e8ceb946ac99200d9f1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-0699098e769a2d80e60f33dbb3332b61.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-272ae9468b7883e5cf61873a17271fb4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-66ac49ef3f48ac9482049e1ab57a53e9.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-71915ab0b1cc7350091ef7073a312d16.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-94f94e608d647b1b433f4d0ecc21e023.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-0699098e769a2d80e60f33dbb3332b61.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-272ae9468b7883e5cf61873a17271fb4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-559dcf17d281e285b7f09f943b9706de.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-66ac49ef3f48ac9482049e1ab57a53e9.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-71915ab0b1cc7350091ef7073a312d16.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-8f2b481b7fd9bd745e620b7c01a18df2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a1f9d85a8243b884d40e74f656c55e75.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-fcac2d6a6a739e8ceb946ac99200d9f1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m3-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m3-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m4-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.

… 153 output lines omitted here; the complete original log is linked below …

ERROR: --> Regression loading /tmp/tester/gimp-full-data/psp/gimp-issues/issue-10072-ZDI-CAN-22096.psp. Loading unexpectedly failed.
ERROR: --> Plug-in crashed while loading /tmp/tester/gimp-full-data/psp/gimp-issues/issue-16205-poc.psp.

… 15 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-qoi-load' not found!
ERROR: --> Plug-in procedure 'file-qoi-load' not found!

… 64 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-wmf-load' not found!

… 80 output lines omitted here; the complete original log is linked below …
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6e3914f26bcc8f9d004ffeac71656c01.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-80e163ebface8b0d2fbf9823bca02936.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-8f2b481b7fd9bd745e620b7c01a18df2.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-9a3e0c7b687b526987e2270541002d47.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-a4842373fc20cc42b8e023a329761915.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-aded9dc1dc9361363ad0b426c2ff1846.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-b977e74d9de1f6689fdd84c4e38830f5.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-bfce28c0e44bc8d1824d48fbec5075e2.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-c5a372c145ce25ce712959cd3b6df35e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-d87a07bdc461bf81e43447ca0620d71d.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-fcac2d6a6a739e8ceb946ac99200d9f1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-0699098e769a2d80e60f33dbb3332b61.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-272ae9468b7883e5cf61873a17271fb4.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-66ac49ef3f48ac9482049e1ab57a53e9.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-71915ab0b1cc7350091ef7073a312d16.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-80e163ebface8b0d2fbf9823bca02936.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-94f94e608d647b1b433f4d0ecc21e023.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-b977e74d9de1f6689fdd84c4e38830f5.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-0699098e769a2d80e60f33dbb3332b61.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-272ae9468b7883e5cf61873a17271fb4.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-559dcf17d281e285b7f09f943b9706de.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-66ac49ef3f48ac9482049e1ab57a53e9.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-71915ab0b1cc7350091ef7073a312d16.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-80e163ebface8b0d2fbf9823bca02936.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-8f2b481b7fd9bd745e620b7c01a18df2.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-9a3e0c7b687b526987e2270541002d47.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a1f9d85a8243b884d40e74f656c55e75.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-b977e74d9de1f6689fdd84c4e38830f5.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-fcac2d6a6a739e8ceb946ac99200d9f1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m3-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m3-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m4-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/psp/gimp-issues/issue-10072-ZDI-CAN-22096.psp
/tmp/tester/gimp-full-data/psp/gimp-issues/issue-16205-poc.psp

--------------------------------
INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/builds/gimp/x86_64-tests-on/manifest.json).

## tests OFF — passed entries

<details>
<summary>/usr/bin/gimp-test-clipboard-3.2 — Passed (exit 0)</summary>

Installed file-plug-in framework needs the matching complete import/export corpus and expected-result INI lists; a one-PNG smoke fixture does not satisfy full acceptance.

Prerequisites: private Xvfb and two independent installed clipboard processes; byte-for-byte transfer oracle for primary, secondary and clipboard selections.

Environment:

```json
{
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
python3 -c 'import subprocess,sys,pathlib,time
p=sys.argv[1];root=pathlib.Path('"'"'/tmp/tester/clipboard-check'"'"');root.mkdir(exist_ok=True)
for selection in ['"'"'primary'"'"','"'"'secondary'"'"','"'"'clipboard'"'"']:
 for target,data in [('"'"'UTF8_STRING'"'"','"'"'clipboard UTF-8 验收\n'"'"'.encode()),('"'"'application/octet-stream'"'"',bytes(range(256)))]:
  src=root/'"'"'input'"'"';dst=root/'"'"'output'"'"';src.write_bytes(data)
  if dst.exists():dst.unlink()
  owner=subprocess.Popen([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-c'"'"',str(src)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  try:
   ready=False
   for attempt in range(50):
    listing=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-l'"'"'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if target in listing.stdout:ready=True;break
    time.sleep(.1)
   assert ready,listing.stdout
   r=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-p'"'"',str(dst)]);assert r.returncode==0 and dst.exists() and dst.read_bytes()==data
   print('"'"'PASS'"'"',selection,target,len(data),'"'"'bytes matched'"'"',flush=True)
  finally:
   owner.terminate();out=owner.communicate(timeout=5)[0];sys.stdout.buffer.write(out);sys.stdout.flush()
' /usr/bin/gimp-test-clipboard-3.2
```

Exit: 0.

**Output:**

```text

(process:121): Gtk-WARNING **: 17:06:11.568: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS primary UTF8_STRING 23 bytes matched

(process:117): Gtk-WARNING **: 17:06:11.492: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:128): Gtk-WARNING **: 17:06:11.696: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS primary application/octet-stream 256 bytes matched

(process:123): Gtk-WARNING **: 17:06:11.625: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:135): Gtk-WARNING **: 17:06:11.838: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS secondary UTF8_STRING 23 bytes matched

(process:130): Gtk-WARNING **: 17:06:11.762: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:144): Gtk-WARNING **: 17:06:12.152: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS secondary application/octet-stream 256 bytes matched

(process:137): Gtk-WARNING **: 17:06:11.899: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:151): Gtk-WARNING **: 17:06:12.326: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS clipboard UTF8_STRING 23 bytes matched

(process:146): Gtk-WARNING **: 17:06:12.249: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:158): Gtk-WARNING **: 17:06:12.466: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS clipboard application/octet-stream 256 bytes matched

(process:153): Gtk-WARNING **: 17:06:12.386: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/gimp/3.0/plug-ins/test-sphere-v3/test-sphere-v3.scm — Passed (exit 0)</summary>

The three real procedure calls and all exported PNGs passed dimension, pixel-content and visual checks.

Environment:

```json
{
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
/usr/sbin/gimp-3.2 --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'import os;from pathlib import Path
code=Path('"'"'/bundle/gimp-api-case.py'"'"').read_text()
for case in ['"'"'sphere-default'"'"','"'"'sphere-horizontal'"'"','"'"'sphere-vertical'"'"']:
 os.environ['"'"'GIMP_CASE'"'"']=case;os.environ['"'"'GIMP_CASE_RESULT'"'"']='"'"'/tmp/tester/gimp-acceptance-images/'"'"'+case+'"'"'.json'"'"';exec(compile(code,'"'"'/bundle/gimp-api-case.py'"'"','"'"'exec'"'"'))' --quit
```

Exit: 0.

**Output:**

```text

(gimp:112): Gtk-WARNING **: 03:42:08.172: Locale not supported by C library.
	Using the fallback 'C' locale.

(gimp:112): GLib-CRITICAL **: 03:42:08.625: g_file_test: assertion 'filename != NULL' failed

(gimp:112): GLib-CRITICAL **: 03:42:08.625: g_file_test: assertion 'filename != NULL' failed
Could not access portal: Error spawning command line “dbus-launch --autolaunch=bc6c3da7d52848fdae8b7568e35655fd --binary-syntax --close-stderr”: Child process exited with code 1Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x

(spyro-plus.py:133): Gtk-WARNING **: 03:42:11.636: Locale not supported by C library.
	Using the fallback 'C' locale.

(python-console.py:145): Gtk-WARNING **: 03:42:13.260: Locale not supported by C library.
	Using the fallback 'C' locale.

(histogram-export.py:171): Gtk-WARNING **: 03:42:17.013: Locale not supported by C library.
	Using the fallback 'C' locale.
env: 'gjs': No such file or directory
/usr/sbin/gimp-3.2: LibGimpBase-WARNING: gimp: gimp_wire_read(): unexpected EOF

(goat-exercise-py3.py:272): Gtk-WARNING **: 03:42:28.669: Locale not supported by C library.
	Using the fallback 'C' locale.
gui_dbus_name_lost: connection to the bus cannot be established.

(file-png:305): LibGimp-WARNING **: 03:42:39.694: file-png: gimp_flush(): error: Broken pipe
GIMP_ACCEPTANCE_JSON {"case": "sphere-default", "parameters": {"adjustment": 100, "adjustment-2": 45.0, "toggle": true, "option": 0, "background": "white", "sphere-color": "red", "font": "DejaVu Sans Book"}, "images": [{"file": "/tmp/tester/gimp-acceptance-images/sphere-default-0.png", "width": 375, "height": 250, "export_status": "3", "procedure_succeeded": true}], "procedure": "script-fu-test-sphere-v3", "available_font_names": ["Monospace", "Monospace Bold", "Monospace Bold Italic", "Monospace Italic", "Sans-serif", "Sans-serif Bold", "Sans-serif Bold Italic", "Sans-serif Italic", "Serif", "Serif Bold", "Serif Bold Italic", "Serif Italic", "DejaVu Math TeX Gyre Regular", "DejaVu Sans Bold", "DejaVu Sans Bold Oblique", "DejaVu Sans Book", "DejaVu Sans Condensed", "DejaVu Sans Condensed Bold", "DejaVu Sans Condensed Bold Oblique", "DejaVu Sans Condensed Oblique", "DejaVu Sans ExtraLight", "DejaVu Sans Mono Bold", "DejaVu Sans Mono Bold Oblique", "DejaVu Sans Mono Book", "DejaVu Sans Mono Oblique", "DejaVu Sans Oblique", "DejaVu Serif Bold", "DejaVu Serif Bold Italic", "DejaVu Serif Book", "DejaVu Serif Condensed", "DejaVu Serif Condensed Bold", "DejaVu Serif Condensed Bold Italic", "DejaVu Serif Condensed Italic", "DejaVu Serif Italic"], "pdb_status": "3", "expected_dimensions": [375, 250], "status": "PASS"}
GIMP_ACCEPTANCE_JSON {"case": "sphere-horizontal", "parameters": {"adjustment": 100, "adjustment-2": 0.0, "toggle": false, "option": 0, "background": "white", "sphere-color": "red", "font": "DejaVu Sans Book"}, "images": [{"file": "/tmp/tester/gimp-acceptance-images/sphere-horizontal-0.png", "width": 375, "height": 250, "export_status": "3", "procedure_succeeded": true}], "procedure": "script-fu-test-sphere-v3", "available_font_names": ["Monospace", "Monospace Bold", "Monospace Bold Italic", "Monospace Italic", "Sans-serif", "Sans-serif Bold", "Sans-serif Bold Italic", "Sans-serif Italic", "Serif", "Serif Bold", "Serif Bold Italic", "Serif Italic", "DejaVu Math TeX Gyre Regular", "DejaVu Sans Bold", "DejaVu Sans Bold Oblique", "DejaVu Sans Book", "DejaVu Sans Condensed", "DejaVu Sans Condensed Bold", "DejaVu Sans Condensed Bold Oblique", "DejaVu Sans Condensed Oblique", "DejaVu Sans ExtraLight", "DejaVu Sans Mono Bold", "DejaVu Sans Mono Bold Oblique", "DejaVu Sans Mono Book", "DejaVu Sans Mono Oblique", "DejaVu Sans Oblique", "DejaVu Serif Bold", "DejaVu Serif Bold Italic", "DejaVu Serif Book", "DejaVu Serif Condensed", "DejaVu Serif Condensed Bold", "DejaVu Serif Condensed Bold Italic", "DejaVu Serif Condensed Italic", "DejaVu Serif Italic"], "pdb_status": "3", "expected_dimensions": [375, 250], "status": "PASS"}
GIMP_ACCEPTANCE_JSON {"case": "sphere-vertical", "parameters": {"adjustment": 100, "adjustment-2": 180.0, "toggle": false, "option": 1, "background": "white", "sphere-color": "red", "font": "DejaVu Sans Book"}, "images": [{"file": "/tmp/tester/gimp-acceptance-images/sphere-vertical-0.png", "width": 250, "height": 375, "export_status": "3", "procedure_succeeded": true}], "procedure": "script-fu-test-sphere-v3", "available_font_names": ["Monospace", "Monospace Bold", "Monospace Bold Italic", "Monospace Italic", "Sans-serif", "Sans-serif Bold", "Sans-serif Bold Italic", "Sans-serif Italic", "Serif", "Serif Bold", "Serif Bold Italic", "Serif Italic", "DejaVu Math TeX Gyre Regular", "DejaVu Sans Bold", "DejaVu Sans Bold Oblique", "DejaVu Sans Book", "DejaVu Sans Condensed", "DejaVu Sans Condensed Bold", "DejaVu Sans Condensed Bold Oblique", "DejaVu Sans Condensed Oblique", "DejaVu Sans ExtraLight", "DejaVu Sans Mono Bold", "DejaVu Sans Mono Bold Oblique", "DejaVu Sans Mono Book", "DejaVu Sans Mono Oblique", "DejaVu Sans Oblique", "DejaVu Serif Bold", "DejaVu Serif Bold Italic", "DejaVu Serif Book", "DejaVu Serif Condensed", "DejaVu Serif Condensed Bold", "DejaVu Serif Condensed Bold Italic", "DejaVu Serif Condensed Italic", "DejaVu Serif Italic"], "pdb_status": "3", "expected_dimensions": [250, 375], "status": "PASS"}
batch command executed successfully
/usr/sbin/gimp-3.2: Gimp-Widgets-CRITICAL: gimp_device_info_save_tool: assertion 'GIMP_IS_DEVICE_INFO (info)' failed
INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"
(gimp:112): Gimp-Core-WARNING **: 03:42:41.988: gimp_finalize: list of contexts not empty upon exit (4 contexts left)

stale context: (null) (of type GimpStrokeOptions)
stale context: (null) (of type GimpFillOptions)
stale context: (null) (of type GimpStrokeOptions)
stale context: (null) (of type GimpFillOptions)
```

The complete original output is retained in the profile archive linked in the appendix.

Subcases:

```json
[
  {
    "case": "sphere-default",
    "status": "PASS",
    "parameters": {
      "adjustment": 100,
      "adjustment-2": 45.0,
      "toggle": true,
      "option": 0,
      "background": "white",
      "sphere-color": "red",
      "font": "DejaVu Sans Book"
    },
    "pdb_status": "3",
    "exit_code": 0
  },
  {
    "case": "sphere-horizontal",
    "status": "PASS",
    "parameters": {
      "adjustment": 100,
      "adjustment-2": 0.0,
      "toggle": false,
      "option": 0,
      "background": "white",
      "sphere-color": "red",
      "font": "DejaVu Sans Book"
    },
    "pdb_status": "3",
    "exit_code": 0
  },
  {
    "case": "sphere-vertical",
    "status": "PASS",
    "parameters": {
      "adjustment": 100,
      "adjustment-2": 180.0,
      "toggle": false,
      "option": 1,
      "background": "white",
      "sphere-color": "red",
      "font": "DejaVu Sans Book"
    },
    "pdb_status": "3",
    "exit_code": 0
  }
]
```

[sphere-default PNG](https://github.com/berial23/openRuyi/blob/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/OFF/final-installed-tests/supplements/supplement10/sphere-default-0.png)

![sphere-default PNG](https://raw.githubusercontent.com/berial23/openRuyi/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/OFF/final-installed-tests/supplements/supplement10/sphere-default-0.png)

[sphere-horizontal PNG](https://github.com/berial23/openRuyi/blob/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/OFF/final-installed-tests/supplements/supplement10/sphere-horizontal-0.png)

![sphere-horizontal PNG](https://raw.githubusercontent.com/berial23/openRuyi/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/OFF/final-installed-tests/supplements/supplement10/sphere-horizontal-0.png)

[sphere-vertical PNG](https://github.com/berial23/openRuyi/blob/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/OFF/final-installed-tests/supplements/supplement10/sphere-vertical-0.png)

![sphere-vertical PNG](https://raw.githubusercontent.com/berial23/openRuyi/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/OFF/final-installed-tests/supplements/supplement10/sphere-vertical-0.png)

[PNG validation script](https://github.com/berial23/openRuyi/blob/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/OFF/final-installed-tests/image-verification/verify-png.py) · [PNG and visual verification results](https://github.com/berial23/openRuyi/blob/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/OFF/final-installed-tests/image-verification/results.json) · [Current commit input equality](https://github.com/berial23/openRuyi/blob/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/OFF/final-installed-tests/image-verification/current-input-equality.json).

</details>

## tests ON — skipped, prerequisite-limited and failed entries

<details open>
<summary>/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py — Failed (exit 64)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "GIMP_CASE": "batch-export",
  "GIMP_CASE_RESULT": "/tmp/tester/gimp-acceptance-images/batch-export.json",
  "GIMP_TESTS_CONFIG_FILE": "/tmp/tester/gimp-acceptance-config/batch-config.ini",
  "GIMP_TESTS_DATA_FOLDER": "/tmp/tester/gimp-full-data/",
  "GIMP_TESTS_LOG_FILE": "/tmp/tester/gimp-acceptance-images/batch-export-framework.log",
  "PYTHONPATH": "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins"
}
```

**Command and arguments:**

```sh
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'import sys;sys.path.insert(0,'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins'"'"');exec(compile(open('"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py'"'"').read(),'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py'"'"',"exec"))' --quit
```

Exit: 64.

**Output:**

```text
env: 'gjs': No such file or directory
/usr/sbin/gimp-console-3.2: LibGimpBase-WARNING: gimp: gimp_wire_read(): unexpected EOF

(script-fu:14466): scriptfu-WARNING **: 17:29:48.867: script_fu_add_resource_arg declared resource name is invalid Default

(script-fu:14466): scriptfu-WARNING **: 17:29:48.878: script_fu_add_resource_arg declared resource name is invalid Incandescent

(script-fu:14466): scriptfu-WARNING **: 17:29:48.888: script_fu_add_resource_arg declared resource name is invalid Coffee
GIMP-Warning: Welcome to GIMP 3.2.0!


GIMP file plug-in tests version 0.5

--- Starting export test run ---
--------------------------------
Running tests for bmp
    1. Using 1bpp indexed BMP...
batch command experienced a calling error:
Traceback (most recent call last):
  File "/usr/lib64/gimp/3.0/plug-ins/python-eval/python-eval.py", line 42, in code_eval
    exec(code, globals())
    ~~~~^^^^^^^^^^^^^^^^^
  File "<string>", line 1, in <module>
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py", line 54, in <module>
    runner.run_tests()
    ~~~~~~~~~~~~~~~~^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py", line 622, in run_tests
    test.execute(test_config, self.test_cfg.data_folder)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py", line 578, in execute
    self.run_test(group_config)
    ~~~~~~~~~~~~~^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 137, in run_test
    self.bmp_1bpp_indexed('test1-exp1.bmp',   "    1. Using 1bpp indexed BMP...")
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 89, in bmp_1bpp_indexed
    self.export_bmp(img, "1bpp-norle-nospace.bmp", 0, 0, 0)
    ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 62, in export_bmp
    pdb_config.set_property('num-drawables', 1)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: object of type `GimpProcedureConfig-file-bmp-export' does not have property `num-drawables'

Stopping at failing batch command [0]: import sys;sys.path.insert(0,'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins');exec(compile(open('/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py').read(),'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py',"exec"))
INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"
(gimp:14443): Gimp-Core-WARNING **: 17:29:51.285: gimp_finalize: list of contexts not empty upon exit (2 contexts left)

stale context: (null) (of type GimpStrokeOptions)
stale context: PDB Context (of type GimpPDBContext)
```

**Captured generated stdout:**

```json
{
  "path": "supplements/supplement09/batch-export-framework.log"
}
```

```text
2026-12-18 17:29:50,980 | root | INFO | 
GIMP file plug-in tests version 0.5

--- Starting export test run ---
--------------------------------
2026-12-18 17:29:50,980 | root | INFO | Running tests for bmp
2026-12-18 17:29:50,980 | root | INFO |     1. Using 1bpp indexed BMP...
```

The complete original output is retained in the profile archive linked in the appendix.

Subcases:

```json
[]
```

Export checks:

```json
{
  "success_messages": 0,
  "failure_messages": 0,
  "upstream_summary_not_implemented": true
}
```

</details>

<details open>
<summary>/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-import-tests.py — Failed (exit 0)</summary>

Environment:

```json
{
  "DISPLAY": ":99",
  "GIMP_CASE": "batch-import",
  "GIMP_CASE_RESULT": "/tmp/tester/gimp-acceptance-images/batch-import.json",
  "GIMP_TESTS_CONFIG_FILE": "/tmp/tester/gimp-acceptance-config/batch-config.ini",
  "GIMP_TESTS_DATA_FOLDER": "/tmp/tester/gimp-full-data/",
  "GIMP_TESTS_LOG_FILE": "/tmp/tester/gimp-acceptance-images/batch-import-framework.log",
  "PYTHONPATH": "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins"
}
```

**Command and arguments:**

```sh
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'import sys;sys.path.insert(0,'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins'"'"');exec(compile(open('"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-import-tests.py'"'"').read(),'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-import-tests.py'"'"',"exec"))' --quit
```

Exit: 0.

**Output:**

```text
env: 'gjs': No such file or directory
/usr/sbin/gimp-console-3.2: LibGimpBase-WARNING: gimp: gimp_wire_read(): unexpected EOF

(script-fu:7680): scriptfu-WARNING **: 17:21:07.596: script_fu_add_resource_arg declared resource name is invalid Default

(script-fu:7680): scriptfu-WARNING **: 17:21:07.606: script_fu_add_resource_arg declared resource name is invalid Incandescent

(script-fu:7680): scriptfu-WARNING **: 17:21:07.614: script_fu_add_resource_arg declared resource name is invalid Coffee
GIMP-Warning: Welcome to GIMP 3.2.0!

GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/q/rgb24jpeg.bmp' is not a valid BMP file

GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/q/rgb24png.bmp' is not a valid BMP file

GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/b/badbitcount.bmp' is not a valid BMP file

GIMP-Error: Calling error for procedure 'file-bmp-load':
'/tmp/tester/gimp-full-data/bmp/bmpsuite/b/badplanes.bmp' is not a valid BMP file

GIMP-Error: Calling error for procedure 'file-bmp-load':
Unsupported or invalid image width: -127
… 150 output lines omitted here; the complete original log is linked below …
Failed to read frame 1. Possibly corrupt animation.
Error reading compressed data. Error reading from file.

… 19 output lines omitted here; the complete original log is linked below …
** (file-fli:8595): WARNING **: 17:22:00.368: Failed to read frame 2. Possibly corrupt animation.
Error reading compressed data. Error reading from file.
GIF: bogus character 0x00, ignoring.
… 48 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-gif-load':
Error reading compressed image data. Image may be corrupt!

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-gif-load':
Error reading screen descriptor. Image may be corrupt!

… 406 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xc1n0g08.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xc9n2c08.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xcrn0g04.png'. File corrupted?

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xcsn0g01.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xd0n2c08.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xd3n2c08.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xd9n2c08.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xdtn0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xhdn0g08.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xlfn0g04.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs1n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs2n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs4n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs7n0g01.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_crc.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_length.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_private_critical.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_type.png'. File corrupted?

… 8 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_16bit_palette.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_1bit_alpha.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_bit_depth.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_color_type.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_compression_method.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_filter_method.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_image_size.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_interlace_method.png'. File corrupted?

… 12 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/length_ihdr.png'. File corrupted?

… 10 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_idat.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_ihdr.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_plte.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_plte_2.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/multiple_ihdr.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/multiple_plte.png'. File corrupted?

… 10 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/plte_after_idat.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/plte_empty.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/plte_length_mod_three.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_compression_method.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_filter_method.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_filter_type.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_interlace_method.png'. File corrupted?

… 22 output lines omitted here; the complete original log is linked below …
libpng warning: tRNS: invalid
Error loading PNG file: Not enough image data
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_0.png'. File corrupted?

Error loading PNG file: Not enough image data
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_1.png'. File corrupted?

Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib.png'. File corrupted?

Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib_2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/unknown_filter_type.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/x00n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/xcrn0g04.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/xlfn0g04.png'. File corrupted?

… 9 output lines omitted here; the complete original log is linked below …
libpng warning: bKGD: duplicate
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/18288f761922f9b9b00e927eaeb9e707.png'. File corrupted?

… 10 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/463d3570f92a6b6ecba0cc4fd9a7a384.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/4aae896ba900c48c63cffc0cc9f8c4dc.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
libpng warning: bKGD: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/586914b5d01d3889fb7bb5c44fe29771.png'. File corrupted?

… 8 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/71dd006377602359ebd2cbe7b9eaab09.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/743b8442c69efbc457af7376af71b44c.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/7ce702ec69b7af26b3218d1278520bce.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/817f96555e2d683e7b12f778c4e38022.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: sCAL: bad width format
Error loading PNG file: IHDR: out of place
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/9032e447e32e09aef5b7de2fab42494d.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: sPLT: out of place
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/94e1bdbb03c42581d8407602634636ea.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/a1d1aafb5bca660229f8e9fc65291eab.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/b583e48e218193e4c287f033931a6314.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/bd927c8547634cdbdd22af0afe818a9b.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
libpng warning: gAMA: out of place
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c53911b0385c34a8204c30fdc14ea5cc.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/d3ffec5786387c590721e674d705f16e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/e585afb2ecf50c04eaf0dedb71602cb8.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/ea01d6c175bb25dc75757cf8a5793822.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f23a99688fa66359f6186678e6b2f14a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f427b6bee1acd1fea3ec953bc556a18a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f5e7b9db8e8d002a26304f5c81889ee1.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f85c09bb72db5a572d24b8d3a0d56542.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/fde6410fe7fb87f095bc855279d5beab.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

libpng warning: bKGD: invalid gray level
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-586914b5d01d3889fb7bb5c44fe29771.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-71dd006377602359ebd2cbe7b9eaab09.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-817f96555e2d683e7b12f778c4e38022.png'. File corrupted?

Error loading PNG file: IHDR: out of place
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-9032e447e32e09aef5b7de2fab42494d.png'. File corrupted?

libpng warning: sPLT: out of place
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-94e1bdbb03c42581d8407602634636ea.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-c53911b0385c34a8204c30fdc14ea5cc.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-d3ffec5786387c590721e674d705f16e.png'. File corrupted?

libpng warning: bKGD: invalid
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-e585afb2ecf50c04eaf0dedb71602cb8.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-ea01d6c175bb25dc75757cf8a5793822.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-f23a99688fa66359f6186678e6b2f14a.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-04c2707d63235dd5ab2c66ee98a36521.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-0699098e769a2d80e60f33dbb3332b61.png'. File corrupted?

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-19e0d1d0dfe97dca39e9d449c6b8b3d2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-1b5df699719c4a7cc8314ab9af139405.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: iTXt: CRC error
Error loading PNG file: IdND: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-1fc0c0de88608a9445d6f98a544b5abc.png'. File corrupted?

libpng warning: sRGd: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-272ae9468b7883e5cf61873a17271fb4.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-49e39033e275de9786d8c41f834c710b.png'. File corrupted?

libpng warning: Ignoring invalid time value
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-4bdd87fd0324f0a3d84d6905d17e1731.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-585dd0ac594e8226c49ae7986b8f47d3.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-58d30745083f25952342caafb6ee5f37.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-5ae377bebf643e2e53ba7038103e48c4.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-5e149c14dc7b7c16ff6bcedd1625ca31.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: Ignoring invalid time value
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-5efba06832cc674ae5d290ba7ebc2533.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-6593e140dba21ccb8c8724f8fe88fdb6.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-6e3914f26bcc8f9d004ffeac71656c01.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-7dc9db3d3e510156c619273f8f913cbe.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-814fcedc62fe4e43923c042ff1d6747f.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: wEND: CRC error
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-94f94e608d647b1b433f4d0ecc21e023.png'. File corrupted?

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: iCCP: bad compression method
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-9bec9d0461c0ef0f5faf16d0d4bdcc13.png'. File corrupted?

libpng warning: tRNS: invalid
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-9eb5b67f01da30f0e16062004c343e4a.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-a1f9d85a8243b884d40e74f656c55e75.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-aded9dc1dc9361363ad0b426c2ff1846.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: iCCP: profile 'icc': 'CMYK': invalid ICC profile color space
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-bfce28c0e44bc8d1824d48fbec5075e2.png'. File corrupted?

libpng warning: cHRM: CRC error
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-c5a372c145ce25ce712959cd3b6df35e.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-cb265e4ae8967567fca5b0ecd58b90cb.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: sBIT: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-d4b25a2b8b5fcec0a3e284579d539f35.png'. File corrupted?

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-d87a07bdc461bf81e43447ca0620d71d.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-e275d32a37943b0d5eeb86ffb04b7cf2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png'. File corrupted?

libpng warning: mkBT: CRC error
Error loading PNG file: IDAT: incorrect data check
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-19e0d1d0dfe97dca39e9d449c6b8b3d2.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

libpng warning: iTXt: bad keyword
Error loading PNG file: IdND: unhandled critical chunk
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-1fc0c0de88608a9445d6f98a544b5abc.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: IDAT: incorrect data check
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-49e39033e275de9786d8c41f834c710b.png'. File corrupted?

libpng warning: Ignoring invalid time value
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-4bdd87fd0324f0a3d84d6905d17e1731.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: IDAT: invalid distance code
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-585dd0ac594e8226c49ae7986b8f47d3.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-58d30745083f25952342caafb6ee5f37.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-5e149c14dc7b7c16ff6bcedd1625ca31.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6593e140dba21ccb8c8724f8fe88fdb6.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: PLTE: ignored in grayscale PNG
Error loading PNG file: Not enough image data
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

libpng warning: bKGD: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6e3914f26bcc8f9d004ffeac71656c01.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

libpng warning: wEND: CRC error
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: hIST: out of place
Error loading PNG file: IENc: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-aded9dc1dc9361363ad0b426c2ff1846.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
libpng warning: iCCP: profile 'icc': 'CMYK': invalid ICC profile color space
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-bfce28c0e44bc8d1824d48fbec5075e2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-c5a372c145ce25ce712959cd3b6df35e.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-d87a07bdc461bf81e43447ca0620d71d.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: pIST: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

libpng warning: pHYs: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-0699098e769a2d80e60f33dbb3332b61.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-272ae9468b7883e5cf61873a17271fb4.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

libpng warning: zTXt: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-66ac49ef3f48ac9482049e1ab57a53e9.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: vpAg: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-814fcedc62fe4e43923c042ff1d6747f.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-94f94e608d647b1b433f4d0ecc21e023.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-a1f9d85a8243b884d40e74f656c55e75.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
libpng warning: zTXt: CRC error
Error loading PNG file: IDAT: invalid code -- missing end-of-block
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-d87a07bdc461bf81e43447ca0620d71d.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-e275d32a37943b0d5eeb86ffb04b7cf2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-0699098e769a2d80e60f33dbb3332b61.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-272ae9468b7883e5cf61873a17271fb4.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: tEXt: CRC error
Error loading PNG file: IDAT: invalid distance too far back
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

libpng warning: zTXt: invalid distance too far back
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-66ac49ef3f48ac9482049e1ab57a53e9.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
libpng warning: tEXt: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a1f9d85a8243b884d40e74f656c55e75.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: zTXt: invalid distance too far back
Error loading PNG file: IDAT: invalid code -- missing end-of-block
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

libpng warning: iCCP: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m5-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m5-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m6-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m6-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

libpng warning: Ignoring invalid time value
Error loading PNG file: IDAT: missing LZ dictionary
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m7-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m7-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
(file-png:11951): LibGimp-WARNING **: 17:25:48.700: file-png: gimp_flush(): error: Broken pipe
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m8-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m8-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 29 output lines omitted here; the complete original log is linked below …

(file-psp:13007): LibGimp-CRITICAL **: 17:27:32.025: gimp_palette_set_colormap: assertion 'GIMP_IS_PALETTE (palette)' failed
Paint Shop Pro image-Warning: Unsupported layer type Group (Group - Raster 1)
… 28 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-psp-load':
Error: Unsupported palette size

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-psp-load':
Error reading creator keyword data

… 12788 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!

… 31 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!

… 97 output lines omitted here; the complete original log is linked below …

ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/pngsuite/xcsn0g01.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/private_filter_type.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_0.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib_2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/unknown_filter_type.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/18288f761922f9b9b00e927eaeb9e707.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/586914b5d01d3889fb7bb5c44fe29771.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/9032e447e32e09aef5b7de2fab42494d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/94e1bdbb03c42581d8407602634636ea.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/bd927c8547634cdbdd22af0afe818a9b.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c53911b0385c34a8204c30fdc14ea5cc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-586914b5d01d3889fb7bb5c44fe29771.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-9032e447e32e09aef5b7de2fab42494d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-94e1bdbb03c42581d8407602634636ea.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-c53911b0385c34a8204c30fdc14ea5cc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-d3ffec5786387c590721e674d705f16e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-e585afb2ecf50c04eaf0dedb71602cb8.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-04c2707d63235dd5ab2c66ee98a36521.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-1b5df699719c4a7cc8314ab9af139405.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-1fc0c0de88608a9445d6f98a544b5abc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-272ae9468b7883e5cf61873a17271fb4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-4bdd87fd0324f0a3d84d6905d17e1731.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-5ae377bebf643e2e53ba7038103e48c4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-5e149c14dc7b7c16ff6bcedd1625ca31.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-5efba06832cc674ae5d290ba7ebc2533.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-814fcedc62fe4e43923c042ff1d6747f.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-8f2b481b7fd9bd745e620b7c01a18df2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-94f94e608d647b1b433f4d0ecc21e023.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-9bec9d0461c0ef0f5faf16d0d4bdcc13.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-9eb5b67f01da30f0e16062004c343e4a.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-bfce28c0e44bc8d1824d48fbec5075e2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-c5a372c145ce25ce712959cd3b6df35e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-d4b25a2b8b5fcec0a3e284579d539f35.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-d87a07bdc461bf81e43447ca0620d71d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-19e0d1d0dfe97dca39e9d449c6b8b3d2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-1fc0c0de88608a9445d6f98a544b5abc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-49e39033e275de9786d8c41f834c710b.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-4bdd87fd0324f0a3d84d6905d17e1731.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-559dcf17d281e285b7f09f943b9706de.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-585dd0ac594e8226c49ae7986b8f47d3.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-5e149c14dc7b7c16ff6bcedd1625ca31.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6593e140dba21ccb8c8724f8fe88fdb6.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6bfb149151f58d124d6fa76eaad75520.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6e3914f26bcc8f9d004ffeac71656c01.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-8f2b481b7fd9bd745e620b7c01a18df2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-a4842373fc20cc42b8e023a329761915.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-aded9dc1dc9361363ad0b426c2ff1846.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-bfce28c0e44bc8d1824d48fbec5075e2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-c5a372c145ce25ce712959cd3b6df35e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-d87a07bdc461bf81e43447ca0620d71d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-fcac2d6a6a739e8ceb946ac99200d9f1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-0699098e769a2d80e60f33dbb3332b61.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-272ae9468b7883e5cf61873a17271fb4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-66ac49ef3f48ac9482049e1ab57a53e9.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-71915ab0b1cc7350091ef7073a312d16.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-94f94e608d647b1b433f4d0ecc21e023.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-0699098e769a2d80e60f33dbb3332b61.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-272ae9468b7883e5cf61873a17271fb4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-559dcf17d281e285b7f09f943b9706de.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-66ac49ef3f48ac9482049e1ab57a53e9.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-71915ab0b1cc7350091ef7073a312d16.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-8f2b481b7fd9bd745e620b7c01a18df2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a1f9d85a8243b884d40e74f656c55e75.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-fcac2d6a6a739e8ceb946ac99200d9f1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m3-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m3-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m4-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.

… 153 output lines omitted here; the complete original log is linked below …

ERROR: --> Regression loading /tmp/tester/gimp-full-data/psp/gimp-issues/issue-10072-ZDI-CAN-22096.psp. Loading unexpectedly failed.
ERROR: --> Plug-in crashed while loading /tmp/tester/gimp-full-data/psp/gimp-issues/issue-16205-poc.psp.

… 15 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-qoi-load' not found!
ERROR: --> Plug-in procedure 'file-qoi-load' not found!

… 64 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-wmf-load' not found!

… 80 output lines omitted here; the complete original log is linked below …
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6e3914f26bcc8f9d004ffeac71656c01.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-80e163ebface8b0d2fbf9823bca02936.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-8f2b481b7fd9bd745e620b7c01a18df2.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-9a3e0c7b687b526987e2270541002d47.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-a4842373fc20cc42b8e023a329761915.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-aded9dc1dc9361363ad0b426c2ff1846.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-b977e74d9de1f6689fdd84c4e38830f5.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-bfce28c0e44bc8d1824d48fbec5075e2.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-c5a372c145ce25ce712959cd3b6df35e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-d87a07bdc461bf81e43447ca0620d71d.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-fcac2d6a6a739e8ceb946ac99200d9f1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-0699098e769a2d80e60f33dbb3332b61.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-272ae9468b7883e5cf61873a17271fb4.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-66ac49ef3f48ac9482049e1ab57a53e9.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-71915ab0b1cc7350091ef7073a312d16.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-80e163ebface8b0d2fbf9823bca02936.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-94f94e608d647b1b433f4d0ecc21e023.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-b977e74d9de1f6689fdd84c4e38830f5.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-0699098e769a2d80e60f33dbb3332b61.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-272ae9468b7883e5cf61873a17271fb4.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-559dcf17d281e285b7f09f943b9706de.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-66ac49ef3f48ac9482049e1ab57a53e9.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-71915ab0b1cc7350091ef7073a312d16.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-80e163ebface8b0d2fbf9823bca02936.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-8f2b481b7fd9bd745e620b7c01a18df2.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-9a3e0c7b687b526987e2270541002d47.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a1f9d85a8243b884d40e74f656c55e75.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-b977e74d9de1f6689fdd84c4e38830f5.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-fcac2d6a6a739e8ceb946ac99200d9f1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m3-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m3-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m4-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/psp/gimp-issues/issue-10072-ZDI-CAN-22096.psp
/tmp/tester/gimp-full-data/psp/gimp-issues/issue-16205-poc.psp

--------------------------------
INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"
```

**Captured generated stdout:**

```json
{
  "path": "supplements/supplement09/batch-import-framework.log"
}
```

```text
2026-12-18 17:21:09,453 | root | INFO | 
GIMP file plug-in tests version 0.5

--- Starting import test run ---
--------------------------------
2026-12-18 17:21:09,457 | root | INFO | 
Testing avif import using file-heif-av1-load...

2026-12-18 17:21:14,697 | root | INFO | 
----- Test result totals -----
Total avif tests: 21
Tests failed: 0
Tests todo: 0
2026-12-18 17:21:14,697 | root | INFO | 
Finished testing avif

2026-12-18 17:21:14,697 | root | INFO | 
Testing bmp import using file-bmp-load...

2026-12-18 17:21:30,957 | root | INFO | 
----- Test result totals -----
Total bmp tests: 91
Tests failed: 0
Tests todo: 0
… 609 output lines omitted here; the complete original log is linked below …
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6bfb149151f58d124d6fa76eaad75520.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6e3914f26bcc8f9d004ffeac71656c01.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-80e163ebface8b0d2fbf9823bca02936.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-8f2b481b7fd9bd745e620b7c01a18df2.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-9a3e0c7b687b526987e2270541002d47.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-a4842373fc20cc42b8e023a329761915.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-aded9dc1dc9361363ad0b426c2ff1846.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-b977e74d9de1f6689fdd84c4e38830f5.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-bfce28c0e44bc8d1824d48fbec5075e2.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-c5a372c145ce25ce712959cd3b6df35e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-d87a07bdc461bf81e43447ca0620d71d.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-fcac2d6a6a739e8ceb946ac99200d9f1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-0699098e769a2d80e60f33dbb3332b61.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-272ae9468b7883e5cf61873a17271fb4.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-66ac49ef3f48ac9482049e1ab57a53e9.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-71915ab0b1cc7350091ef7073a312d16.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-80e163ebface8b0d2fbf9823bca02936.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-94f94e608d647b1b433f4d0ecc21e023.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-b977e74d9de1f6689fdd84c4e38830f5.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-0699098e769a2d80e60f33dbb3332b61.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-272ae9468b7883e5cf61873a17271fb4.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-559dcf17d281e285b7f09f943b9706de.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-66ac49ef3f48ac9482049e1ab57a53e9.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-71915ab0b1cc7350091ef7073a312d16.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-80e163ebface8b0d2fbf9823bca02936.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-8f2b481b7fd9bd745e620b7c01a18df2.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-9a3e0c7b687b526987e2270541002d47.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a1f9d85a8243b884d40e74f656c55e75.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-b977e74d9de1f6689fdd84c4e38830f5.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-fcac2d6a6a739e8ceb946ac99200d9f1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m3-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m3-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m4-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/psp/gimp-issues/issue-10072-ZDI-CAN-22096.psp
/tmp/tester/gimp-full-data/psp/gimp-issues/issue-16205-poc.psp

--------------------------------
```

The complete original output is retained in the profile archive linked in the appendix.

Subcases:

```json
[
  "2026-12-18 17:27:36,183 | root | ERROR | --> Plug-in crashed while loading /tmp/tester/gimp-full-data/psp/gimp-issues/issue-16205-poc.psp.",
  "Tests crashed: 1",
  "Tests failed: 2 (including crashes)",
  "Total number of tests executed: 1577",
  "Total number of regressions: 120",
  "Total number of crashes: 1",
  "Total number of todo tests: 7"
]
```

</details>

<details open>
<summary>/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/test-file-plug-ins.py — Failed</summary>

Both installed import/export procedures were called noninteractively through the public GIMP procedure interface. Process return codes and framework verdicts are recorded separately.

Environment:

```json
{
  "DISPLAY": ":99",
  "GIMP_CASE": "plugin-import",
  "GIMP_CASE_RESULT": "/tmp/tester/gimp-acceptance-images/plugin-import.json",
  "GIMP_TESTS_CONFIG_FILE": "/tmp/tester/gimp-acceptance-config/batch-config.ini",
  "GIMP_TESTS_DATA_FOLDER": "/tmp/tester/gimp-full-data/",
  "GIMP_TESTS_LOG_FILE": "/tmp/tester/gimp-acceptance-images/plugin-import-framework.log",
  "PYTHONPATH": "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins"
}
```

**Command and arguments:**

```sh
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'exec(compile(open('"'"'/bundle/gimp-api-case.py'"'"').read(),'"'"'/bundle/gimp-api-case.py'"'"','"'"'exec'"'"'))' --quit
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'exec(compile(open('"'"'/bundle/gimp-api-case.py'"'"').read(),'"'"'/bundle/gimp-api-case.py'"'"','"'"'exec'"'"'))' --quit
```

Exit: per invocation; see the records below.

**Output:**

```text
COMMAND ["/usr/sbin/gimp-console-3.2", "--no-interface", "--no-data", "--no-splash", "--new-instance", "--batch-interpreter=python-fu-eval", "--batch", "exec(compile(open('/bundle/gimp-api-case.py').read(),'/bundle/gimp-api-case.py','exec'))", "--quit"]

(test-sphere-v3.scm:696): scriptfu-WARNING **: 17:11:57.330: script_fu_add_resource_arg declared resource name is invalid 2. Hardness 100

(test-sphere-v3.scm:696): scriptfu-WARNING **: 17:11:57.330: script_fu_add_resource_arg declared resource name is invalid Maple Leaves

(test-sphere-v3.scm:696): scriptfu-WARNING **: 17:11:57.330: script_fu_add_resource_arg declared resource name is invalid Deep Sea

(test-sphere-v3.scm:696): scriptfu-WARNING **: 17:11:57.331: script_fu_add_resource_arg declared resource name is invalid Default

(spyro-plus.py:699): Gtk-WARNING **: 17:11:57.844: Locale not supported by C library.
	Using the fallback 'C' locale.

(python-console.py:712): Gtk-WARNING **: 17:11:58.677: Locale not supported by C library.
	Using the fallback 'C' locale.

(histogram-export.py:739): Gtk-WARNING **: 17:12:00.394: Locale not supported by C library.
	Using the fallback 'C' locale.
env: 'gjs': No such file or directory
/usr/sbin/gimp-console-3.2: LibGimpBase-WARNING: gimp: gimp_wire_read(): unexpected EOF

(goat-exercise-py3.py:841): Gtk-WARNING **: 17:12:04.853: Locale not supported by C library.
	Using the fallback 'C' locale.

… 242 output lines omitted here; the complete original log is linked below …
Failed to read frame 1. Possibly corrupt animation.
Error reading compressed data. Error reading from file.

… 19 output lines omitted here; the complete original log is linked below …
** (file-fli:1771): WARNING **: 17:12:57.560: Failed to read frame 2. Possibly corrupt animation.
Error reading compressed data. Error reading from file.
Test file import plug-ins-Warning: 
… 56 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-gif-load':
Error reading compressed image data. Image may be corrupt!

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-gif-load':
Error reading screen descriptor. Image may be corrupt!

… 491 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xc1n0g08.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xc9n2c08.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xcrn0g04.png'. File corrupted?

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xcsn0g01.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xd0n2c08.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xd3n2c08.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xd9n2c08.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xdtn0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xhdn0g08.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xlfn0g04.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs1n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs2n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs4n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs7n0g01.png'. File corrupted?

… 7 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_crc.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_length.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_private_critical.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_type.png'. File corrupted?

… 10 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_16bit_palette.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_1bit_alpha.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_bit_depth.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_color_type.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_compression_method.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_filter_method.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_image_size.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_interlace_method.png'. File corrupted?

… 12 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/length_ihdr.png'. File corrupted?

… 14 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_idat.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_ihdr.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_plte.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_plte_2.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/multiple_ihdr.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/multiple_plte.png'. File corrupted?

… 10 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/plte_after_idat.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/plte_empty.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/plte_length_mod_three.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_compression_method.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_filter_method.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_filter_type.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_interlace_method.png'. File corrupted?

… 20 output lines omitted here; the complete original log is linked below …
libpng warning: tRNS: invalid
Error loading PNG file: Not enough image data
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_0.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: Not enough image data
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_1.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib_2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/unknown_filter_type.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/x00n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/xcrn0g04.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/xlfn0g04.png'. File corrupted?

… 12 output lines omitted here; the complete original log is linked below …
libpng warning: bKGD: duplicate
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/18288f761922f9b9b00e927eaeb9e707.png'. File corrupted?

… 12 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/463d3570f92a6b6ecba0cc4fd9a7a384.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/4aae896ba900c48c63cffc0cc9f8c4dc.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
libpng warning: bKGD: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/586914b5d01d3889fb7bb5c44fe29771.png'. File corrupted?

… 10 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/71dd006377602359ebd2cbe7b9eaab09.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/743b8442c69efbc457af7376af71b44c.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/7ce702ec69b7af26b3218d1278520bce.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/817f96555e2d683e7b12f778c4e38022.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: sCAL: bad width format
Error loading PNG file: IHDR: out of place
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/9032e447e32e09aef5b7de2fab42494d.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
libpng warning: sPLT: out of place
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/94e1bdbb03c42581d8407602634636ea.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/a1d1aafb5bca660229f8e9fc65291eab.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/b583e48e218193e4c287f033931a6314.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/bd927c8547634cdbdd22af0afe818a9b.png'. File corrupted?

… 9 output lines omitted here; the complete original log is linked below …
libpng warning: gAMA: out of place
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c53911b0385c34a8204c30fdc14ea5cc.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/d3ffec5786387c590721e674d705f16e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/e585afb2ecf50c04eaf0dedb71602cb8.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/ea01d6c175bb25dc75757cf8a5793822.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f23a99688fa66359f6186678e6b2f14a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f427b6bee1acd1fea3ec953bc556a18a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f5e7b9db8e8d002a26304f5c81889ee1.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f85c09bb72db5a572d24b8d3a0d56542.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/fde6410fe7fb87f095bc855279d5beab.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

libpng warning: bKGD: invalid gray level
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-586914b5d01d3889fb7bb5c44fe29771.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-71dd006377602359ebd2cbe7b9eaab09.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-817f96555e2d683e7b12f778c4e38022.png'. File corrupted?

Error loading PNG file: IHDR: out of place
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-9032e447e32e09aef5b7de2fab42494d.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: sPLT: out of place
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-94e1bdbb03c42581d8407602634636ea.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-c53911b0385c34a8204c30fdc14ea5cc.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-d3ffec5786387c590721e674d705f16e.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: bKGD: invalid
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-e585afb2ecf50c04eaf0dedb71602cb8.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-ea01d6c175bb25dc75757cf8a5793822.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-f23a99688fa66359f6186678e6b2f14a.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-04c2707d63235dd5ab2c66ee98a36521.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-0699098e769a2d80e60f33dbb3332b61.png'. File corrupted?

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-19e0d1d0dfe97dca39e9d449c6b8b3d2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-1b5df699719c4a7cc8314ab9af139405.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: iTXt: CRC error
Error loading PNG file: IdND: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-1fc0c0de88608a9445d6f98a544b5abc.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: sRGd: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-272ae9468b7883e5cf61873a17271fb4.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-49e39033e275de9786d8c41f834c710b.png'. File corrupted?

libpng warning: Ignoring invalid time value
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-4bdd87fd0324f0a3d84d6905d17e1731.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-585dd0ac594e8226c49ae7986b8f47d3.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-58d30745083f25952342caafb6ee5f37.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-5ae377bebf643e2e53ba7038103e48c4.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-5e149c14dc7b7c16ff6bcedd1625ca31.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
libpng warning: Ignoring invalid time value
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-5efba06832cc674ae5d290ba7ebc2533.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-6593e140dba21ccb8c8724f8fe88fdb6.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-6e3914f26bcc8f9d004ffeac71656c01.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-7dc9db3d3e510156c619273f8f913cbe.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-814fcedc62fe4e43923c042ff1d6747f.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
libpng warning: wEND: CRC error
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-94f94e608d647b1b433f4d0ecc21e023.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
libpng warning: iCCP: bad compression method
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-9bec9d0461c0ef0f5faf16d0d4bdcc13.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: tRNS: invalid
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-9eb5b67f01da30f0e16062004c343e4a.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-a1f9d85a8243b884d40e74f656c55e75.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-aded9dc1dc9361363ad0b426c2ff1846.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: iCCP: profile 'icc': 'CMYK': invalid ICC profile color space
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-bfce28c0e44bc8d1824d48fbec5075e2.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: cHRM: CRC error
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-c5a372c145ce25ce712959cd3b6df35e.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-cb265e4ae8967567fca5b0ecd58b90cb.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: sBIT: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-d4b25a2b8b5fcec0a3e284579d539f35.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-d87a07bdc461bf81e43447ca0620d71d.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-e275d32a37943b0d5eeb86ffb04b7cf2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: mkBT: CRC error
Error loading PNG file: IDAT: incorrect data check
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-19e0d1d0dfe97dca39e9d449c6b8b3d2.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: iTXt: bad keyword
Error loading PNG file: IdND: unhandled critical chunk
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-1fc0c0de88608a9445d6f98a544b5abc.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: IDAT: incorrect data check
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-49e39033e275de9786d8c41f834c710b.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: Ignoring invalid time value
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-4bdd87fd0324f0a3d84d6905d17e1731.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: IDAT: invalid distance code
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-585dd0ac594e8226c49ae7986b8f47d3.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-58d30745083f25952342caafb6ee5f37.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-5e149c14dc7b7c16ff6bcedd1625ca31.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6593e140dba21ccb8c8724f8fe88fdb6.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: PLTE: ignored in grayscale PNG
Error loading PNG file: Not enough image data
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: bKGD: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6e3914f26bcc8f9d004ffeac71656c01.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: wEND: CRC error
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
libpng warning: hIST: out of place
Error loading PNG file: IENc: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-aded9dc1dc9361363ad0b426c2ff1846.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
libpng warning: iCCP: profile 'icc': 'CMYK': invalid ICC profile color space
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-bfce28c0e44bc8d1824d48fbec5075e2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-c5a372c145ce25ce712959cd3b6df35e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-d87a07bdc461bf81e43447ca0620d71d.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: pIST: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: pHYs: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-0699098e769a2d80e60f33dbb3332b61.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-272ae9468b7883e5cf61873a17271fb4.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: zTXt: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-66ac49ef3f48ac9482049e1ab57a53e9.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: vpAg: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-814fcedc62fe4e43923c042ff1d6747f.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-94f94e608d647b1b433f4d0ecc21e023.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-a1f9d85a8243b884d40e74f656c55e75.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
libpng warning: zTXt: CRC error
Error loading PNG file: IDAT: invalid code -- missing end-of-block
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-d87a07bdc461bf81e43447ca0620d71d.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-e275d32a37943b0d5eeb86ffb04b7cf2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-0699098e769a2d80e60f33dbb3332b61.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-272ae9468b7883e5cf61873a17271fb4.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: tEXt: CRC error
Error loading PNG file: IDAT: invalid distance too far back
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: zTXt: invalid distance too far back
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-66ac49ef3f48ac9482049e1ab57a53e9.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

… 8 output lines omitted here; the complete original log is linked below …
libpng warning: tEXt: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a1f9d85a8243b884d40e74f656c55e75.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 8 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: zTXt: invalid distance too far back
Error loading PNG file: IDAT: invalid code -- missing end-of-block
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

libpng warning: iCCP: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m5-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m5-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m6-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m6-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

libpng warning: Ignoring invalid time value
Error loading PNG file: IDAT: missing LZ dictionary
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m7-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m7-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m8-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m8-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 171 output lines omitted here; the complete original log is linked below …

(file-psp:6187): LibGimp-CRITICAL **: 17:18:47.990: gimp_palette_set_colormap: assertion 'GIMP_IS_PALETTE (palette)' failed
Paint Shop Pro image-Warning: Unsupported layer type Group (Group - Raster 1)
… 28 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-psp-load':
Error: Unsupported palette size

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-psp-load':
Error reading creator keyword data

… 12977 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!

… 31 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!

… 97 output lines omitted here; the complete original log is linked below …

ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/pngsuite/xcsn0g01.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/private_filter_type.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_0.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib_2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/unknown_filter_type.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/18288f761922f9b9b00e927eaeb9e707.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/586914b5d01d3889fb7bb5c44fe29771.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/9032e447e32e09aef5b7de2fab42494d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/94e1bdbb03c42581d8407602634636ea.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/bd927c8547634cdbdd22af0afe818a9b.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c53911b0385c34a8204c30fdc14ea5cc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-586914b5d01d3889fb7bb5c44fe29771.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-9032e447e32e09aef5b7de2fab42494d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-94e1bdbb03c42581d8407602634636ea.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-c53911b0385c34a8204c30fdc14ea5cc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-d3ffec5786387c590721e674d705f16e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-e585afb2ecf50c04eaf0dedb71602cb8.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-04c2707d63235dd5ab2c66ee98a36521.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-1b5df699719c4a7cc8314ab9af139405.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-1fc0c0de88608a9445d6f98a544b5abc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-272ae9468b7883e5cf61873a17271fb4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-4bdd87fd0324f0a3d84d6905d17e1731.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-5ae377bebf643e2e53ba7038103e48c4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-5e149c14dc7b7c16ff6bcedd1625ca31.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-5efba06832cc674ae5d290ba7ebc2533.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-814fcedc62fe4e43923c042ff1d6747f.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-8f2b481b7fd9bd745e620b7c01a18df2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-94f94e608d647b1b433f4d0ecc21e023.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-9bec9d0461c0ef0f5faf16d0d4bdcc13.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-9eb5b67f01da30f0e16062004c343e4a.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-bfce28c0e44bc8d1824d48fbec5075e2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-c5a372c145ce25ce712959cd3b6df35e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-d4b25a2b8b5fcec0a3e284579d539f35.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-d87a07bdc461bf81e43447ca0620d71d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-19e0d1d0dfe97dca39e9d449c6b8b3d2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-1fc0c0de88608a9445d6f98a544b5abc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-49e39033e275de9786d8c41f834c710b.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-4bdd87fd0324f0a3d84d6905d17e1731.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-559dcf17d281e285b7f09f943b9706de.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-585dd0ac594e8226c49ae7986b8f47d3.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-5e149c14dc7b7c16ff6bcedd1625ca31.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6593e140dba21ccb8c8724f8fe88fdb6.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6bfb149151f58d124d6fa76eaad75520.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6e3914f26bcc8f9d004ffeac71656c01.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-8f2b481b7fd9bd745e620b7c01a18df2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-a4842373fc20cc42b8e023a329761915.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-aded9dc1dc9361363ad0b426c2ff1846.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-bfce28c0e44bc8d1824d48fbec5075e2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-c5a372c145ce25ce712959cd3b6df35e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-d87a07bdc461bf81e43447ca0620d71d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-fcac2d6a6a739e8ceb946ac99200d9f1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-0699098e769a2d80e60f33dbb3332b61.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-272ae9468b7883e5cf61873a17271fb4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-66ac49ef3f48ac9482049e1ab57a53e9.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-71915ab0b1cc7350091ef7073a312d16.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-94f94e608d647b1b433f4d0ecc21e023.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-0699098e769a2d80e60f33dbb3332b61.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-272ae9468b7883e5cf61873a17271fb4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-559dcf17d281e285b7f09f943b9706de.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-66ac49ef3f48ac9482049e1ab57a53e9.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-71915ab0b1cc7350091ef7073a312d16.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-8f2b481b7fd9bd745e620b7c01a18df2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a1f9d85a8243b884d40e74f656c55e75.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-fcac2d6a6a739e8ceb946ac99200d9f1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m3-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m3-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m4-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.

… 153 output lines omitted here; the complete original log is linked below …

ERROR: --> Regression loading /tmp/tester/gimp-full-data/psp/gimp-issues/issue-10072-ZDI-CAN-22096.psp. Loading unexpectedly failed.
ERROR: --> Plug-in crashed while loading /tmp/tester/gimp-full-data/psp/gimp-issues/issue-16205-poc.psp.

… 15 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-qoi-load' not found!
ERROR: --> Plug-in procedure 'file-qoi-load' not found!

… 64 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-wmf-load' not found!

… 142 output lines omitted here; the complete original log is linked below …

Test file export plug-ins-Warning: 
GIMP file plug-in tests version 0.5

--- Starting export test run ---
--------------------------------

Test file export plug-ins-Warning: Running tests for bmp

Traceback (most recent call last):
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/test-file-plug-ins.py", line 127, in run_export_tests
    runner.run_tests()
    ~~~~~~~~~~~~~~~~^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py", line 622, in run_tests
    test.execute(test_config, self.test_cfg.data_folder)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py", line 578, in execute
    self.run_test(group_config)
    ~~~~~~~~~~~~~^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 137, in run_test
    self.bmp_1bpp_indexed('test1-exp1.bmp',   "    1. Using 1bpp indexed BMP...")
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 89, in bmp_1bpp_indexed
    self.export_bmp(img, "1bpp-norle-nospace.bmp", 0, 0, 0)
    ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 62, in export_bmp
    pdb_config.set_property('num-drawables', 1)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: object of type `GimpProcedureConfig-file-bmp-export' does not have property `num-drawables'

(test-file-plug-ins.py:7652): LibGimp-WARNING **: 17:21:06.822: _gimp_procedure_run_array: no return values, shouldn't happen
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/test-file-plug-ins.py:131: Warning: g_error_new: assertion 'domain != 0' failed
  Gimp.main(PythonTest.__gtype__, sys.argv)

GIMP file plug-in tests version 0.5

--- Starting export test run ---
--------------------------------
Running tests for bmp
    1. Using 1bpp indexed BMP...
GIMP_ACCEPTANCE_JSON {"case": "plugin-export", "parameters": {}, "images": [], "procedure": "test-export-plug-ins", "pdb_status": "0", "status": "FAIL"}
batch command executed successfully
INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"
(gimp:7623): Gimp-Core-WARNING **: 17:21:06.858: gimp_finalize: list of contexts not empty upon exit (2 contexts left)

stale context: (null) (of type GimpStrokeOptions)
stale context: PDB Context (of type GimpPDBContext)
```

The complete original output is retained in the profile archive linked in the appendix.

Subcases:

```json
[
  {
    "case": "plugin-import",
    "command": [
      "/usr/sbin/gimp-console-3.2",
      "--no-interface",
      "--no-data",
      "--no-splash",
      "--new-instance",
      "--batch-interpreter=python-fu-eval",
      "--batch",
      "exec(compile(open('/bundle/gimp-api-case.py').read(),'/bundle/gimp-api-case.py','exec'))",
      "--quit"
    ],
    "environment": {
      "DISPLAY": ":99",
      "GIMP_CASE": "plugin-import",
      "GIMP_CASE_RESULT": "/tmp/tester/gimp-acceptance-images/plugin-import.json",
      "GIMP_TESTS_CONFIG_FILE": "/tmp/tester/gimp-acceptance-config/batch-config.ini",
      "GIMP_TESTS_DATA_FOLDER": "/tmp/tester/gimp-full-data/",
      "GIMP_TESTS_LOG_FILE": "/tmp/tester/gimp-acceptance-images/plugin-import-framework.log",
      "PYTHONPATH": "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins"
    },
    "exit_code": 0,
    "status": "FAIL",
    "pdb_status": "3",
    "framework_summary": [
      "2026-12-18 17:18:52,661 | root | ERROR | --> Plug-in crashed while loading /tmp/tester/gimp-full-data/psp/gimp-issues/issue-16205-poc.psp.",
      "Tests crashed: 1",
      "Tests failed: 2 (including crashes)",
      "Total number of tests executed: 1577",
      "Total number of regressions: 120",
      "Total number of crashes: 1",
      "Total number of todo tests: 7"
    ]
  },
  {
    "case": "plugin-export",
    "command": [
      "/usr/sbin/gimp-console-3.2",
      "--no-interface",
      "--no-data",
      "--no-splash",
      "--new-instance",
      "--batch-interpreter=python-fu-eval",
      "--batch",
      "exec(compile(open('/bundle/gimp-api-case.py').read(),'/bundle/gimp-api-case.py','exec'))",
      "--quit"
    ],
    "environment": {
      "DISPLAY": ":99",
      "GIMP_CASE": "plugin-export",
      "GIMP_CASE_RESULT": "/tmp/tester/gimp-acceptance-images/plugin-export.json",
      "GIMP_TESTS_CONFIG_FILE": "/tmp/tester/gimp-acceptance-config/batch-config.ini",
      "GIMP_TESTS_DATA_FOLDER": "/tmp/tester/gimp-full-data/",
      "GIMP_TESTS_LOG_FILE": "/tmp/tester/gimp-acceptance-images/plugin-export-framework.log",
      "PYTHONPATH": "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins"
    },
    "exit_code": 0,
    "status": "FAIL",
    "pdb_status": "0",
    "framework_summary": []
  }
]
```

Registered case:

```sh
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'exec(compile(open('"'"'/bundle/gimp-api-case.py'"'"').read(),'"'"'/bundle/gimp-api-case.py'"'"','"'"'exec'"'"'))' --quit
```

```text

(test-sphere-v3.scm:696): scriptfu-WARNING **: 17:11:57.330: script_fu_add_resource_arg declared resource name is invalid 2. Hardness 100

(test-sphere-v3.scm:696): scriptfu-WARNING **: 17:11:57.330: script_fu_add_resource_arg declared resource name is invalid Maple Leaves

(test-sphere-v3.scm:696): scriptfu-WARNING **: 17:11:57.330: script_fu_add_resource_arg declared resource name is invalid Deep Sea

(test-sphere-v3.scm:696): scriptfu-WARNING **: 17:11:57.331: script_fu_add_resource_arg declared resource name is invalid Default

(spyro-plus.py:699): Gtk-WARNING **: 17:11:57.844: Locale not supported by C library.
	Using the fallback 'C' locale.

(python-console.py:712): Gtk-WARNING **: 17:11:58.677: Locale not supported by C library.
	Using the fallback 'C' locale.

(histogram-export.py:739): Gtk-WARNING **: 17:12:00.394: Locale not supported by C library.
	Using the fallback 'C' locale.
env: 'gjs': No such file or directory
/usr/sbin/gimp-console-3.2: LibGimpBase-WARNING: gimp: gimp_wire_read(): unexpected EOF

(goat-exercise-py3.py:841): Gtk-WARNING **: 17:12:04.853: Locale not supported by C library.
	Using the fallback 'C' locale.

(script-fu:855): scriptfu-WARNING **: 17:12:05.296: script_fu_add_resource_arg declared resource name is invalid Default
… 241 output lines omitted here; the complete original log is linked below …
Failed to read frame 1. Possibly corrupt animation.
Error reading compressed data. Error reading from file.

… 19 output lines omitted here; the complete original log is linked below …
** (file-fli:1771): WARNING **: 17:12:57.560: Failed to read frame 2. Possibly corrupt animation.
Error reading compressed data. Error reading from file.
Test file import plug-ins-Warning: 
… 56 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-gif-load':
Error reading compressed image data. Image may be corrupt!

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-gif-load':
Error reading screen descriptor. Image may be corrupt!

… 491 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xc1n0g08.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xc9n2c08.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xcrn0g04.png'. File corrupted?

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xcsn0g01.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xd0n2c08.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xd3n2c08.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xd9n2c08.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xdtn0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xhdn0g08.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xlfn0g04.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs1n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs2n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs4n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/pngsuite/xs7n0g01.png'. File corrupted?

… 7 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_crc.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_length.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_private_critical.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/chunk_type.png'. File corrupted?

… 10 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_16bit_palette.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_1bit_alpha.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_bit_depth.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_color_type.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_compression_method.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_filter_method.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_image_size.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/ihdr_interlace_method.png'. File corrupted?

… 12 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/length_ihdr.png'. File corrupted?

… 14 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_idat.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_ihdr.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_plte.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/missing_plte_2.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/multiple_ihdr.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/multiple_plte.png'. File corrupted?

… 10 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/plte_after_idat.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/plte_empty.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/plte_length_mod_three.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_compression_method.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_filter_method.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_filter_type.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/private_interlace_method.png'. File corrupted?

… 20 output lines omitted here; the complete original log is linked below …
libpng warning: tRNS: invalid
Error loading PNG file: Not enough image data
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_0.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: Not enough image data
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_1.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib_2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/unknown_filter_type.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/x00n0g01.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/xcrn0g04.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/brokensuite/xlfn0g04.png'. File corrupted?

… 12 output lines omitted here; the complete original log is linked below …
libpng warning: bKGD: duplicate
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/18288f761922f9b9b00e927eaeb9e707.png'. File corrupted?

… 12 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/463d3570f92a6b6ecba0cc4fd9a7a384.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/4aae896ba900c48c63cffc0cc9f8c4dc.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
libpng warning: bKGD: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/586914b5d01d3889fb7bb5c44fe29771.png'. File corrupted?

… 10 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/71dd006377602359ebd2cbe7b9eaab09.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/743b8442c69efbc457af7376af71b44c.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/7ce702ec69b7af26b3218d1278520bce.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/817f96555e2d683e7b12f778c4e38022.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: sCAL: bad width format
Error loading PNG file: IHDR: out of place
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/9032e447e32e09aef5b7de2fab42494d.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
libpng warning: sPLT: out of place
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/94e1bdbb03c42581d8407602634636ea.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/a1d1aafb5bca660229f8e9fc65291eab.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/b583e48e218193e4c287f033931a6314.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/bd927c8547634cdbdd22af0afe818a9b.png'. File corrupted?

… 9 output lines omitted here; the complete original log is linked below …
libpng warning: gAMA: out of place
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c53911b0385c34a8204c30fdc14ea5cc.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/d3ffec5786387c590721e674d705f16e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/e585afb2ecf50c04eaf0dedb71602cb8.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/ea01d6c175bb25dc75757cf8a5793822.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f23a99688fa66359f6186678e6b2f14a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f427b6bee1acd1fea3ec953bc556a18a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f5e7b9db8e8d002a26304f5c81889ee1.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/f85c09bb72db5a572d24b8d3a0d56542.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/fde6410fe7fb87f095bc855279d5beab.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

libpng warning: bKGD: invalid gray level
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-586914b5d01d3889fb7bb5c44fe29771.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-71dd006377602359ebd2cbe7b9eaab09.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-817f96555e2d683e7b12f778c4e38022.png'. File corrupted?

Error loading PNG file: IHDR: out of place
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-9032e447e32e09aef5b7de2fab42494d.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: sPLT: out of place
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-94e1bdbb03c42581d8407602634636ea.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-c53911b0385c34a8204c30fdc14ea5cc.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-d3ffec5786387c590721e674d705f16e.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: bKGD: invalid
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-e585afb2ecf50c04eaf0dedb71602cb8.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-ea01d6c175bb25dc75757cf8a5793822.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-f23a99688fa66359f6186678e6b2f14a.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-04c2707d63235dd5ab2c66ee98a36521.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-0699098e769a2d80e60f33dbb3332b61.png'. File corrupted?

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-19e0d1d0dfe97dca39e9d449c6b8b3d2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-1b5df699719c4a7cc8314ab9af139405.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: iTXt: CRC error
Error loading PNG file: IdND: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-1fc0c0de88608a9445d6f98a544b5abc.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: sRGd: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-272ae9468b7883e5cf61873a17271fb4.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-49e39033e275de9786d8c41f834c710b.png'. File corrupted?

libpng warning: Ignoring invalid time value
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-4bdd87fd0324f0a3d84d6905d17e1731.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-585dd0ac594e8226c49ae7986b8f47d3.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-58d30745083f25952342caafb6ee5f37.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-5ae377bebf643e2e53ba7038103e48c4.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-5e149c14dc7b7c16ff6bcedd1625ca31.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
libpng warning: Ignoring invalid time value
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-5efba06832cc674ae5d290ba7ebc2533.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-6593e140dba21ccb8c8724f8fe88fdb6.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-6e3914f26bcc8f9d004ffeac71656c01.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-7dc9db3d3e510156c619273f8f913cbe.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-814fcedc62fe4e43923c042ff1d6747f.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
libpng warning: wEND: CRC error
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-94f94e608d647b1b433f4d0ecc21e023.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
libpng warning: iCCP: bad compression method
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-9bec9d0461c0ef0f5faf16d0d4bdcc13.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: tRNS: invalid
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-9eb5b67f01da30f0e16062004c343e4a.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-a1f9d85a8243b884d40e74f656c55e75.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-aded9dc1dc9361363ad0b426c2ff1846.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: iCCP: profile 'icc': 'CMYK': invalid ICC profile color space
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-bfce28c0e44bc8d1824d48fbec5075e2.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: cHRM: CRC error
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-c5a372c145ce25ce712959cd3b6df35e.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-cb265e4ae8967567fca5b0ecd58b90cb.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: sBIT: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-d4b25a2b8b5fcec0a3e284579d539f35.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-d87a07bdc461bf81e43447ca0620d71d.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-e275d32a37943b0d5eeb86ffb04b7cf2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m1-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: mkBT: CRC error
Error loading PNG file: IDAT: incorrect data check
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-19e0d1d0dfe97dca39e9d449c6b8b3d2.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: iTXt: bad keyword
Error loading PNG file: IdND: unhandled critical chunk
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-1fc0c0de88608a9445d6f98a544b5abc.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: IDAT: incorrect data check
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-49e39033e275de9786d8c41f834c710b.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: Ignoring invalid time value
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-4bdd87fd0324f0a3d84d6905d17e1731.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: IDAT: invalid distance code
Error loading PNG file: IDAT: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-585dd0ac594e8226c49ae7986b8f47d3.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-58d30745083f25952342caafb6ee5f37.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-5e149c14dc7b7c16ff6bcedd1625ca31.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6593e140dba21ccb8c8724f8fe88fdb6.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: PLTE: ignored in grayscale PNG
Error loading PNG file: Not enough image data
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: bKGD: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6e3914f26bcc8f9d004ffeac71656c01.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: wEND: CRC error
Error loading PNG file: Read Error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
libpng warning: hIST: out of place
Error loading PNG file: IENc: CRC error
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-aded9dc1dc9361363ad0b426c2ff1846.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
libpng warning: iCCP: profile 'icc': 'CMYK': invalid ICC profile color space
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-bfce28c0e44bc8d1824d48fbec5075e2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-c5a372c145ce25ce712959cd3b6df35e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-d87a07bdc461bf81e43447ca0620d71d.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: pIST: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: pHYs: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-0699098e769a2d80e60f33dbb3332b61.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-272ae9468b7883e5cf61873a17271fb4.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-3625f98e00148cdc136c53bdcd2d2e1e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: zTXt: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-66ac49ef3f48ac9482049e1ab57a53e9.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
libpng warning: vpAg: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-814fcedc62fe4e43923c042ff1d6747f.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-94f94e608d647b1b433f4d0ecc21e023.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-a1f9d85a8243b884d40e74f656c55e75.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
libpng warning: zTXt: CRC error
Error loading PNG file: IDAT: invalid code -- missing end-of-block
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-d87a07bdc461bf81e43447ca0620d71d.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-e275d32a37943b0d5eeb86ffb04b7cf2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m2-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-0699098e769a2d80e60f33dbb3332b61.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-272ae9468b7883e5cf61873a17271fb4.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-2dc3bdd9274b121b851fa536b0e35b6a.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
libpng warning: tEXt: CRC error
Error loading PNG file: IDAT: invalid distance too far back
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-559dcf17d281e285b7f09f943b9706de.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: zTXt: invalid distance too far back
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-66ac49ef3f48ac9482049e1ab57a53e9.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 20%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-80e163ebface8b0d2fbf9823bca02936.png'. File corrupted?

… 8 output lines omitted here; the complete original log is linked below …
libpng warning: tEXt: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-8f2b481b7fd9bd745e620b7c01a18df2.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a1f9d85a8243b884d40e74f656c55e75.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 8 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a4842373fc20cc42b8e023a329761915.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
libpng warning: zTXt: invalid distance too far back
Error loading PNG file: IDAT: invalid code -- missing end-of-block
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-b977e74d9de1f6689fdd84c4e38830f5.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-fcac2d6a6a739e8ceb946ac99200d9f1.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-71915ab0b1cc7350091ef7073a312d16.png'. File corrupted?

libpng warning: iCCP: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-9a3e0c7b687b526987e2270541002d47.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m3-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
gimp_drawable_get_format: failed to create Babl space from profile: Dot Gain 15%: not a display or input-class profile
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-593d4b1a0b5d13b539c6c098dc5797ca.png'. File corrupted?

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-b68163a6a8e2ccf3c8ad2c70a26c1150.png'. File corrupted?

… 2 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-6bfb149151f58d124d6fa76eaad75520.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m4-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-96b70653ba3f8a83b7cfd48749bed8b1.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m5-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m5-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

libpng warning: cHRM: CRC error
Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 6 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m6-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 4 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m6-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

libpng warning: Ignoring invalid time value
Error loading PNG file: IDAT: missing LZ dictionary
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m7-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m7-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m8-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

… 1 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/m8-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 3 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-1f97f040d0b6b26faeb0a1a7f1499590.png'. File corrupted?

Error loading PNG file: bad adaptive filter value
GIMP-Error: Calling error for procedure 'file-png-load':
Error while reading '/tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-a46ce91d8975a017917156b8824f936e.png'. File corrupted?

… 171 output lines omitted here; the complete original log is linked below …

(file-psp:6187): LibGimp-CRITICAL **: 17:18:47.990: gimp_palette_set_colormap: assertion 'GIMP_IS_PALETTE (palette)' failed
Paint Shop Pro image-Warning: Unsupported layer type Group (Group - Raster 1)
… 28 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-psp-load':
Error: Unsupported palette size

… 5 output lines omitted here; the complete original log is linked below …
GIMP-Error: Calling error for procedure 'file-psp-load':
Error reading creator keyword data

… 12977 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!
ERROR: --> Plug-in procedure 'file-fits-load' not found!

… 31 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!
ERROR: --> Plug-in procedure 'file-heif-load' not found!

… 97 output lines omitted here; the complete original log is linked below …

ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/pngsuite/xcsn0g01.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/private_filter_type.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_0.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_idat_1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/truncate_zlib_2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/brokensuite/unknown_filter_type.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/18288f761922f9b9b00e927eaeb9e707.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/586914b5d01d3889fb7bb5c44fe29771.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/9032e447e32e09aef5b7de2fab42494d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/94e1bdbb03c42581d8407602634636ea.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/bd927c8547634cdbdd22af0afe818a9b.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c53911b0385c34a8204c30fdc14ea5cc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-586914b5d01d3889fb7bb5c44fe29771.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-9032e447e32e09aef5b7de2fab42494d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-94e1bdbb03c42581d8407602634636ea.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-c53911b0385c34a8204c30fdc14ea5cc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-d3ffec5786387c590721e674d705f16e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-e585afb2ecf50c04eaf0dedb71602cb8.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-04c2707d63235dd5ab2c66ee98a36521.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-1b5df699719c4a7cc8314ab9af139405.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-1fc0c0de88608a9445d6f98a544b5abc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-272ae9468b7883e5cf61873a17271fb4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-4bdd87fd0324f0a3d84d6905d17e1731.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-5ae377bebf643e2e53ba7038103e48c4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-5e149c14dc7b7c16ff6bcedd1625ca31.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-5efba06832cc674ae5d290ba7ebc2533.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-814fcedc62fe4e43923c042ff1d6747f.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-8f2b481b7fd9bd745e620b7c01a18df2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-94f94e608d647b1b433f4d0ecc21e023.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-9bec9d0461c0ef0f5faf16d0d4bdcc13.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-9eb5b67f01da30f0e16062004c343e4a.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-bfce28c0e44bc8d1824d48fbec5075e2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-c5a372c145ce25ce712959cd3b6df35e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-d4b25a2b8b5fcec0a3e284579d539f35.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m1-d87a07bdc461bf81e43447ca0620d71d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-125cdc39e13ce7c237b7b4a9e1d8f21c.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-19e0d1d0dfe97dca39e9d449c6b8b3d2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-1fc0c0de88608a9445d6f98a544b5abc.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-49e39033e275de9786d8c41f834c710b.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-4bdd87fd0324f0a3d84d6905d17e1731.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-559dcf17d281e285b7f09f943b9706de.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-585dd0ac594e8226c49ae7986b8f47d3.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-5e149c14dc7b7c16ff6bcedd1625ca31.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6593e140dba21ccb8c8724f8fe88fdb6.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6bfb149151f58d124d6fa76eaad75520.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-6e3914f26bcc8f9d004ffeac71656c01.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-8f2b481b7fd9bd745e620b7c01a18df2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-a4842373fc20cc42b8e023a329761915.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-aded9dc1dc9361363ad0b426c2ff1846.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-bfce28c0e44bc8d1824d48fbec5075e2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-c5a372c145ce25ce712959cd3b6df35e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-d87a07bdc461bf81e43447ca0620d71d.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-fcac2d6a6a739e8ceb946ac99200d9f1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-0699098e769a2d80e60f33dbb3332b61.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-272ae9468b7883e5cf61873a17271fb4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-66ac49ef3f48ac9482049e1ab57a53e9.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-71915ab0b1cc7350091ef7073a312d16.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-94f94e608d647b1b433f4d0ecc21e023.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m2-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-0699098e769a2d80e60f33dbb3332b61.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-272ae9468b7883e5cf61873a17271fb4.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-559dcf17d281e285b7f09f943b9706de.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-66ac49ef3f48ac9482049e1ab57a53e9.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-71915ab0b1cc7350091ef7073a312d16.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-80e163ebface8b0d2fbf9823bca02936.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-8f2b481b7fd9bd745e620b7c01a18df2.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-9a3e0c7b687b526987e2270541002d47.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a1f9d85a8243b884d40e74f656c55e75.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-b977e74d9de1f6689fdd84c4e38830f5.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-fcac2d6a6a739e8ceb946ac99200d9f1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m3-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m3-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-593d4b1a0b5d13b539c6c098dc5797ca.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/m4-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-96b70653ba3f8a83b7cfd48749bed8b1.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.
ERROR: --> Regression loading /tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-a46ce91d8975a017917156b8824f936e.png. Loading unexpectedly failed.

… 153 output lines omitted here; the complete original log is linked below …

ERROR: --> Regression loading /tmp/tester/gimp-full-data/psp/gimp-issues/issue-10072-ZDI-CAN-22096.psp. Loading unexpectedly failed.
ERROR: --> Plug-in crashed while loading /tmp/tester/gimp-full-data/psp/gimp-issues/issue-16205-poc.psp.

… 15 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-qoi-load' not found!
ERROR: --> Plug-in procedure 'file-qoi-load' not found!

… 64 output lines omitted here; the complete original log is linked below …

ERROR: --> Plug-in procedure 'file-wmf-load' not found!

… 84 output lines omitted here; the complete original log is linked below …
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-a4842373fc20cc42b8e023a329761915.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-aded9dc1dc9361363ad0b426c2ff1846.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-b977e74d9de1f6689fdd84c4e38830f5.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-bfce28c0e44bc8d1824d48fbec5075e2.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-c5a372c145ce25ce712959cd3b6df35e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-d87a07bdc461bf81e43447ca0620d71d.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m1-fcac2d6a6a739e8ceb946ac99200d9f1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-0699098e769a2d80e60f33dbb3332b61.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-272ae9468b7883e5cf61873a17271fb4.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-66ac49ef3f48ac9482049e1ab57a53e9.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-71915ab0b1cc7350091ef7073a312d16.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-80e163ebface8b0d2fbf9823bca02936.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-94f94e608d647b1b433f4d0ecc21e023.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m2-b977e74d9de1f6689fdd84c4e38830f5.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-0699098e769a2d80e60f33dbb3332b61.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-272ae9468b7883e5cf61873a17271fb4.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-559dcf17d281e285b7f09f943b9706de.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-66ac49ef3f48ac9482049e1ab57a53e9.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-71915ab0b1cc7350091ef7073a312d16.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-80e163ebface8b0d2fbf9823bca02936.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-8f2b481b7fd9bd745e620b7c01a18df2.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-9a3e0c7b687b526987e2270541002d47.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a1f9d85a8243b884d40e74f656c55e75.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-b977e74d9de1f6689fdd84c4e38830f5.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m2-fcac2d6a6a739e8ceb946ac99200d9f1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m3-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m3-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m3-593d4b1a0b5d13b539c6c098dc5797ca.png
/tmp/tester/gimp-full-data/png/imagetestsuite/m4-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m4-96b70653ba3f8a83b7cfd48749bed8b1.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m5-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m6-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m7-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/png/imagetestsuite/c-m8-a46ce91d8975a017917156b8824f936e.png
/tmp/tester/gimp-full-data/psp/gimp-issues/issue-10072-ZDI-CAN-22096.psp
/tmp/tester/gimp-full-data/psp/gimp-issues/issue-16205-poc.psp

--------------------------------
GIMP_ACCEPTANCE_JSON {"case": "plugin-import", "parameters": {}, "images": [], "procedure": "test-import-plug-ins", "pdb_status": "3", "status": "PASS"}
batch command executed successfully

(python-eval.py:859): LibGimp-WARNING **: 17:21:03.366: python-eval.py: gimp_flush(): error: Broken pipe
INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"
```

Registered case:

```sh
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'exec(compile(open('"'"'/bundle/gimp-api-case.py'"'"').read(),'"'"'/bundle/gimp-api-case.py'"'"','"'"'exec'"'"'))' --quit
```

```text
env: 'gjs': No such file or directory
/usr/sbin/gimp-console-3.2: LibGimpBase-WARNING: gimp: gimp_wire_read(): unexpected EOF

(script-fu:7646): scriptfu-WARNING **: 17:21:04.496: script_fu_add_resource_arg declared resource name is invalid Default

(script-fu:7646): scriptfu-WARNING **: 17:21:04.506: script_fu_add_resource_arg declared resource name is invalid Incandescent

(script-fu:7646): scriptfu-WARNING **: 17:21:04.515: script_fu_add_resource_arg declared resource name is invalid Coffee
GIMP-Warning: Welcome to GIMP 3.2.0!

Test file export plug-ins-Warning: 
GIMP file plug-in tests version 0.5

--- Starting export test run ---
--------------------------------

Test file export plug-ins-Warning: Running tests for bmp

Traceback (most recent call last):
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/test-file-plug-ins.py", line 127, in run_export_tests
    runner.run_tests()
    ~~~~~~~~~~~~~~~~^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py", line 622, in run_tests
    test.execute(test_config, self.test_cfg.data_folder)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py", line 578, in execute
    self.run_test(group_config)
    ~~~~~~~~~~~~~^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 137, in run_test
    self.bmp_1bpp_indexed('test1-exp1.bmp',   "    1. Using 1bpp indexed BMP...")
    ~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 89, in bmp_1bpp_indexed
    self.export_bmp(img, "1bpp-norle-nospace.bmp", 0, 0, 0)
    ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py", line 62, in export_bmp
    pdb_config.set_property('num-drawables', 1)
    ~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
TypeError: object of type `GimpProcedureConfig-file-bmp-export' does not have property `num-drawables'

(test-file-plug-ins.py:7652): LibGimp-WARNING **: 17:21:06.822: _gimp_procedure_run_array: no return values, shouldn't happen
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/test-file-plug-ins.py:131: Warning: g_error_new: assertion 'domain != 0' failed
  Gimp.main(PythonTest.__gtype__, sys.argv)

GIMP file plug-in tests version 0.5

--- Starting export test run ---
--------------------------------
Running tests for bmp
    1. Using 1bpp indexed BMP...
GIMP_ACCEPTANCE_JSON {"case": "plugin-export", "parameters": {}, "images": [], "procedure": "test-export-plug-ins", "pdb_status": "0", "status": "FAIL"}
batch command executed successfully
INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"
(gimp:7623): Gimp-Core-WARNING **: 17:21:06.858: gimp_finalize: list of contexts not empty upon exit (2 contexts left)

stale context: (null) (of type GimpStrokeOptions)
stale context: PDB Context (of type GimpPDBContext)
```

</details>

## tests ON — passed entries

<details>
<summary>/usr/bin/gimp-test-clipboard-3.2 — Passed (exit 0)</summary>

Prerequisites: private Xvfb and two independent installed clipboard processes; byte-for-byte transfer oracle for primary, secondary and clipboard selections.

Environment:

```json
{
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
python3 -c 'import subprocess,sys,pathlib,time
p=sys.argv[1];root=pathlib.Path('"'"'/tmp/tester/clipboard-check'"'"');root.mkdir(exist_ok=True)
for selection in ['"'"'primary'"'"','"'"'secondary'"'"','"'"'clipboard'"'"']:
 for target,data in [('"'"'UTF8_STRING'"'"','"'"'clipboard UTF-8 验收\n'"'"'.encode()),('"'"'application/octet-stream'"'"',bytes(range(256)))]:
  src=root/'"'"'input'"'"';dst=root/'"'"'output'"'"';src.write_bytes(data)
  if dst.exists():dst.unlink()
  owner=subprocess.Popen([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-c'"'"',str(src)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  try:
   ready=False
   for attempt in range(50):
    listing=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-l'"'"'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if target in listing.stdout:ready=True;break
    time.sleep(.1)
   assert ready,listing.stdout
   r=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-p'"'"',str(dst)]);assert r.returncode==0 and dst.exists() and dst.read_bytes()==data
   print('"'"'PASS'"'"',selection,target,len(data),'"'"'bytes matched'"'"',flush=True)
  finally:
   owner.terminate();out=owner.communicate(timeout=5)[0];sys.stdout.buffer.write(out);sys.stdout.flush()
' /usr/bin/gimp-test-clipboard-3.2
```

Exit: 0.

**Output:**

```text

(process:123): Gtk-WARNING **: 17:08:39.006: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS primary UTF8_STRING 23 bytes matched

(process:117): Gtk-WARNING **: 17:08:38.731: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:130): Gtk-WARNING **: 17:08:39.229: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS primary application/octet-stream 256 bytes matched

(process:125): Gtk-WARNING **: 17:08:39.094: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:139): Gtk-WARNING **: 17:08:39.605: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS secondary UTF8_STRING 23 bytes matched

(process:132): Gtk-WARNING **: 17:08:39.315: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:146): Gtk-WARNING **: 17:08:39.790: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS secondary application/octet-stream 256 bytes matched

(process:141): Gtk-WARNING **: 17:08:39.700: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:155): Gtk-WARNING **: 17:08:40.144: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS clipboard UTF8_STRING 23 bytes matched

(process:148): Gtk-WARNING **: 17:08:39.857: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
(process:164): Gtk-WARNING **: 17:08:40.474: Locale not supported by C library.
	Using the fallback 'C' locale.
PASS clipboard application/octet-stream 256 bytes matched

(process:157): Gtk-WARNING **: 17:08:40.227: Locale not supported by C library.
	Using the fallback 'C' locale.
test_clipboard_copy_callback: data transfer in progress, hit <ctrl>+c when pasted...
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/gimp/3.0/plug-ins/test-sphere-v3/test-sphere-v3.scm — Passed (exit 0)</summary>

The three real procedure calls and all exported PNGs passed dimension, pixel-content and visual checks.

Environment:

```json
{
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
/usr/sbin/gimp-3.2 --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'import os;from pathlib import Path
code=Path('"'"'/bundle/gimp-api-case.py'"'"').read_text()
for case in ['"'"'sphere-default'"'"','"'"'sphere-horizontal'"'"','"'"'sphere-vertical'"'"']:
 os.environ['"'"'GIMP_CASE'"'"']=case;os.environ['"'"'GIMP_CASE_RESULT'"'"']='"'"'/tmp/tester/gimp-acceptance-images/'"'"'+case+'"'"'.json'"'"';exec(compile(code,'"'"'/bundle/gimp-api-case.py'"'"','"'"'exec'"'"'))' --quit
```

Exit: 0.

**Output:**

```text

(gimp:114): Gtk-WARNING **: 03:44:52.556: Locale not supported by C library.
	Using the fallback 'C' locale.

(gimp:114): GLib-CRITICAL **: 03:44:52.835: g_file_test: assertion 'filename != NULL' failed

(gimp:114): GLib-CRITICAL **: 03:44:52.835: g_file_test: assertion 'filename != NULL' failed
Could not access portal: Error spawning command line “dbus-launch --autolaunch=1e023ed90ea648f2b1a6005560a403d6 --binary-syntax --close-stderr”: Child process exited with code 1Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x
Warning: Unknown input_id: -1 for input: surfacemap_x

(spyro-plus.py:136): Gtk-WARNING **: 03:44:55.848: Locale not supported by C library.
	Using the fallback 'C' locale.

(python-console.py:148): Gtk-WARNING **: 03:44:57.233: Locale not supported by C library.
	Using the fallback 'C' locale.

(histogram-export.py:174): Gtk-WARNING **: 03:45:02.037: Locale not supported by C library.
	Using the fallback 'C' locale.
env: 'gjs': No such file or directory
/usr/sbin/gimp-3.2: LibGimpBase-WARNING: gimp: gimp_wire_read(): unexpected EOF

(goat-exercise-py3.py:275): Gtk-WARNING **: 03:45:10.243: Locale not supported by C library.
	Using the fallback 'C' locale.
gui_dbus_name_lost: connection to the bus cannot be established.
GIMP_ACCEPTANCE_JSON {"case": "sphere-default", "parameters": {"adjustment": 100, "adjustment-2": 45.0, "toggle": true, "option": 0, "background": "white", "sphere-color": "red", "font": "DejaVu Sans Book"}, "images": [{"file": "/tmp/tester/gimp-acceptance-images/sphere-default-0.png", "width": 375, "height": 250, "export_status": "3", "procedure_succeeded": true}], "procedure": "script-fu-test-sphere-v3", "available_font_names": ["Monospace", "Monospace Bold", "Monospace Bold Italic", "Monospace Italic", "Sans-serif", "Sans-serif Bold", "Sans-serif Bold Italic", "Sans-serif Italic", "Serif", "Serif Bold", "Serif Bold Italic", "Serif Italic", "DejaVu Math TeX Gyre Regular", "DejaVu Sans Bold", "DejaVu Sans Bold Oblique", "DejaVu Sans Book", "DejaVu Sans Condensed", "DejaVu Sans Condensed Bold", "DejaVu Sans Condensed Bold Oblique", "DejaVu Sans Condensed Oblique", "DejaVu Sans ExtraLight", "DejaVu Sans Mono Bold", "DejaVu Sans Mono Bold Oblique", "DejaVu Sans Mono Book", "DejaVu Sans Mono Oblique", "DejaVu Sans Oblique", "DejaVu Serif Bold", "DejaVu Serif Bold Italic", "DejaVu Serif Book", "DejaVu Serif Condensed", "DejaVu Serif Condensed Bold", "DejaVu Serif Condensed Bold Italic", "DejaVu Serif Condensed Italic", "DejaVu Serif Italic"], "pdb_status": "3", "expected_dimensions": [375, 250], "status": "PASS"}

(file-png:323): LibGimp-WARNING **: 03:45:21.170: file-png: gimp_flush(): error: Broken pipe
GIMP_ACCEPTANCE_JSON {"case": "sphere-horizontal", "parameters": {"adjustment": 100, "adjustment-2": 0.0, "toggle": false, "option": 0, "background": "white", "sphere-color": "red", "font": "DejaVu Sans Book"}, "images": [{"file": "/tmp/tester/gimp-acceptance-images/sphere-horizontal-0.png", "width": 375, "height": 250, "export_status": "3", "procedure_succeeded": true}], "procedure": "script-fu-test-sphere-v3", "available_font_names": ["Monospace", "Monospace Bold", "Monospace Bold Italic", "Monospace Italic", "Sans-serif", "Sans-serif Bold", "Sans-serif Bold Italic", "Sans-serif Italic", "Serif", "Serif Bold", "Serif Bold Italic", "Serif Italic", "DejaVu Math TeX Gyre Regular", "DejaVu Sans Bold", "DejaVu Sans Bold Oblique", "DejaVu Sans Book", "DejaVu Sans Condensed", "DejaVu Sans Condensed Bold", "DejaVu Sans Condensed Bold Oblique", "DejaVu Sans Condensed Oblique", "DejaVu Sans ExtraLight", "DejaVu Sans Mono Bold", "DejaVu Sans Mono Bold Oblique", "DejaVu Sans Mono Book", "DejaVu Sans Mono Oblique", "DejaVu Sans Oblique", "DejaVu Serif Bold", "DejaVu Serif Bold Italic", "DejaVu Serif Book", "DejaVu Serif Condensed", "DejaVu Serif Condensed Bold", "DejaVu Serif Condensed Bold Italic", "DejaVu Serif Condensed Italic", "DejaVu Serif Italic"], "pdb_status": "3", "expected_dimensions": [375, 250], "status": "PASS"}
GIMP_ACCEPTANCE_JSON {"case": "sphere-vertical", "parameters": {"adjustment": 100, "adjustment-2": 180.0, "toggle": false, "option": 1, "background": "white", "sphere-color": "red", "font": "DejaVu Sans Book"}, "images": [{"file": "/tmp/tester/gimp-acceptance-images/sphere-vertical-0.png", "width": 250, "height": 375, "export_status": "3", "procedure_succeeded": true}], "procedure": "script-fu-test-sphere-v3", "available_font_names": ["Monospace", "Monospace Bold", "Monospace Bold Italic", "Monospace Italic", "Sans-serif", "Sans-serif Bold", "Sans-serif Bold Italic", "Sans-serif Italic", "Serif", "Serif Bold", "Serif Bold Italic", "Serif Italic", "DejaVu Math TeX Gyre Regular", "DejaVu Sans Bold", "DejaVu Sans Bold Oblique", "DejaVu Sans Book", "DejaVu Sans Condensed", "DejaVu Sans Condensed Bold", "DejaVu Sans Condensed Bold Oblique", "DejaVu Sans Condensed Oblique", "DejaVu Sans ExtraLight", "DejaVu Sans Mono Bold", "DejaVu Sans Mono Bold Oblique", "DejaVu Sans Mono Book", "DejaVu Sans Mono Oblique", "DejaVu Sans Oblique", "DejaVu Serif Bold", "DejaVu Serif Bold Italic", "DejaVu Serif Book", "DejaVu Serif Condensed", "DejaVu Serif Condensed Bold", "DejaVu Serif Condensed Bold Italic", "DejaVu Serif Condensed Italic", "DejaVu Serif Italic"], "pdb_status": "3", "expected_dimensions": [250, 375], "status": "PASS"}
batch command executed successfully
/usr/sbin/gimp-3.2: Gimp-Widgets-CRITICAL: gimp_device_info_save_tool: assertion 'GIMP_IS_DEVICE_INFO (info)' failed
INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"INFO: a stray image seems to have been left around by a plug-in: "[Untitled]"
(gimp:114): Gimp-Core-WARNING **: 03:45:22.520: gimp_finalize: list of contexts not empty upon exit (4 contexts left)

stale context: (null) (of type GimpStrokeOptions)
stale context: (null) (of type GimpFillOptions)
stale context: (null) (of type GimpStrokeOptions)
stale context: (null) (of type GimpFillOptions)
```

The complete original output is retained in the profile archive linked in the appendix.

Subcases:

```json
[
  {
    "case": "sphere-default",
    "status": "PASS",
    "parameters": {
      "adjustment": 100,
      "adjustment-2": 45.0,
      "toggle": true,
      "option": 0,
      "background": "white",
      "sphere-color": "red",
      "font": "DejaVu Sans Book"
    },
    "pdb_status": "3",
    "exit_code": 0
  },
  {
    "case": "sphere-horizontal",
    "status": "PASS",
    "parameters": {
      "adjustment": 100,
      "adjustment-2": 0.0,
      "toggle": false,
      "option": 0,
      "background": "white",
      "sphere-color": "red",
      "font": "DejaVu Sans Book"
    },
    "pdb_status": "3",
    "exit_code": 0
  },
  {
    "case": "sphere-vertical",
    "status": "PASS",
    "parameters": {
      "adjustment": 100,
      "adjustment-2": 180.0,
      "toggle": false,
      "option": 1,
      "background": "white",
      "sphere-color": "red",
      "font": "DejaVu Sans Book"
    },
    "pdb_status": "3",
    "exit_code": 0
  }
]
```

[sphere-default PNG](https://github.com/berial23/openRuyi/blob/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/ON/final-installed-tests/supplements/supplement10/sphere-default-0.png)

![sphere-default PNG](https://raw.githubusercontent.com/berial23/openRuyi/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/ON/final-installed-tests/supplements/supplement10/sphere-default-0.png)

[sphere-horizontal PNG](https://github.com/berial23/openRuyi/blob/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/ON/final-installed-tests/supplements/supplement10/sphere-horizontal-0.png)

![sphere-horizontal PNG](https://raw.githubusercontent.com/berial23/openRuyi/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/ON/final-installed-tests/supplements/supplement10/sphere-horizontal-0.png)

[sphere-vertical PNG](https://github.com/berial23/openRuyi/blob/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/ON/final-installed-tests/supplements/supplement10/sphere-vertical-0.png)

![sphere-vertical PNG](https://raw.githubusercontent.com/berial23/openRuyi/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/ON/final-installed-tests/supplements/supplement10/sphere-vertical-0.png)

[PNG validation script](https://github.com/berial23/openRuyi/blob/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/ON/final-installed-tests/image-verification/verify-png.py) · [PNG and visual verification results](https://github.com/berial23/openRuyi/blob/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/ON/final-installed-tests/image-verification/results.json) · [Current commit input equality](https://github.com/berial23/openRuyi/blob/7c0cfa17d3943b698ca213d91c3ddd622631b6ba/artifacts/gimp-final-validation/architectures/x86_64/results/x86_64/gimp/ON/final-installed-tests/image-verification/current-input-equality.json).

</details>

