# python-pyside6 — riscv64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Failed | 2 | 2 | 0 |
| Passed | 37 | 37 | 0 |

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-pyside6-6.12.0-5.1.nor.it20261201off.riscv64.rpm /bundle/rpms/python-shiboken6-6.12.0-5.1.nor.it20261201off.riscv64.rpm /bundle/rpms/shiboken6-6.12.0-5.1.nor.it20261201off.riscv64.rpm clang python-pytest diffutils
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  14.4 MiB/s |  23.6 MiB |  00m02s
Repositories loaded.
Package                                 Arch    Version                                  Repository        Size
Upgrading:
 glibc                                  riscv64 0:2.44+git20261107.c5c6fc6f449d-26.20.or Base           4.0 MiB
   replacing glibc                      riscv64 0:2.44+git20261107.c5c6fc6f449d-26.4.or  Base           4.0 MiB
 glibc-locale-base                      riscv64 0:2.44+git20261107.c5c6fc6f449d-26.20.or Base           6.2 MiB
   replacing glibc-locale-base          riscv64 0:2.44+git20261107.c5c6fc6f449d-26.4.or  Base           6.2 MiB
 libstdc++                              riscv64 0:16.2.0-16.19.or                        Base           2.4 MiB
   replacing libstdc++                  riscv64 0:16.2.0-16.6.or                         Base           2.4 MiB
 libxml2                                riscv64 0:2.14.5-8.18.or                         Base           1.3 MiB
   replacing libxml2                    riscv64 0:2.14.5-8.14.or                         Base           1.3 MiB
 python-unversioned-command             noarch  0:3.15.2-18.14.or                        Base          23.0   B
   replacing python-unversioned-command noarch  0:3.14.9-16.5.or                         Base          23.0   B
 python3                                riscv64 0:3.15.2-18.14.or                        Base          23.2 KiB
   replacing python3                    riscv64 0:3.14.9-16.5.or                         Base          23.3 KiB
 python3-libs                           riscv64 0:3.15.2-18.14.or                        Base          46.6 MiB
   replacing python3-libs               riscv64 0:3.14.9-16.5.or                         Base          43.1 MiB
 systemd-libs                           riscv64 0:262.2-29.6.or                          Base           2.1 MiB
   replacing systemd-libs               riscv64 0:262.2-29.2.or                          Base           2.1 MiB
 xz                                     riscv64 0:5.8.4-7.5.or                           Base         626.5 KiB
   replacing xz                         riscv64 0:5.8.4-7.4.or                           Base         630.8 KiB
 zlib-ng-compat                         riscv64 0:2.3.3-10.14.or                         Base         118.3 KiB
… 757 output lines omitted here; the complete original log is linked below …
[208/253] Installing avahi-0:0.9~rc5-9. 100% |   8.0 MiB/s |   1.2 MiB |  00m00s
[209/253] Installing cups-0:2.4.20-17.3 100% |  44.0 MiB/s |  13.0 MiB |  00m00s
[210/253] Installing gtk3-0:3.24.52-12. 100% | 115.7 MiB/s |  14.2 MiB |  00m00s
[211/253] Installing qt6-qtbase-gui-0:6 100% | 113.0 MiB/s |  23.5 MiB |  00m00s
[212/253] Installing qt6-qtsvg-0:6.12.1 100% |  21.4 MiB/s | 809.2 KiB |  00m00s
[213/253] Installing qt6-qtdeclarative- 100% |  90.4 MiB/s |  63.4 MiB |  00m01s
[214/253] Installing qt6-qtpositioning- 100% |  35.6 MiB/s |   1.4 MiB |  00m00s
[215/253] Installing qt6-qtcanvaspainte 100% |  35.6 MiB/s |   1.3 MiB |  00m00s
[216/253] Installing qt6-qtwebchannel-0 100% |  11.3 MiB/s | 382.6 KiB |  00m00s
[217/253] Installing qt6-qtwebengine-0: 100% | 220.1 MiB/s | 243.4 MiB |  00m01s
[218/253] Installing qt6-qtwebsockets-0 100% |  14.7 MiB/s | 391.8 KiB |  00m00s
[219/253] Installing qt6-qtshadertools- 100% | 103.4 MiB/s |   5.9 MiB |  00m00s
[220/253] Installing qt6-qt3d-0:6.12.1- 100% |  90.5 MiB/s |  10.9 MiB |  00m00s
[221/253] Installing qt6-qthttpserver-0 100% |  13.8 MiB/s | 325.5 KiB |  00m00s
[222/253] Installing qt6-qtwebview-0:6. 100% |   7.7 MiB/s | 267.2 KiB |  00m00s
[223/253] Installing qt6-qtlocation-0:6 100% |  61.9 MiB/s |   2.7 MiB |  00m00s
[224/253] Installing qt6-qtcharts-0:6.1 100% |  61.2 MiB/s |   3.4 MiB |  00m00s
[225/253] Installing qt6-qtdatavis3d-0: 100% |  53.6 MiB/s |   2.3 MiB |  00m00s
[226/253] Installing qt6-qtremoteobject 100% |  40.5 MiB/s |   1.6 MiB |  00m00s
[227/253] Installing qt6-qtscxml-0:6.12 100% |  35.2 MiB/s |   1.8 MiB |  00m00s
[228/253] Installing qt6-qtsensors-0:6. 100% |  25.0 MiB/s | 896.0 KiB |  00m00s
[229/253] Installing qt6-qttools-0:6.12 100% | 134.5 MiB/s |  10.6 MiB |  00m00s
[230/253] Installing qt6-qtquicktimelin 100% |   6.0 MiB/s | 262.9 KiB |  00m00s
[231/253] Installing qt6-qtquick3d-0:6. 100% |  61.9 MiB/s |  13.6 MiB |  00m00s
[232/253] Installing qt6-qtmultimedia-0 100% |   1.2 MiB/s |   4.4 MiB |  00m04s
[233/253] Installing qt6-qtspeech-0:6.1 100% | 334.4 KiB/s | 539.4 KiB |  00m02s
[234/253] Installing qt6-qtgraphs-0:6.1 100% |  52.9 MiB/s |   4.0 MiB |  00m00s
[235/253] Installing qt6-qtnetworkauth- 100% |   2.3 MiB/s | 369.4 KiB |  00m00s
[236/253] Installing clang-rpm-macros-0 100% |   2.4 KiB/s | 868.0   B |  00m00s
[237/253] Installing clang-0:23-26.2.or 100% |   4.3 KiB/s | 844.0   B |  00m00s
[238/253] Installing python-pyside6-0:6 100% |  21.6 MiB/s |  38.5 MiB |  00m02s
[239/253] Installing python-pytest-0:9. 100% |   3.8 MiB/s |   3.2 MiB |  00m01s
[240/253] Upgrading python-unversioned- 100% |   6.9 KiB/s | 424.0   B |  00m00s
[241/253] Installing shiboken6-0:6.12.0 100% |   1.3 MiB/s | 112.8 KiB |  00m00s
[242/253] Installing diffutils-0:3.12-4 100% |   2.1 MiB/s | 355.9 KiB |  00m00s
[243/253] Upgrading glibc-locale-base-0 100% |   5.4 MiB/s |   6.2 MiB |  00m01s
[244/253] Removing libxml2-0:2.14.5-8.1 100% | 243.0   B/s |  18.0   B |  00m00s
[245/253] Removing libstdc++-0:16.2.0-1 100% | 259.0   B/s |  20.0   B |  00m00s
[246/253] Removing glibc-locale-base-0: 100% | 666.0   B/s |  44.0   B |  00m00s
[247/253] Removing python-unversioned-c 100% |  30.0   B/s |   2.0   B |  00m00s
[248/253] Removing systemd-libs-0:262.2 100% | 253.0   B/s |  16.0   B |  00m00s
[249/253] Removing python3-0:3.14.9-16. 100% | 164.0   B/s |  12.0   B |  00m00s
[250/253] Removing python3-libs-0:3.14. 100% |   4.5 KiB/s |   2.3 KiB |  00m01s
[251/253] Removing xz-0:5.8.4-7.4.or.ri 100% | 120.0   B/s |  82.0   B |  00m01s
[252/253] Removing zlib-ng-compat-0:2.3 100% |  75.0   B/s |  10.0   B |  00m00s
[253/253] Removing glibc-0:2.44+git2026 100% |   4.0   B/s | 123.0   B |  00m27s
Warning: skipped OpenPGP checks for 3 packages from repository: @commandline
Complete!
```

#### test-prerequisites-nevra

```sh
rpm -q --whatprovides --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' clang python-pytest diffutils
```

Exit: 0.

```text
clang-23-26.2.or.riscv64
python-pytest-9.0.3-1.33.or.noarch
diffutils-3.12-4.21.or.riscv64
```

#### clang-resource-directory

```sh
clang -print-resource-dir
```

Exit: 0.

```text
/usr/lib64/llvm23/lib/clang/23
```

#### clang-resource-owner

```sh
rpm -qf /usr/lib64/llvm23/lib/clang/23/include/stddef.h
```

Exit: 0.

```text
clang23-libs-23.1.7-12.1.or.riscv64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-pyside6 python-shiboken6 shiboken6
```

Exit: 0.

```text
python-pyside6-6.12.0-5.1.nor.it20261201off.riscv64
python-shiboken6-6.12.0-5.1.nor.it20261201off.riscv64
shiboken6-6.12.0-5.1.nor.it20261201off.riscv64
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
libtiff 0:4.7.2-8.2.or.riscv64
libogg 0:1.3.6-6.4.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
ncurses 0:6.5-9.6.or.riscv64
tzdata 0:2026f-10.2.or.riscv64
libmount 0:2.42.4-17.5.or.riscv64
glib 0:2.87.1-17.5.or.riscv64
rpm 0:6.0.1-22.1.or.riscv64
python-unversioned-command 0:3.15.2-18.14.or.noarch
gmp 0:6.3.0-3.37.or.riscv64
openssl-3 0:3.6.5-2.3.or.riscv64
shiboken6 0:6.12.0-5.1.nor.it20261201off.riscv64
json-c 0:0.19-8.5.or.riscv64
libgpg-error 0:1.61-6.3.or.riscv64
libsmartcols 0:2.42.4-17.5.or.riscv64
libunistring 0:1.4.2-6.10.or.riscv64
setup 0:2.15-11.23.or.noarch
libX11 0:1.8.13-9.10.or.riscv64
libglvnd 0:1.7.0-9.3.or.riscv64
libXfixes 0:6.0.2-8.4.or.riscv64
libXrender 0:0.9.12-8.6.or.riscv64
libXi 0:1.8.3-5.6.or.riscv64
… 243 output lines omitted here; the complete original log is linked below …
libxcb-devel 0:1.17.0-6.14.or.riscv64
xcb-util-devel 0:0.4.1-5.20.or.riscv64
xz-devel 0:5.8.4-7.5.or.riscv64
zlib-ng-compat-devel 0:2.3.3-10.14.or.riscv64
libxml2-devel 0:2.14.5-8.18.or.riscv64
libxkbcommon-devel 0:1.13.0-5.39.or.riscv64
libxkbcommon-x11-devel 0:1.13.0-5.39.or.riscv64
hwdata 0:0.407-9.12.or.noarch
libpciaccess 0:0.18-5.34.or.riscv64
libdrm 0:2.4.134-12.3.or.riscv64
libva 0:2.23.0-7.16.or.riscv64
libgbm 0:26.3.1-31.2.or.riscv64
gstreamer-plugins-base 0:1.27.50-8.13.or.riscv64
pulseaudio 0:17.0-11.10.or.riscv64
ffmpeg 0:9.0.2-13.2.or.riscv64
flite 0:2.2-4.4.or.riscv64
speech-dispatcher 0:0.12.1-11.12.or.riscv64
libwacom-data 0:2.17.0-7.19.or.noarch
libwacom 0:2.17.0-7.19.or.riscv64
libinput 0:1.32.0-13.4.or.riscv64
color-rpm-macros 0:1-2.21.or.noarch
colord 0:1.4.8-10.15.or.riscv64
avahi 0:0.9~rc5-9.3.or.riscv64
cups 0:2.4.20-17.3.or.riscv64
gtk3 0:3.24.52-12.1.or.riscv64
qt6-qtbase-gui 0:6.12.1-14.3.or.riscv64
qt6-qtsvg 0:6.12.1-9.4.or.riscv64
qt6-qtdeclarative 0:6.12.1-15.3.or.riscv64
qt6-qtpositioning 0:6.12.1-9.4.or.riscv64
qt6-qtcanvaspainter 0:6.12.1-2.4.or.riscv64
qt6-qtwebchannel 0:6.12.1-7.3.or.riscv64
qt6-qtwebengine 0:6.140.0-16.2.or.riscv64
qt6-qtwebsockets 0:6.12.1-11.4.or.riscv64
qt6-qtshadertools 0:6.12.1-7.3.or.riscv64
qt6-qt3d 0:6.12.1-8.4.or.riscv64
qt6-qthttpserver 0:6.12.1-8.3.or.riscv64
qt6-qtwebview 0:6.12.1-7.3.or.riscv64
qt6-qtlocation 0:6.12.1-8.2.or.riscv64
qt6-qtcharts 0:6.12.1-12.4.or.riscv64
qt6-qtdatavis3d 0:6.12.1-11.4.or.riscv64
qt6-qtremoteobjects 0:6.12.1-10.4.or.riscv64
qt6-qtscxml 0:6.12.1-10.4.or.riscv64
qt6-qtsensors 0:6.12.1-7.4.or.riscv64
qt6-qttools 0:6.12.1-14.1.or.riscv64
qt6-qtquicktimeline 0:6.12.1-8.4.or.riscv64
qt6-qtquick3d 0:6.12.1-9.2.or.riscv64
qt6-qtmultimedia 0:6.12.1-8.1.or.riscv64
qt6-qtspeech 0:6.12.1-6.2.or.riscv64
```

#### smoke-0

```sh
python3 -c 'from PySide6.QtCore import qVersion; print(qVersion())'
```

Exit: 0.

```text
6.12.1
```

#### baseline-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.cpp /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.py /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py
```

Exit: 0.

```text
python-pyside6
python-pyside6
python-pyside6
```

#### baseline-rpm-verify

```sh
rpm -V python-pyside6 python-shiboken6 shiboken6
```

Exit: 0.

```text

```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib/python3.15/site-packages/PySide6/QtQuickTest.cpython-315-riscv64-linux-gnu.so /usr/lib/python3.15/site-packages/PySide6/QtTest.cpython-315-riscv64-linux-gnu.so /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.cpp /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.py /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py
```

Exit: 0.

```text
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
```

#### inventory-rpm-integrity

```sh
rpm -V python-pyside6 python-shiboken6 shiboken6
```

Exit: 0.

```text

```

#### entry-00000

```sh
python3 -m pytest -vv -o cache_dir=/tmp/tester/pytest-cache /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py
```

Exit: 1.

```text
============================= test session starts ==============================
platform linux -- Python 3.15.2, pytest-9.0.3, pluggy-1.6.0 -- /usr/sbin/python3
cachedir: /tmp/tester/pytest-cache
rootdir: /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests
collecting ... collected 1 item

../../usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py::test_examples FAILED [100%]

