# python-pyside6 — x86_64 commands and output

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-pyside6-6.12.0-4.1.nor.it20261201off.x86_64.rpm /bundle/rpms/python-shiboken6-6.12.0-4.1.nor.it20261201off.x86_64.rpm /bundle/rpms/shiboken6-6.12.0-4.1.nor.it20261201off.x86_64.rpm clang python-pytest diffutils
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  17.7 MiB/s |  23.8 MiB |  00m01s
Repositories loaded.
Package                       Arch   Version                                  Repository        Size
Installing:
 clang                        x86_64 0:23-26.3.or                             Base          59.0   B
 diffutils                    x86_64 0:3.12-4.29.or                           Base         401.2 KiB
 python-pyside6               x86_64 0:6.12.0-4.1.nor.it20261201off           @commandline  37.8 MiB
 python-pytest                noarch 0:9.0.3-1.116.or                         Base           3.1 MiB
 python-shiboken6             x86_64 0:6.12.0-4.1.nor.it20261201off           @commandline 650.3 KiB
 shiboken6                    x86_64 0:6.12.0-4.1.nor.it20261201off           @commandline 110.4 KiB
Installing dependencies:
 SDL2                         x86_64 0:2.32.10-8.6.or                         Base           1.8 MiB
 abseil-cpp                   x86_64 0:20260817.0-15.3.or                     Base           2.7 MiB
 alsa-lib                     x86_64 0:1.2.15.3-9.20.or                       Base           1.5 MiB
 assimp                       x86_64 0:6.0.5-2.4.or                           Base           8.2 MiB
 at-spi2-core                 x86_64 0:2.58.2-5.18.or                         Base           1.0 MiB
 audit                        x86_64 0:4.2.1-9.3.or                           Base           1.0 MiB
 authselect                   x86_64 0:1.6.1-13.12.or                         Base         226.4 KiB
 avahi                        x86_64 0:0.9~rc5-9.3.or                         Base           1.4 MiB
 bluez                        x86_64 0:5.86-9.29.or                           Base           4.1 MiB
 brotli                       x86_64 0:1.2.1-13.3.or                          Base         915.7 KiB
 cairo                        x86_64 0:1.18.6-5.1.or                          Base           1.8 MiB
 cairo-gobject                x86_64 0:1.18.6-5.1.or                          Base          41.9 KiB
… 724 output lines omitted here; the complete original log is linked below …
[203/234] Installing qt6-qtquick3d-0:6. 100% |  15.0 MiB/s |  16.4 MiB |  00m01s
[204/234] Installing qt6-qtgraphs-0:6.1 100% |  48.6 MiB/s |   4.2 MiB |  00m00s
[205/234] Installing qt6-qtnetworkauth- 100% |  16.7 MiB/s | 410.2 KiB |  00m00s
[206/234] Installing gstreamer-plugins- 100% |  31.6 MiB/s |   6.6 MiB |  00m00s
[207/234] Installing pulseaudio-0:17.0- 100% |  15.5 MiB/s |   5.1 MiB |  00m00s
>>> Running %post scriptlet: pulseaudio-0:17.0-11.21.or.x86_64
>>> Finished %post scriptlet: pulseaudio-0:17.0-11.21.or.x86_64
>>> Scriptlet output:
>>> Created symlink '/etc/systemd/user/sockets.target.wants/pulseaudio.socket' → '/usr/lib/systemd/user/pulseaudio.socket'.
>>> Created symlink '/etc/systemd/user/default.target.wants/pulseaudio.service' → '/usr/lib/systemd/user/pulseaudio.service'.
>>> 
[208/234] Installing ffmpeg-0:9.0.2-13. 100% |  96.9 MiB/s |  22.2 MiB |  00m00s
[209/234] Installing qt6-qtmultimedia-0 100% |  30.2 MiB/s |   4.7 MiB |  00m00s
[210/234] Installing flite-0:2.2-4.3.or 100% | 871.7 KiB/s |  26.0 MiB |  00m31s
[211/234] Installing speech-dispatcher- 100% |  38.8 MiB/s |  27.5 MiB |  00m01s
[212/234] Installing qt6-qtspeech-0:6.1 100% |   9.7 MiB/s | 573.4 KiB |  00m00s
[213/234] Installing bluez-0:5.86-9.29. 100% |  41.3 MiB/s |   4.1 MiB |  00m00s
[214/234] Installing qt6-qtconnectivity 100% |  61.8 MiB/s |   1.8 MiB |  00m00s
[215/234] Installing libedit-0:20250104 100% |  14.4 MiB/s | 251.0 KiB |  00m00s
[216/234] Installing llvm23-libs-0:23.1 100% | 108.9 MiB/s | 136.4 MiB |  00m01s
[217/234] Installing clang23-libs-0:23. 100% | 123.7 MiB/s | 125.0 MiB |  00m01s
[218/234] Installing clang23-0:23.1.7-1 100% |   6.9 MiB/s | 442.5 KiB |  00m00s
[219/234] Installing minizip-ng-0:4.1.0 100% |   6.9 MiB/s | 169.9 KiB |  00m00s
[220/234] Installing libxslt-0:1.1.43-4 100% |   9.1 MiB/s | 465.1 KiB |  00m00s
[221/234] Installing libatomic-0:16.2.0 100% | 897.9 KiB/s |  35.0 KiB |  00m00s
[222/234] Installing qt6-qtwebengine-0: 100% | 185.7 MiB/s | 263.4 MiB |  00m01s
[223/234] Installing qt6-qtwebview-0:6. 100% |   6.6 MiB/s | 271.8 KiB |  00m00s
[224/234] Installing python-pygments-0: 100% |  19.6 MiB/s |   8.6 MiB |  00m00s
[225/234] Installing python-pluggy-0:1. 100% |   2.6 MiB/s | 157.4 KiB |  00m00s
[226/234] Installing python-packaging-0 100% |  17.1 MiB/s |   1.2 MiB |  00m00s
[227/234] Installing python-iniconfig-0 100% |   2.0 MiB/s |  47.0 KiB |  00m00s
[228/234] Installing clang-rpm-macros-0 100% |  53.0 KiB/s | 868.0   B |  00m00s
[229/234] Installing python-shiboken6-0 100% |  22.8 MiB/s | 654.6 KiB |  00m00s
[230/234] Installing python-pyside6-0:6 100% | 104.1 MiB/s |  37.9 MiB |  00m00s
[231/234] Installing clang-0:23-26.3.or 100% |  68.7 KiB/s | 844.0   B |  00m00s
[232/234] Installing python-pytest-0:9. 100% |  19.0 MiB/s |   3.2 MiB |  00m00s
[233/234] Installing shiboken6-0:6.12.0 100% |   3.1 MiB/s | 112.8 KiB |  00m00s
[234/234] Installing diffutils-0:3.12-4 100% |  10.6 KiB/s | 404.9 KiB |  00m38s
>>> Running %triggerin scriptlet: systemd-0:262.2-29.10.or.x86_64
>>> Finished %triggerin scriptlet: systemd-0:262.2-29.10.or.x86_64
>>> Scriptlet output:
>>> Creating group 'pulse-access' with GID 990.
>>> Creating group 'pulse-rt' with GID 989.
>>> Creating group 'pulse' with GID 171.
>>> Creating user 'pulse' (PulseAudio System Daemon) with UID 171 and GID 171.
>>> 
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
clang-23-26.3.or.x86_64
python-pytest-9.0.3-1.116.or.noarch
diffutils-3.12-4.29.or.x86_64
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
clang23-libs-23.1.7-12.3.or.x86_64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-pyside6 python-shiboken6 shiboken6
```

Exit: 0.

```text
python-pyside6-6.12.0-4.1.nor.it20261201off.x86_64
python-shiboken6-6.12.0-4.1.nor.it20261201off.x86_64
shiboken6-6.12.0-4.1.nor.it20261201off.x86_64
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
libcap 0:2.78-9.15.or.x86_64
libeconf 0:0.7.8-4.140.or.x86_64
libxkbcommon 0:1.13.0-5.58.or.x86_64
p11-kit 0:0.26.5-10.81.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
pam 0:1.7.1-11.89.or.x86_64
kbd 0:2.9.0-8.21.or.x86_64
elfutils 0:0.196-18.50.or.x86_64
pkgconf 0:3.0.11-9.2.or.x86_64
linux-headers 0:7.3.5-14.2.or.x86_64
iso-codes 0:4.18.0-7.21.or.noarch
libunwind 0:1.8.3-11.3.or.x86_64
gstreamer 0:1.27.50-8.25.or.x86_64
libquadmath 0:16.2.0-16.23.or.x86_64
fftw 0:3.3.11-12.2.or.x86_64
libssh 0:0.12.2-7.4.or.x86_64
libdvdcss 0:1.5.0-4.49.or.x86_64
libdvdread 0:7.0.1-4.49.or.x86_64
libdvdnav 0:7.0.0-6.3.or.x86_64
libunibreak 0:6.1-4.30.or.x86_64
mpg123-libs 0:1.33.7-2.2.or.x86_64
lame 0:4.0-6.2.or.x86_64
libsndfile 0:1.2.2-5.3.or.x86_64
… 241 output lines omitted here; the complete original log is linked below …
qt6-qtdeclarative 0:6.12.1-15.5.or.x86_64
qt6-qtpositioning 0:6.12.1-9.5.or.x86_64
qt6-qtcanvaspainter 0:6.12.1-2.5.or.x86_64
qt6-qtwebchannel 0:6.12.1-7.5.or.x86_64
qt6-qtwebsockets 0:6.12.1-11.5.or.x86_64
qt6-qtshadertools 0:6.12.1-7.5.or.x86_64
qt6-qt3d 0:6.12.1-8.5.or.x86_64
qt6-qthttpserver 0:6.12.1-8.5.or.x86_64
qt6-qtlocation 0:6.12.1-8.5.or.x86_64
qt6-qtcharts 0:6.12.1-12.5.or.x86_64
qt6-qtdatavis3d 0:6.12.1-11.5.or.x86_64
qt6-qtremoteobjects 0:6.12.1-10.5.or.x86_64
qt6-qtscxml 0:6.12.1-10.5.or.x86_64
qt6-qtsensors 0:6.12.1-7.5.or.x86_64
qt6-qttools 0:6.12.1-14.5.or.x86_64
qt6-qtquicktimeline 0:6.12.1-8.5.or.x86_64
qt6-qtquick3d 0:6.12.1-9.5.or.x86_64
qt6-qtgraphs 0:6.12.1-9.5.or.x86_64
qt6-qtnetworkauth 0:6.12.1-9.5.or.x86_64
gstreamer-plugins-base 0:1.27.50-8.21.or.x86_64
pulseaudio 0:17.0-11.21.or.x86_64
ffmpeg 0:9.0.2-13.2.or.x86_64
qt6-qtmultimedia 0:6.12.1-8.5.or.x86_64
flite 0:2.2-4.3.or.x86_64
speech-dispatcher 0:0.12.1-11.26.or.x86_64
qt6-qtspeech 0:6.12.1-6.4.or.x86_64
bluez 0:5.86-9.29.or.x86_64
qt6-qtconnectivity 0:6.12.1-10.5.or.x86_64
libedit 0:20250104.3.1-4.97.or.x86_64
llvm23-libs 0:23.1.7-12.3.or.x86_64
clang23-libs 0:23.1.7-12.3.or.x86_64
clang23 0:23.1.7-12.3.or.x86_64
minizip-ng 0:4.1.0-2.43.or.x86_64
libxslt 0:1.1.43-4.116.or.x86_64
libatomic 0:16.2.0-16.23.or.x86_64
qt6-qtwebengine 0:6.140.0-16.5.or.x86_64
qt6-qtwebview 0:6.12.1-7.5.or.x86_64
python-pygments 0:2.20.0-6.110.or.noarch
python-pluggy 0:1.6.0-4.117.or.noarch
python-packaging 0:26.4-7.1.or.noarch
python-iniconfig 0:2.3.0-5.111.or.noarch
clang-rpm-macros 0:23-26.3.or.noarch
python-shiboken6 0:6.12.0-4.1.nor.it20261201off.x86_64
python-pyside6 0:6.12.0-4.1.nor.it20261201off.x86_64
clang 0:23-26.3.or.x86_64
python-pytest 0:9.0.3-1.116.or.noarch
shiboken6 0:6.12.0-4.1.nor.it20261201off.x86_64
diffutils 0:3.12-4.29.or.x86_64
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
' /usr/lib/python3.15/site-packages/PySide6/QtQuickTest.cpython-315-x86_64-linux-gnu.so /usr/lib/python3.15/site-packages/PySide6/QtTest.cpython-315-x86_64-linux-gnu.so /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.cpp /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.py /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py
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
============================== 1 failed in 0.24s ===============================
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/two-06/python-pyside6/archive/builds/python-pyside6/x86_64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-pyside6-6.12.0-4.1.nor.it20261201on.x86_64.rpm /bundle/rpms/python-shiboken6-6.12.0-4.1.nor.it20261201on.x86_64.rpm /bundle/rpms/shiboken6-6.12.0-4.1.nor.it20261201on.x86_64.rpm clang python-pytest diffutils
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |   1.5 MiB/s |  26.7 MiB |  00m18s
Repositories loaded.
Package                       Arch   Version                                  Repository        Size
Installing:
 clang                        x86_64 0:23-26.3.or                             Base          59.0   B
 diffutils                    x86_64 0:3.12-4.29.or                           Base         401.2 KiB
 python-pyside6               x86_64 0:6.12.0-4.1.nor.it20261201on            @commandline  87.9 MiB
 python-pytest                noarch 0:9.0.3-1.116.or                         Base           3.1 MiB
 python-shiboken6             x86_64 0:6.12.0-4.1.nor.it20261201on            @commandline 650.3 KiB
 shiboken6                    x86_64 0:6.12.0-4.1.nor.it20261201on            @commandline 110.4 KiB