=================================== FAILURES ===================================
________________________________ test_examples _________________________________

    def test_examples():
        dir = Path(__file__).resolve().parent
        tool = dir.parents[1] / "qtpy2cpp.py"
        assert tool.is_file
        for test_file in (dir / "baseline").glob("*.py"):
            assert test_file.is_file
            expected_file = test_file.parent / (test_file.stem + ".cpp")
            if expected_file.is_file():
                actual_code = run_converter(tool, test_file)
                assert actual_code
                expected_code = expected_file.read_text()
                # Strip the license
                code_start = expected_code.find("// Converted from")
… 150 output lines omitted here; the complete original log is linked below …
  -     Window(QWidget * parent = nullptr)
  -     {
  -         super()->__init__(parent);
  -     }
    
  + // module 'ast' has no attribute 'NameConstant'
  -     void paintEvent(QPaintEvent * e)
  -     {
  -         paint("bla");
  -     }
  - 
  -     void paint(const QString & what, color = Qt::blue)
  -     {
  -         { // Converted from context manager
  -             p = QPainter();
  -             p->setPen(QColor(color));
  -             rect = rect();
  -             w = rect->width();
  -             h = rect->height();
  -             p->drawLine(0, 0, w, h);
  -             p->drawLine(0, h, w, 0);
  -             p->drawText(rect->center(), what);
  -         }
  -     }
  - 
  -     void sum()
  -     {
  -         values = {1, 2, 3};
  -         result = 0;
  -         for (v: values) {
  -             result += v
  -         }
  -         return result;
  -     }
  - };
  - 
  - int main(int argc, char *argv[])
  - {
  -     QApplication app(sys->argv);
  -     window = Window();
  -     auto *sc = new QShortcut((Qt::CTRL | Qt::Key_Q), window);
  -     sc->activated->connect(window->close);
  -     window->setWindowTitle("Test");
  -     window->show();
  -     sys->exit(app.exec());
  -     return 0;
  - }
============================== 1 failed in 0.28s ===============================
```

</details>

**Recorded OBS failed:** Both RISC-V OBS jobs failed before package compilation while installing clang23-static: libclangCodeGen.a could not be unpacked (cpio write failed: No such file or directory). Installation tests could not run.

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/two-06/python-pyside6/archive/builds/python-pyside6/riscv64/diagnosis.json).

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/9bd3e855bf3e2ec415bd0e9ad8fab6d13133ec57/artifacts/pyside6-riscv-revision12/resumes/pyside-revision12-19/archive/builds/python-pyside6/riscv64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-pyside6-6.12.0-5.1.nor.it20261201on.riscv64.rpm /bundle/rpms/python-shiboken6-6.12.0-5.1.nor.it20261201on.riscv64.rpm /bundle/rpms/shiboken6-6.12.0-5.1.nor.it20261201on.riscv64.rpm clang python-pytest diffutils
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  14.0 MiB/s |  23.3 MiB |  00m02s
Repositories loaded.
Package                                 Arch    Version                                  Repository        Size
Upgrading:
 glibc                                  riscv64 0:2.44+git20261107.c5c6fc6f449d-26.20.or Base           4.0 MiB
   replacing glibc                      riscv64 0:2.44+git20261107.c5c6fc6f449d-26.4.or  Base           4.0 MiB
 glibc-locale-base                      riscv64 0:2.44+git20261107.c5c6fc6f449d-26.20.or Base           6.2 MiB
   replacing glibc-locale-base          riscv64 0:2.44+git20261107.c5c6fc6f449d-26.4.or  Base           6.2 MiB
 libgcc-s                               riscv64 0:16.2.0-16.19.or                        Base         134.6 KiB
   replacing libgcc-s                   riscv64 0:16.2.0-16.6.or                         Base         134.7 KiB
 libgomp                                riscv64 0:16.2.0-16.19.or                        Base         303.7 KiB
   replacing libgomp                    riscv64 0:16.2.0-16.6.or                         Base         307.8 KiB
 libstdc++                              riscv64 0:16.2.0-16.19.or                        Base           2.4 MiB
   replacing libstdc++                  riscv64 0:16.2.0-16.6.or                         Base           2.4 MiB
 libxml2                                riscv64 0:2.14.5-8.18.or                         Base           1.3 MiB
   replacing libxml2                    riscv64 0:2.14.5-8.14.or                         Base           1.3 MiB
 python-unversioned-command             noarch  0:3.15.2-18.14.or                        Base          23.0   B
   replacing python-unversioned-command noarch  0:3.14.9-16.5.or                         Base          23.0   B
 python3                                riscv64 0:3.15.2-18.14.or                        Base          23.2 KiB
   replacing python3                    riscv64 0:3.14.9-16.5.or                         Base          23.3 KiB
 python3-libs                           riscv64 0:3.15.2-18.14.or                        Base          46.6 MiB
   replacing python3-libs               riscv64 0:3.14.9-16.5.or                         Base          43.1 MiB
 systemd-libs                           riscv64 0:262.2-29.6.or                          Base           2.1 MiB
… 809 output lines omitted here; the complete original log is linked below …
[226/271] Installing gtk3-0:3.24.52-12. 100% | 119.6 MiB/s |  14.2 MiB |  00m00s
[227/271] Installing qt6-qtbase-gui-0:6 100% | 116.4 MiB/s |  23.5 MiB |  00m00s
[228/271] Installing qt6-qtsvg-0:6.12.1 100% |  21.9 MiB/s | 809.2 KiB |  00m00s
[229/271] Installing qt6-qtdeclarative- 100% |  49.7 MiB/s |  63.4 MiB |  00m01s
[230/271] Installing qt6-qtpositioning- 100% |   1.1 MiB/s |   1.4 MiB |  00m01s
[231/271] Installing qt6-qtcanvaspainte 100% |   1.5 MiB/s |   1.3 MiB |  00m01s
[232/271] Installing qt6-qtwebchannel-0 100% | 153.0 KiB/s | 382.6 KiB |  00m03s
[233/271] Installing qt6-qtwebengine-0: 100% | 203.7 MiB/s | 243.4 MiB |  00m01s
[234/271] Installing qt6-qtwebsockets-0 100% |   8.3 MiB/s | 391.8 KiB |  00m00s
[235/271] Installing qt6-qtshadertools- 100% |  38.5 MiB/s |   5.9 MiB |  00m00s
[236/271] Installing qt6-qt3d-0:6.12.1- 100% |  29.6 MiB/s |  10.9 MiB |  00m00s
[237/271] Installing qt6-qthttpserver-0 100% |   1.1 MiB/s | 325.5 KiB |  00m00s
[238/271] Installing qt6-qtwebview-0:6. 100% |   1.3 MiB/s | 267.2 KiB |  00m00s
[239/271] Installing qt6-qtlocation-0:6 100% |  50.2 MiB/s |   2.7 MiB |  00m00s
[240/271] Installing qt6-qtcharts-0:6.1 100% | 608.7 KiB/s |   3.4 MiB |  00m06s
[241/271] Installing qt6-qtdatavis3d-0: 100% | 426.1 KiB/s |   2.3 MiB |  00m06s
[242/271] Installing qt6-qtremoteobject 100% | 979.4 KiB/s |   1.6 MiB |  00m02s
[243/271] Installing qt6-qtscxml-0:6.12 100% |   5.8 MiB/s |   1.8 MiB |  00m00s
[244/271] Installing qt6-qtsensors-0:6. 100% | 669.6 KiB/s | 896.0 KiB |  00m01s
[245/271] Installing qt6-qttools-0:6.12 100% |  65.6 MiB/s |  10.6 MiB |  00m00s
[246/271] Installing qt6-qtquicktimelin 100% |   2.5 MiB/s | 262.9 KiB |  00m00s
[247/271] Installing qt6-qtquick3d-0:6. 100% |  35.8 MiB/s |  13.6 MiB |  00m00s
[248/271] Installing qt6-qtmultimedia-0 100% |  33.8 MiB/s |   4.4 MiB |  00m00s
[249/271] Installing qt6-qtspeech-0:6.1 100% |   1.9 MiB/s | 539.4 KiB |  00m00s
[250/271] Installing qt6-qtgraphs-0:6.1 100% |  29.4 MiB/s |   4.0 MiB |  00m00s
[251/271] Installing qt6-qtnetworkauth- 100% |   4.5 MiB/s | 369.4 KiB |  00m00s
[252/271] Installing clang-rpm-macros-0 100% |  13.7 KiB/s | 868.0   B |  00m00s
[253/271] Installing clang-0:23-26.2.or 100% |  12.5 KiB/s | 844.0   B |  00m00s
[254/271] Installing python-pyside6-0:6 100% | 102.4 MiB/s |  77.3 MiB |  00m01s
[255/271] Installing python-pytest-0:9. 100% |  13.5 MiB/s |   3.2 MiB |  00m00s
[256/271] Upgrading python-unversioned- 100% |   5.2 KiB/s | 424.0   B |  00m00s
[257/271] Installing shiboken6-0:6.12.0 100% |   1.0 MiB/s | 112.8 KiB |  00m00s
[258/271] Installing diffutils-0:3.12-4 100% |   2.8 MiB/s | 355.9 KiB |  00m00s
[259/271] Upgrading glibc-locale-base-0 100% |   8.4 MiB/s |   6.2 MiB |  00m01s
[260/271] Removing libstdc++-0:16.2.0-1 100% | 215.0   B/s |  20.0   B |  00m00s
[261/271] Removing glibc-locale-base-0: 100% | 473.0   B/s |  44.0   B |  00m00s
[262/271] Removing python-unversioned-c 100% |  35.0   B/s |   2.0   B |  00m00s
[263/271] Removing libxml2-0:2.14.5-8.1 100% | 200.0   B/s |  18.0   B |  00m00s
[264/271] Removing systemd-libs-0:262.2 100% | 181.0   B/s |  16.0   B |  00m00s
[265/271] Removing python3-0:3.14.9-16. 100% | 139.0   B/s |  12.0   B |  00m00s
[266/271] Removing python3-libs-0:3.14. 100% |   4.9 KiB/s |   2.3 KiB |  00m00s
[267/271] Removing xz-0:5.8.4-7.4.or.ri 100% | 672.0   B/s |  82.0   B |  00m00s
[268/271] Removing libgomp-0:16.2.0-16. 100% |  72.0   B/s |   5.0   B |  00m00s
[269/271] Removing zlib-ng-compat-0:2.3 100% | 133.0   B/s |  10.0   B |  00m00s
[270/271] Removing libgcc-s-0:16.2.0-16 100% |  75.0   B/s |   5.0   B |  00m00s
[271/271] Removing glibc-0:2.44+git2026 100% |   5.0   B/s | 123.0   B |  00m21s
Warning: skipped OpenPGP checks for 3 packages from repository: @commandline
Complete!
```

#### test-prerequisites-nevra

```sh
rpm -q --whatprovides --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' clang python-pytest diffutils
```

Exit: 0.

```text
clang-23-26.2.or.riscv64
python-pytest-9.0.3-1.33.or.noarch
diffutils-3.12-4.21.or.riscv64
```

#### clang-resource-directory

```sh
clang -print-resource-dir
```

Exit: 0.

```text
/usr/lib64/llvm23/lib/clang/23
```

#### clang-resource-owner

```sh
rpm -qf /usr/lib64/llvm23/lib/clang/23/include/stddef.h
```

Exit: 0.

```text
clang23-libs-23.1.7-12.1.or.riscv64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-pyside6 python-shiboken6 shiboken6
```

Exit: 0.

```text
python-pyside6-6.12.0-5.1.nor.it20261201on.riscv64
python-shiboken6-6.12.0-5.1.nor.it20261201on.riscv64
shiboken6-6.12.0-5.1.nor.it20261201on.riscv64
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
libtiff 0:4.7.2-8.2.or.riscv64
libogg 0:1.3.6-6.4.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
ncurses 0:6.5-9.6.or.riscv64
tzdata 0:2026f-10.2.or.riscv64
libmount 0:2.42.4-17.5.or.riscv64
glib 0:2.87.1-17.5.or.riscv64
rpm 0:6.0.1-22.1.or.riscv64
python-unversioned-command 0:3.15.2-18.14.or.noarch
gmp 0:6.3.0-3.37.or.riscv64
openssl-3 0:3.6.5-2.3.or.riscv64
diffutils 0:3.12-4.21.or.riscv64
json-c 0:0.19-8.5.or.riscv64
libgpg-error 0:1.61-6.3.or.riscv64
libsmartcols 0:2.42.4-17.5.or.riscv64
libunistring 0:1.4.2-6.10.or.riscv64
setup 0:2.15-11.23.or.noarch
audit 0:4.2.1-9.4.or.riscv64
snappy 0:1.2.2-8.9.or.riscv64
mtdev 0:1.1.7-6.4.or.riscv64
libatomic 0:16.2.0-16.19.or.riscv64
libwebp 0:1.6.0-6.4.or.riscv64
… 257 output lines omitted here; the complete original log is linked below …
libxcb-devel 0:1.17.0-6.14.or.riscv64
xcb-util-devel 0:0.4.1-5.20.or.riscv64
xz-devel 0:5.8.4-7.5.or.riscv64
zlib-ng-compat-devel 0:2.3.3-10.14.or.riscv64
libxml2-devel 0:2.14.5-8.18.or.riscv64
libxkbcommon-devel 0:1.13.0-5.39.or.riscv64
libxkbcommon-x11-devel 0:1.13.0-5.39.or.riscv64
hwdata 0:0.407-9.12.or.noarch
libpciaccess 0:0.18-5.34.or.riscv64
libdrm 0:2.4.134-12.3.or.riscv64
libva 0:2.23.0-7.16.or.riscv64
libgbm 0:26.3.1-31.2.or.riscv64
gstreamer-plugins-base 0:1.27.50-8.13.or.riscv64
pulseaudio 0:17.0-11.10.or.riscv64
ffmpeg 0:9.0.2-13.2.or.riscv64
flite 0:2.2-4.4.or.riscv64
speech-dispatcher 0:0.12.1-11.12.or.riscv64
libwacom-data 0:2.17.0-7.19.or.noarch
libwacom 0:2.17.0-7.19.or.riscv64
libinput 0:1.32.0-13.4.or.riscv64
color-rpm-macros 0:1-2.21.or.noarch
colord 0:1.4.8-10.15.or.riscv64
avahi 0:0.9~rc5-9.3.or.riscv64
cups 0:2.4.20-17.3.or.riscv64
gtk3 0:3.24.52-12.1.or.riscv64
qt6-qtbase-gui 0:6.12.1-14.3.or.riscv64
qt6-qtsvg 0:6.12.1-9.4.or.riscv64
qt6-qtdeclarative 0:6.12.1-15.3.or.riscv64
qt6-qtpositioning 0:6.12.1-9.4.or.riscv64
qt6-qtcanvaspainter 0:6.12.1-2.4.or.riscv64
qt6-qtwebchannel 0:6.12.1-7.3.or.riscv64
qt6-qtwebengine 0:6.140.0-16.2.or.riscv64
qt6-qtwebsockets 0:6.12.1-11.4.or.riscv64
qt6-qtshadertools 0:6.12.1-7.3.or.riscv64
qt6-qt3d 0:6.12.1-8.4.or.riscv64
qt6-qthttpserver 0:6.12.1-8.3.or.riscv64
qt6-qtwebview 0:6.12.1-7.3.or.riscv64
qt6-qtlocation 0:6.12.1-8.2.or.riscv64
qt6-qtcharts 0:6.12.1-12.4.or.riscv64
qt6-qtdatavis3d 0:6.12.1-11.4.or.riscv64
qt6-qtremoteobjects 0:6.12.1-10.4.or.riscv64
qt6-qtscxml 0:6.12.1-10.4.or.riscv64
qt6-qtsensors 0:6.12.1-7.4.or.riscv64
qt6-qttools 0:6.12.1-14.1.or.riscv64
qt6-qtquicktimeline 0:6.12.1-8.4.or.riscv64
qt6-qtquick3d 0:6.12.1-9.2.or.riscv64
qt6-qtmultimedia 0:6.12.1-8.1.or.riscv64
qt6-qtspeech 0:6.12.1-6.2.or.riscv64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.cpp /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.py /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py /usr/share/apiextractor/tests/testabstractmetaclass /usr/share/apiextractor/tests/testabstractmetatype /usr/share/apiextractor/tests/testaddfunction /usr/share/apiextractor/tests/testarrayargument /usr/share/apiextractor/tests/testclangparser /usr/share/apiextractor/tests/testcodeinjection /usr/share/apiextractor/tests/testcontainer /usr/share/apiextractor/tests/testconversionoperator /usr/share/apiextractor/tests/testconversionruletag /usr/share/apiextractor/tests/testctorinformation /usr/share/apiextractor/tests/testdroptypeentries /usr/share/apiextractor/tests/testdtorinformation /usr/share/apiextractor/tests/testenum /usr/share/apiextractor/tests/testextrainclude /usr/share/apiextractor/tests/testfunctiontag /usr/share/apiextractor/tests/testimplicitconversions /usr/share/apiextractor/tests/testinserttemplate /usr/share/apiextractor/tests/testmodifydocumentation /usr/share/apiextractor/tests/testmodifyfunction /usr/share/apiextractor/tests/testmultipleinheritance /usr/share/apiextractor/tests/testnamespace /usr/share/apiextractor/tests/testnestedtypes /usr/share/apiextractor/tests/testnumericaltypedef /usr/share/apiextractor/tests/testprimitivetypetag /usr/share/apiextractor/tests/testrefcounttag /usr/share/apiextractor/tests/testreferencetopointer /usr/share/apiextractor/tests/testremovefield /usr/share/apiextractor/tests/testremoveimplconv /usr/share/apiextractor/tests/testremoveoperatormethod /usr/share/apiextractor/tests/testresolvetype /usr/share/apiextractor/tests/testreverseoperators /usr/share/apiextractor/tests/testtemplates /usr/share/apiextractor/tests/testtoposort /usr/share/apiextractor/tests/testtyperevision /usr/share/apiextractor/tests/testvaluetypedefaultctortag /usr/share/apiextractor/tests/testvoidarg /usr/share/shiboken6/tests/qtxmltosphinxtest
```

Exit: 0.

```text
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
```

#### rpm-verify

```sh
rpm -V python-pyside6 python-shiboken6 shiboken6
```

Exit: 0.

```text

```

#### smoke-0

```sh
python3 -c 'from PySide6.QtCore import qVersion; print(qVersion())'
```

Exit: 0.

```text
6.12.1
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib/python3.15/site-packages/PySide6/QtQuickTest.cpython-315-riscv64-linux-gnu.so /usr/lib/python3.15/site-packages/PySide6/QtTest.cpython-315-riscv64-linux-gnu.so /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.cpp /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.py /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py /usr/share/apiextractor/tests/testabstractmetaclass /usr/share/apiextractor/tests/testabstractmetatype /usr/share/apiextractor/tests/testaddfunction /usr/share/apiextractor/tests/testarrayargument /usr/share/apiextractor/tests/testclangparser /usr/share/apiextractor/tests/testcodeinjection /usr/share/apiextractor/tests/testcontainer /usr/share/apiextractor/tests/testconversionoperator /usr/share/apiextractor/tests/testconversionruletag /usr/share/apiextractor/tests/testctorinformation /usr/share/apiextractor/tests/testdroptypeentries /usr/share/apiextractor/tests/testdtorinformation /usr/share/apiextractor/tests/testenum /usr/share/apiextractor/tests/testextrainclude /usr/share/apiextractor/tests/testfunctiontag /usr/share/apiextractor/tests/testimplicitconversions /usr/share/apiextractor/tests/testinserttemplate /usr/share/apiextractor/tests/testmodifydocumentation /usr/share/apiextractor/tests/testmodifyfunction /usr/share/apiextractor/tests/testmultipleinheritance /usr/share/apiextractor/tests/testnamespace /usr/share/apiextractor/tests/testnestedtypes /usr/share/apiextractor/tests/testnumericaltypedef /usr/share/apiextractor/tests/testprimitivetypetag /usr/share/apiextractor/tests/testrefcounttag /usr/share/apiextractor/tests/testreferencetopointer /usr/share/apiextractor/tests/testremovefield /usr/share/apiextractor/tests/testremoveimplconv /usr/share/apiextractor/tests/testremoveoperatormethod /usr/share/apiextractor/tests/testresolvetype /usr/share/apiextractor/tests/testreverseoperators /usr/share/apiextractor/tests/testtemplates /usr/share/apiextractor/tests/testtoposort /usr/share/apiextractor/tests/testtyperevision /usr/share/apiextractor/tests/testvaluetypedefaultctortag /usr/share/apiextractor/tests/testvoidarg /usr/share/shiboken6/tests/qtxmltosphinxtest
```

Exit: 0.

```text
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
python-pyside6
```

#### inventory-rpm-integrity

```sh
rpm -V python-pyside6 python-shiboken6 shiboken6
```

Exit: 0.

```text

```

#### entry-00000

```sh
python3 -m pytest -vv -o cache_dir=/tmp/tester/pytest-cache /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py
```

Exit: 1.

```text
============================= test session starts ==============================
platform linux -- Python 3.15.2, pytest-9.0.3, pluggy-1.6.0 -- /usr/sbin/python3
cachedir: /tmp/tester/pytest-cache
rootdir: /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests
collecting ... collected 1 item

../../usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py::test_examples FAILED [100%]

=================================== FAILURES ===================================
________________________________ test_examples _________________________________

    def test_examples():
        dir = Path(__file__).resolve().parent
        tool = dir.parents[1] / "qtpy2cpp.py"
        assert tool.is_file
        for test_file in (dir / "baseline").glob("*.py"):
            assert test_file.is_file
            expected_file = test_file.parent / (test_file.stem + ".cpp")
            if expected_file.is_file():
                actual_code = run_converter(tool, test_file)
                assert actual_code
                expected_code = expected_file.read_text()
                # Strip the license
                code_start = expected_code.find("// Converted from")
… 150 output lines omitted here; the complete original log is linked below …
  -     Window(QWidget * parent = nullptr)
  -     {
  -         super()->__init__(parent);
  -     }
    
  + // module 'ast' has no attribute 'NameConstant'
  -     void paintEvent(QPaintEvent * e)
  -     {
  -         paint("bla");
  -     }
  - 
  -     void paint(const QString & what, color = Qt::blue)
  -     {
  -         { // Converted from context manager
  -             p = QPainter();
  -             p->setPen(QColor(color));
  -             rect = rect();
  -             w = rect->width();
  -             h = rect->height();
  -             p->drawLine(0, 0, w, h);
  -             p->drawLine(0, h, w, 0);
  -             p->drawText(rect->center(), what);
  -         }
  -     }
  - 
  -     void sum()
  -     {
  -         values = {1, 2, 3};
  -         result = 0;
  -         for (v: values) {
  -             result += v
  -         }
  -         return result;
  -     }
  - };
  - 
  - int main(int argc, char *argv[])
  - {
  -     QApplication app(sys->argv);
  -     window = Window();
  -     auto *sc = new QShortcut((Qt::CTRL | Qt::Key_Q), window);
  -     sc->activated->connect(window->close);
  -     window->setWindowTitle("Test");
  -     window->show();
  -     sys->exit(app.exec());
  -     return 0;
  - }
============================== 1 failed in 0.28s ===============================
```

#### entry-00001

```sh
/usr/share/apiextractor/tests/testabstractmetaclass
```

Exit: 0.

```text
********* Start testing of TestAbstractMetaClass *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestAbstractMetaClass::initTestCase()
QINFO  : TestAbstractMetaClass::testClassName() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassName()
QINFO  : TestAbstractMetaClass::testClassNameUnderNamespace() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassNameUnderNamespace()
QINFO  : TestAbstractMetaClass::testVirtualMethods() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testVirtualMethods()
QINFO  : TestAbstractMetaClass::testVirtualBase() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testVirtualBase()
QINFO  : TestAbstractMetaClass::testDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testDefaultValues()
QINFO  : TestAbstractMetaClass::testModifiedDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testModifiedDefaultValues()
QINFO  : TestAbstractMetaClass::testInnerClassOfAPolymorphicOne() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testInnerClassOfAPolymorphicOne()
QINFO  : TestAbstractMetaClass::testForwardDeclaredInnerClass() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testForwardDeclaredInnerClass()
QINFO  : TestAbstractMetaClass::testSpecialFunctions() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testSpecialFunctions()
QINFO  : TestAbstractMetaClass::testClassDefaultConstructors() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassDefaultConstructors()
QINFO  : TestAbstractMetaClass::testClassInheritedDefaultConstructors() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassInheritedDefaultConstructors()
QINFO  : TestAbstractMetaClass::testAbstractClassDefaultConstructors() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testAbstractClassDefaultConstructors()
QINFO  : TestAbstractMetaClass::testObjectTypesMustNotHaveCopyConstructors() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testObjectTypesMustNotHaveCopyConstructors()
QINFO  : TestAbstractMetaClass::testValueConstructors(implicit copy/default) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(implicit copy/default)
QINFO  : TestAbstractMetaClass::testValueConstructors(old style - private copy/default) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(old style - private copy/default)
QINFO  : TestAbstractMetaClass::testValueConstructors(deleted copy/default) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(deleted copy/default)
QINFO  : TestAbstractMetaClass::testValueConstructors(default/deleted assignment) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(default/deleted assignment)
QINFO  : TestAbstractMetaClass::testValueConstructors(default/deleted move assignment) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(default/deleted move assignment)
QINFO  : TestAbstractMetaClass::testValueConstructors(assignment from other type) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(assignment from other type)
QINFO  : TestAbstractMetaClass::testValueConstructors(param-constructor, deleted move) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(param-constructor, deleted move)
QINFO  : TestAbstractMetaClass::testIsPolymorphic() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testIsPolymorphic()
QINFO  : TestAbstractMetaClass::testClassTypedefedBaseClass() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassTypedefedBaseClass()
QINFO  : TestAbstractMetaClass::testFreeOperators(free) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testFreeOperators(free)
QINFO  : TestAbstractMetaClass::testFreeOperators(free-friend-declared) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testFreeOperators(free-friend-declared)
QINFO  : TestAbstractMetaClass::testFreeOperators(hidden friend) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testFreeOperators(hidden friend)
QINFO  : TestAbstractMetaClass::testUsingMembers() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testUsingMembers()
QINFO  : TestAbstractMetaClass::testUsingTemplateMembers(simple) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testUsingTemplateMembers(simple)
QINFO  : TestAbstractMetaClass::testUsingTemplateMembers(with-template-params) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testUsingTemplateMembers(with-template-params)
QINFO  : TestAbstractMetaClass::testGenerateFunctions() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testGenerateFunctions()
PASS   : TestAbstractMetaClass::cleanupTestCase()
Totals: 31 passed, 0 failed, 0 skipped, 0 blacklisted, 2176ms
********* Finished testing of TestAbstractMetaClass *********
```

#### entry-00002

```sh
/usr/share/apiextractor/tests/testabstractmetatype
```

Exit: 0.

```text
********* Start testing of TestAbstractMetaType *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestAbstractMetaType::initTestCase()
PASS   : TestAbstractMetaType::parsing(primitive)
PASS   : TestAbstractMetaType::parsing(ref)
PASS   : TestAbstractMetaType::parsing(pointer)
PASS   : TestAbstractMetaType::parsing(const ref)
PASS   : TestAbstractMetaType::parsing(const pointer)
PASS   : TestAbstractMetaType::parsing(const pointer const)
QINFO  : TestAbstractMetaType::testConstCharPtrType() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testConstCharPtrType()
QINFO  : TestAbstractMetaType::testCharType() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testCharType()
QINFO  : TestAbstractMetaType::testTypedef() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
QWARN  : TestAbstractMetaType::testTypedef() qt.shiboken: Base class 'B' of class 'C' not found in the type system for setting up inheritance.
PASS   : TestAbstractMetaType::testTypedef()
QINFO  : TestAbstractMetaType::testTypedefWithTemplates() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testTypedefWithTemplates()
QINFO  : TestAbstractMetaType::testApiVersionSupported() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (2).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (64).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestAbstractMetaType::testApiVersionSupported()
QINFO  : TestAbstractMetaType::testApiVersionNotSupported() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testApiVersionNotSupported()
QINFO  : TestAbstractMetaType::testObjectTypeUsedAsValue() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testObjectTypeUsedAsValue()
PASS   : TestAbstractMetaType::cleanupTestCase()
Totals: 15 passed, 0 failed, 0 skipped, 0 blacklisted, 526ms
********* Finished testing of TestAbstractMetaType *********
```

#### entry-00003

```sh
/usr/share/apiextractor/tests/testaddfunction
```

Exit: 0.

```text
********* Start testing of TestAddFunction *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestAddFunction::initTestCase()
PASS   : TestAddFunction::testParsingFuncNameAndConstness()
QINFO  : TestAddFunction::testAddFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunction()
QINFO  : TestAddFunction::testAddFunctionConstructor() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionConstructor()
QINFO  : TestAddFunction::testAddFunctionTagDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionTagDefaultValues()
QINFO  : TestAddFunction::testAddFunctionCodeSnippets() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionCodeSnippets()
QINFO  : TestAddFunction::testAddFunctionWithoutParenteses() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithoutParenteses()
QINFO  : TestAddFunction::testAddFunctionWithDefaultArgs() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithDefaultArgs()
QINFO  : TestAddFunction::testAddFunctionAtModuleLevel() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionAtModuleLevel()
QINFO  : TestAddFunction::testAddFunctionWithVarargs() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithVarargs()
QINFO  : TestAddFunction::testAddStaticFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddStaticFunction()
QINFO  : TestAddFunction::testAddGlobalFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddGlobalFunction()
QINFO  : TestAddFunction::testAddFunctionWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithApiVersion()
QINFO  : TestAddFunction::testModifyAddedFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testModifyAddedFunction()
QINFO  : TestAddFunction::testAddFunctionOnTypedef() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
QWARN  : TestAddFunction::testAddFunctionOnTypedef() qt.shiboken: template baseclass 'Foo<int>' of 'FooInt' is not known
PASS   : TestAddFunction::testAddFunctionOnTypedef()
QINFO  : TestAddFunction::testAddFunctionWithTemplateArg() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithTemplateArg()
PASS   : TestAddFunction::testAddFunctionTypeParser(empty)
PASS   : TestAddFunction::testAddFunctionTypeParser(1-arg)
PASS   : TestAddFunction::testAddFunctionTypeParser(2-args)
PASS   : TestAddFunction::testAddFunctionTypeParser(template-var_args)
PASS   : TestAddFunction::cleanupTestCase()
Totals: 21 passed, 0 failed, 0 skipped, 0 blacklisted, 1048ms
********* Finished testing of TestAddFunction *********
```