Installing dependencies:
 SDL2                         x86_64 0:2.32.10-8.6.or                         Base           1.8 MiB
 abseil-cpp                   x86_64 0:20260817.0-15.3.or                     Base           2.7 MiB
 alsa-lib                     x86_64 0:1.2.15.3-9.20.or                       Base           1.5 MiB
 assimp                       x86_64 0:6.0.5-2.4.or                           Base           8.2 MiB
 at-spi2-core                 x86_64 0:2.58.2-5.18.or                         Base           1.0 MiB
 audit                        x86_64 0:4.2.1-9.3.or                           Base           1.0 MiB
 authselect                   x86_64 0:1.6.1-13.12.or                         Base         226.4 KiB
 avahi                        x86_64 0:0.9~rc5-9.3.or                         Base           1.4 MiB
 binutils                     x86_64 0:2.47+git20261210.ff656a7c4936-16.14.or Base           8.8 MiB
 bluez                        x86_64 0:5.86-9.29.or                           Base           4.1 MiB
 brotli                       x86_64 0:1.2.1-13.3.or                          Base         915.7 KiB
 cairo                        x86_64 0:1.18.6-5.1.or                          Base           1.8 MiB
… 765 output lines omitted here; the complete original log is linked below …
>>> Creating user 'avahi-autoipd' (Avahi IPv4LL Stack) with UID 170 and GID 170.
>>> 
[206/249] Installing avahi-0:0.9~rc5-9. 100% |  13.3 MiB/s |   1.4 MiB |  00m00s
[207/249] Installing cups-0:2.4.20-17.3 100% |  39.8 MiB/s |  13.3 MiB |  00m00s
[208/249] Installing gtk3-0:3.24.52-12. 100% | 107.8 MiB/s |  14.8 MiB |  00m00s
[209/249] Installing qt6-qtbase-gui-0:6 100% | 108.6 MiB/s |  26.3 MiB |  00m00s
[210/249] Installing qt6-qtsvg-0:6.12.1 100% |  13.6 MiB/s | 918.8 KiB |  00m00s
[211/249] Installing qt6-qtdeclarative- 100% |  53.8 MiB/s |  70.6 MiB |  00m01s
[212/249] Installing qt6-qtpositioning- 100% |  46.5 MiB/s |   1.5 MiB |  00m00s
[213/249] Installing qt6-qtcanvaspainte 100% |  47.5 MiB/s |   1.4 MiB |  00m00s
[214/249] Installing qt6-qtwebchannel-0 100% |  16.7 MiB/s | 428.7 KiB |  00m00s
[215/249] Installing qt6-qtwebsockets-0 100% |  16.2 MiB/s | 415.8 KiB |  00m00s
[216/249] Installing qt6-qtshadertools- 100% | 156.5 MiB/s |   6.7 MiB |  00m00s
[217/249] Installing qt6-qt3d-0:6.12.1- 100% | 112.1 MiB/s |  12.1 MiB |  00m00s
[218/249] Installing qt6-qthttpserver-0 100% |  13.8 MiB/s | 353.4 KiB |  00m00s
[219/249] Installing qt6-qtlocation-0:6 100% |  80.8 MiB/s |   2.9 MiB |  00m00s
[220/249] Installing qt6-qtcharts-0:6.1 100% |  70.8 MiB/s |   3.5 MiB |  00m00s
[221/249] Installing qt6-qtdatavis3d-0: 100% |  60.2 MiB/s |   2.5 MiB |  00m00s
[222/249] Installing qt6-qtremoteobject 100% |  70.4 MiB/s |   1.8 MiB |  00m00s
[223/249] Installing qt6-qtscxml-0:6.12 100% |  47.2 MiB/s |   2.0 MiB |  00m00s
[224/249] Installing qt6-qtsensors-0:6. 100% |  31.9 MiB/s | 915.6 KiB |  00m00s
[225/249] Installing qt6-qttools-0:6.12 100% |  64.1 MiB/s |  11.7 MiB |  00m00s
[226/249] Installing qt6-qtquicktimelin 100% |   7.4 MiB/s | 279.4 KiB |  00m00s
[227/249] Installing qt6-qtquick3d-0:6. 100% |  53.8 MiB/s |  16.4 MiB |  00m00s
[228/249] Installing qt6-qtmultimedia-0 100% | 124.6 MiB/s |   4.7 MiB |  00m00s
[229/249] Installing qt6-qtspeech-0:6.1 100% |  20.5 KiB/s | 573.4 KiB |  00m28s
[230/249] Installing qt6-qtgraphs-0:6.1 100% |  86.2 MiB/s |   4.2 MiB |  00m00s
[231/249] Installing qt6-qtnetworkauth- 100% |  26.7 MiB/s | 410.2 KiB |  00m00s
[232/249] Installing libedit-0:20250104 100% |  15.3 MiB/s | 251.0 KiB |  00m00s
[233/249] Installing llvm23-libs-0:23.1 100% | 198.2 MiB/s | 136.4 MiB |  00m01s
[234/249] Installing clang23-libs-0:23. 100% | 178.1 MiB/s | 125.0 MiB |  00m01s
[235/249] Installing clang23-0:23.1.7-1 100% |  18.8 MiB/s | 442.5 KiB |  00m00s
[236/249] Installing minizip-ng-0:4.1.0 100% |  12.8 MiB/s | 169.9 KiB |  00m00s
[237/249] Installing qt6-qtwebengine-0: 100% | 235.2 MiB/s | 263.4 MiB |  00m01s
[238/249] Installing qt6-qtwebview-0:6. 100% |  14.7 MiB/s | 271.8 KiB |  00m00s
[239/249] Installing python-pygments-0: 100% |  41.2 MiB/s |   8.6 MiB |  00m00s
[240/249] Installing python-pluggy-0:1. 100% |   5.3 MiB/s | 157.4 KiB |  00m00s
[241/249] Installing python-packaging-0 100% |  31.8 MiB/s |   1.2 MiB |  00m00s
[242/249] Installing python-iniconfig-0 100% |   2.6 MiB/s |  47.0 KiB |  00m00s
[243/249] Installing clang-rpm-macros-0 100% |  84.8 KiB/s | 868.0   B |  00m00s
[244/249] Installing python-shiboken6-0 100% |  24.6 MiB/s | 654.4 KiB |  00m00s
[245/249] Installing python-pyside6-0:6 100% | 163.4 MiB/s |  87.9 MiB |  00m01s
[246/249] Installing clang-0:23-26.3.or 100% |  28.4 KiB/s | 844.0   B |  00m00s
[247/249] Installing python-pytest-0:9. 100% |  44.5 MiB/s |   3.2 MiB |  00m00s
[248/249] Installing shiboken6-0:6.12.0 100% |  10.0 MiB/s | 112.8 KiB |  00m00s
[249/249] Installing diffutils-0:3.12-4 100% |  88.1 KiB/s | 404.9 KiB |  00m05s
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
clang-23-26.3.or.x86_64
python-pytest-9.0.3-1.116.or.noarch
diffutils-3.12-4.29.or.x86_64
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
clang23-libs-23.1.7-12.3.or.x86_64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-pyside6 python-shiboken6 shiboken6
```

Exit: 0.

```text
python-pyside6-6.12.0-4.1.nor.it20261201on.x86_64
python-shiboken6-6.12.0-4.1.nor.it20261201on.x86_64
shiboken6-6.12.0-4.1.nor.it20261201on.x86_64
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
libcap 0:2.78-9.15.or.x86_64
libeconf 0:0.7.8-4.140.or.x86_64
libxkbcommon 0:1.13.0-5.58.or.x86_64
p11-kit 0:0.26.5-10.81.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
systemd 0:262.2-29.10.or.x86_64
dbus 0:1.16.6-20.2.or.x86_64
dbus-common 0:1.16.6-20.2.or.noarch
at-spi2-core 0:2.58.2-5.18.or.x86_64
authselect 0:1.6.1-13.12.or.x86_64
unixODBC 0:2.3.14-7.28.or.x86_64
flac-libs 0:1.5.0-10.14.or.x86_64
gzip 0:1.14-4.112.or.x86_64
cracklib 0:2.10.3-5.3.or.x86_64
openruyi-authselect-profiles 0:1.6.1-13.12.or.noarch
pam 0:1.7.1-11.89.or.x86_64
libpwquality 0:1.4.5-10.84.or.x86_64
polkit 0:126-8.3.or.x86_64
rtkit 0:0.14-6.2.or.x86_64
kbd 0:2.9.0-8.21.or.x86_64
systemd-udev 0:262.2-29.10.or.x86_64
libgudev 0:238-6.3.or.x86_64
libusb 0:1.0.29-5.3.or.x86_64
… 256 output lines omitted here; the complete original log is linked below …
qt6-qtbase 0:6.12.1-14.6.or.x86_64
qt6-qtserialport 0:6.12.1-9.5.or.x86_64
qt6-qtserialbus 0:6.12.1-7.5.or.x86_64
qt6-qtconnectivity 0:6.12.1-10.5.or.x86_64
libsoup 0:3.7.1-9.20.or.x86_64
tinysparql 0:3.10.1-8.21.or.x86_64
avahi 0:0.9~rc5-9.3.or.x86_64
cups 0:2.4.20-17.3.or.x86_64
gtk3 0:3.24.52-12.1.or.x86_64
qt6-qtbase-gui 0:6.12.1-14.6.or.x86_64
qt6-qtsvg 0:6.12.1-9.5.or.x86_64
qt6-qtdeclarative 0:6.12.1-15.5.or.x86_64
qt6-qtpositioning 0:6.12.1-9.5.or.x86_64
qt6-qtcanvaspainter 0:6.12.1-2.5.or.x86_64
qt6-qtwebchannel 0:6.12.1-7.5.or.x86_64
qt6-qtwebsockets 0:6.12.1-11.5.or.x86_64
qt6-qtshadertools 0:6.12.1-7.5.or.x86_64
qt6-qt3d 0:6.12.1-8.5.or.x86_64
qt6-qthttpserver 0:6.12.1-8.5.or.x86_64
qt6-qtlocation 0:6.12.1-8.5.or.x86_64
qt6-qtcharts 0:6.12.1-12.5.or.x86_64
qt6-qtdatavis3d 0:6.12.1-11.5.or.x86_64
qt6-qtremoteobjects 0:6.12.1-10.5.or.x86_64
qt6-qtscxml 0:6.12.1-10.5.or.x86_64
qt6-qtsensors 0:6.12.1-7.5.or.x86_64
qt6-qttools 0:6.12.1-14.5.or.x86_64
qt6-qtquicktimeline 0:6.12.1-8.5.or.x86_64
qt6-qtquick3d 0:6.12.1-9.5.or.x86_64
qt6-qtmultimedia 0:6.12.1-8.5.or.x86_64
qt6-qtspeech 0:6.12.1-6.4.or.x86_64
qt6-qtgraphs 0:6.12.1-9.5.or.x86_64
qt6-qtnetworkauth 0:6.12.1-9.5.or.x86_64
libedit 0:20250104.3.1-4.97.or.x86_64
llvm23-libs 0:23.1.7-12.3.or.x86_64
clang23-libs 0:23.1.7-12.3.or.x86_64
clang23 0:23.1.7-12.3.or.x86_64
minizip-ng 0:4.1.0-2.43.or.x86_64
qt6-qtwebengine 0:6.140.0-16.5.or.x86_64
qt6-qtwebview 0:6.12.1-7.5.or.x86_64
python-pygments 0:2.20.0-6.110.or.noarch
python-pluggy 0:1.6.0-4.117.or.noarch
python-packaging 0:26.4-7.1.or.noarch
python-iniconfig 0:2.3.0-5.111.or.noarch
python-shiboken6 0:6.12.0-4.1.nor.it20261201on.x86_64
python-pyside6 0:6.12.0-4.1.nor.it20261201on.x86_64
python-pytest 0:9.0.3-1.116.or.noarch
shiboken6 0:6.12.0-4.1.nor.it20261201on.x86_64
diffutils 0:3.12-4.29.or.x86_64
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
' /usr/lib/python3.15/site-packages/PySide6/QtQuickTest.cpython-315-x86_64-linux-gnu.so /usr/lib/python3.15/site-packages/PySide6/QtTest.cpython-315-x86_64-linux-gnu.so /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.cpp /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.py /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py /usr/share/apiextractor/tests/testabstractmetaclass /usr/share/apiextractor/tests/testabstractmetatype /usr/share/apiextractor/tests/testaddfunction /usr/share/apiextractor/tests/testarrayargument /usr/share/apiextractor/tests/testclangparser /usr/share/apiextractor/tests/testcodeinjection /usr/share/apiextractor/tests/testcontainer /usr/share/apiextractor/tests/testconversionoperator /usr/share/apiextractor/tests/testconversionruletag /usr/share/apiextractor/tests/testctorinformation /usr/share/apiextractor/tests/testdroptypeentries /usr/share/apiextractor/tests/testdtorinformation /usr/share/apiextractor/tests/testenum /usr/share/apiextractor/tests/testextrainclude /usr/share/apiextractor/tests/testfunctiontag /usr/share/apiextractor/tests/testimplicitconversions /usr/share/apiextractor/tests/testinserttemplate /usr/share/apiextractor/tests/testmodifydocumentation /usr/share/apiextractor/tests/testmodifyfunction /usr/share/apiextractor/tests/testmultipleinheritance /usr/share/apiextractor/tests/testnamespace /usr/share/apiextractor/tests/testnestedtypes /usr/share/apiextractor/tests/testnumericaltypedef /usr/share/apiextractor/tests/testprimitivetypetag /usr/share/apiextractor/tests/testrefcounttag /usr/share/apiextractor/tests/testreferencetopointer /usr/share/apiextractor/tests/testremovefield /usr/share/apiextractor/tests/testremoveimplconv /usr/share/apiextractor/tests/testremoveoperatormethod /usr/share/apiextractor/tests/testresolvetype /usr/share/apiextractor/tests/testreverseoperators /usr/share/apiextractor/tests/testtemplates /usr/share/apiextractor/tests/testtoposort /usr/share/apiextractor/tests/testtyperevision /usr/share/apiextractor/tests/testvaluetypedefaultctortag /usr/share/apiextractor/tests/testvoidarg /usr/share/shiboken6/tests/qtxmltosphinxtest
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
============================== 1 failed in 0.15s ===============================
```

#### entry-00001

```sh
/usr/share/apiextractor/tests/testabstractmetaclass
```

Exit: 0.

```text
********* Start testing of TestAbstractMetaClass *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestAbstractMetaClass::initTestCase()
QINFO  : TestAbstractMetaClass::testClassName() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassName()
QINFO  : TestAbstractMetaClass::testClassNameUnderNamespace() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassNameUnderNamespace()
QINFO  : TestAbstractMetaClass::testVirtualMethods() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testVirtualMethods()
QINFO  : TestAbstractMetaClass::testVirtualBase() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testVirtualBase()
QINFO  : TestAbstractMetaClass::testDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testDefaultValues()
QINFO  : TestAbstractMetaClass::testModifiedDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testModifiedDefaultValues()
QINFO  : TestAbstractMetaClass::testInnerClassOfAPolymorphicOne() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testInnerClassOfAPolymorphicOne()
QINFO  : TestAbstractMetaClass::testForwardDeclaredInnerClass() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testForwardDeclaredInnerClass()
QINFO  : TestAbstractMetaClass::testSpecialFunctions() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testSpecialFunctions()
QINFO  : TestAbstractMetaClass::testClassDefaultConstructors() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassDefaultConstructors()
QINFO  : TestAbstractMetaClass::testClassInheritedDefaultConstructors() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassInheritedDefaultConstructors()
QINFO  : TestAbstractMetaClass::testAbstractClassDefaultConstructors() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testAbstractClassDefaultConstructors()
QINFO  : TestAbstractMetaClass::testObjectTypesMustNotHaveCopyConstructors() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testObjectTypesMustNotHaveCopyConstructors()
QINFO  : TestAbstractMetaClass::testValueConstructors(implicit copy/default) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(implicit copy/default)
QINFO  : TestAbstractMetaClass::testValueConstructors(old style - private copy/default) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(old style - private copy/default)
QINFO  : TestAbstractMetaClass::testValueConstructors(deleted copy/default) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(deleted copy/default)
QINFO  : TestAbstractMetaClass::testValueConstructors(default/deleted assignment) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(default/deleted assignment)
QINFO  : TestAbstractMetaClass::testValueConstructors(default/deleted move assignment) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(default/deleted move assignment)
QINFO  : TestAbstractMetaClass::testValueConstructors(assignment from other type) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(assignment from other type)
QINFO  : TestAbstractMetaClass::testValueConstructors(param-constructor, deleted move) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(param-constructor, deleted move)
QINFO  : TestAbstractMetaClass::testIsPolymorphic() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testIsPolymorphic()
QINFO  : TestAbstractMetaClass::testClassTypedefedBaseClass() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassTypedefedBaseClass()
QINFO  : TestAbstractMetaClass::testFreeOperators(free) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testFreeOperators(free)
QINFO  : TestAbstractMetaClass::testFreeOperators(free-friend-declared) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testFreeOperators(free-friend-declared)
QINFO  : TestAbstractMetaClass::testFreeOperators(hidden friend) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testFreeOperators(hidden friend)
QINFO  : TestAbstractMetaClass::testUsingMembers() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testUsingMembers()
QINFO  : TestAbstractMetaClass::testUsingTemplateMembers(simple) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testUsingTemplateMembers(simple)
QINFO  : TestAbstractMetaClass::testUsingTemplateMembers(with-template-params) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testUsingTemplateMembers(with-template-params)
QINFO  : TestAbstractMetaClass::testGenerateFunctions() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testGenerateFunctions()
PASS   : TestAbstractMetaClass::cleanupTestCase()
Totals: 31 passed, 0 failed, 0 skipped, 0 blacklisted, 1358ms
********* Finished testing of TestAbstractMetaClass *********
```

#### entry-00002

```sh
/usr/share/apiextractor/tests/testabstractmetatype
```

Exit: 0.

```text
********* Start testing of TestAbstractMetaType *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestAbstractMetaType::initTestCase()
PASS   : TestAbstractMetaType::parsing(primitive)
PASS   : TestAbstractMetaType::parsing(ref)
PASS   : TestAbstractMetaType::parsing(pointer)
PASS   : TestAbstractMetaType::parsing(const ref)
PASS   : TestAbstractMetaType::parsing(const pointer)
PASS   : TestAbstractMetaType::parsing(const pointer const)
QINFO  : TestAbstractMetaType::testConstCharPtrType() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testConstCharPtrType()
QINFO  : TestAbstractMetaType::testCharType() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testCharType()
QINFO  : TestAbstractMetaType::testTypedef() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
QWARN  : TestAbstractMetaType::testTypedef() qt.shiboken: Base class 'B' of class 'C' not found in the type system for setting up inheritance.
PASS   : TestAbstractMetaType::testTypedef()
QINFO  : TestAbstractMetaType::testTypedefWithTemplates() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testTypedefWithTemplates()
QINFO  : TestAbstractMetaType::testApiVersionSupported() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (2).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (64).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [41ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestAbstractMetaType::testApiVersionSupported()
QINFO  : TestAbstractMetaType::testApiVersionNotSupported() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testApiVersionNotSupported()
QINFO  : TestAbstractMetaType::testObjectTypeUsedAsValue() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testObjectTypeUsedAsValue()
PASS   : TestAbstractMetaType::cleanupTestCase()
Totals: 15 passed, 0 failed, 0 skipped, 0 blacklisted, 298ms
********* Finished testing of TestAbstractMetaType *********
```

#### entry-00003

```sh
/usr/share/apiextractor/tests/testaddfunction
```

Exit: 0.

```text
********* Start testing of TestAddFunction *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestAddFunction::initTestCase()
PASS   : TestAddFunction::testParsingFuncNameAndConstness()
QINFO  : TestAddFunction::testAddFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunction()
QINFO  : TestAddFunction::testAddFunctionConstructor() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionConstructor()
QINFO  : TestAddFunction::testAddFunctionTagDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionTagDefaultValues()
QINFO  : TestAddFunction::testAddFunctionCodeSnippets() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionCodeSnippets()
QINFO  : TestAddFunction::testAddFunctionWithoutParenteses() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithoutParenteses()
QINFO  : TestAddFunction::testAddFunctionWithDefaultArgs() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithDefaultArgs()
QINFO  : TestAddFunction::testAddFunctionAtModuleLevel() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionAtModuleLevel()
QINFO  : TestAddFunction::testAddFunctionWithVarargs() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithVarargs()
QINFO  : TestAddFunction::testAddStaticFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddStaticFunction()
QINFO  : TestAddFunction::testAddGlobalFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddGlobalFunction()
QINFO  : TestAddFunction::testAddFunctionWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithApiVersion()
QINFO  : TestAddFunction::testModifyAddedFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testModifyAddedFunction()
QINFO  : TestAddFunction::testAddFunctionOnTypedef() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
QWARN  : TestAddFunction::testAddFunctionOnTypedef() qt.shiboken: template baseclass 'Foo<int>' of 'FooInt' is not known
PASS   : TestAddFunction::testAddFunctionOnTypedef()
QINFO  : TestAddFunction::testAddFunctionWithTemplateArg() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithTemplateArg()
PASS   : TestAddFunction::testAddFunctionTypeParser(empty)
PASS   : TestAddFunction::testAddFunctionTypeParser(1-arg)
PASS   : TestAddFunction::testAddFunctionTypeParser(2-args)
PASS   : TestAddFunction::testAddFunctionTypeParser(template-var_args)
PASS   : TestAddFunction::cleanupTestCase()
Totals: 21 passed, 0 failed, 0 skipped, 0 blacklisted, 583ms
********* Finished testing of TestAddFunction *********
```

#### entry-00004

```sh
/usr/share/apiextractor/tests/testarrayargument
```

Exit: 0.

```text
********* Start testing of TestArrayArgument *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestArrayArgument::initTestCase()
QINFO  : TestArrayArgument::testArrayArgumentWithSizeDefinedByInteger() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (1).                                  [[0;32mOK[0m]
   [42ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [42ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [42ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [42ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArrayArgumentWithSizeDefinedByInteger()
QINFO  : TestArrayArgument::testArraySignature() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [45ms] Generated class model (1).                                  [[0;32mOK[0m]
   [45ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [45ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [46ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [46ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [46ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [46ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [46ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [46ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArraySignature()
QINFO  : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValue() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [44ms] Generated class model (1).                                  [[0;32mOK[0m]
   [44ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [44ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [44ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [44ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [44ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValue()
QINFO  : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValueFromGlobalEnum() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [37ms] Generated class model (1).                                  [[0;32mOK[0m]
   [37ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [37ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [37ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [37ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [37ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [37ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [37ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [37ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValueFromGlobalEnum()
PASS   : TestArrayArgument::cleanupTestCase()
Totals: 6 passed, 0 failed, 0 skipped, 0 blacklisted, 174ms
********* Finished testing of TestArrayArgument *********
```

#### entry-00005

```sh
/usr/share/apiextractor/tests/testclangparser
```

Exit: 0.

```text
********* Start testing of TestClangParser *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestClangParser::initTestCase()
PASS   : TestClangParser::testClangTypeParsing(list)
PASS   : TestClangParser::testClangTypeParsing(mapData)
PASS   : TestClangParser::testClangTypeParsing(fail)
QINFO  : TestClangParser::testFunctionPointers() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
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
Totals: 14 passed, 0 failed, 0 skipped, 0 blacklisted, 50ms
********* Finished testing of TestClangParser *********
```

#### entry-00006

```sh
/usr/share/apiextractor/tests/testcodeinjection
```

Exit: 0.

```text
********* Start testing of TestCodeInjections *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestCodeInjections::initTestCase()
QWARN  : TestCodeInjections::testReadFile(utf8) Detected locale "C" with character encoding "ANSI_X3.4-1968", which is not UTF-8.
Qt depends on a UTF-8 locale, but has failed to switch to one.
If this causes problems, reconfigure your locale. See the locale(1) manual
for more information.
QWARN  : TestCodeInjections::testReadFile(utf8) qt.shiboken: Specifying conversion rules by "file" is deprecated.
QINFO  : TestCodeInjections::testReadFile(utf8) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
QWARN  : TestCodeInjections::testReadFile(utf8) qt.shiboken: type 'A::B' is specified in typesystem, but not defined. This could potentially lead to compilation errors.
PASS   : TestCodeInjections::testReadFile(utf8)
QWARN  : TestCodeInjections::testReadFile(snippet) qt.shiboken: Specifying conversion rules by "file" is deprecated.
QINFO  : TestCodeInjections::testReadFile(snippet) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
QWARN  : TestCodeInjections::testReadFile(snippet) qt.shiboken: type 'A::B' is specified in typesystem, but not defined. This could potentially lead to compilation errors.
PASS   : TestCodeInjections::testReadFile(snippet)
QINFO  : TestCodeInjections::testInjectWithValidApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestCodeInjections::testInjectWithValidApiVersion()
QINFO  : TestCodeInjections::testInjectWithInvalidApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestCodeInjections::testInjectWithInvalidApiVersion()
PASS   : TestCodeInjections::testTextStream()
PASS   : TestCodeInjections::testTextStreamRst()
PASS   : TestCodeInjections::cleanupTestCase()
Totals: 8 passed, 0 failed, 0 skipped, 0 blacklisted, 176ms
********* Finished testing of TestCodeInjections *********
```

#### entry-00007

```sh
/usr/share/apiextractor/tests/testcontainer
```

Exit: 0.

```text
********* Start testing of TestContainer *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestContainer::initTestCase()
QINFO  : TestContainer::testContainerType() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestContainer::testContainerType()
QINFO  : TestContainer::testListOfValueType() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestContainer::testListOfValueType()
PASS   : TestContainer::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 96ms
********* Finished testing of TestContainer *********
```

#### entry-00008

```sh
/usr/share/apiextractor/tests/testconversionoperator
```

Exit: 0.

```text
********* Start testing of TestConversionOperator *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestConversionOperator::initTestCase()
QINFO  : TestConversionOperator::testConversionOperator() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperator()
QINFO  : TestConversionOperator::testConversionOperatorOfDiscardedClass() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperatorOfDiscardedClass()
QINFO  : TestConversionOperator::testRemovedConversionOperator() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testRemovedConversionOperator()
QINFO  : TestConversionOperator::testConversionOperatorReturningReference() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperatorReturningReference()
QINFO  : TestConversionOperator::testConversionOperatorReturningConstReference() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperatorReturningConstReference()
PASS   : TestConversionOperator::cleanupTestCase()
Totals: 7 passed, 0 failed, 0 skipped, 0 blacklisted, 228ms
********* Finished testing of TestConversionOperator *********
```

#### entry-00009

```sh
/usr/share/apiextractor/tests/testconversionruletag
```

Exit: 0.

```text
********* Start testing of TestConversionRuleTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestConversionRuleTag::initTestCase()
QWARN  : TestConversionRuleTag::testConversionRuleTagWithFile() qt.shiboken: Specifying conversion rules by "file" is deprecated.
QINFO  : TestConversionRuleTag::testConversionRuleTagWithFile() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagWithFile()
QINFO  : TestConversionRuleTag::testConversionRuleTagReplace() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagReplace()
QINFO  : TestConversionRuleTag::testConversionRuleTagAdd() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagAdd()
QINFO  : TestConversionRuleTag::testConversionRuleTagWithInsertTemplate() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagWithInsertTemplate()
PASS   : TestConversionRuleTag::cleanupTestCase()
Totals: 6 passed, 0 failed, 0 skipped, 0 blacklisted, 171ms
********* Finished testing of TestConversionRuleTag *********
```

#### entry-00010

```sh
/usr/share/apiextractor/tests/testctorinformation
```

Exit: 0.

```text
********* Start testing of TestCtorInformation *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestCtorInformation::initTestCase()
QINFO  : TestCtorInformation::testCtorIsPrivate() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestCtorInformation::testCtorIsPrivate()
QINFO  : TestCtorInformation::testHasNonPrivateCtor() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestCtorInformation::testHasNonPrivateCtor()
PASS   : TestCtorInformation::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 93ms
********* Finished testing of TestCtorInformation *********
```

#### entry-00011

```sh
/usr/share/apiextractor/tests/testdroptypeentries
```

Exit: 0.

```text
********* Start testing of TestDropTypeEntries *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestDropTypeEntries::initTestCase()
QINFO  : TestDropTypeEntries::testDropEntries() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [45ms] Generated class model (4).                                  [[0;32mOK[0m]
QWARN  : TestDropTypeEntries::testDropEntries() qt.shiboken: /tmp/st_GDIlcw_main.cpp:11:	Enum 'EnumB' does not have a type entry (type systems: Foo)
   [45ms] Generated enum model (2).                                   [[0;32mOK[0m]
QWARN  : TestDropTypeEntries::testDropEntries() qt.shiboken: /tmp/st_GDIlcw_main.cpp:7:	namespace 'NamespaceA::InnerNamespaceA' does not have a type entry (type systems: Foo)
QWARN  : TestDropTypeEntries::testDropEntries() qt.shiboken: /tmp/st_GDIlcw_main.cpp:9:	namespace 'NamespaceB' does not have a type entry (type systems: Foo)
   [45ms] Generated namespace model (2).                              [[0;32mOK[0m]
   [45ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [45ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in typesystem (66).             [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [45ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDropEntries()
QINFO  : TestDropTypeEntries::testDontDropEntries() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (4).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (2).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (2).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (74).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [41ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDontDropEntries()
QINFO  : TestDropTypeEntries::testDropEntryWithChildTags() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (1).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (60).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [41ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDropEntryWithChildTags()
QINFO  : TestDropTypeEntries::testDontDropEntryWithChildTags() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (1).                                  [[0;32mOK[0m]
   [43ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [43ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [43ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [43ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [43ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDontDropEntryWithChildTags()
PASS   : TestDropTypeEntries::testConditionalParsing(no-keywords)
PASS   : TestDropTypeEntries::testConditionalParsing(skip-nested-condition)
PASS   : TestDropTypeEntries::testConditionalParsing(both/check-not)
PASS   : TestDropTypeEntries::testEntityParsing()
PASS   : TestDropTypeEntries::cleanupTestCase()
Totals: 10 passed, 0 failed, 0 skipped, 0 blacklisted, 175ms
********* Finished testing of TestDropTypeEntries *********
```

#### entry-00012

```sh
/usr/share/apiextractor/tests/testdtorinformation
```

Exit: 0.

```text
********* Start testing of TestDtorInformation *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestDtorInformation::initTestCase()
QINFO  : TestDtorInformation::testDtorIsPrivate() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorIsPrivate()
QINFO  : TestDtorInformation::testDtorIsProtected() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorIsProtected()
QINFO  : TestDtorInformation::testDtorIsVirtual() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorIsVirtual()
QINFO  : TestDtorInformation::testDtorFromBaseIsVirtual() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorFromBaseIsVirtual()
QINFO  : TestDtorInformation::testClassWithVirtualDtorIsPolymorphic() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testClassWithVirtualDtorIsPolymorphic()
PASS   : TestDtorInformation::cleanupTestCase()
Totals: 7 passed, 0 failed, 0 skipped, 0 blacklisted, 220ms
********* Finished testing of TestDtorInformation *********
```

#### entry-00013

```sh
/usr/share/apiextractor/tests/testenum
```

Exit: 0.

```text
********* Start testing of TestEnum *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestEnum::initTestCase()
QINFO  : TestEnum::testEnumCppSignature() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestEnum::testEnumCppSignature()
QINFO  : TestEnum::testEnumWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
QWARN  : TestEnum::testEnumWithApiVersion() qt.shiboken: /tmp/st_MHXkUz_main.cpp:3:	Enum 'A::ClassEnum2' (class: A) does not have a type entry (type systems: Foo)
PASS   : TestEnum::testEnumWithApiVersion()
QINFO  : TestEnum::testAnonymousEnum() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (1).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (70).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestEnum::testAnonymousEnum()
QINFO  : TestEnum::testGlobalEnums() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (0).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (2).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
… 33 output lines omitted here; the complete original log is linked below …
   [44ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in typesystem (67).             [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [45ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestEnum::testPrivateEnum()
QINFO  : TestEnum::testTypedefEnum() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [40ms] Generated class model (0).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [41ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestEnum::testTypedefEnum()
QINFO  : TestEnum::testEnumDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [39ms] Generated class model (0).                                  [[0;32mOK[0m]
   [39ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [39ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [39ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [39ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in typesystem (72).             [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [40ms] Wrote log files.                                            [[0;32mOK[0m]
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
Totals: 28 passed, 0 failed, 0 skipped, 0 blacklisted, 394ms
********* Finished testing of TestEnum *********
```

#### entry-00014

```sh
/usr/share/apiextractor/tests/testextrainclude
```

Exit: 0.

```text
********* Start testing of TestExtraInclude *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestExtraInclude::initTestCase()
QINFO  : TestExtraInclude::testClassExtraInclude() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (1).                                  [[0;32mOK[0m]
   [43ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [43ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [43ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [43ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [44ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestExtraInclude::testClassExtraInclude()
QINFO  : TestExtraInclude::testGlobalExtraIncludes() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [44ms] Generated class model (1).                                  [[0;32mOK[0m]
   [44ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [44ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [44ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [44ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [44ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestExtraInclude::testGlobalExtraIncludes()
PASS   : TestExtraInclude::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 90ms
********* Finished testing of TestExtraInclude *********
```

#### entry-00015

```sh
/usr/share/apiextractor/tests/testfunctiontag
```

Exit: 0.

```text
********* Start testing of TestFunctionTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestFunctionTag::initTestCase()
QINFO  : TestFunctionTag::testFunctionTagForSpecificSignature() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [47ms] Generated class model (0).                                  [[0;32mOK[0m]
   [47ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [47ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [47ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [48ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [48ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [48ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [48ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [48ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestFunctionTag::testFunctionTagForSpecificSignature()
QINFO  : TestFunctionTag::testFunctionTagForAllSignatures() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (0).                                  [[0;32mOK[0m]
   [42ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [42ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [42ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [42ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestFunctionTag::testFunctionTagForAllSignatures()
QINFO  : TestFunctionTag::testRenameGlobalFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [39ms] Generated class model (0).                                  [[0;32mOK[0m]
   [39ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [39ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [39ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [39ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [39ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestFunctionTag::testRenameGlobalFunction()
PASS   : TestFunctionTag::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 132ms
********* Finished testing of TestFunctionTag *********
```

#### entry-00016

```sh
/usr/share/apiextractor/tests/testimplicitconversions
```

Exit: 0.

```text
********* Start testing of TestImplicitConversions *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestImplicitConversions::initTestCase()
QINFO  : TestImplicitConversions::testWithPrivateCtors() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithPrivateCtors()
QINFO  : TestImplicitConversions::testWithModifiedVisibility() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithModifiedVisibility()
QINFO  : TestImplicitConversions::testWithAddedCtor() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithAddedCtor()
QINFO  : TestImplicitConversions::testWithExternalConversionOperator() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithExternalConversionOperator()
PASS   : TestImplicitConversions::cleanupTestCase()
Totals: 6 passed, 0 failed, 0 skipped, 0 blacklisted, 177ms
********* Finished testing of TestImplicitConversions *********
```

#### entry-00017

```sh
/usr/share/apiextractor/tests/testinserttemplate
```

Exit: 0.

```text
********* Start testing of TestInsertTemplate *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestInsertTemplate::initTestCase()
QINFO  : TestInsertTemplate::testInsertTemplateOnClassInjectCode() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [45ms] Generated class model (1).                                  [[0;32mOK[0m]
   [45ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [45ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [45ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [45ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [45ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestInsertTemplate::testInsertTemplateOnClassInjectCode()
QINFO  : TestInsertTemplate::testInsertTemplateOnModuleInjectCode() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [45ms] Generated class model (0).                                  [[0;32mOK[0m]
   [45ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [45ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [45ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [45ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in typesystem (60).             [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [45ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestInsertTemplate::testInsertTemplateOnModuleInjectCode()
PASS   : TestInsertTemplate::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 92ms
********* Finished testing of TestInsertTemplate *********
```

#### entry-00018

```sh
/usr/share/apiextractor/tests/testmodifydocumentation
```

Exit: 0.

```text
********* Start testing of TestModifyDocumentation *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestModifyDocumentation::initTestCase()
QINFO  : TestModifyDocumentation::testModifyDocumentation() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestModifyDocumentation::testModifyDocumentation()
QINFO  : TestModifyDocumentation::testInjectAddedFunctionDocumentation() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestModifyDocumentation::testInjectAddedFunctionDocumentation()
PASS   : TestModifyDocumentation::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 104ms
********* Finished testing of TestModifyDocumentation *********
```

#### entry-00019

```sh
/usr/share/apiextractor/tests/testmodifyfunction
```

Exit: 0.

```text
********* Start testing of TestModifyFunction *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestModifyFunction::initTestCase()
QINFO  : TestModifyFunction::testOwnershipTransfer() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [44ms] Generated class model (2).                                  [[0;32mOK[0m]
   [44ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [44ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [44ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [44ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [45ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testOwnershipTransfer()
QINFO  : TestModifyFunction::testWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [40ms] Generated class model (2).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [41ms] Wrote log files.                                            [[0;32mOK[0m]
… 91 output lines omitted here; the complete original log is linked below …
   [41ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(typesystem-on)
QINFO  : TestModifyFunction::testScopedModifications(class-on) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (2).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(class-on)
QINFO  : TestModifyFunction::testScopedModifications(baseclass-on) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (2).                                  [[0;32mOK[0m]
   [43ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [43ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [43ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [43ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [43ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(baseclass-on)
QINFO  : TestModifyFunction::testScopedModifications(override-class-on) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [37ms] Generated class model (2).                                  [[0;32mOK[0m]
   [37ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [37ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [37ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [37ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [37ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [37ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [37ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [37ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(override-class-on)
PASS   : TestModifyFunction::testSnakeCaseRenaming(s1)
PASS   : TestModifyFunction::testSnakeCaseRenaming(s2)
PASS   : TestModifyFunction::testSnakeCaseRenaming(consecutive-uppercase)
PASS   : TestModifyFunction::cleanupTestCase()
Totals: 19 passed, 0 failed, 0 skipped, 0 blacklisted, 598ms
********* Finished testing of TestModifyFunction *********
```

#### entry-00020

```sh
/usr/share/apiextractor/tests/testmultipleinheritance
```

Exit: 0.

```text
********* Start testing of TestMultipleInheritance *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestMultipleInheritance::initTestCase()
QINFO  : TestMultipleInheritance::testVirtualClass() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestMultipleInheritance::testVirtualClass()
PASS   : TestMultipleInheritance::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 50ms
********* Finished testing of TestMultipleInheritance *********
```

#### entry-00021

```sh
/usr/share/apiextractor/tests/testnamespace
```

Exit: 0.

```text
********* Start testing of NamespaceTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : NamespaceTest::initTestCase()
QINFO  : NamespaceTest::testNamespaceMembers() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [51ms] Generated class model (0).                                  [[0;32mOK[0m]
   [51ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [51ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [51ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [51ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [51ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [51ms] Checked for inconsistencies in typesystem (64).             [[0;32mOK[0m]
   [51ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [51ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : NamespaceTest::testNamespaceMembers()
QINFO  : NamespaceTest::testNamespaceInnerClassMembers() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [40ms] Generated class model (0).                                  [[0;32mOK[0m]
   [40ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [40ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [40ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [40ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [40ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [40ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [40ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [40ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : NamespaceTest::testNamespaceInnerClassMembers()
PASS   : NamespaceTest::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 94ms
********* Finished testing of NamespaceTest *********
```

#### entry-00022

```sh
/usr/share/apiextractor/tests/testnestedtypes
```

Exit: 0.

```text
********* Start testing of TestNestedTypes *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestNestedTypes::initTestCase()
QINFO  : TestNestedTypes::testNestedTypesModifications() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [44ms] Generated class model (0).                                  [[0;32mOK[0m]
   [44ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [44ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [44ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [44ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [44ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNestedTypes::testNestedTypesModifications()
QINFO  : TestNestedTypes::testDuplicationOfNestedTypes() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [52ms] Generated class model (0).                                  [[0;32mOK[0m]
   [52ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [53ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [53ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [53ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [53ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [53ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [53ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [53ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNestedTypes::testDuplicationOfNestedTypes()
PASS   : TestNestedTypes::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 100ms
********* Finished testing of TestNestedTypes *********
```

#### entry-00023

```sh
/usr/share/apiextractor/tests/testnumericaltypedef
```

Exit: 0.

```text
********* Start testing of TestNumericalTypedef *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestNumericalTypedef::initTestCase()
QINFO  : TestNumericalTypedef::testNumericalTypedef() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [47ms] Generated class model (0).                                  [[0;32mOK[0m]
   [47ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [47ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [47ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [47ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [47ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [47ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [47ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [47ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNumericalTypedef::testNumericalTypedef()
QINFO  : TestNumericalTypedef::testUnsignedNumericalTypedef() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (0).                                  [[0;32mOK[0m]
   [42ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [42ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [42ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [42ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNumericalTypedef::testUnsignedNumericalTypedef()
PASS   : TestNumericalTypedef::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 92ms
********* Finished testing of TestNumericalTypedef *********
```

#### entry-00024

```sh
/usr/share/apiextractor/tests/testprimitivetypetag
```

Exit: 0.

```text
********* Start testing of TestPrimitiveTypeTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestPrimitiveTypeTag::initTestCase()
QINFO  : TestPrimitiveTypeTag::testPrimitiveTypeDefaultConstructor() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [44ms] Generated class model (2).                                  [[0;32mOK[0m]
   [44ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [44ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [44ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [44ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [44ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestPrimitiveTypeTag::testPrimitiveTypeDefaultConstructor()
PASS   : TestPrimitiveTypeTag::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 46ms
********* Finished testing of TestPrimitiveTypeTag *********
```

#### entry-00025

```sh
/usr/share/apiextractor/tests/testrefcounttag
```

Exit: 0.

```text
********* Start testing of TestRefCountTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRefCountTag::initTestCase()
QINFO  : TestRefCountTag::testReferenceCountTag() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [46ms] Generated class model (2).                                  [[0;32mOK[0m]
   [46ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [46ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [46ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [46ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [46ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [46ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [46ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [46ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRefCountTag::testReferenceCountTag()
QINFO  : TestRefCountTag::testWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [39ms] Generated class model (2).                                  [[0;32mOK[0m]
   [39ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [39ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [39ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [39ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [40ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRefCountTag::testWithApiVersion()
PASS   : TestRefCountTag::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 88ms
********* Finished testing of TestRefCountTag *********
```

#### entry-00026

```sh
/usr/share/apiextractor/tests/testreferencetopointer
```

Exit: 0.

```text
********* Start testing of TestReferenceToPointer *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestReferenceToPointer::initTestCase()
QINFO  : TestReferenceToPointer::testReferenceToPointerArgument() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [53ms] Generated class model (2).                                  [[0;32mOK[0m]
   [54ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [54ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [54ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [54ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [54ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [54ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [54ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [54ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReferenceToPointer::testReferenceToPointerArgument()
PASS   : TestReferenceToPointer::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 56ms
********* Finished testing of TestReferenceToPointer *********
```

#### entry-00027

```sh
/usr/share/apiextractor/tests/testremovefield
```

Exit: 0.

```text
********* Start testing of TestRemoveField *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRemoveField::initTestCase()
QINFO  : TestRemoveField::testRemoveField() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (1).                                  [[0;32mOK[0m]
   [42ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [42ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [42ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [42ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRemoveField::testRemoveField()
QINFO  : TestRemoveField::testConstExprField() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (1).                                  [[0;32mOK[0m]
   [42ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [42ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [42ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [42ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRemoveField::testConstExprField()
PASS   : TestRemoveField::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 86ms
********* Finished testing of TestRemoveField *********
```

#### entry-00028

```sh
/usr/share/apiextractor/tests/testremoveimplconv
```

Exit: 0.

```text
********* Start testing of TestRemoveImplConv *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRemoveImplConv::initTestCase()
QINFO  : TestRemoveImplConv::testRemoveImplConv() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestRemoveImplConv::testRemoveImplConv()
PASS   : TestRemoveImplConv::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 45ms
********* Finished testing of TestRemoveImplConv *********
```

#### entry-00029

```sh
/usr/share/apiextractor/tests/testremoveoperatormethod
```

Exit: 0.

```text
********* Start testing of TestRemoveOperatorMethod *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRemoveOperatorMethod::initTestCase()
QINFO  : TestRemoveOperatorMethod::testRemoveOperatorMethod() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [64ms] Generated class model (6).                                  [[0;32mOK[0m]
   [64ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [64ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [64ms] Resolved typedefs (83).                                     [[0;32mOK[0m]
   [64ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [64ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [64ms] Checked for inconsistencies in typesystem (145).            [[0;32mOK[0m]
   [64ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [64ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRemoveOperatorMethod::testRemoveOperatorMethod()
PASS   : TestRemoveOperatorMethod::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 66ms
********* Finished testing of TestRemoveOperatorMethod *********
```

#### entry-00030

```sh
/usr/share/apiextractor/tests/testresolvetype
```

Exit: 0.

```text
********* Start testing of TestResolveType *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestResolveType::initTestCase()
QINFO  : TestResolveType::testResolveReturnTypeFromParentScope() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [45ms] Generated class model (0).                                  [[0;32mOK[0m]
   [45ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [45ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [45ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [45ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in typesystem (64).             [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [46ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestResolveType::testResolveReturnTypeFromParentScope()
QINFO  : TestResolveType::testFixDefaultArguments() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
  [568ms] Generated class model (10).                                 [[0;32mOK[0m]
  [569ms] Generated enum model (0).                                   [[0;32mOK[0m]
  [569ms] Generated namespace model (1).                              [[0;32mOK[0m]
  [569ms] Resolved typedefs (113).                                    [[0;32mOK[0m]
  [569ms] Fixed class inheritance.                                    [[0;32mOK[0m]
  [569ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
  [569ms] Checked for inconsistencies in typesystem (172).            [[0;32mOK[0m]
  [569ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
  [569ms] Wrote log files.                                            [[0;32mOK[0m]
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
QINFO  : TestResolveType::testCppTypes() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (3).                                  [[0;32mOK[0m]
   [42ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [42ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [42ms] Resolved typedefs (83).                                     [[0;32mOK[0m]
   [42ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in typesystem (142).            [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [43ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestResolveType::testCppTypes()
PASS   : TestResolveType::cleanupTestCase()
Totals: 21 passed, 0 failed, 0 skipped, 0 blacklisted, 662ms
********* Finished testing of TestResolveType *********
```

#### entry-00031

```sh
/usr/share/apiextractor/tests/testreverseoperators
```

Exit: 0.

```text
********* Start testing of TestReverseOperators *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestReverseOperators::initTestCase()
QINFO  : TestReverseOperators::testReverseSum() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (1).                                  [[0;32mOK[0m]
   [42ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [42ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [42ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [42ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReverseOperators::testReverseSum()
QINFO  : TestReverseOperators::testReverseSumWithAmbiguity() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (2).                                  [[0;32mOK[0m]
   [43ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [43ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [43ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [43ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [43ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReverseOperators::testReverseSumWithAmbiguity()
QINFO  : TestReverseOperators::testSpaceshipOperator() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (1).                                  [[0;32mOK[0m]
   [43ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [43ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [43ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [43ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [44ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReverseOperators::testSpaceshipOperator()
PASS   : TestReverseOperators::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 133ms
********* Finished testing of TestReverseOperators *********
```

#### entry-00032

```sh
/usr/share/apiextractor/tests/testtemplates
```

Exit: 0.

```text
********* Start testing of TestTemplates *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestTemplates::initTestCase()
QINFO  : TestTemplates::testTemplateOnContainers() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [51ms] Generated class model (2).                                  [[0;32mOK[0m]
   [51ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [52ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [52ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [52ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [52ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [52ms] Checked for inconsistencies in typesystem (68).             [[0;32mOK[0m]
   [52ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [52ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTemplateOnContainers()
QWARN  : TestTemplates::testTemplateWithNamespace() qt.shiboken: Duplicate type entry: 'Url'
QINFO  : TestTemplates::testTemplateWithNamespace() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [49ms] Generated class model (2).                                  [[0;32mOK[0m]
   [49ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [49ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [49ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [49ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [49ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [49ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [49ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
… 57 output lines omitted here; the complete original log is linked below …
QINFO  : TestTemplates::testTemplateInheritanceMixedWithForwardDeclaration() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [58ms] Generated class model (2).                                  [[0;32mOK[0m]
   [58ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [58ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [58ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [58ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [58ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [58ms] Checked for inconsistencies in typesystem (66).             [[0;32mOK[0m]
   [58ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [58ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTemplateInheritanceMixedWithForwardDeclaration()
QINFO  : TestTemplates::testTemplateInheritanceMixedWithNamespaceAndForwardDeclaration() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [45ms] Generated class model (0).                                  [[0;32mOK[0m]
   [45ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [45ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [45ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [45ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in typesystem (67).             [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [45ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTemplateInheritanceMixedWithNamespaceAndForwardDeclaration()
QINFO  : TestTemplates::testTypedefOfInstantiationOfTemplateClass() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [53ms] Generated class model (0).                                  [[0;32mOK[0m]
   [53ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [54ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [54ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [54ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [54ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [54ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [54ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [54ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTypedefOfInstantiationOfTemplateClass()
QINFO  : TestTemplates::testContainerTypeIncompleteArgument() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testContainerTypeIncompleteArgument()
QINFO  : TestTemplates::testNonTypeTemplates() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testNonTypeTemplates()
QINFO  : TestTemplates::testTemplateTypeDefs(global-namespace) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeDefs(global-namespace)
QINFO  : TestTemplates::testTemplateTypeDefs(namespace-Std) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeDefs(namespace-Std)
QINFO  : TestTemplates::testTemplateTypeDefs(nested-class) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeDefs(nested-class)
QINFO  : TestTemplates::testTemplateTypeAliases() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeAliases()
PASS   : TestTemplates::cleanupTestCase()
Totals: 18 passed, 0 failed, 0 skipped, 0 blacklisted, 830ms
********* Finished testing of TestTemplates *********
```

#### entry-00033

```sh
/usr/share/apiextractor/tests/testtoposort
```

Exit: 0.

```text
********* Start testing of TestTopoSort *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestTopoSort::initTestCase()
PASS   : TestTopoSort::testTopoSort(DAG)
PASS   : TestTopoSort::testTopoSort(No edges)
PASS   : TestTopoSort::testTopoSort(Cyclic)
PASS   : TestTopoSort::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 2ms
********* Finished testing of TestTopoSort *********
```

#### entry-00034

```sh
/usr/share/apiextractor/tests/testtyperevision
```

Exit: 0.

```text
********* Start testing of TestTypeRevision *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestTypeRevision::initTestCase()
QINFO  : TestTypeRevision::testRevisionAttr() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testRevisionAttr()
QINFO  : TestTypeRevision::testVersion(none) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(none)
QINFO  : TestTypeRevision::testVersion(1.0) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(1.0)
QINFO  : TestTypeRevision::testVersion(2.0) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(2.0)
QINFO  : TestTypeRevision::testVersion(3.0) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(3.0)
PASS   : TestTypeRevision::cleanupTestCase()
Totals: 7 passed, 0 failed, 0 skipped, 0 blacklisted, 214ms
********* Finished testing of TestTypeRevision *********
```

#### entry-00035

```sh
/usr/share/apiextractor/tests/testvaluetypedefaultctortag
```

Exit: 0.

```text
********* Start testing of TestValueTypeDefaultCtorTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestValueTypeDefaultCtorTag::initTestCase()
QINFO  : TestValueTypeDefaultCtorTag::testValueTypeDefaultCtorTagArgument() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [46ms] Generated class model (2).                                  [[0;32mOK[0m]
   [46ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [47ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [47ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [47ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [47ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [47ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [47ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [47ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestValueTypeDefaultCtorTag::testValueTypeDefaultCtorTagArgument()
PASS   : TestValueTypeDefaultCtorTag::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 49ms
********* Finished testing of TestValueTypeDefaultCtorTag *********
```

#### entry-00036

```sh
/usr/share/apiextractor/tests/testvoidarg
```

Exit: 0.

```text
********* Start testing of TestVoidArg *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestVoidArg::initTestCase()
QINFO  : TestVoidArg::testVoidParsedFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestVoidArg::testVoidParsedFunction()
QINFO  : TestVoidArg::testVoidPointerParsedFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestVoidArg::testVoidPointerParsedFunction()
QINFO  : TestVoidArg::testVoidAddedFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestVoidArg::testVoidAddedFunction()
PASS   : TestVoidArg::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 142ms
********* Finished testing of TestVoidArg *********
```

#### entry-00037

```sh
/usr/share/shiboken6/tests/qtxmltosphinxtest
```

Exit: 0.

```text
********* Start testing of QtXmlToSphinxTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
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
Totals: 16 passed, 0 failed, 0 skipped, 0 blacklisted, 9ms
********* Finished testing of QtXmlToSphinxTest *********
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/two-06/python-pyside6/archive/builds/python-pyside6/x86_64-tests-on/manifest.json).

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
============================== 1 failed in 0.24s ===============================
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
============================== 1 failed in 0.15s ===============================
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestAbstractMetaClass::initTestCase()
QINFO  : TestAbstractMetaClass::testClassName() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassName()
QINFO  : TestAbstractMetaClass::testClassNameUnderNamespace() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassNameUnderNamespace()
QINFO  : TestAbstractMetaClass::testVirtualMethods() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testVirtualMethods()
QINFO  : TestAbstractMetaClass::testVirtualBase() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testVirtualBase()
QINFO  : TestAbstractMetaClass::testDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testDefaultValues()
QINFO  : TestAbstractMetaClass::testModifiedDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testModifiedDefaultValues()
QINFO  : TestAbstractMetaClass::testInnerClassOfAPolymorphicOne() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testInnerClassOfAPolymorphicOne()
QINFO  : TestAbstractMetaClass::testForwardDeclaredInnerClass() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testForwardDeclaredInnerClass()
QINFO  : TestAbstractMetaClass::testSpecialFunctions() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testSpecialFunctions()
QINFO  : TestAbstractMetaClass::testClassDefaultConstructors() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassDefaultConstructors()
QINFO  : TestAbstractMetaClass::testClassInheritedDefaultConstructors() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassInheritedDefaultConstructors()
QINFO  : TestAbstractMetaClass::testAbstractClassDefaultConstructors() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testAbstractClassDefaultConstructors()
QINFO  : TestAbstractMetaClass::testObjectTypesMustNotHaveCopyConstructors() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testObjectTypesMustNotHaveCopyConstructors()
QINFO  : TestAbstractMetaClass::testValueConstructors(implicit copy/default) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(implicit copy/default)
QINFO  : TestAbstractMetaClass::testValueConstructors(old style - private copy/default) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(old style - private copy/default)
QINFO  : TestAbstractMetaClass::testValueConstructors(deleted copy/default) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(deleted copy/default)
QINFO  : TestAbstractMetaClass::testValueConstructors(default/deleted assignment) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(default/deleted assignment)
QINFO  : TestAbstractMetaClass::testValueConstructors(default/deleted move assignment) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(default/deleted move assignment)
QINFO  : TestAbstractMetaClass::testValueConstructors(assignment from other type) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(assignment from other type)
QINFO  : TestAbstractMetaClass::testValueConstructors(param-constructor, deleted move) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(param-constructor, deleted move)
QINFO  : TestAbstractMetaClass::testIsPolymorphic() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testIsPolymorphic()
QINFO  : TestAbstractMetaClass::testClassTypedefedBaseClass() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassTypedefedBaseClass()
QINFO  : TestAbstractMetaClass::testFreeOperators(free) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testFreeOperators(free)
QINFO  : TestAbstractMetaClass::testFreeOperators(free-friend-declared) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testFreeOperators(free-friend-declared)
QINFO  : TestAbstractMetaClass::testFreeOperators(hidden friend) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testFreeOperators(hidden friend)
QINFO  : TestAbstractMetaClass::testUsingMembers() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testUsingMembers()
QINFO  : TestAbstractMetaClass::testUsingTemplateMembers(simple) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testUsingTemplateMembers(simple)
QINFO  : TestAbstractMetaClass::testUsingTemplateMembers(with-template-params) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testUsingTemplateMembers(with-template-params)
QINFO  : TestAbstractMetaClass::testGenerateFunctions() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testGenerateFunctions()
PASS   : TestAbstractMetaClass::cleanupTestCase()
Totals: 31 passed, 0 failed, 0 skipped, 0 blacklisted, 1358ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestAbstractMetaType::initTestCase()
PASS   : TestAbstractMetaType::parsing(primitive)
PASS   : TestAbstractMetaType::parsing(ref)
PASS   : TestAbstractMetaType::parsing(pointer)
PASS   : TestAbstractMetaType::parsing(const ref)
PASS   : TestAbstractMetaType::parsing(const pointer)
PASS   : TestAbstractMetaType::parsing(const pointer const)
QINFO  : TestAbstractMetaType::testConstCharPtrType() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testConstCharPtrType()
QINFO  : TestAbstractMetaType::testCharType() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testCharType()
QINFO  : TestAbstractMetaType::testTypedef() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
QWARN  : TestAbstractMetaType::testTypedef() qt.shiboken: Base class 'B' of class 'C' not found in the type system for setting up inheritance.
PASS   : TestAbstractMetaType::testTypedef()
QINFO  : TestAbstractMetaType::testTypedefWithTemplates() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testTypedefWithTemplates()
QINFO  : TestAbstractMetaType::testApiVersionSupported() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (2).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (64).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [41ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestAbstractMetaType::testApiVersionSupported()
QINFO  : TestAbstractMetaType::testApiVersionNotSupported() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testApiVersionNotSupported()
QINFO  : TestAbstractMetaType::testObjectTypeUsedAsValue() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testObjectTypeUsedAsValue()
PASS   : TestAbstractMetaType::cleanupTestCase()
Totals: 15 passed, 0 failed, 0 skipped, 0 blacklisted, 298ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestAddFunction::initTestCase()
PASS   : TestAddFunction::testParsingFuncNameAndConstness()
QINFO  : TestAddFunction::testAddFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunction()
QINFO  : TestAddFunction::testAddFunctionConstructor() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionConstructor()
QINFO  : TestAddFunction::testAddFunctionTagDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionTagDefaultValues()
QINFO  : TestAddFunction::testAddFunctionCodeSnippets() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionCodeSnippets()
QINFO  : TestAddFunction::testAddFunctionWithoutParenteses() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithoutParenteses()
QINFO  : TestAddFunction::testAddFunctionWithDefaultArgs() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithDefaultArgs()
QINFO  : TestAddFunction::testAddFunctionAtModuleLevel() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionAtModuleLevel()
QINFO  : TestAddFunction::testAddFunctionWithVarargs() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithVarargs()
QINFO  : TestAddFunction::testAddStaticFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddStaticFunction()
QINFO  : TestAddFunction::testAddGlobalFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddGlobalFunction()
QINFO  : TestAddFunction::testAddFunctionWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithApiVersion()
QINFO  : TestAddFunction::testModifyAddedFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testModifyAddedFunction()
QINFO  : TestAddFunction::testAddFunctionOnTypedef() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
QWARN  : TestAddFunction::testAddFunctionOnTypedef() qt.shiboken: template baseclass 'Foo<int>' of 'FooInt' is not known
PASS   : TestAddFunction::testAddFunctionOnTypedef()
QINFO  : TestAddFunction::testAddFunctionWithTemplateArg() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithTemplateArg()
PASS   : TestAddFunction::testAddFunctionTypeParser(empty)
PASS   : TestAddFunction::testAddFunctionTypeParser(1-arg)
PASS   : TestAddFunction::testAddFunctionTypeParser(2-args)
PASS   : TestAddFunction::testAddFunctionTypeParser(template-var_args)
PASS   : TestAddFunction::cleanupTestCase()
Totals: 21 passed, 0 failed, 0 skipped, 0 blacklisted, 583ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestArrayArgument::initTestCase()
QINFO  : TestArrayArgument::testArrayArgumentWithSizeDefinedByInteger() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (1).                                  [[0;32mOK[0m]
   [42ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [42ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [42ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [42ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArrayArgumentWithSizeDefinedByInteger()
QINFO  : TestArrayArgument::testArraySignature() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [45ms] Generated class model (1).                                  [[0;32mOK[0m]
   [45ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [45ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [46ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [46ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [46ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [46ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [46ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [46ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArraySignature()
QINFO  : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValue() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [44ms] Generated class model (1).                                  [[0;32mOK[0m]
   [44ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [44ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [44ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [44ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [44ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValue()
QINFO  : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValueFromGlobalEnum() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [37ms] Generated class model (1).                                  [[0;32mOK[0m]
   [37ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [37ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [37ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [37ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [37ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [37ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [37ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [37ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValueFromGlobalEnum()
PASS   : TestArrayArgument::cleanupTestCase()
Totals: 6 passed, 0 failed, 0 skipped, 0 blacklisted, 174ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestClangParser::initTestCase()
PASS   : TestClangParser::testClangTypeParsing(list)
PASS   : TestClangParser::testClangTypeParsing(mapData)
PASS   : TestClangParser::testClangTypeParsing(fail)
QINFO  : TestClangParser::testFunctionPointers() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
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
Totals: 14 passed, 0 failed, 0 skipped, 0 blacklisted, 50ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestCodeInjections::initTestCase()
QWARN  : TestCodeInjections::testReadFile(utf8) Detected locale "C" with character encoding "ANSI_X3.4-1968", which is not UTF-8.
Qt depends on a UTF-8 locale, but has failed to switch to one.
If this causes problems, reconfigure your locale. See the locale(1) manual
for more information.
QWARN  : TestCodeInjections::testReadFile(utf8) qt.shiboken: Specifying conversion rules by "file" is deprecated.
QINFO  : TestCodeInjections::testReadFile(utf8) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
QWARN  : TestCodeInjections::testReadFile(utf8) qt.shiboken: type 'A::B' is specified in typesystem, but not defined. This could potentially lead to compilation errors.
PASS   : TestCodeInjections::testReadFile(utf8)
QWARN  : TestCodeInjections::testReadFile(snippet) qt.shiboken: Specifying conversion rules by "file" is deprecated.
QINFO  : TestCodeInjections::testReadFile(snippet) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
QWARN  : TestCodeInjections::testReadFile(snippet) qt.shiboken: type 'A::B' is specified in typesystem, but not defined. This could potentially lead to compilation errors.
PASS   : TestCodeInjections::testReadFile(snippet)
QINFO  : TestCodeInjections::testInjectWithValidApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestCodeInjections::testInjectWithValidApiVersion()
QINFO  : TestCodeInjections::testInjectWithInvalidApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestCodeInjections::testInjectWithInvalidApiVersion()
PASS   : TestCodeInjections::testTextStream()
PASS   : TestCodeInjections::testTextStreamRst()
PASS   : TestCodeInjections::cleanupTestCase()
Totals: 8 passed, 0 failed, 0 skipped, 0 blacklisted, 176ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestContainer::initTestCase()
QINFO  : TestContainer::testContainerType() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestContainer::testContainerType()
QINFO  : TestContainer::testListOfValueType() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestContainer::testListOfValueType()
PASS   : TestContainer::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 96ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestConversionOperator::initTestCase()
QINFO  : TestConversionOperator::testConversionOperator() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperator()
QINFO  : TestConversionOperator::testConversionOperatorOfDiscardedClass() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperatorOfDiscardedClass()
QINFO  : TestConversionOperator::testRemovedConversionOperator() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testRemovedConversionOperator()
QINFO  : TestConversionOperator::testConversionOperatorReturningReference() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperatorReturningReference()
QINFO  : TestConversionOperator::testConversionOperatorReturningConstReference() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperatorReturningConstReference()
PASS   : TestConversionOperator::cleanupTestCase()
Totals: 7 passed, 0 failed, 0 skipped, 0 blacklisted, 228ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestConversionRuleTag::initTestCase()
QWARN  : TestConversionRuleTag::testConversionRuleTagWithFile() qt.shiboken: Specifying conversion rules by "file" is deprecated.
QINFO  : TestConversionRuleTag::testConversionRuleTagWithFile() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagWithFile()
QINFO  : TestConversionRuleTag::testConversionRuleTagReplace() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagReplace()
QINFO  : TestConversionRuleTag::testConversionRuleTagAdd() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagAdd()
QINFO  : TestConversionRuleTag::testConversionRuleTagWithInsertTemplate() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagWithInsertTemplate()
PASS   : TestConversionRuleTag::cleanupTestCase()
Totals: 6 passed, 0 failed, 0 skipped, 0 blacklisted, 171ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestCtorInformation::initTestCase()
QINFO  : TestCtorInformation::testCtorIsPrivate() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestCtorInformation::testCtorIsPrivate()
QINFO  : TestCtorInformation::testHasNonPrivateCtor() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestCtorInformation::testHasNonPrivateCtor()
PASS   : TestCtorInformation::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 93ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestDropTypeEntries::initTestCase()
QINFO  : TestDropTypeEntries::testDropEntries() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [45ms] Generated class model (4).                                  [[0;32mOK[0m]
QWARN  : TestDropTypeEntries::testDropEntries() qt.shiboken: /tmp/st_GDIlcw_main.cpp:11:	Enum 'EnumB' does not have a type entry (type systems: Foo)
   [45ms] Generated enum model (2).                                   [[0;32mOK[0m]
QWARN  : TestDropTypeEntries::testDropEntries() qt.shiboken: /tmp/st_GDIlcw_main.cpp:7:	namespace 'NamespaceA::InnerNamespaceA' does not have a type entry (type systems: Foo)
QWARN  : TestDropTypeEntries::testDropEntries() qt.shiboken: /tmp/st_GDIlcw_main.cpp:9:	namespace 'NamespaceB' does not have a type entry (type systems: Foo)
   [45ms] Generated namespace model (2).                              [[0;32mOK[0m]
   [45ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [45ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in typesystem (66).             [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [45ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDropEntries()
QINFO  : TestDropTypeEntries::testDontDropEntries() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (4).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (2).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (2).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (74).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [41ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDontDropEntries()
QINFO  : TestDropTypeEntries::testDropEntryWithChildTags() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (1).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (60).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [41ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDropEntryWithChildTags()
QINFO  : TestDropTypeEntries::testDontDropEntryWithChildTags() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (1).                                  [[0;32mOK[0m]
   [43ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [43ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [43ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [43ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [43ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestDropTypeEntries::testDontDropEntryWithChildTags()
PASS   : TestDropTypeEntries::testConditionalParsing(no-keywords)
PASS   : TestDropTypeEntries::testConditionalParsing(skip-nested-condition)
PASS   : TestDropTypeEntries::testConditionalParsing(both/check-not)
PASS   : TestDropTypeEntries::testEntityParsing()
PASS   : TestDropTypeEntries::cleanupTestCase()
Totals: 10 passed, 0 failed, 0 skipped, 0 blacklisted, 175ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestDtorInformation::initTestCase()
QINFO  : TestDtorInformation::testDtorIsPrivate() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorIsPrivate()
QINFO  : TestDtorInformation::testDtorIsProtected() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorIsProtected()
QINFO  : TestDtorInformation::testDtorIsVirtual() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorIsVirtual()
QINFO  : TestDtorInformation::testDtorFromBaseIsVirtual() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorFromBaseIsVirtual()
QINFO  : TestDtorInformation::testClassWithVirtualDtorIsPolymorphic() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testClassWithVirtualDtorIsPolymorphic()
PASS   : TestDtorInformation::cleanupTestCase()
Totals: 7 passed, 0 failed, 0 skipped, 0 blacklisted, 220ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestEnum::initTestCase()
QINFO  : TestEnum::testEnumCppSignature() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestEnum::testEnumCppSignature()
QINFO  : TestEnum::testEnumWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
QWARN  : TestEnum::testEnumWithApiVersion() qt.shiboken: /tmp/st_MHXkUz_main.cpp:3:	Enum 'A::ClassEnum2' (class: A) does not have a type entry (type systems: Foo)
PASS   : TestEnum::testEnumWithApiVersion()
QINFO  : TestEnum::testAnonymousEnum() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (1).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (70).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestEnum::testAnonymousEnum()
QINFO  : TestEnum::testGlobalEnums() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (0).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (2).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
… 33 output lines omitted here; the complete original log is linked below …
   [44ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in typesystem (67).             [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [45ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestEnum::testPrivateEnum()
QINFO  : TestEnum::testTypedefEnum() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [40ms] Generated class model (0).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [41ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestEnum::testTypedefEnum()
QINFO  : TestEnum::testEnumDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [39ms] Generated class model (0).                                  [[0;32mOK[0m]
   [39ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [39ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [39ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [39ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in typesystem (72).             [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [40ms] Wrote log files.                                            [[0;32mOK[0m]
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
Totals: 28 passed, 0 failed, 0 skipped, 0 blacklisted, 394ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestExtraInclude::initTestCase()
QINFO  : TestExtraInclude::testClassExtraInclude() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (1).                                  [[0;32mOK[0m]
   [43ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [43ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [43ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [43ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [44ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestExtraInclude::testClassExtraInclude()
QINFO  : TestExtraInclude::testGlobalExtraIncludes() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [44ms] Generated class model (1).                                  [[0;32mOK[0m]
   [44ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [44ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [44ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [44ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [44ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestExtraInclude::testGlobalExtraIncludes()
PASS   : TestExtraInclude::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 90ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestFunctionTag::initTestCase()
QINFO  : TestFunctionTag::testFunctionTagForSpecificSignature() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [47ms] Generated class model (0).                                  [[0;32mOK[0m]
   [47ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [47ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [47ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [48ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [48ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [48ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [48ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [48ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestFunctionTag::testFunctionTagForSpecificSignature()
QINFO  : TestFunctionTag::testFunctionTagForAllSignatures() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (0).                                  [[0;32mOK[0m]
   [42ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [42ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [42ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [42ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestFunctionTag::testFunctionTagForAllSignatures()
QINFO  : TestFunctionTag::testRenameGlobalFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [39ms] Generated class model (0).                                  [[0;32mOK[0m]
   [39ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [39ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [39ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [39ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [39ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestFunctionTag::testRenameGlobalFunction()
PASS   : TestFunctionTag::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 132ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestImplicitConversions::initTestCase()
QINFO  : TestImplicitConversions::testWithPrivateCtors() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithPrivateCtors()
QINFO  : TestImplicitConversions::testWithModifiedVisibility() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithModifiedVisibility()
QINFO  : TestImplicitConversions::testWithAddedCtor() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithAddedCtor()
QINFO  : TestImplicitConversions::testWithExternalConversionOperator() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithExternalConversionOperator()
PASS   : TestImplicitConversions::cleanupTestCase()
Totals: 6 passed, 0 failed, 0 skipped, 0 blacklisted, 177ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestInsertTemplate::initTestCase()
QINFO  : TestInsertTemplate::testInsertTemplateOnClassInjectCode() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [45ms] Generated class model (1).                                  [[0;32mOK[0m]
   [45ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [45ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [45ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [45ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [45ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestInsertTemplate::testInsertTemplateOnClassInjectCode()
QINFO  : TestInsertTemplate::testInsertTemplateOnModuleInjectCode() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [45ms] Generated class model (0).                                  [[0;32mOK[0m]
   [45ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [45ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [45ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [45ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in typesystem (60).             [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [45ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestInsertTemplate::testInsertTemplateOnModuleInjectCode()
PASS   : TestInsertTemplate::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 92ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestModifyDocumentation::initTestCase()
QINFO  : TestModifyDocumentation::testModifyDocumentation() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestModifyDocumentation::testModifyDocumentation()
QINFO  : TestModifyDocumentation::testInjectAddedFunctionDocumentation() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestModifyDocumentation::testInjectAddedFunctionDocumentation()
PASS   : TestModifyDocumentation::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 104ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestModifyFunction::initTestCase()
QINFO  : TestModifyFunction::testOwnershipTransfer() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [44ms] Generated class model (2).                                  [[0;32mOK[0m]
   [44ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [44ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [44ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [44ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [45ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testOwnershipTransfer()
QINFO  : TestModifyFunction::testWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [40ms] Generated class model (2).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [41ms] Wrote log files.                                            [[0;32mOK[0m]
… 91 output lines omitted here; the complete original log is linked below …
   [41ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(typesystem-on)
QINFO  : TestModifyFunction::testScopedModifications(class-on) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (2).                                  [[0;32mOK[0m]
   [41ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [41ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [41ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [41ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [41ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(class-on)
QINFO  : TestModifyFunction::testScopedModifications(baseclass-on) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (2).                                  [[0;32mOK[0m]
   [43ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [43ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [43ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [43ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [43ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(baseclass-on)
QINFO  : TestModifyFunction::testScopedModifications(override-class-on) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [37ms] Generated class model (2).                                  [[0;32mOK[0m]
   [37ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [37ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [37ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [37ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [37ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [37ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [37ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [37ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestModifyFunction::testScopedModifications(override-class-on)
PASS   : TestModifyFunction::testSnakeCaseRenaming(s1)
PASS   : TestModifyFunction::testSnakeCaseRenaming(s2)
PASS   : TestModifyFunction::testSnakeCaseRenaming(consecutive-uppercase)
PASS   : TestModifyFunction::cleanupTestCase()
Totals: 19 passed, 0 failed, 0 skipped, 0 blacklisted, 598ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestMultipleInheritance::initTestCase()
QINFO  : TestMultipleInheritance::testVirtualClass() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestMultipleInheritance::testVirtualClass()
PASS   : TestMultipleInheritance::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 50ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : NamespaceTest::initTestCase()
QINFO  : NamespaceTest::testNamespaceMembers() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [51ms] Generated class model (0).                                  [[0;32mOK[0m]
   [51ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [51ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [51ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [51ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [51ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [51ms] Checked for inconsistencies in typesystem (64).             [[0;32mOK[0m]
   [51ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [51ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : NamespaceTest::testNamespaceMembers()
QINFO  : NamespaceTest::testNamespaceInnerClassMembers() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [40ms] Generated class model (0).                                  [[0;32mOK[0m]
   [40ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [40ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [40ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [40ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [40ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [40ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [40ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [40ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : NamespaceTest::testNamespaceInnerClassMembers()
PASS   : NamespaceTest::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 94ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestNestedTypes::initTestCase()
QINFO  : TestNestedTypes::testNestedTypesModifications() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [44ms] Generated class model (0).                                  [[0;32mOK[0m]
   [44ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [44ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [44ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [44ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [44ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNestedTypes::testNestedTypesModifications()
QINFO  : TestNestedTypes::testDuplicationOfNestedTypes() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [52ms] Generated class model (0).                                  [[0;32mOK[0m]
   [52ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [53ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [53ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [53ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [53ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [53ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [53ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [53ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNestedTypes::testDuplicationOfNestedTypes()
PASS   : TestNestedTypes::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 100ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestNumericalTypedef::initTestCase()
QINFO  : TestNumericalTypedef::testNumericalTypedef() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [47ms] Generated class model (0).                                  [[0;32mOK[0m]
   [47ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [47ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [47ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [47ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [47ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [47ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [47ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [47ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNumericalTypedef::testNumericalTypedef()
QINFO  : TestNumericalTypedef::testUnsignedNumericalTypedef() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (0).                                  [[0;32mOK[0m]
   [42ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [42ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [42ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [42ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in typesystem (63).             [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestNumericalTypedef::testUnsignedNumericalTypedef()
PASS   : TestNumericalTypedef::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 92ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestPrimitiveTypeTag::initTestCase()
QINFO  : TestPrimitiveTypeTag::testPrimitiveTypeDefaultConstructor() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [44ms] Generated class model (2).                                  [[0;32mOK[0m]
   [44ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [44ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [44ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [44ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [44ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [44ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestPrimitiveTypeTag::testPrimitiveTypeDefaultConstructor()
PASS   : TestPrimitiveTypeTag::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 46ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRefCountTag::initTestCase()
QINFO  : TestRefCountTag::testReferenceCountTag() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [46ms] Generated class model (2).                                  [[0;32mOK[0m]
   [46ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [46ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [46ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [46ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [46ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [46ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [46ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [46ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRefCountTag::testReferenceCountTag()
QINFO  : TestRefCountTag::testWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [39ms] Generated class model (2).                                  [[0;32mOK[0m]
   [39ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [39ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [39ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [39ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [39ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [40ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRefCountTag::testWithApiVersion()
PASS   : TestRefCountTag::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 88ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestReferenceToPointer::initTestCase()
QINFO  : TestReferenceToPointer::testReferenceToPointerArgument() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [53ms] Generated class model (2).                                  [[0;32mOK[0m]
   [54ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [54ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [54ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [54ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [54ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [54ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [54ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [54ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReferenceToPointer::testReferenceToPointerArgument()
PASS   : TestReferenceToPointer::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 56ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRemoveField::initTestCase()
QINFO  : TestRemoveField::testRemoveField() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (1).                                  [[0;32mOK[0m]
   [42ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [42ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [42ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [42ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRemoveField::testRemoveField()
QINFO  : TestRemoveField::testConstExprField() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (1).                                  [[0;32mOK[0m]
   [42ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [42ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [42ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [42ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRemoveField::testConstExprField()
PASS   : TestRemoveField::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 86ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRemoveImplConv::initTestCase()
QINFO  : TestRemoveImplConv::testRemoveImplConv() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestRemoveImplConv::testRemoveImplConv()
PASS   : TestRemoveImplConv::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 45ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestRemoveOperatorMethod::initTestCase()
QINFO  : TestRemoveOperatorMethod::testRemoveOperatorMethod() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [64ms] Generated class model (6).                                  [[0;32mOK[0m]
   [64ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [64ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [64ms] Resolved typedefs (83).                                     [[0;32mOK[0m]
   [64ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [64ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [64ms] Checked for inconsistencies in typesystem (145).            [[0;32mOK[0m]
   [64ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [64ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestRemoveOperatorMethod::testRemoveOperatorMethod()
PASS   : TestRemoveOperatorMethod::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 66ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestResolveType::initTestCase()
QINFO  : TestResolveType::testResolveReturnTypeFromParentScope() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [45ms] Generated class model (0).                                  [[0;32mOK[0m]
   [45ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [45ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [45ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [45ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in typesystem (64).             [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [46ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestResolveType::testResolveReturnTypeFromParentScope()
QINFO  : TestResolveType::testFixDefaultArguments() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
  [568ms] Generated class model (10).                                 [[0;32mOK[0m]
  [569ms] Generated enum model (0).                                   [[0;32mOK[0m]
  [569ms] Generated namespace model (1).                              [[0;32mOK[0m]
  [569ms] Resolved typedefs (113).                                    [[0;32mOK[0m]
  [569ms] Fixed class inheritance.                                    [[0;32mOK[0m]
  [569ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
  [569ms] Checked for inconsistencies in typesystem (172).            [[0;32mOK[0m]
  [569ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
  [569ms] Wrote log files.                                            [[0;32mOK[0m]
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
QINFO  : TestResolveType::testCppTypes() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (3).                                  [[0;32mOK[0m]
   [42ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [42ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [42ms] Resolved typedefs (83).                                     [[0;32mOK[0m]
   [42ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in typesystem (142).            [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [43ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestResolveType::testCppTypes()
PASS   : TestResolveType::cleanupTestCase()
Totals: 21 passed, 0 failed, 0 skipped, 0 blacklisted, 662ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestReverseOperators::initTestCase()
QINFO  : TestReverseOperators::testReverseSum() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (1).                                  [[0;32mOK[0m]
   [42ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [42ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [42ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [42ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [42ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [42ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReverseOperators::testReverseSum()
QINFO  : TestReverseOperators::testReverseSumWithAmbiguity() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (2).                                  [[0;32mOK[0m]
   [43ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [43ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [43ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [43ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [43ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReverseOperators::testReverseSumWithAmbiguity()
QINFO  : TestReverseOperators::testSpaceshipOperator() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (1).                                  [[0;32mOK[0m]
   [43ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [43ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [43ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [43ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in typesystem (61).             [[0;32mOK[0m]
   [43ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [44ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestReverseOperators::testSpaceshipOperator()
PASS   : TestReverseOperators::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 133ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestTemplates::initTestCase()
QINFO  : TestTemplates::testTemplateOnContainers() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [51ms] Generated class model (2).                                  [[0;32mOK[0m]
   [51ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [52ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [52ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [52ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [52ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [52ms] Checked for inconsistencies in typesystem (68).             [[0;32mOK[0m]
   [52ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [52ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTemplateOnContainers()
QWARN  : TestTemplates::testTemplateWithNamespace() qt.shiboken: Duplicate type entry: 'Url'
QINFO  : TestTemplates::testTemplateWithNamespace() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [49ms] Generated class model (2).                                  [[0;32mOK[0m]
   [49ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [49ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [49ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [49ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [49ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [49ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [49ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
… 57 output lines omitted here; the complete original log is linked below …
QINFO  : TestTemplates::testTemplateInheritanceMixedWithForwardDeclaration() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [58ms] Generated class model (2).                                  [[0;32mOK[0m]
   [58ms] Generated enum model (1).                                   [[0;32mOK[0m]
   [58ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [58ms] Resolved typedefs (1).                                      [[0;32mOK[0m]
   [58ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [58ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [58ms] Checked for inconsistencies in typesystem (66).             [[0;32mOK[0m]
   [58ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [58ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTemplateInheritanceMixedWithForwardDeclaration()
QINFO  : TestTemplates::testTemplateInheritanceMixedWithNamespaceAndForwardDeclaration() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [45ms] Generated class model (0).                                  [[0;32mOK[0m]
   [45ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [45ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [45ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [45ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in typesystem (67).             [[0;32mOK[0m]
   [45ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [45ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTemplateInheritanceMixedWithNamespaceAndForwardDeclaration()
QINFO  : TestTemplates::testTypedefOfInstantiationOfTemplateClass() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [53ms] Generated class model (0).                                  [[0;32mOK[0m]
   [53ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [54ms] Generated namespace model (1).                              [[0;32mOK[0m]
   [54ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [54ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [54ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [54ms] Checked for inconsistencies in typesystem (65).             [[0;32mOK[0m]
   [54ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [54ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestTemplates::testTypedefOfInstantiationOfTemplateClass()
QINFO  : TestTemplates::testContainerTypeIncompleteArgument() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testContainerTypeIncompleteArgument()
QINFO  : TestTemplates::testNonTypeTemplates() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testNonTypeTemplates()
QINFO  : TestTemplates::testTemplateTypeDefs(global-namespace) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeDefs(global-namespace)
QINFO  : TestTemplates::testTemplateTypeDefs(namespace-Std) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeDefs(namespace-Std)
QINFO  : TestTemplates::testTemplateTypeDefs(nested-class) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeDefs(nested-class)
QINFO  : TestTemplates::testTemplateTypeAliases() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeAliases()
PASS   : TestTemplates::cleanupTestCase()
Totals: 18 passed, 0 failed, 0 skipped, 0 blacklisted, 830ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestTopoSort::initTestCase()
PASS   : TestTopoSort::testTopoSort(DAG)
PASS   : TestTopoSort::testTopoSort(No edges)
PASS   : TestTopoSort::testTopoSort(Cyclic)
PASS   : TestTopoSort::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 2ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestTypeRevision::initTestCase()
QINFO  : TestTypeRevision::testRevisionAttr() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testRevisionAttr()
QINFO  : TestTypeRevision::testVersion(none) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(none)
QINFO  : TestTypeRevision::testVersion(1.0) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(1.0)
QINFO  : TestTypeRevision::testVersion(2.0) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(2.0)
QINFO  : TestTypeRevision::testVersion(3.0) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(3.0)
PASS   : TestTypeRevision::cleanupTestCase()
Totals: 7 passed, 0 failed, 0 skipped, 0 blacklisted, 214ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestValueTypeDefaultCtorTag::initTestCase()
QINFO  : TestValueTypeDefaultCtorTag::testValueTypeDefaultCtorTagArgument() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [46ms] Generated class model (2).                                  [[0;32mOK[0m]
   [46ms] Generated enum model (0).                                   [[0;32mOK[0m]
   [47ms] Generated namespace model (0).                              [[0;32mOK[0m]
   [47ms] Resolved typedefs (0).                                      [[0;32mOK[0m]
   [47ms] Fixed class inheritance.                                    [[0;32mOK[0m]
   [47ms] Checked for inconsistencies in class model.                 [[0;32mOK[0m]
   [47ms] Checked for inconsistencies in typesystem (62).             [[0;32mOK[0m]
   [47ms] Checked for inconsistencies in function modifications.      [[0;32mOK[0m]
   [47ms] Wrote log files.                                            [[0;32mOK[0m]
PASS   : TestValueTypeDefaultCtorTag::testValueTypeDefaultCtorTagArgument()
PASS   : TestValueTypeDefaultCtorTag::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 49ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestVoidArg::initTestCase()
QINFO  : TestVoidArg::testVoidParsedFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestVoidArg::testVoidParsedFunction()
QINFO  : TestVoidArg::testVoidPointerParsedFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestVoidArg::testVoidPointerParsedFunction()
QINFO  : TestVoidArg::testVoidAddedFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestVoidArg::testVoidAddedFunction()
PASS   : TestVoidArg::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 142ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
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
Totals: 16 passed, 0 failed, 0 skipped, 0 blacklisted, 9ms
********* Finished testing of QtXmlToSphinxTest *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

## Original source converter comparison

The pristine 6.12.0 converter and its original test reproduce the ast.NameConstant failure under Python 3.15.2. The unmodified SPEC installs this converter/test unconditionally, and its stock patches/preparation do not alter these files. The official stock x86_64 RPM build succeeds; that is separate from this installed-tool failure.

```sh
python3 -m pytest -vv -o cache_dir=/tmp/pytest-cache /bundle/pyside-pristine/qtpy2cpp_lib/tests/test_qtpy2cpp.py
```

Exit: 1.

```text
E                 + // module 'ast' has no attribute 'NameConstant'
+// module 'ast' has no attribute 'NameConstant'
/bundle/pyside-pristine/qtpy2cpp_lib/visitor.py:85: UserWarning: /bundle/pyside-pristine/qtpy2cpp_lib/tests/baseline/basic_test.py:-1: Error "module 'ast' has no attribute 'NameConstant'"
  + // module 'ast' has no attribute 'NameConstant'
============================== 1 failed in 0.18s ===============================
```

[Actual control runner](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/original-spec-controls-13/collected/stock-controls-13/results/python-pyside6/executed-control.py) · [Complete pytest output](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/original-spec-controls-13/collected/stock-controls-13/results/python-pyside6/original-qtpy2cpp-entry.log.gz) · [Control configuration/results and hashes](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/original-spec-controls-13/collected/stock-controls-13/results/python-pyside6/result.json) · [Pristine converter and test files](https://github.com/berial23/openRuyi/blob/5b20157b6c7c1c10057587fa58de015986274bf7/artifacts/mariadb-pyside6-validation/resumes/mariadb-pyside-pr-14/pristine-pyside-converter.tar.gz)