#### entry-00004

```sh
/usr/share/apiextractor/tests/testarrayargument
```

Exit: 0.

```text
********* Start testing of TestArrayArgument *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestArrayArgument::initTestCase()
QINFO  : TestArrayArgument::testArrayArgumentWithSizeDefinedByInteger() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [79ms] Generated class model (1).                                  [[0;32mOK[0m]
   [79ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [79ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArrayArgumentWithSizeDefinedByInteger()
QINFO  : TestArrayArgument::testArraySignature() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (1).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [75ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [75ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [75ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArraySignature()
QINFO  : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValue() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (1).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValue()
QINFO  : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValueFromGlobalEnum() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (1).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValueFromGlobalEnum()
PASS   : TestArrayArgument::cleanupTestCase()
Totals: 6 passed, 0 failed, 0 skipped, 0 blacklisted, 306ms
********* Finished testing of TestArrayArgument *********
```

#### entry-00005

```sh
/usr/share/apiextractor/tests/testclangparser
```

Exit: 0.

```text
********* Start testing of TestClangParser *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestClangParser::initTestCase()
PASS   : TestClangParser::testClangTypeParsing(list)
PASS   : TestClangParser::testClangTypeParsing(mapData)
PASS   : TestClangParser::testClangTypeParsing(fail)
QINFO  : TestClangParser::testFunctionPointers() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestClangParser::testFunctionPointers()
PASS   : TestClangParser::testParseTriplet(Invalid)
PASS   : TestClangParser::testParseTriplet(Linux)
PASS   : TestClangParser::testParseTriplet(Poky Linux)
PASS   : TestClangParser::testParseTriplet(WindowsArm)
PASS   : TestClangParser::testParseTriplet(Apple)
PASS   : TestClangParser::testParseTriplet(AndroidArm32)
PASS   : TestClangParser::testParseTriplet(AndroidArm64)
PASS   : TestClangParser::testParseTriplet(iOS)
PASS   : TestClangParser::cleanupTestCase()
Totals: 14 passed, 0 failed, 0 skipped, 0 blacklisted, 79ms
********* Finished testing of TestClangParser *********
```

#### entry-00006

```sh
/usr/share/apiextractor/tests/testcodeinjection
```

Exit: 0.

```text
********* Start testing of TestCodeInjections *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestCodeInjections::initTestCase()
QWARN  : TestCodeInjections::testReadFile(utf8) qt.shiboken: Specifying conversion rules by "file" is deprecated.
QINFO  : TestCodeInjections::testReadFile(utf8) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
QWARN  : TestCodeInjections::testReadFile(utf8) qt.shiboken: type 'A::B' is specified in typesystem, but not defined. This could potentially lead to compilation errors.
PASS   : TestCodeInjections::testReadFile(utf8)
QWARN  : TestCodeInjections::testReadFile(snippet) qt.shiboken: Specifying conversion rules by "file" is deprecated.
QINFO  : TestCodeInjections::testReadFile(snippet) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
QWARN  : TestCodeInjections::testReadFile(snippet) qt.shiboken: type 'A::B' is specified in typesystem, but not defined. This could potentially lead to compilation errors.
PASS   : TestCodeInjections::testReadFile(snippet)
QINFO  : TestCodeInjections::testInjectWithValidApiVersion() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestCodeInjections::testInjectWithValidApiVersion()
QINFO  : TestCodeInjections::testInjectWithInvalidApiVersion() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestCodeInjections::testInjectWithInvalidApiVersion()
PASS   : TestCodeInjections::testTextStream()
PASS   : TestCodeInjections::testTextStreamRst()
PASS   : TestCodeInjections::cleanupTestCase()
Totals: 8 passed, 0 failed, 0 skipped, 0 blacklisted, 305ms
********* Finished testing of TestCodeInjections *********
```

#### entry-00007

```sh
/usr/share/apiextractor/tests/testcontainer
```

Exit: 0.

```text
********* Start testing of TestContainer *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestContainer::initTestCase()
QINFO  : TestContainer::testContainerType() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestContainer::testContainerType()
QINFO  : TestContainer::testListOfValueType() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestContainer::testListOfValueType()
PASS   : TestContainer::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 157ms
********* Finished testing of TestContainer *********
```

#### entry-00008

```sh
/usr/share/apiextractor/tests/testconversionoperator
```

Exit: 0.

```text
********* Start testing of TestConversionOperator *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestConversionOperator::initTestCase()
QINFO  : TestConversionOperator::testConversionOperator() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperator()
QINFO  : TestConversionOperator::testConversionOperatorOfDiscardedClass() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperatorOfDiscardedClass()
QINFO  : TestConversionOperator::testRemovedConversionOperator() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testRemovedConversionOperator()
QINFO  : TestConversionOperator::testConversionOperatorReturningReference() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperatorReturningReference()
QINFO  : TestConversionOperator::testConversionOperatorReturningConstReference() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperatorReturningConstReference()
PASS   : TestConversionOperator::cleanupTestCase()
Totals: 7 passed, 0 failed, 0 skipped, 0 blacklisted, 379ms
********* Finished testing of TestConversionOperator *********
```

#### entry-00009

```sh
/usr/share/apiextractor/tests/testconversionruletag
```

Exit: 0.

```text
********* Start testing of TestConversionRuleTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestConversionRuleTag::initTestCase()
QWARN  : TestConversionRuleTag::testConversionRuleTagWithFile() qt.shiboken: Specifying conversion rules by "file" is deprecated.
QINFO  : TestConversionRuleTag::testConversionRuleTagWithFile() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagWithFile()
QINFO  : TestConversionRuleTag::testConversionRuleTagReplace() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagReplace()
QINFO  : TestConversionRuleTag::testConversionRuleTagAdd() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagAdd()
QINFO  : TestConversionRuleTag::testConversionRuleTagWithInsertTemplate() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagWithInsertTemplate()
PASS   : TestConversionRuleTag::cleanupTestCase()
Totals: 6 passed, 0 failed, 0 skipped, 0 blacklisted, 305ms
********* Finished testing of TestConversionRuleTag *********
```

#### entry-00010

```sh
/usr/share/apiextractor/tests/testctorinformation
```

Exit: 0.

```text
********* Start testing of TestCtorInformation *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestCtorInformation::initTestCase()
QINFO  : TestCtorInformation::testCtorIsPrivate() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestCtorInformation::testCtorIsPrivate()
QINFO  : TestCtorInformation::testHasNonPrivateCtor() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestCtorInformation::testHasNonPrivateCtor()
PASS   : TestCtorInformation::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 156ms
********* Finished testing of TestCtorInformation *********
```

#### entry-00011

```sh
/usr/share/apiextractor/tests/testdroptypeentries
```

Exit: 0.

```text
********* Start testing of TestDropTypeEntries *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestDropTypeEntries::initTestCase()
QINFO  : TestDropTypeEntries::testDropEntries() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [79ms] Generated class model (4).                                  [[0;32mOK[0m]
QWARN  : TestDropTypeEntries::testDropEntries() qt.shiboken: /tmp/st_SjKNYX_main.cpp:11:	Enum 'EnumB' does not have a type entry (type systems: Foo)
   [79ms] Generated enum model (2).                                   [[0;32mOK[0m]
QWARN  : TestDropTypeEntries::testDropEntries() qt.shiboken: /tmp/st_SjKNYX_main.cpp:7:	namespace 'NamespaceA::InnerNamespaceA' does not have a type entry (type systems: Foo)
QWARN  : TestDropTypeEntries::testDropEntries() qt.shiboken: /tmp/st_SjKNYX_main.cpp:9:	namespace 'NamespaceB' does not have a type entry (type systems: Foo)
   [79ms] Generated namespace model (2).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (66).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [80ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDropEntries()
QINFO  : TestDropTypeEntries::testDontDropEntries() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (4).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (2).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (2).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (74).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [75ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDontDropEntries()
QINFO  : TestDropTypeEntries::testDropEntryWithChildTags() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (1).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (60).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDropEntryWithChildTags()
QINFO  : TestDropTypeEntries::testDontDropEntryWithChildTags() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (1).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDontDropEntryWithChildTags()
PASS   : TestDropTypeEntries::testConditionalParsing(no-keywords)
PASS   : TestDropTypeEntries::testConditionalParsing(skip-nested-condition)
PASS   : TestDropTypeEntries::testConditionalParsing(both/check-not)
PASS   : TestDropTypeEntries::testEntityParsing()
PASS   : TestDropTypeEntries::cleanupTestCase()
Totals: 10 passed, 0 failed, 0 skipped, 0 blacklisted, 307ms
********* Finished testing of TestDropTypeEntries *********
```

#### entry-00012

```sh
/usr/share/apiextractor/tests/testdtorinformation
```

Exit: 0.

```text
********* Start testing of TestDtorInformation *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestDtorInformation::initTestCase()
QINFO  : TestDtorInformation::testDtorIsPrivate() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorIsPrivate()
QINFO  : TestDtorInformation::testDtorIsProtected() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorIsProtected()
QINFO  : TestDtorInformation::testDtorIsVirtual() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorIsVirtual()
QINFO  : TestDtorInformation::testDtorFromBaseIsVirtual() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorFromBaseIsVirtual()
QINFO  : TestDtorInformation::testClassWithVirtualDtorIsPolymorphic() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testClassWithVirtualDtorIsPolymorphic()
PASS   : TestDtorInformation::cleanupTestCase()
Totals: 7 passed, 0 failed, 0 skipped, 0 blacklisted, 381ms
********* Finished testing of TestDtorInformation *********
```

#### entry-00013

```sh
/usr/share/apiextractor/tests/testenum
```

Exit: 0.

```text
********* Start testing of TestEnum *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestEnum::initTestCase()
QINFO  : TestEnum::testEnumCppSignature() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestEnum::testEnumCppSignature()
QINFO  : TestEnum::testEnumWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
QWARN  : TestEnum::testEnumWithApiVersion() qt.shiboken: /tmp/st_PIUtdJ_main.cpp:3:	Enum 'A::ClassEnum2' (class: A) does not have a type entry (type systems: Foo)
PASS   : TestEnum::testEnumWithApiVersion()
QINFO  : TestEnum::testAnonymousEnum() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (1).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (70).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestEnum::testAnonymousEnum()
QINFO  : TestEnum::testGlobalEnums() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (0).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (2).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
… 33 output lines omitted here; the complete original log is linked below …
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (67).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestEnum::testPrivateEnum()
QINFO  : TestEnum::testTypedefEnum() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (0).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [73ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestEnum::testTypedefEnum()
QINFO  : TestEnum::testEnumDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (0).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (72).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestEnum::testEnumDefaultValues(global)
PASS   : TestEnum::testEnumDefaultValues(global-int)
PASS   : TestEnum::testEnumDefaultValues(global-hex-int)
PASS   : TestEnum::testEnumDefaultValues(global-int-cast)
PASS   : TestEnum::testEnumDefaultValues(namespace-enum-int)
PASS   : TestEnum::testEnumDefaultValues(namespace-enum-hex-int)
PASS   : TestEnum::testEnumDefaultValues(namespace-enum-qualified)
PASS   : TestEnum::testEnumDefaultValues(namespace-enum-unqualified)
PASS   : TestEnum::testEnumDefaultValues(namespace-enum-int-cast)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-int)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-expression)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-expression1)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-expression2)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-expression-paren)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-int-cast)
PASS   : TestEnum::testEnumDefaultValues(namespace-options-int-cast)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-cast-expression1)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-cast-expression2)
PASS   : TestEnum::cleanupTestCase()
Totals: 28 passed, 0 failed, 0 skipped, 0 blacklisted, 676ms
********* Finished testing of TestEnum *********
```

#### entry-00014

```sh
/usr/share/apiextractor/tests/testextrainclude
```

Exit: 0.

```text
********* Start testing of TestExtraInclude *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestExtraInclude::initTestCase()
QINFO  : TestExtraInclude::testClassExtraInclude() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (1).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [78ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestExtraInclude::testClassExtraInclude()
QINFO  : TestExtraInclude::testGlobalExtraIncludes() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (1).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestExtraInclude::testGlobalExtraIncludes()
PASS   : TestExtraInclude::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 154ms
********* Finished testing of TestExtraInclude *********
```

#### entry-00015

```sh
/usr/share/apiextractor/tests/testfunctiontag
```

Exit: 0.

```text
********* Start testing of TestFunctionTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestFunctionTag::initTestCase()
QINFO  : TestFunctionTag::testFunctionTagForSpecificSignature() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [79ms] Generated class model (0).                                  [[0;32mOK[0m]
   [79ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [79ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestFunctionTag::testFunctionTagForSpecificSignature()
QINFO  : TestFunctionTag::testFunctionTagForAllSignatures() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (0).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestFunctionTag::testFunctionTagForAllSignatures()
QINFO  : TestFunctionTag::testRenameGlobalFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (0).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestFunctionTag::testRenameGlobalFunction()
PASS   : TestFunctionTag::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 230ms
********* Finished testing of TestFunctionTag *********
```

#### entry-00016

```sh
/usr/share/apiextractor/tests/testimplicitconversions
```

Exit: 0.

```text
********* Start testing of TestImplicitConversions *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestImplicitConversions::initTestCase()
QINFO  : TestImplicitConversions::testWithPrivateCtors() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithPrivateCtors()
QINFO  : TestImplicitConversions::testWithModifiedVisibility() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithModifiedVisibility()
QINFO  : TestImplicitConversions::testWithAddedCtor() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithAddedCtor()
QINFO  : TestImplicitConversions::testWithExternalConversionOperator() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithExternalConversionOperator()
PASS   : TestImplicitConversions::cleanupTestCase()
Totals: 6 passed, 0 failed, 0 skipped, 0 blacklisted, 306ms
********* Finished testing of TestImplicitConversions *********
```

#### entry-00017

```sh
/usr/share/apiextractor/tests/testinserttemplate
```

Exit: 0.

```text
********* Start testing of TestInsertTemplate *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestInsertTemplate::initTestCase()
QINFO  : TestInsertTemplate::testInsertTemplateOnClassInjectCode() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (1).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [78ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestInsertTemplate::testInsertTemplateOnClassInjectCode()
QINFO  : TestInsertTemplate::testInsertTemplateOnModuleInjectCode() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (0).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (60).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [73ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestInsertTemplate::testInsertTemplateOnModuleInjectCode()
PASS   : TestInsertTemplate::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 154ms
********* Finished testing of TestInsertTemplate *********
```

#### entry-00018

```sh
/usr/share/apiextractor/tests/testmodifydocumentation
```

Exit: 0.

```text
********* Start testing of TestModifyDocumentation *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestModifyDocumentation::initTestCase()
QINFO  : TestModifyDocumentation::testModifyDocumentation() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestModifyDocumentation::testModifyDocumentation()
QINFO  : TestModifyDocumentation::testInjectAddedFunctionDocumentation() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestModifyDocumentation::testInjectAddedFunctionDocumentation()
PASS   : TestModifyDocumentation::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 169ms
********* Finished testing of TestModifyDocumentation *********
```

#### entry-00019

```sh
/usr/share/apiextractor/tests/testmodifyfunction
```

Exit: 0.

```text
********* Start testing of TestModifyFunction *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestModifyFunction::initTestCase()
QINFO  : TestModifyFunction::testOwnershipTransfer() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [79ms] Generated class model (2).                                  [[0;32mOK[0m]
   [79ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [79ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testOwnershipTransfer()
QINFO  : TestModifyFunction::testWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (2).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
… 91 output lines omitted here; the complete original log is linked below …
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(typesystem-on)
QINFO  : TestModifyFunction::testScopedModifications(class-on) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (2).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(class-on)
QINFO  : TestModifyFunction::testScopedModifications(baseclass-on) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (2).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(baseclass-on)
QINFO  : TestModifyFunction::testScopedModifications(override-class-on) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (2).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(override-class-on)
PASS   : TestModifyFunction::testSnakeCaseRenaming(s1)
PASS   : TestModifyFunction::testSnakeCaseRenaming(s2)
PASS   : TestModifyFunction::testSnakeCaseRenaming(consecutive-uppercase)
PASS   : TestModifyFunction::cleanupTestCase()
Totals: 19 passed, 0 failed, 0 skipped, 0 blacklisted, 1053ms
********* Finished testing of TestModifyFunction *********
```

#### entry-00020

```sh
/usr/share/apiextractor/tests/testmultipleinheritance
```

Exit: 0.

```text
********* Start testing of TestMultipleInheritance *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestMultipleInheritance::initTestCase()
QINFO  : TestMultipleInheritance::testVirtualClass() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestMultipleInheritance::testVirtualClass()
PASS   : TestMultipleInheritance::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 81ms
********* Finished testing of TestMultipleInheritance *********
```

#### entry-00021

```sh
/usr/share/apiextractor/tests/testnamespace
```

Exit: 0.

```text
********* Start testing of NamespaceTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : NamespaceTest::initTestCase()
QINFO  : NamespaceTest::testNamespaceMembers() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (0).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (64).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : NamespaceTest::testNamespaceMembers()
QINFO  : NamespaceTest::testNamespaceInnerClassMembers() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (0).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : NamespaceTest::testNamespaceInnerClassMembers()
PASS   : NamespaceTest::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 156ms
********* Finished testing of NamespaceTest *********
```

#### entry-00022

```sh
/usr/share/apiextractor/tests/testnestedtypes
```

Exit: 0.

```text
********* Start testing of TestNestedTypes *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestNestedTypes::initTestCase()
QINFO  : TestNestedTypes::testNestedTypesModifications() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (0).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNestedTypes::testNestedTypesModifications()
QINFO  : TestNestedTypes::testDuplicationOfNestedTypes() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (0).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNestedTypes::testDuplicationOfNestedTypes()
PASS   : TestNestedTypes::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 155ms
********* Finished testing of TestNestedTypes *********
```

#### entry-00023

```sh
/usr/share/apiextractor/tests/testnumericaltypedef
```

Exit: 0.

```text
********* Start testing of TestNumericalTypedef *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestNumericalTypedef::initTestCase()
QINFO  : TestNumericalTypedef::testNumericalTypedef() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [79ms] Generated class model (0).                                  [[0;32mOK[0m]
   [79ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [79ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNumericalTypedef::testNumericalTypedef()
QINFO  : TestNumericalTypedef::testUnsignedNumericalTypedef() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [75ms] Generated class model (0).                                  [[0;32mOK[0m]
   [75ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [75ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [75ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [75ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [75ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNumericalTypedef::testUnsignedNumericalTypedef()
PASS   : TestNumericalTypedef::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 157ms
********* Finished testing of TestNumericalTypedef *********
```

#### entry-00024

```sh
/usr/share/apiextractor/tests/testprimitivetypetag
```

Exit: 0.

```text
********* Start testing of TestPrimitiveTypeTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestPrimitiveTypeTag::initTestCase()
QINFO  : TestPrimitiveTypeTag::testPrimitiveTypeDefaultConstructor() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (2).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [78ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestPrimitiveTypeTag::testPrimitiveTypeDefaultConstructor()
PASS   : TestPrimitiveTypeTag::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 80ms
********* Finished testing of TestPrimitiveTypeTag *********
```

#### entry-00025

```sh
/usr/share/apiextractor/tests/testrefcounttag
```

Exit: 0.

```text
********* Start testing of TestRefCountTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRefCountTag::initTestCase()
QINFO  : TestRefCountTag::testReferenceCountTag() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [79ms] Generated class model (2).                                  [[0;32mOK[0m]
   [79ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [79ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRefCountTag::testReferenceCountTag()
QINFO  : TestRefCountTag::testWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [75ms] Generated class model (2).                                  [[0;32mOK[0m]
   [75ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [75ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [75ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [75ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [75ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRefCountTag::testWithApiVersion()
PASS   : TestRefCountTag::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 157ms
********* Finished testing of TestRefCountTag *********
```

#### entry-00026

```sh
/usr/share/apiextractor/tests/testreferencetopointer
```

Exit: 0.

```text
********* Start testing of TestReferenceToPointer *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestReferenceToPointer::initTestCase()
QINFO  : TestReferenceToPointer::testReferenceToPointerArgument() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (2).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReferenceToPointer::testReferenceToPointerArgument()
PASS   : TestReferenceToPointer::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 80ms
********* Finished testing of TestReferenceToPointer *********
```

#### entry-00027

```sh
/usr/share/apiextractor/tests/testremovefield
```

Exit: 0.

```text
********* Start testing of TestRemoveField *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRemoveField::initTestCase()
QINFO  : TestRemoveField::testRemoveField() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (1).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRemoveField::testRemoveField()
QINFO  : TestRemoveField::testConstExprField() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [75ms] Generated class model (1).                                  [[0;32mOK[0m]
   [75ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [75ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [75ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [75ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [75ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRemoveField::testConstExprField()
PASS   : TestRemoveField::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 156ms
********* Finished testing of TestRemoveField *********
```

#### entry-00028

```sh
/usr/share/apiextractor/tests/testremoveimplconv
```

Exit: 0.

```text
********* Start testing of TestRemoveImplConv *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRemoveImplConv::initTestCase()
QINFO  : TestRemoveImplConv::testRemoveImplConv() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestRemoveImplConv::testRemoveImplConv()
PASS   : TestRemoveImplConv::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 81ms
********* Finished testing of TestRemoveImplConv *********
```

#### entry-00029

```sh
/usr/share/apiextractor/tests/testremoveoperatormethod
```

Exit: 0.

```text
********* Start testing of TestRemoveOperatorMethod *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRemoveOperatorMethod::initTestCase()
QINFO  : TestRemoveOperatorMethod::testRemoveOperatorMethod() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [92ms] Generated class model (6).                                  [[0;32mOK[0m]
   [92ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [92ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [93ms] Resolved typedefs (83).                                     [[0;32mOK[0m]
   [93ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [93ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [93ms] Checked for inconsistencies in typesystem (145).            [[0;32mOK[0m]
   [93ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [94ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRemoveOperatorMethod::testRemoveOperatorMethod()
PASS   : TestRemoveOperatorMethod::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 96ms
********* Finished testing of TestRemoveOperatorMethod *********
```

#### entry-00030

```sh
/usr/share/apiextractor/tests/testresolvetype
```

Exit: 0.

```text
********* Start testing of TestResolveType *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestResolveType::initTestCase()
QINFO  : TestResolveType::testResolveReturnTypeFromParentScope() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (0).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (64).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestResolveType::testResolveReturnTypeFromParentScope()
QINFO  : TestResolveType::testFixDefaultArguments() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
  [729ms] Generated class model (10).                                 [[0;32mOK[0m]
  [729ms] Generated enum model (0).                                   [[0;32mOK[0m]
  [729ms] Generated namespace model (1).                              [[0;32mOK[0m]
  [730ms] Resolved typedefs (113).                                    [[0;32mOK[0m]
  [730ms] Fixed class inheritance.                                    [[0;32mOK[0m]
  [730ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
  [730ms] Checked for inconsistencies in typesystem (172).            [[0;32mOK[0m]
  [730ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
  [730ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestResolveType::testFixDefaultArguments(int)
PASS   : TestResolveType::testFixDefaultArguments(int-macro)
PASS   : TestResolveType::testFixDefaultArguments(int-enum)
PASS   : TestResolveType::testFixDefaultArguments(list)
PASS   : TestResolveType::testFixDefaultArguments(partially qualified list)
PASS   : TestResolveType::testFixDefaultArguments(qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(partially qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(unqualified class field)
PASS   : TestResolveType::testFixDefaultArguments(class from qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(class from partially qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(class from unqualified class field)
PASS   : TestResolveType::testFixDefaultArguments(self from qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(self from partially qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(self from unqualified class field)
PASS   : TestResolveType::testFixDefaultArguments(self from qualified enum)
PASS   : TestResolveType::testFixDefaultArguments(self from enum)
PASS   : TestResolveType::testFixDefaultArguments(enum from static field)
QINFO  : TestResolveType::testCppTypes() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [83ms] Generated class model (3).                                  [[0;32mOK[0m]
   [83ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [83ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [83ms] Resolved typedefs (83).                                     [[0;32mOK[0m]
   [83ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [83ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [83ms] Checked for inconsistencies in typesystem (142).            [[0;32mOK[0m]
   [83ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [84ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestResolveType::testCppTypes()
PASS   : TestResolveType::cleanupTestCase()
Totals: 21 passed, 0 failed, 0 skipped, 0 blacklisted, 897ms
********* Finished testing of TestResolveType *********
```

#### entry-00031

```sh
/usr/share/apiextractor/tests/testreverseoperators
```

Exit: 0.

```text
********* Start testing of TestReverseOperators *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestReverseOperators::initTestCase()
QINFO  : TestReverseOperators::testReverseSum() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (1).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReverseOperators::testReverseSum()
QINFO  : TestReverseOperators::testReverseSumWithAmbiguity() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (2).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [75ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReverseOperators::testReverseSumWithAmbiguity()
QINFO  : TestReverseOperators::testSpaceshipOperator() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (1).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReverseOperators::testSpaceshipOperator()
PASS   : TestReverseOperators::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 231ms
********* Finished testing of TestReverseOperators *********
```

#### entry-00032

```sh
/usr/share/apiextractor/tests/testtemplates
```

Exit: 0.

```text
********* Start testing of TestTemplates *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestTemplates::initTestCase()
QINFO  : TestTemplates::testTemplateOnContainers() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [79ms] Generated class model (2).                                  [[0;32mOK[0m]
   [79ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [79ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [80ms] Checked for inconsistencies in typesystem (68).             [[0;32mOK[0m]
   [80ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [80ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTemplateOnContainers()
QWARN  : TestTemplates::testTemplateWithNamespace() qt.shiboken: Duplicate type entry: 'Url'
QINFO  : TestTemplates::testTemplateWithNamespace() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (2).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
… 57 output lines omitted here; the complete original log is linked below …
QINFO  : TestTemplates::testTemplateInheritanceMixedWithForwardDeclaration() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (2).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (66).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTemplateInheritanceMixedWithForwardDeclaration()
QINFO  : TestTemplates::testTemplateInheritanceMixedWithNamespaceAndForwardDeclaration() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (0).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (67).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [75ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTemplateInheritanceMixedWithNamespaceAndForwardDeclaration()
QINFO  : TestTemplates::testTypedefOfInstantiationOfTemplateClass() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (0).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTypedefOfInstantiationOfTemplateClass()
QINFO  : TestTemplates::testContainerTypeIncompleteArgument() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testContainerTypeIncompleteArgument()
QINFO  : TestTemplates::testNonTypeTemplates() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testNonTypeTemplates()
QINFO  : TestTemplates::testTemplateTypeDefs(global-namespace) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeDefs(global-namespace)
QINFO  : TestTemplates::testTemplateTypeDefs(namespace-Std) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeDefs(namespace-Std)
QINFO  : TestTemplates::testTemplateTypeDefs(nested-class) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeDefs(nested-class)
QINFO  : TestTemplates::testTemplateTypeAliases() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeAliases()
PASS   : TestTemplates::cleanupTestCase()
Totals: 18 passed, 0 failed, 0 skipped, 0 blacklisted, 1206ms
********* Finished testing of TestTemplates *********
```

#### entry-00033

```sh
/usr/share/apiextractor/tests/testtoposort
```

Exit: 0.

```text
********* Start testing of TestTopoSort *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestTopoSort::initTestCase()
PASS   : TestTopoSort::testTopoSort(DAG)
PASS   : TestTopoSort::testTopoSort(No edges)
PASS   : TestTopoSort::testTopoSort(Cyclic)
PASS   : TestTopoSort::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 1ms
********* Finished testing of TestTopoSort *********
```

#### entry-00034

```sh
/usr/share/apiextractor/tests/testtyperevision
```

Exit: 0.

```text
********* Start testing of TestTypeRevision *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestTypeRevision::initTestCase()
QINFO  : TestTypeRevision::testRevisionAttr() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testRevisionAttr()
QINFO  : TestTypeRevision::testVersion(none) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(none)
QINFO  : TestTypeRevision::testVersion(1.0) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(1.0)
QINFO  : TestTypeRevision::testVersion(2.0) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(2.0)
QINFO  : TestTypeRevision::testVersion(3.0) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(3.0)
PASS   : TestTypeRevision::cleanupTestCase()
Totals: 7 passed, 0 failed, 0 skipped, 0 blacklisted, 378ms
********* Finished testing of TestTypeRevision *********
```

#### entry-00035

```sh
/usr/share/apiextractor/tests/testvaluetypedefaultctortag
```

Exit: 0.

```text
********* Start testing of TestValueTypeDefaultCtorTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestValueTypeDefaultCtorTag::initTestCase()
QINFO  : TestValueTypeDefaultCtorTag::testValueTypeDefaultCtorTagArgument() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (2).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestValueTypeDefaultCtorTag::testValueTypeDefaultCtorTagArgument()
PASS   : TestValueTypeDefaultCtorTag::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 80ms
********* Finished testing of TestValueTypeDefaultCtorTag *********
```

#### entry-00036

```sh
/usr/share/apiextractor/tests/testvoidarg
```

Exit: 0.

```text
********* Start testing of TestVoidArg *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestVoidArg::initTestCase()
QINFO  : TestVoidArg::testVoidParsedFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestVoidArg::testVoidParsedFunction()
QINFO  : TestVoidArg::testVoidPointerParsedFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestVoidArg::testVoidPointerParsedFunction()
QINFO  : TestVoidArg::testVoidAddedFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestVoidArg::testVoidAddedFunction()
PASS   : TestVoidArg::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 229ms
********* Finished testing of TestVoidArg *********
```

#### entry-00037

```sh
/usr/share/shiboken6/tests/qtxmltosphinxtest
```

Exit: 0.

```text
********* Start testing of QtXmlToSphinxTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : QtXmlToSphinxTest::initTestCase()
PASS   : QtXmlToSphinxTest::testTable(emptyString)
PASS   : QtXmlToSphinxTest::testTable(testSimpleTable)
PASS   : QtXmlToSphinxTest::testTable(testColSpan)
PASS   : QtXmlToSphinxTest::testTable(testRowSpan)
PASS   : QtXmlToSphinxTest::testTable(testComplexTable)
PASS   : QtXmlToSphinxTest::testTable(testRowSpan2)
PASS   : QtXmlToSphinxTest::testTable(testNestedList)
XFAIL  : QtXmlToSphinxTest::testTable(testBrokenTable) testBrokenTable fails
   Loc: [/home/abuild/rpmbuild/BUILD/python-pyside6-6.12.0-build/python-pyside6-6.12.0/sources/shiboken6_generator/tests/qtxmltosphinxtest/qtxmltosphinxtest.cpp(388)]
PASS   : QtXmlToSphinxTest::testTable(testBrokenTable)
PASS   : QtXmlToSphinxTest::testTableFormatting(normal)
PASS   : QtXmlToSphinxTest::testTableFormatting(multi-line)
PASS   : QtXmlToSphinxTest::testTableFormattingIoDevice(normal)
PASS   : QtXmlToSphinxTest::testTableFormattingIoDevice(multi-line)
PASS   : QtXmlToSphinxTest::testSnippetExtraction(c++)
PASS   : QtXmlToSphinxTest::testSnippetExtraction(Python)
PASS   : QtXmlToSphinxTest::cleanupTestCase()
Totals: 16 passed, 0 failed, 0 skipped, 0 blacklisted, 4ms
********* Finished testing of QtXmlToSphinxTest *********
```

</details>

**Recorded OBS failed:** Both RISC-V OBS jobs failed before package compilation while installing clang23-static: libclangCodeGen.a could not be unpacked (cpio write failed: No such file or directory). Installation tests could not run.

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/two-06/python-pyside6/archive/builds/python-pyside6/riscv64-tests-on/diagnosis.json).

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/9bd3e855bf3e2ec415bd0e9ad8fab6d13133ec57/artifacts/pyside6-riscv-revision12/resumes/pyside-revision12-19/archive/builds/python-pyside6/riscv64-tests-on/manifest.json).

## tests OFF — skipped, prerequisite-limited and failed entries

<details open>
<summary>/usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py — Failed (exit 1)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
python3 -m pytest -vv -o cache_dir=/tmp/tester/pytest-cache /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py
```

Exit: 1.

**Output:**

```text
============================= test session starts ==============================
platform linux -- Python 3.15.2, pytest-9.0.3, pluggy-1.6.0 -- /usr/sbin/python3
cachedir: /tmp/tester/pytest-cache
rootdir: /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests
collecting ... collected 1 item

../../usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py::test_examples FAILED [100%]

=================================== FAILURES ===================================
________________________________ test_examples _________________________________

    def test_examples():
        dir = Path(__file__).resolve().parent
        tool = dir.parents[1] / "qtpy2cpp.py"
        assert tool.is_file
        for test_file in (dir / "baseline").glob("*.py"):
            assert test_file.is_file
            expected_file = test_file.parent / (test_file.stem + ".cpp")
            if expected_file.is_file():
                actual_code = run_converter(tool, test_file)
                assert actual_code
                expected_code = expected_file.read_text()
                # Strip the license
                code_start = expected_code.find("// Converted from")
… 150 output lines omitted here; the complete original log is linked below …
  -     Window(QWidget * parent = nullptr)
  -     {
  -         super()->__init__(parent);
  -     }
    
  + // module 'ast' has no attribute 'NameConstant'
  -     void paintEvent(QPaintEvent * e)
  -     {
  -         paint("bla");
  -     }
  - 
  -     void paint(const QString & what, color = Qt::blue)
  -     {
  -         { // Converted from context manager
  -             p = QPainter();
  -             p->setPen(QColor(color));
  -             rect = rect();
  -             w = rect->width();
  -             h = rect->height();
  -             p->drawLine(0, 0, w, h);
  -             p->drawLine(0, h, w, 0);
  -             p->drawText(rect->center(), what);
  -         }
  -     }
  - 
  -     void sum()
  -     {
  -         values = {1, 2, 3};
  -         result = 0;
  -         for (v: values) {
  -             result += v
  -         }
  -         return result;
  -     }
  - };
  - 
  - int main(int argc, char *argv[])
  - {
  -     QApplication app(sys->argv);
  -     window = Window();
  -     auto *sc = new QShortcut((Qt::CTRL | Qt::Key_Q), window);
  -     sc->activated->connect(window->close);
  -     window->setWindowTitle("Test");
  -     window->show();
  -     sys->exit(app.exec());
  -     return 0;
  - }
============================== 1 failed in 0.28s ===============================
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

## tests ON — skipped, prerequisite-limited and failed entries

<details open>
<summary>/usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py — Failed (exit 1)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
python3 -m pytest -vv -o cache_dir=/tmp/tester/pytest-cache /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py
```

Exit: 1.

**Output:**

```text
============================= test session starts ==============================
platform linux -- Python 3.15.2, pytest-9.0.3, pluggy-1.6.0 -- /usr/sbin/python3
cachedir: /tmp/tester/pytest-cache
rootdir: /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests
collecting ... collected 1 item

../../usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py::test_examples FAILED [100%]

=================================== FAILURES ===================================
________________________________ test_examples _________________________________

    def test_examples():
        dir = Path(__file__).resolve().parent
        tool = dir.parents[1] / "qtpy2cpp.py"
        assert tool.is_file
        for test_file in (dir / "baseline").glob("*.py"):
            assert test_file.is_file
            expected_file = test_file.parent / (test_file.stem + ".cpp")
            if expected_file.is_file():
                actual_code = run_converter(tool, test_file)
                assert actual_code
                expected_code = expected_file.read_text()
                # Strip the license
                code_start = expected_code.find("// Converted from")
… 150 output lines omitted here; the complete original log is linked below …
  -     Window(QWidget * parent = nullptr)
  -     {
  -         super()->__init__(parent);
  -     }
    
  + // module 'ast' has no attribute 'NameConstant'
  -     void paintEvent(QPaintEvent * e)
  -     {
  -         paint("bla");
  -     }
  - 
  -     void paint(const QString & what, color = Qt::blue)
  -     {
  -         { // Converted from context manager
  -             p = QPainter();
  -             p->setPen(QColor(color));
  -             rect = rect();
  -             w = rect->width();
  -             h = rect->height();
  -             p->drawLine(0, 0, w, h);
  -             p->drawLine(0, h, w, 0);
  -             p->drawText(rect->center(), what);
  -         }
  -     }
  - 
  -     void sum()
  -     {
  -         values = {1, 2, 3};
  -         result = 0;
  -         for (v: values) {
  -             result += v
  -         }
  -         return result;
  -     }
  - };
  - 
  - int main(int argc, char *argv[])
  - {
  -     QApplication app(sys->argv);
  -     window = Window();
  -     auto *sc = new QShortcut((Qt::CTRL | Qt::Key_Q), window);
  -     sc->activated->connect(window->close);
  -     window->setWindowTitle("Test");
  -     window->show();
  -     sys->exit(app.exec());
  -     return 0;
  - }
============================== 1 failed in 0.28s ===============================
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

## tests ON — passed entries

<details>
<summary>/usr/share/apiextractor/tests/testabstractmetaclass — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testabstractmetaclass
```

Exit: 0.

**Output:**

```text
********* Start testing of TestAbstractMetaClass *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestAbstractMetaClass::initTestCase()
QINFO  : TestAbstractMetaClass::testClassName() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassName()
QINFO  : TestAbstractMetaClass::testClassNameUnderNamespace() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassNameUnderNamespace()
QINFO  : TestAbstractMetaClass::testVirtualMethods() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testVirtualMethods()
QINFO  : TestAbstractMetaClass::testVirtualBase() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testVirtualBase()
QINFO  : TestAbstractMetaClass::testDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testDefaultValues()
QINFO  : TestAbstractMetaClass::testModifiedDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testModifiedDefaultValues()
QINFO  : TestAbstractMetaClass::testInnerClassOfAPolymorphicOne() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testInnerClassOfAPolymorphicOne()
QINFO  : TestAbstractMetaClass::testForwardDeclaredInnerClass() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testForwardDeclaredInnerClass()
QINFO  : TestAbstractMetaClass::testSpecialFunctions() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testSpecialFunctions()
QINFO  : TestAbstractMetaClass::testClassDefaultConstructors() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassDefaultConstructors()
QINFO  : TestAbstractMetaClass::testClassInheritedDefaultConstructors() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassInheritedDefaultConstructors()
QINFO  : TestAbstractMetaClass::testAbstractClassDefaultConstructors() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testAbstractClassDefaultConstructors()
QINFO  : TestAbstractMetaClass::testObjectTypesMustNotHaveCopyConstructors() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testObjectTypesMustNotHaveCopyConstructors()
QINFO  : TestAbstractMetaClass::testValueConstructors(implicit copy/default) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(implicit copy/default)
QINFO  : TestAbstractMetaClass::testValueConstructors(old style - private copy/default) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(old style - private copy/default)
QINFO  : TestAbstractMetaClass::testValueConstructors(deleted copy/default) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(deleted copy/default)
QINFO  : TestAbstractMetaClass::testValueConstructors(default/deleted assignment) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(default/deleted assignment)
QINFO  : TestAbstractMetaClass::testValueConstructors(default/deleted move assignment) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(default/deleted move assignment)
QINFO  : TestAbstractMetaClass::testValueConstructors(assignment from other type) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(assignment from other type)
QINFO  : TestAbstractMetaClass::testValueConstructors(param-constructor, deleted move) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(param-constructor, deleted move)
QINFO  : TestAbstractMetaClass::testIsPolymorphic() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testIsPolymorphic()
QINFO  : TestAbstractMetaClass::testClassTypedefedBaseClass() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassTypedefedBaseClass()
QINFO  : TestAbstractMetaClass::testFreeOperators(free) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testFreeOperators(free)
QINFO  : TestAbstractMetaClass::testFreeOperators(free-friend-declared) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testFreeOperators(free-friend-declared)
QINFO  : TestAbstractMetaClass::testFreeOperators(hidden friend) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testFreeOperators(hidden friend)
QINFO  : TestAbstractMetaClass::testUsingMembers() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testUsingMembers()
QINFO  : TestAbstractMetaClass::testUsingTemplateMembers(simple) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testUsingTemplateMembers(simple)
QINFO  : TestAbstractMetaClass::testUsingTemplateMembers(with-template-params) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testUsingTemplateMembers(with-template-params)
QINFO  : TestAbstractMetaClass::testGenerateFunctions() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testGenerateFunctions()
PASS   : TestAbstractMetaClass::cleanupTestCase()
Totals: 31 passed, 0 failed, 0 skipped, 0 blacklisted, 2176ms
********* Finished testing of TestAbstractMetaClass *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testabstractmetatype — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testabstractmetatype
```

Exit: 0.

**Output:**

```text
********* Start testing of TestAbstractMetaType *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestAbstractMetaType::initTestCase()
PASS   : TestAbstractMetaType::parsing(primitive)
PASS   : TestAbstractMetaType::parsing(ref)
PASS   : TestAbstractMetaType::parsing(pointer)
PASS   : TestAbstractMetaType::parsing(const ref)
PASS   : TestAbstractMetaType::parsing(const pointer)
PASS   : TestAbstractMetaType::parsing(const pointer const)
QINFO  : TestAbstractMetaType::testConstCharPtrType() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testConstCharPtrType()
QINFO  : TestAbstractMetaType::testCharType() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testCharType()
QINFO  : TestAbstractMetaType::testTypedef() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
QWARN  : TestAbstractMetaType::testTypedef() qt.shiboken: Base class 'B' of class 'C' not found in the type system for setting up inheritance.
PASS   : TestAbstractMetaType::testTypedef()
QINFO  : TestAbstractMetaType::testTypedefWithTemplates() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testTypedefWithTemplates()
QINFO  : TestAbstractMetaType::testApiVersionSupported() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (2).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (64).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestAbstractMetaType::testApiVersionSupported()
QINFO  : TestAbstractMetaType::testApiVersionNotSupported() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testApiVersionNotSupported()
QINFO  : TestAbstractMetaType::testObjectTypeUsedAsValue() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testObjectTypeUsedAsValue()
PASS   : TestAbstractMetaType::cleanupTestCase()
Totals: 15 passed, 0 failed, 0 skipped, 0 blacklisted, 526ms
********* Finished testing of TestAbstractMetaType *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testaddfunction — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testaddfunction
```

Exit: 0.

**Output:**

```text
********* Start testing of TestAddFunction *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestAddFunction::initTestCase()
PASS   : TestAddFunction::testParsingFuncNameAndConstness()
QINFO  : TestAddFunction::testAddFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunction()
QINFO  : TestAddFunction::testAddFunctionConstructor() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionConstructor()
QINFO  : TestAddFunction::testAddFunctionTagDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionTagDefaultValues()
QINFO  : TestAddFunction::testAddFunctionCodeSnippets() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionCodeSnippets()
QINFO  : TestAddFunction::testAddFunctionWithoutParenteses() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithoutParenteses()
QINFO  : TestAddFunction::testAddFunctionWithDefaultArgs() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithDefaultArgs()
QINFO  : TestAddFunction::testAddFunctionAtModuleLevel() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionAtModuleLevel()
QINFO  : TestAddFunction::testAddFunctionWithVarargs() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithVarargs()
QINFO  : TestAddFunction::testAddStaticFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddStaticFunction()
QINFO  : TestAddFunction::testAddGlobalFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddGlobalFunction()
QINFO  : TestAddFunction::testAddFunctionWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithApiVersion()
QINFO  : TestAddFunction::testModifyAddedFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testModifyAddedFunction()
QINFO  : TestAddFunction::testAddFunctionOnTypedef() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
QWARN  : TestAddFunction::testAddFunctionOnTypedef() qt.shiboken: template baseclass 'Foo<int>' of 'FooInt' is not known
PASS   : TestAddFunction::testAddFunctionOnTypedef()
QINFO  : TestAddFunction::testAddFunctionWithTemplateArg() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithTemplateArg()
PASS   : TestAddFunction::testAddFunctionTypeParser(empty)
PASS   : TestAddFunction::testAddFunctionTypeParser(1-arg)
PASS   : TestAddFunction::testAddFunctionTypeParser(2-args)
PASS   : TestAddFunction::testAddFunctionTypeParser(template-var_args)
PASS   : TestAddFunction::cleanupTestCase()
Totals: 21 passed, 0 failed, 0 skipped, 0 blacklisted, 1048ms
********* Finished testing of TestAddFunction *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testarrayargument — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testarrayargument
```

Exit: 0.

**Output:**

```text
********* Start testing of TestArrayArgument *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestArrayArgument::initTestCase()
QINFO  : TestArrayArgument::testArrayArgumentWithSizeDefinedByInteger() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [79ms] Generated class model (1).                                  [[0;32mOK[0m]
   [79ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [79ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArrayArgumentWithSizeDefinedByInteger()
QINFO  : TestArrayArgument::testArraySignature() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (1).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [75ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [75ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [75ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArraySignature()
QINFO  : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValue() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (1).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValue()
QINFO  : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValueFromGlobalEnum() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (1).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValueFromGlobalEnum()
PASS   : TestArrayArgument::cleanupTestCase()
Totals: 6 passed, 0 failed, 0 skipped, 0 blacklisted, 306ms
********* Finished testing of TestArrayArgument *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testclangparser — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testclangparser
```

Exit: 0.

**Output:**

```text
********* Start testing of TestClangParser *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestClangParser::initTestCase()
PASS   : TestClangParser::testClangTypeParsing(list)
PASS   : TestClangParser::testClangTypeParsing(mapData)
PASS   : TestClangParser::testClangTypeParsing(fail)
QINFO  : TestClangParser::testFunctionPointers() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestClangParser::testFunctionPointers()
PASS   : TestClangParser::testParseTriplet(Invalid)
PASS   : TestClangParser::testParseTriplet(Linux)
PASS   : TestClangParser::testParseTriplet(Poky Linux)
PASS   : TestClangParser::testParseTriplet(WindowsArm)
PASS   : TestClangParser::testParseTriplet(Apple)
PASS   : TestClangParser::testParseTriplet(AndroidArm32)
PASS   : TestClangParser::testParseTriplet(AndroidArm64)
PASS   : TestClangParser::testParseTriplet(iOS)
PASS   : TestClangParser::cleanupTestCase()
Totals: 14 passed, 0 failed, 0 skipped, 0 blacklisted, 79ms
********* Finished testing of TestClangParser *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testcodeinjection — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testcodeinjection
```

Exit: 0.

**Output:**

```text
********* Start testing of TestCodeInjections *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestCodeInjections::initTestCase()
QWARN  : TestCodeInjections::testReadFile(utf8) qt.shiboken: Specifying conversion rules by "file" is deprecated.
QINFO  : TestCodeInjections::testReadFile(utf8) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
QWARN  : TestCodeInjections::testReadFile(utf8) qt.shiboken: type 'A::B' is specified in typesystem, but not defined. This could potentially lead to compilation errors.
PASS   : TestCodeInjections::testReadFile(utf8)
QWARN  : TestCodeInjections::testReadFile(snippet) qt.shiboken: Specifying conversion rules by "file" is deprecated.
QINFO  : TestCodeInjections::testReadFile(snippet) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
QWARN  : TestCodeInjections::testReadFile(snippet) qt.shiboken: type 'A::B' is specified in typesystem, but not defined. This could potentially lead to compilation errors.
PASS   : TestCodeInjections::testReadFile(snippet)
QINFO  : TestCodeInjections::testInjectWithValidApiVersion() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestCodeInjections::testInjectWithValidApiVersion()
QINFO  : TestCodeInjections::testInjectWithInvalidApiVersion() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestCodeInjections::testInjectWithInvalidApiVersion()
PASS   : TestCodeInjections::testTextStream()
PASS   : TestCodeInjections::testTextStreamRst()
PASS   : TestCodeInjections::cleanupTestCase()
Totals: 8 passed, 0 failed, 0 skipped, 0 blacklisted, 305ms
********* Finished testing of TestCodeInjections *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testcontainer — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testcontainer
```

Exit: 0.

**Output:**

```text
********* Start testing of TestContainer *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestContainer::initTestCase()
QINFO  : TestContainer::testContainerType() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestContainer::testContainerType()
QINFO  : TestContainer::testListOfValueType() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestContainer::testListOfValueType()
PASS   : TestContainer::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 157ms
********* Finished testing of TestContainer *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testconversionoperator — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testconversionoperator
```

Exit: 0.

**Output:**

```text
********* Start testing of TestConversionOperator *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestConversionOperator::initTestCase()
QINFO  : TestConversionOperator::testConversionOperator() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperator()
QINFO  : TestConversionOperator::testConversionOperatorOfDiscardedClass() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperatorOfDiscardedClass()
QINFO  : TestConversionOperator::testRemovedConversionOperator() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testRemovedConversionOperator()
QINFO  : TestConversionOperator::testConversionOperatorReturningReference() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperatorReturningReference()
QINFO  : TestConversionOperator::testConversionOperatorReturningConstReference() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperatorReturningConstReference()
PASS   : TestConversionOperator::cleanupTestCase()
Totals: 7 passed, 0 failed, 0 skipped, 0 blacklisted, 379ms
********* Finished testing of TestConversionOperator *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testconversionruletag — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testconversionruletag
```

Exit: 0.

**Output:**

```text
********* Start testing of TestConversionRuleTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestConversionRuleTag::initTestCase()
QWARN  : TestConversionRuleTag::testConversionRuleTagWithFile() qt.shiboken: Specifying conversion rules by "file" is deprecated.
QINFO  : TestConversionRuleTag::testConversionRuleTagWithFile() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagWithFile()
QINFO  : TestConversionRuleTag::testConversionRuleTagReplace() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagReplace()
QINFO  : TestConversionRuleTag::testConversionRuleTagAdd() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagAdd()
QINFO  : TestConversionRuleTag::testConversionRuleTagWithInsertTemplate() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagWithInsertTemplate()
PASS   : TestConversionRuleTag::cleanupTestCase()
Totals: 6 passed, 0 failed, 0 skipped, 0 blacklisted, 305ms
********* Finished testing of TestConversionRuleTag *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testctorinformation — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testctorinformation
```

Exit: 0.

**Output:**

```text
********* Start testing of TestCtorInformation *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestCtorInformation::initTestCase()
QINFO  : TestCtorInformation::testCtorIsPrivate() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestCtorInformation::testCtorIsPrivate()
QINFO  : TestCtorInformation::testHasNonPrivateCtor() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestCtorInformation::testHasNonPrivateCtor()
PASS   : TestCtorInformation::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 156ms
********* Finished testing of TestCtorInformation *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testdroptypeentries — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testdroptypeentries
```

Exit: 0.

**Output:**

```text
********* Start testing of TestDropTypeEntries *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestDropTypeEntries::initTestCase()
QINFO  : TestDropTypeEntries::testDropEntries() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [79ms] Generated class model (4).                                  [[0;32mOK[0m]
QWARN  : TestDropTypeEntries::testDropEntries() qt.shiboken: /tmp/st_SjKNYX_main.cpp:11:	Enum 'EnumB' does not have a type entry (type systems: Foo)
   [79ms] Generated enum model (2).                                   [[0;32mOK[0m]
QWARN  : TestDropTypeEntries::testDropEntries() qt.shiboken: /tmp/st_SjKNYX_main.cpp:7:	namespace 'NamespaceA::InnerNamespaceA' does not have a type entry (type systems: Foo)
QWARN  : TestDropTypeEntries::testDropEntries() qt.shiboken: /tmp/st_SjKNYX_main.cpp:9:	namespace 'NamespaceB' does not have a type entry (type systems: Foo)
   [79ms] Generated namespace model (2).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (66).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [80ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDropEntries()
QINFO  : TestDropTypeEntries::testDontDropEntries() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (4).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (2).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (2).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (74).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [75ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDontDropEntries()
QINFO  : TestDropTypeEntries::testDropEntryWithChildTags() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (1).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (60).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDropEntryWithChildTags()
QINFO  : TestDropTypeEntries::testDontDropEntryWithChildTags() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (1).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDontDropEntryWithChildTags()
PASS   : TestDropTypeEntries::testConditionalParsing(no-keywords)
PASS   : TestDropTypeEntries::testConditionalParsing(skip-nested-condition)
PASS   : TestDropTypeEntries::testConditionalParsing(both/check-not)
PASS   : TestDropTypeEntries::testEntityParsing()
PASS   : TestDropTypeEntries::cleanupTestCase()
Totals: 10 passed, 0 failed, 0 skipped, 0 blacklisted, 307ms
********* Finished testing of TestDropTypeEntries *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testdtorinformation — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testdtorinformation
```

Exit: 0.

**Output:**

```text
********* Start testing of TestDtorInformation *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestDtorInformation::initTestCase()
QINFO  : TestDtorInformation::testDtorIsPrivate() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorIsPrivate()
QINFO  : TestDtorInformation::testDtorIsProtected() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorIsProtected()
QINFO  : TestDtorInformation::testDtorIsVirtual() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorIsVirtual()
QINFO  : TestDtorInformation::testDtorFromBaseIsVirtual() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorFromBaseIsVirtual()
QINFO  : TestDtorInformation::testClassWithVirtualDtorIsPolymorphic() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testClassWithVirtualDtorIsPolymorphic()
PASS   : TestDtorInformation::cleanupTestCase()
Totals: 7 passed, 0 failed, 0 skipped, 0 blacklisted, 381ms
********* Finished testing of TestDtorInformation *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testenum — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testenum
```

Exit: 0.

**Output:**

```text
********* Start testing of TestEnum *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestEnum::initTestCase()
QINFO  : TestEnum::testEnumCppSignature() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestEnum::testEnumCppSignature()
QINFO  : TestEnum::testEnumWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
QWARN  : TestEnum::testEnumWithApiVersion() qt.shiboken: /tmp/st_PIUtdJ_main.cpp:3:	Enum 'A::ClassEnum2' (class: A) does not have a type entry (type systems: Foo)
PASS   : TestEnum::testEnumWithApiVersion()
QINFO  : TestEnum::testAnonymousEnum() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (1).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (70).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestEnum::testAnonymousEnum()
QINFO  : TestEnum::testGlobalEnums() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (0).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (2).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
… 33 output lines omitted here; the complete original log is linked below …
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (67).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestEnum::testPrivateEnum()
QINFO  : TestEnum::testTypedefEnum() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (0).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [73ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestEnum::testTypedefEnum()
QINFO  : TestEnum::testEnumDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (0).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (72).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestEnum::testEnumDefaultValues(global)
PASS   : TestEnum::testEnumDefaultValues(global-int)
PASS   : TestEnum::testEnumDefaultValues(global-hex-int)
PASS   : TestEnum::testEnumDefaultValues(global-int-cast)
PASS   : TestEnum::testEnumDefaultValues(namespace-enum-int)
PASS   : TestEnum::testEnumDefaultValues(namespace-enum-hex-int)
PASS   : TestEnum::testEnumDefaultValues(namespace-enum-qualified)
PASS   : TestEnum::testEnumDefaultValues(namespace-enum-unqualified)
PASS   : TestEnum::testEnumDefaultValues(namespace-enum-int-cast)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-int)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-expression)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-expression1)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-expression2)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-expression-paren)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-int-cast)
PASS   : TestEnum::testEnumDefaultValues(namespace-options-int-cast)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-cast-expression1)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-cast-expression2)
PASS   : TestEnum::cleanupTestCase()
Totals: 28 passed, 0 failed, 0 skipped, 0 blacklisted, 676ms
********* Finished testing of TestEnum *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testextrainclude — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testextrainclude
```

Exit: 0.

**Output:**

```text
********* Start testing of TestExtraInclude *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestExtraInclude::initTestCase()
QINFO  : TestExtraInclude::testClassExtraInclude() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (1).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [78ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestExtraInclude::testClassExtraInclude()
QINFO  : TestExtraInclude::testGlobalExtraIncludes() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (1).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestExtraInclude::testGlobalExtraIncludes()
PASS   : TestExtraInclude::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 154ms
********* Finished testing of TestExtraInclude *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testfunctiontag — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testfunctiontag
```

Exit: 0.

**Output:**

```text
********* Start testing of TestFunctionTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestFunctionTag::initTestCase()
QINFO  : TestFunctionTag::testFunctionTagForSpecificSignature() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [79ms] Generated class model (0).                                  [[0;32mOK[0m]
   [79ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [79ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestFunctionTag::testFunctionTagForSpecificSignature()
QINFO  : TestFunctionTag::testFunctionTagForAllSignatures() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (0).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestFunctionTag::testFunctionTagForAllSignatures()
QINFO  : TestFunctionTag::testRenameGlobalFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (0).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestFunctionTag::testRenameGlobalFunction()
PASS   : TestFunctionTag::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 230ms
********* Finished testing of TestFunctionTag *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testimplicitconversions — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testimplicitconversions
```

Exit: 0.

**Output:**

```text
********* Start testing of TestImplicitConversions *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestImplicitConversions::initTestCase()
QINFO  : TestImplicitConversions::testWithPrivateCtors() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithPrivateCtors()
QINFO  : TestImplicitConversions::testWithModifiedVisibility() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithModifiedVisibility()
QINFO  : TestImplicitConversions::testWithAddedCtor() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithAddedCtor()
QINFO  : TestImplicitConversions::testWithExternalConversionOperator() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithExternalConversionOperator()
PASS   : TestImplicitConversions::cleanupTestCase()
Totals: 6 passed, 0 failed, 0 skipped, 0 blacklisted, 306ms
********* Finished testing of TestImplicitConversions *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testinserttemplate — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testinserttemplate
```

Exit: 0.

**Output:**

```text
********* Start testing of TestInsertTemplate *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestInsertTemplate::initTestCase()
QINFO  : TestInsertTemplate::testInsertTemplateOnClassInjectCode() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (1).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [78ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestInsertTemplate::testInsertTemplateOnClassInjectCode()
QINFO  : TestInsertTemplate::testInsertTemplateOnModuleInjectCode() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (0).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (60).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [73ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestInsertTemplate::testInsertTemplateOnModuleInjectCode()
PASS   : TestInsertTemplate::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 154ms
********* Finished testing of TestInsertTemplate *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testmodifydocumentation — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testmodifydocumentation
```

Exit: 0.

**Output:**

```text
********* Start testing of TestModifyDocumentation *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestModifyDocumentation::initTestCase()
QINFO  : TestModifyDocumentation::testModifyDocumentation() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestModifyDocumentation::testModifyDocumentation()
QINFO  : TestModifyDocumentation::testInjectAddedFunctionDocumentation() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestModifyDocumentation::testInjectAddedFunctionDocumentation()
PASS   : TestModifyDocumentation::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 169ms
********* Finished testing of TestModifyDocumentation *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testmodifyfunction — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testmodifyfunction
```

Exit: 0.

**Output:**

```text
********* Start testing of TestModifyFunction *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestModifyFunction::initTestCase()
QINFO  : TestModifyFunction::testOwnershipTransfer() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [79ms] Generated class model (2).                                  [[0;32mOK[0m]
   [79ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [79ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testOwnershipTransfer()
QINFO  : TestModifyFunction::testWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (2).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
… 91 output lines omitted here; the complete original log is linked below …
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(typesystem-on)
QINFO  : TestModifyFunction::testScopedModifications(class-on) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (2).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [73ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(class-on)
QINFO  : TestModifyFunction::testScopedModifications(baseclass-on) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (2).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(baseclass-on)
QINFO  : TestModifyFunction::testScopedModifications(override-class-on) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (2).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(override-class-on)
PASS   : TestModifyFunction::testSnakeCaseRenaming(s1)
PASS   : TestModifyFunction::testSnakeCaseRenaming(s2)
PASS   : TestModifyFunction::testSnakeCaseRenaming(consecutive-uppercase)
PASS   : TestModifyFunction::cleanupTestCase()
Totals: 19 passed, 0 failed, 0 skipped, 0 blacklisted, 1053ms
********* Finished testing of TestModifyFunction *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testmultipleinheritance — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testmultipleinheritance
```

Exit: 0.

**Output:**

```text
********* Start testing of TestMultipleInheritance *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestMultipleInheritance::initTestCase()
QINFO  : TestMultipleInheritance::testVirtualClass() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestMultipleInheritance::testVirtualClass()
PASS   : TestMultipleInheritance::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 81ms
********* Finished testing of TestMultipleInheritance *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testnamespace — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testnamespace
```

Exit: 0.

**Output:**

```text
********* Start testing of NamespaceTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : NamespaceTest::initTestCase()
QINFO  : NamespaceTest::testNamespaceMembers() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (0).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (64).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : NamespaceTest::testNamespaceMembers()
QINFO  : NamespaceTest::testNamespaceInnerClassMembers() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (0).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : NamespaceTest::testNamespaceInnerClassMembers()
PASS   : NamespaceTest::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 156ms
********* Finished testing of NamespaceTest *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testnestedtypes — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testnestedtypes
```

Exit: 0.

**Output:**

```text
********* Start testing of TestNestedTypes *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestNestedTypes::initTestCase()
QINFO  : TestNestedTypes::testNestedTypesModifications() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (0).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNestedTypes::testNestedTypesModifications()
QINFO  : TestNestedTypes::testDuplicationOfNestedTypes() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (0).                                  [[0;32mOK[0m]
   [73ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [73ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [73ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [73ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNestedTypes::testDuplicationOfNestedTypes()
PASS   : TestNestedTypes::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 155ms
********* Finished testing of TestNestedTypes *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testnumericaltypedef — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testnumericaltypedef
```

Exit: 0.

**Output:**

```text
********* Start testing of TestNumericalTypedef *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestNumericalTypedef::initTestCase()
QINFO  : TestNumericalTypedef::testNumericalTypedef() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [79ms] Generated class model (0).                                  [[0;32mOK[0m]
   [79ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [79ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNumericalTypedef::testNumericalTypedef()
QINFO  : TestNumericalTypedef::testUnsignedNumericalTypedef() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [75ms] Generated class model (0).                                  [[0;32mOK[0m]
   [75ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [75ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [75ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [75ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [75ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNumericalTypedef::testUnsignedNumericalTypedef()
PASS   : TestNumericalTypedef::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 157ms
********* Finished testing of TestNumericalTypedef *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testprimitivetypetag — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testprimitivetypetag
```

Exit: 0.

**Output:**

```text
********* Start testing of TestPrimitiveTypeTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestPrimitiveTypeTag::initTestCase()
QINFO  : TestPrimitiveTypeTag::testPrimitiveTypeDefaultConstructor() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (2).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [78ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestPrimitiveTypeTag::testPrimitiveTypeDefaultConstructor()
PASS   : TestPrimitiveTypeTag::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 80ms
********* Finished testing of TestPrimitiveTypeTag *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testrefcounttag — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testrefcounttag
```

Exit: 0.

**Output:**

```text
********* Start testing of TestRefCountTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRefCountTag::initTestCase()
QINFO  : TestRefCountTag::testReferenceCountTag() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [79ms] Generated class model (2).                                  [[0;32mOK[0m]
   [79ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [79ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRefCountTag::testReferenceCountTag()
QINFO  : TestRefCountTag::testWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [75ms] Generated class model (2).                                  [[0;32mOK[0m]
   [75ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [75ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [75ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [75ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [75ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRefCountTag::testWithApiVersion()
PASS   : TestRefCountTag::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 157ms
********* Finished testing of TestRefCountTag *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testreferencetopointer — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testreferencetopointer
```

Exit: 0.

**Output:**

```text
********* Start testing of TestReferenceToPointer *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestReferenceToPointer::initTestCase()
QINFO  : TestReferenceToPointer::testReferenceToPointerArgument() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (2).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReferenceToPointer::testReferenceToPointerArgument()
PASS   : TestReferenceToPointer::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 80ms
********* Finished testing of TestReferenceToPointer *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testremovefield — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testremovefield
```

Exit: 0.

**Output:**

```text
********* Start testing of TestRemoveField *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRemoveField::initTestCase()
QINFO  : TestRemoveField::testRemoveField() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (1).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRemoveField::testRemoveField()
QINFO  : TestRemoveField::testConstExprField() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [75ms] Generated class model (1).                                  [[0;32mOK[0m]
   [75ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [75ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [75ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [75ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [75ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [75ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRemoveField::testConstExprField()
PASS   : TestRemoveField::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 156ms
********* Finished testing of TestRemoveField *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testremoveimplconv — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testremoveimplconv
```

Exit: 0.

**Output:**

```text
********* Start testing of TestRemoveImplConv *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRemoveImplConv::initTestCase()
QINFO  : TestRemoveImplConv::testRemoveImplConv() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestRemoveImplConv::testRemoveImplConv()
PASS   : TestRemoveImplConv::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 81ms
********* Finished testing of TestRemoveImplConv *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testremoveoperatormethod — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testremoveoperatormethod
```

Exit: 0.

**Output:**

```text
********* Start testing of TestRemoveOperatorMethod *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRemoveOperatorMethod::initTestCase()
QINFO  : TestRemoveOperatorMethod::testRemoveOperatorMethod() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [92ms] Generated class model (6).                                  [[0;32mOK[0m]
   [92ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [92ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [93ms] Resolved typedefs (83).                                     [[0;32mOK[0m]
   [93ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [93ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [93ms] Checked for inconsistencies in typesystem (145).            [[0;32mOK[0m]
   [93ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [94ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRemoveOperatorMethod::testRemoveOperatorMethod()
PASS   : TestRemoveOperatorMethod::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 96ms
********* Finished testing of TestRemoveOperatorMethod *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testresolvetype — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testresolvetype
```

Exit: 0.

**Output:**

```text
********* Start testing of TestResolveType *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestResolveType::initTestCase()
QINFO  : TestResolveType::testResolveReturnTypeFromParentScope() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (0).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (64).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestResolveType::testResolveReturnTypeFromParentScope()
QINFO  : TestResolveType::testFixDefaultArguments() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
  [729ms] Generated class model (10).                                 [[0;32mOK[0m]
  [729ms] Generated enum model (0).                                   [[0;32mOK[0m]
  [729ms] Generated namespace model (1).                              [[0;32mOK[0m]
  [730ms] Resolved typedefs (113).                                    [[0;32mOK[0m]
  [730ms] Fixed class inheritance.                                    [[0;32mOK[0m]
  [730ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
  [730ms] Checked for inconsistencies in typesystem (172).            [[0;32mOK[0m]
  [730ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
  [730ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestResolveType::testFixDefaultArguments(int)
PASS   : TestResolveType::testFixDefaultArguments(int-macro)
PASS   : TestResolveType::testFixDefaultArguments(int-enum)
PASS   : TestResolveType::testFixDefaultArguments(list)
PASS   : TestResolveType::testFixDefaultArguments(partially qualified list)
PASS   : TestResolveType::testFixDefaultArguments(qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(partially qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(unqualified class field)
PASS   : TestResolveType::testFixDefaultArguments(class from qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(class from partially qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(class from unqualified class field)
PASS   : TestResolveType::testFixDefaultArguments(self from qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(self from partially qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(self from unqualified class field)
PASS   : TestResolveType::testFixDefaultArguments(self from qualified enum)
PASS   : TestResolveType::testFixDefaultArguments(self from enum)
PASS   : TestResolveType::testFixDefaultArguments(enum from static field)
QINFO  : TestResolveType::testCppTypes() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [83ms] Generated class model (3).                                  [[0;32mOK[0m]
   [83ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [83ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [83ms] Resolved typedefs (83).                                     [[0;32mOK[0m]
   [83ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [83ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [83ms] Checked for inconsistencies in typesystem (142).            [[0;32mOK[0m]
   [83ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [84ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestResolveType::testCppTypes()
PASS   : TestResolveType::cleanupTestCase()
Totals: 21 passed, 0 failed, 0 skipped, 0 blacklisted, 897ms
********* Finished testing of TestResolveType *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testreverseoperators — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testreverseoperators
```

Exit: 0.

**Output:**

```text
********* Start testing of TestReverseOperators *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestReverseOperators::initTestCase()
QINFO  : TestReverseOperators::testReverseSum() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (1).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReverseOperators::testReverseSum()
QINFO  : TestReverseOperators::testReverseSumWithAmbiguity() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (2).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [75ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReverseOperators::testReverseSumWithAmbiguity()
QINFO  : TestReverseOperators::testSpaceshipOperator() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (1).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReverseOperators::testSpaceshipOperator()
PASS   : TestReverseOperators::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 231ms
********* Finished testing of TestReverseOperators *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testtemplates — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testtemplates
```

Exit: 0.

**Output:**

```text
********* Start testing of TestTemplates *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestTemplates::initTestCase()
QINFO  : TestTemplates::testTemplateOnContainers() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [79ms] Generated class model (2).                                  [[0;32mOK[0m]
   [79ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [79ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [79ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [79ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [79ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [80ms] Checked for inconsistencies in typesystem (68).             [[0;32mOK[0m]
   [80ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [80ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTemplateOnContainers()
QWARN  : TestTemplates::testTemplateWithNamespace() qt.shiboken: Duplicate type entry: 'Url'
QINFO  : TestTemplates::testTemplateWithNamespace() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (2).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
… 57 output lines omitted here; the complete original log is linked below …
QINFO  : TestTemplates::testTemplateInheritanceMixedWithForwardDeclaration() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (2).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (66).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTemplateInheritanceMixedWithForwardDeclaration()
QINFO  : TestTemplates::testTemplateInheritanceMixedWithNamespaceAndForwardDeclaration() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [74ms] Generated class model (0).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (67).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [75ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTemplateInheritanceMixedWithNamespaceAndForwardDeclaration()
QINFO  : TestTemplates::testTypedefOfInstantiationOfTemplateClass() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [73ms] Generated class model (0).                                  [[0;32mOK[0m]
   [74ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [74ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [74ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [74ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [74ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [74ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTypedefOfInstantiationOfTemplateClass()
QINFO  : TestTemplates::testContainerTypeIncompleteArgument() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testContainerTypeIncompleteArgument()
QINFO  : TestTemplates::testNonTypeTemplates() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testNonTypeTemplates()
QINFO  : TestTemplates::testTemplateTypeDefs(global-namespace) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeDefs(global-namespace)
QINFO  : TestTemplates::testTemplateTypeDefs(namespace-Std) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeDefs(namespace-Std)
QINFO  : TestTemplates::testTemplateTypeDefs(nested-class) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeDefs(nested-class)
QINFO  : TestTemplates::testTemplateTypeAliases() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeAliases()
PASS   : TestTemplates::cleanupTestCase()
Totals: 18 passed, 0 failed, 0 skipped, 0 blacklisted, 1206ms
********* Finished testing of TestTemplates *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testtoposort — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testtoposort
```

Exit: 0.

**Output:**

```text
********* Start testing of TestTopoSort *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestTopoSort::initTestCase()
PASS   : TestTopoSort::testTopoSort(DAG)
PASS   : TestTopoSort::testTopoSort(No edges)
PASS   : TestTopoSort::testTopoSort(Cyclic)
PASS   : TestTopoSort::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 1ms
********* Finished testing of TestTopoSort *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testtyperevision — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testtyperevision
```

Exit: 0.

**Output:**

```text
********* Start testing of TestTypeRevision *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestTypeRevision::initTestCase()
QINFO  : TestTypeRevision::testRevisionAttr() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testRevisionAttr()
QINFO  : TestTypeRevision::testVersion(none) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(none)
QINFO  : TestTypeRevision::testVersion(1.0) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(1.0)
QINFO  : TestTypeRevision::testVersion(2.0) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(2.0)
QINFO  : TestTypeRevision::testVersion(3.0) qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(3.0)
PASS   : TestTypeRevision::cleanupTestCase()
Totals: 7 passed, 0 failed, 0 skipped, 0 blacklisted, 378ms
********* Finished testing of TestTypeRevision *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testvaluetypedefaultctortag — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testvaluetypedefaultctortag
```

Exit: 0.

**Output:**

```text
********* Start testing of TestValueTypeDefaultCtorTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestValueTypeDefaultCtorTag::initTestCase()
QINFO  : TestValueTypeDefaultCtorTag::testValueTypeDefaultCtorTagArgument() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
   [78ms] Generated class model (2).                                  [[0;32mOK[0m]
   [78ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [78ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [78ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [78ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [78ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [79ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestValueTypeDefaultCtorTag::testValueTypeDefaultCtorTagArgument()
PASS   : TestValueTypeDefaultCtorTag::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 80ms
********* Finished testing of TestValueTypeDefaultCtorTag *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/apiextractor/tests/testvoidarg — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/apiextractor/tests/testvoidarg
```

Exit: 0.

**Output:**

```text
********* Start testing of TestVoidArg *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestVoidArg::initTestCase()
QINFO  : TestVoidArg::testVoidParsedFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestVoidArg::testVoidParsedFunction()
QINFO  : TestVoidArg::testVoidPointerParsedFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestVoidArg::testVoidPointerParsedFunction()
QINFO  : TestVoidArg::testVoidAddedFunction() qt.shiboken: CLANG v23/0.64 targeting "riscv64-openruyi-linux"/gnu, 64bit.
PASS   : TestVoidArg::testVoidAddedFunction()
PASS   : TestVoidArg::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 229ms
********* Finished testing of TestVoidArg *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/shiboken6/tests/qtxmltosphinxtest — Passed (exit 0)</summary>

Environment:

```json
{
  "QT_QPA_PLATFORM": "offscreen"
}
```

**Command and arguments:**

```sh
/usr/share/shiboken6/tests/qtxmltosphinxtest
```

Exit: 0.

**Output:**

```text
********* Start testing of QtXmlToSphinxTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : QtXmlToSphinxTest::initTestCase()
PASS   : QtXmlToSphinxTest::testTable(emptyString)
PASS   : QtXmlToSphinxTest::testTable(testSimpleTable)
PASS   : QtXmlToSphinxTest::testTable(testColSpan)
PASS   : QtXmlToSphinxTest::testTable(testRowSpan)
PASS   : QtXmlToSphinxTest::testTable(testComplexTable)
PASS   : QtXmlToSphinxTest::testTable(testRowSpan2)
PASS   : QtXmlToSphinxTest::testTable(testNestedList)
XFAIL  : QtXmlToSphinxTest::testTable(testBrokenTable) testBrokenTable fails
   Loc: [/home/abuild/rpmbuild/BUILD/python-pyside6-6.12.0-build/python-pyside6-6.12.0/sources/shiboken6_generator/tests/qtxmltosphinxtest/qtxmltosphinxtest.cpp(388)]
PASS   : QtXmlToSphinxTest::testTable(testBrokenTable)
PASS   : QtXmlToSphinxTest::testTableFormatting(normal)
PASS   : QtXmlToSphinxTest::testTableFormatting(multi-line)
PASS   : QtXmlToSphinxTest::testTableFormattingIoDevice(normal)
PASS   : QtXmlToSphinxTest::testTableFormattingIoDevice(multi-line)
PASS   : QtXmlToSphinxTest::testSnippetExtraction(c++)
PASS   : QtXmlToSphinxTest::testSnippetExtraction(Python)
PASS   : QtXmlToSphinxTest::cleanupTestCase()
Totals: 16 passed, 0 failed, 0 skipped, 0 blacklisted, 4ms
********* Finished testing of QtXmlToSphinxTest *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

## Build environment

The OBS builds use the official riscv64 worker constraint excluding SPACEMIT_K3. BUILD_TESTS remains enabled in both modes; the original ApiExtractor 36/36 and Shiboken 156/156 build-time checks pass.

[Verified build options and checks](https://github.com/berial23/openRuyi/blob/9bd3e855bf3e2ec415bd0e9ad8fab6d13133ec57/artifacts/pyside6-riscv-revision12/resumes/pyside-revision12-19/build-verification-summary.json) · [Official worker constraint](https://github.com/berial23/openRuyi/blob/9bd3e855bf3e2ec415bd0e9ad8fab6d13133ec57/artifacts/pyside6-riscv-revision12/resumes/pyside-riscv-check-17/evidence/official-constraints.xml)

