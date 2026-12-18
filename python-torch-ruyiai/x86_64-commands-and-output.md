# python-torch-ruyiai — x86_64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 120 | 120 | 0 |
| Passed with upstream skips | 2 | 2 | 0 |
| Failed | 1 | 1 | 0 |
| Timed out | 1 | 1 | 0 |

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install '/bundle/rpms/python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-4.1.nor.it20261201off.x86_64.rpm'
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |   3.5 MiB/s |  23.8 MiB |  00m07s
Repositories loaded.
Package                   Arch   Version                                               Repository        Size
Installing:
 python-torch-ruyiai      x86_64 0:2.15.0~a0+git20260921.6d667e1-4.1.nor.it20261201off @commandline 300.5 MiB
Installing dependencies:
 abseil-cpp               x86_64 0:20260817.0-15.3.or                                  Base           2.7 MiB
 cpuinfo-devel            x86_64 0:0+git20260202.877328f-4.36.or                       Base         111.7 KiB
 libedit                  x86_64 0:20250104.3.1-4.97.or                                Base         249.5 KiB
 libomp                   x86_64 0:23-26.3.or                                          Base         130.0   B
 libomp23                 x86_64 0:23.1.7-12.3.or                                      Base           1.3 MiB
 libpkgconf8              x86_64 0:3.0.11-9.2.or                                       Base         114.6 KiB
 libyaml                  x86_64 0:0.2.5-6.3.or                                        Base         134.1 KiB
 llvm23-libs              x86_64 0:23.1.7-12.3.or                                      Base         136.4 MiB
 numactl                  x86_64 0:2.0.19-4.29.or                                      Base         222.9 KiB
 onnx                     x86_64 0:1.20.1-5.4.or                                       Base           3.8 MiB
 openblas                 x86_64 0:0.3.31-12.11.or                                     Base          71.2 MiB
 pkgconf                  x86_64 0:3.0.11-9.2.or                                       Base         235.2 KiB
 pkgconf-m4               noarch 0:3.0.11-9.2.or                                       Base          14.3 KiB
 pkgconf-pkg-config       x86_64 0:3.0.11-9.2.or                                       Base           1.3 KiB
 protobuf                 x86_64 0:36.2-12.3.or                                        Base           7.7 MiB
 python-dill              noarch 0:0.4.1-3.30.or                                       Base         836.6 KiB
 python-filelock          noarch 0:3.29.0-5.28.or                                      Base         305.3 KiB
… 30 output lines omitted here; the complete original log is linked below …
[15/27] sleef-0:3.9.0-2.43.or.x86_64    100% |   5.3 MiB/s | 958.1 KiB |  00m00s
[16/27] pkgconf-pkg-config-0:3.0.11-9.2 100% | 168.3 KiB/s |   9.1 KiB |  00m00s
[17/27] libomp23-0:23.1.7-12.3.or.x86_6 100% |   4.9 MiB/s | 526.3 KiB |  00m00s
[18/27] python-markupsafe-0:3.0.2-5.114 100% | 532.7 KiB/s |  32.0 KiB |  00m00s
[19/27] libyaml-0:0.2.5-6.3.or.x86_64   100% |   1.3 MiB/s |  65.7 KiB |  00m00s
[20/27] python-mpmath-0:1.3.0-4.32.or.n 100% |   6.5 MiB/s |   1.2 MiB |  00m00s
[21/27] pkgconf-0:3.0.11-9.2.or.x86_64  100% |   1.8 MiB/s | 105.1 KiB |  00m00s
[22/27] pkgconf-m4-0:3.0.11-9.2.or.noar 100% | 278.5 KiB/s |  14.2 KiB |  00m00s
[23/27] python-sympy-0:1.14.0-4.31.or.n 100% |  12.2 MiB/s |  17.9 MiB |  00m01s
[24/27] libpkgconf8-0:3.0.11-9.2.or.x86 100% |   1.4 MiB/s |  60.2 KiB |  00m00s
[25/27] libedit-0:20250104.3.1-4.97.or. 100% |   2.6 MiB/s | 120.7 KiB |  00m00s
[26/27] python-networkx-0:3.6.1-3.39.or 100% |   1.7 MiB/s |   4.1 MiB |  00m02s
[27/27] llvm23-libs-0:23.1.7-12.3.or.x8 100% |   5.7 MiB/s |  44.0 MiB |  00m08s
--------------------------------------------------------------------------------
[27/27] Total                           100% |   9.4 MiB/s |  92.5 MiB |  00m10s
Running transaction
[ 1/30] Verify package files            100% |  39.0   B/s |  28.0   B |  00m01s
[ 2/30] Prepare transaction             100% | 261.0   B/s |  28.0   B |  00m00s
[ 3/30] Installing abseil-cpp-0:2026081 100% |  32.0 MiB/s |   2.7 MiB |  00m00s
[ 4/30] Installing protobuf-0:36.2-12.3 100% |  63.8 MiB/s |   7.7 MiB |  00m00s
[ 5/30] Installing onnx-0:1.20.1-5.4.or 100% |  64.2 MiB/s |   3.8 MiB |  00m00s
[ 6/30] Installing libedit-0:20250104.3 100% |  12.3 MiB/s | 251.0 KiB |  00m00s
[ 7/30] Installing llvm23-libs-0:23.1.7 100% | 104.6 MiB/s | 136.4 MiB |  00m01s
[ 8/30] Installing libomp23-0:23.1.7-12 100% |  72.3 MiB/s |   1.3 MiB |  00m00s
[ 9/30] Installing libomp-0:23-26.3.or. 100% | 108.1 KiB/s | 664.0   B |  00m00s
[10/30] Installing libpkgconf8-0:3.0.11 100% |  12.6 MiB/s | 115.8 KiB |  00m00s
[11/30] Installing pkgconf-0:3.0.11-9.2 100% |  18.0 MiB/s | 239.7 KiB |  00m00s
[12/30] Installing pkgconf-m4-0:3.0.11- 100% |   1.8 MiB/s |  15.1 KiB |  00m00s
[13/30] Installing pkgconf-pkg-config-0 100% | 243.9 KiB/s |   2.2 KiB |  00m00s
[14/30] Installing cpuinfo-devel-0:0+gi 100% |  12.3 MiB/s | 113.2 KiB |  00m00s
[15/30] Installing python-mpmath-0:1.3. 100% |  46.4 MiB/s |   4.5 MiB |  00m00s
[16/30] Installing python-sympy-0:1.14. 100% |  55.4 MiB/s |  70.1 MiB |  00m01s
[17/30] Installing libyaml-0:0.2.5-6.3. 100% |   9.4 MiB/s | 134.9 KiB |  00m00s
[18/30] Installing python-pyyaml-0:6.0. 100% |  32.0 MiB/s | 786.4 KiB |  00m00s
[19/30] Installing python-markupsafe-0: 100% |   4.4 MiB/s |  72.7 KiB |  00m00s
[20/30] Installing python-jinja2-0:3.1. 100% |  39.4 MiB/s |   1.3 MiB |  00m00s
[21/30] Installing sleef-0:3.9.0-2.43.o 100% |  72.9 MiB/s |   2.1 MiB |  00m00s
[22/30] Installing python-typing-extens 100% |  29.3 MiB/s | 390.6 KiB |  00m00s
[23/30] Installing python-setuptools-0: 100% |  38.4 MiB/s |   6.4 MiB |  00m00s
[24/30] Installing python-networkx-0:3. 100% |  43.2 MiB/s |  15.2 MiB |  00m00s
[25/30] Installing python-fsspec-0:2026 100% |  30.0 MiB/s |   1.7 MiB |  00m00s
[26/30] Installing python-filelock-0:3. 100% |  16.1 MiB/s | 312.5 KiB |  00m00s
[27/30] Installing python-dill-0:0.4.1- 100% |  21.4 MiB/s | 856.1 KiB |  00m00s
[28/30] Installing openblas-0:0.3.31-12 100% | 160.6 MiB/s |  71.2 MiB |  00m00s
[29/30] Installing numactl-0:2.0.19-4.2 100% |   6.7 MiB/s | 227.3 KiB |  00m00s
[30/30] Installing python-torch-ruyiai- 100% | 104.2 MiB/s | 301.7 MiB |  00m03s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-torch-ruyiai
```

Exit: 0.

```text
python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-4.1.nor.it20261201off.x86_64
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
onnx 0:1.20.1-5.4.or.x86_64
p11-kit 0:0.26.5-10.81.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
python-sympy 0:1.14.0-4.31.or.noarch
python-networkx 0:3.6.1-3.39.or.noarch
glib 0:2.90.2-19.4.or.x86_64
libblkid 0:2.42.4-17.11.or.x86_64
pkgconf-pkg-config 0:3.0.11-9.2.or.x86_64
libmount 0:2.42.4-17.11.or.x86_64
libpkgconf8 0:3.0.11-9.2.or.x86_64
gnutls-libs 0:3.8.13-11.57.or.x86_64
tzdata 0:2026f-10.3.or.x86_64
coreutils 0:9.11-13.81.or.x86_64
jitterentropy 0:3.6.3-3.107.or.x86_64
pinentry 0:1.3.2-5.18.or.x86_64
libgomp 0:16.2.0-16.23.or.x86_64
protobuf 0:36.2-12.3.or.x86_64
lz4 0:1.10.0-8.77.or.x86_64
nghttp2 0:1.69.0-8.76.or.x86_64
findutils 0:4.10.0-3.108.or.x86_64
… 37 output lines omitted here; the complete original log is linked below …
python-setuptools 0:83.0.0-13.1.or.noarch
npth 0:1.8-5.3.or.x86_64
popt 0:1.19-5.3.or.x86_64
rpm 0:6.1.0-24.2.or.x86_64
rpm-config-openruyi 0:20251216-43.1.or.noarch
python3-libs 0:3.15.2-18.10.or.x86_64
mpdecimal 0:4.0.1-5.3.or.x86_64
pkgconf 0:3.0.11-9.2.or.x86_64
dnf5 0:5.4.9.0-15.1.or.x86_64
libomp 0:23-26.3.or.x86_64
python3 0:3.15.2-18.10.or.x86_64
libomp23 0:23.1.7-12.3.or.x86_64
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
cpuinfo-devel 0:0+git20260202.877328f-4.36.or.x86_64
libyaml 0:0.2.5-6.3.or.x86_64
libtasn1 0:4.21.0-6.87.or.x86_64
python-torch-ruyiai 0:2.15.0~a0+git20260921.6d667e1-4.1.nor.it20261201off.x86_64
```

#### smoke-0

```sh
python3 -c 'import torch; torch.set_num_threads(2); x=torch.tensor([[1.,2.],[3.,4.]]); y=x@x; assert torch.equal(y,torch.tensor([[7.,10.],[15.,22.]])); print(torch.__version__); print(y)'
```

Exit: 0.

```text
/usr/lib64/python3.15/site-packages/torch/_subclasses/functional_tensor.py:377: UserWarning: Failed to initialize NumPy: No module named 'numpy' (Triggered internally at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/torch/csrc/utils/tensor_numpy.cpp:82.)
  cpu = _conversion_method_template(device=torch.device("cpu"))
2.15.0a0+git6d667e1
tensor([[ 7., 10.],
        [15., 22.]])
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/python-torch-ruyiai/x86_64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install '/bundle/rpms/python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-4.1.nor.it20261201on.x86_64.rpm'
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |   1.2 MiB/s |  23.8 MiB |  00m21s
Repositories loaded.
Package                   Arch   Version                                              Repository        Size
Installing:
 python-torch-ruyiai      x86_64 0:2.15.0~a0+git20260921.6d667e1-4.1.nor.it20261201on @commandline 401.1 MiB
Installing dependencies:
 abseil-cpp               x86_64 0:20260817.0-15.3.or                                 Base           2.7 MiB
 benchmark                x86_64 0:1.9.5-2.14.or                                      Base         697.0 KiB
 cpuinfo-devel            x86_64 0:0+git20260202.877328f-4.36.or                      Base         111.7 KiB
 libedit                  x86_64 0:20250104.3.1-4.97.or                               Base         249.5 KiB
 libomp                   x86_64 0:23-26.3.or                                         Base         130.0   B
 libomp23                 x86_64 0:23.1.7-12.3.or                                     Base           1.3 MiB
 libpkgconf8              x86_64 0:3.0.11-9.2.or                                      Base         114.6 KiB
 libyaml                  x86_64 0:0.2.5-6.3.or                                       Base         134.1 KiB
 llvm23-libs              x86_64 0:23.1.7-12.3.or                                     Base         136.4 MiB
 numactl                  x86_64 0:2.0.19-4.29.or                                     Base         222.9 KiB
 onnx                     x86_64 0:1.20.1-5.4.or                                      Base           3.8 MiB
 openblas                 x86_64 0:0.3.31-12.11.or                                    Base          71.2 MiB
 pkgconf                  x86_64 0:3.0.11-9.2.or                                      Base         235.2 KiB
 pkgconf-m4               noarch 0:3.0.11-9.2.or                                      Base          14.3 KiB
 pkgconf-pkg-config       x86_64 0:3.0.11-9.2.or                                      Base           1.3 KiB
 protobuf                 x86_64 0:36.2-12.3.or                                       Base           7.7 MiB
 python-dill              noarch 0:0.4.1-3.30.or                                      Base         836.6 KiB
… 33 output lines omitted here; the complete original log is linked below …
[17/28] pkgconf-pkg-config-0:3.0.11-9.2 100% | 185.5 KiB/s |   9.1 KiB |  00m00s
[18/28] libomp23-0:23.1.7-12.3.or.x86_6 100% |   6.9 MiB/s | 526.3 KiB |  00m00s
[19/28] python-markupsafe-0:3.0.2-5.114 100% | 652.3 KiB/s |  32.0 KiB |  00m00s
[20/28] libyaml-0:0.2.5-6.3.or.x86_64   100% |   1.4 MiB/s |  65.7 KiB |  00m00s
[21/28] python-sympy-0:1.14.0-4.31.or.n 100% |  26.9 MiB/s |  17.9 MiB |  00m01s
[22/28] pkgconf-0:3.0.11-9.2.or.x86_64  100% |   2.4 MiB/s | 105.1 KiB |  00m00s
[23/28] python-networkx-0:3.6.1-3.39.or 100% |   4.1 MiB/s |   4.1 MiB |  00m01s
[24/28] python-mpmath-0:1.3.0-4.32.or.n 100% |   6.3 MiB/s |   1.2 MiB |  00m00s
[25/28] pkgconf-m4-0:3.0.11-9.2.or.noar 100% | 373.7 KiB/s |  14.2 KiB |  00m00s
[26/28] libpkgconf8-0:3.0.11-9.2.or.x86 100% |   1.6 MiB/s |  60.2 KiB |  00m00s
[27/28] libedit-0:20250104.3.1-4.97.or. 100% |   2.6 MiB/s | 120.7 KiB |  00m00s
[28/28] llvm23-libs-0:23.1.7-12.3.or.x8 100% |   3.0 MiB/s |  44.0 MiB |  00m15s
--------------------------------------------------------------------------------
[28/28] Total                           100% |   5.6 MiB/s |  92.8 MiB |  00m16s
Running transaction
[ 1/31] Verify package files            100% |  36.0   B/s |  29.0   B |  00m01s
[ 2/31] Prepare transaction             100% | 381.0   B/s |  29.0   B |  00m00s
[ 3/31] Installing abseil-cpp-0:2026081 100% |  42.9 MiB/s |   2.7 MiB |  00m00s
[ 4/31] Installing protobuf-0:36.2-12.3 100% | 179.6 MiB/s |   7.7 MiB |  00m00s
[ 5/31] Installing onnx-0:1.20.1-5.4.or 100% | 199.2 MiB/s |   3.8 MiB |  00m00s
[ 6/31] Installing libedit-0:20250104.3 100% |  13.6 MiB/s | 251.0 KiB |  00m00s
[ 7/31] Installing llvm23-libs-0:23.1.7 100% | 299.7 MiB/s | 136.4 MiB |  00m00s
[ 8/31] Installing libomp23-0:23.1.7-12 100% |  76.5 MiB/s |   1.3 MiB |  00m00s
[ 9/31] Installing libomp-0:23-26.3.or. 100% |  64.8 KiB/s | 664.0   B |  00m00s
[10/31] Installing libpkgconf8-0:3.0.11 100% |  10.3 MiB/s | 115.8 KiB |  00m00s
[11/31] Installing pkgconf-0:3.0.11-9.2 100% |  10.6 MiB/s | 239.7 KiB |  00m00s
[12/31] Installing pkgconf-m4-0:3.0.11- 100% |   1.3 MiB/s |  15.1 KiB |  00m00s
[13/31] Installing pkgconf-pkg-config-0 100% | 199.6 KiB/s |   2.2 KiB |  00m00s
[14/31] Installing cpuinfo-devel-0:0+gi 100% |  11.1 MiB/s | 113.2 KiB |  00m00s
[15/31] Installing python-mpmath-0:1.3. 100% |  56.1 MiB/s |   4.5 MiB |  00m00s
[16/31] Installing python-sympy-0:1.14. 100% |  64.5 MiB/s |  70.1 MiB |  00m01s
[17/31] Installing libyaml-0:0.2.5-6.3. 100% |   8.2 MiB/s | 134.9 KiB |  00m00s
[18/31] Installing python-pyyaml-0:6.0. 100% |  34.9 MiB/s | 786.4 KiB |  00m00s
[19/31] Installing python-markupsafe-0: 100% |   6.5 MiB/s |  72.7 KiB |  00m00s
[20/31] Installing python-jinja2-0:3.1. 100% |  48.1 MiB/s |   1.3 MiB |  00m00s
[21/31] Installing sleef-0:3.9.0-2.43.o 100% | 140.9 MiB/s |   2.1 MiB |  00m00s
[22/31] Installing python-typing-extens 100% |  38.1 MiB/s | 390.6 KiB |  00m00s
[23/31] Installing python-setuptools-0: 100% |  37.9 MiB/s |   6.4 MiB |  00m00s
[24/31] Installing python-networkx-0:3. 100% |  52.8 MiB/s |  15.2 MiB |  00m00s
[25/31] Installing python-fsspec-0:2026 100% |  41.0 MiB/s |   1.7 MiB |  00m00s
[26/31] Installing python-filelock-0:3. 100% |  19.1 MiB/s | 312.5 KiB |  00m00s
[27/31] Installing python-dill-0:0.4.1- 100% |  29.9 MiB/s | 856.1 KiB |  00m00s
[28/31] Installing openblas-0:0.3.31-12 100% | 345.4 MiB/s |  71.2 MiB |  00m00s
[29/31] Installing numactl-0:2.0.19-4.2 100% |   9.7 MiB/s | 227.3 KiB |  00m00s
[30/31] Installing benchmark-0:1.9.5-2. 100% |  13.8 MiB/s | 705.2 KiB |  00m00s
[31/31] Installing python-torch-ruyiai- 100% | 126.2 MiB/s | 402.3 MiB |  00m03s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-torch-ruyiai
```

Exit: 0.

```text
python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-4.1.nor.it20261201on.x86_64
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
onnx 0:1.20.1-5.4.or.x86_64
p11-kit 0:0.26.5-10.81.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
python-sympy 0:1.14.0-4.31.or.noarch
python-networkx 0:3.6.1-3.39.or.noarch
glib 0:2.90.2-19.4.or.x86_64
libblkid 0:2.42.4-17.11.or.x86_64
pkgconf-pkg-config 0:3.0.11-9.2.or.x86_64
libmount 0:2.42.4-17.11.or.x86_64
libpkgconf8 0:3.0.11-9.2.or.x86_64
gnutls-libs 0:3.8.13-11.57.or.x86_64
tzdata 0:2026f-10.3.or.x86_64
coreutils 0:9.11-13.81.or.x86_64
benchmark 0:1.9.5-2.14.or.x86_64
jitterentropy 0:3.6.3-3.107.or.x86_64
pinentry 0:1.3.2-5.18.or.x86_64
libgomp 0:16.2.0-16.23.or.x86_64
protobuf 0:36.2-12.3.or.x86_64
lz4 0:1.10.0-8.77.or.x86_64
nghttp2 0:1.69.0-8.76.or.x86_64
… 38 output lines omitted here; the complete original log is linked below …
python-setuptools 0:83.0.0-13.1.or.noarch
npth 0:1.8-5.3.or.x86_64
popt 0:1.19-5.3.or.x86_64
rpm 0:6.1.0-24.2.or.x86_64
rpm-config-openruyi 0:20251216-43.1.or.noarch
python3-libs 0:3.15.2-18.10.or.x86_64
mpdecimal 0:4.0.1-5.3.or.x86_64
pkgconf 0:3.0.11-9.2.or.x86_64
dnf5 0:5.4.9.0-15.1.or.x86_64
libomp 0:23-26.3.or.x86_64
python3 0:3.15.2-18.10.or.x86_64
libomp23 0:23.1.7-12.3.or.x86_64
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
cpuinfo-devel 0:0+git20260202.877328f-4.36.or.x86_64
libyaml 0:0.2.5-6.3.or.x86_64
libtasn1 0:4.21.0-6.87.or.x86_64
python-torch-ruyiai 0:2.15.0~a0+git20260921.6d667e1-4.1.nor.it20261201on.x86_64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib64/python3.15/site-packages/torch/bin/FileStoreTest /usr/lib64/python3.15/site-packages/torch/bin/HashStoreTest /usr/lib64/python3.15/site-packages/torch/bin/TCPStoreTest /usr/lib64/python3.15/site-packages/torch/bin/script_module_v4.ptl /usr/lib64/python3.15/site-packages/torch/bin/test_aoti_abi_check /usr/lib64/python3.15/site-packages/torch/bin/test_api /usr/lib64/python3.15/site-packages/torch/bin/test_cpp_rpc /usr/lib64/python3.15/site-packages/torch/bin/test_dist_autograd /usr/lib64/python3.15/site-packages/torch/bin/test_interpreter_async.pt /usr/lib64/python3.15/site-packages/torch/bin/test_jit /usr/lib64/python3.15/site-packages/torch/bin/test_lazy /usr/lib64/python3.15/site-packages/torch/bin/test_shim /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_float_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_float_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_float_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_float_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_int_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_int_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_int_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_int_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_float_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_float_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_int_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_int_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_scalar_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_scalar_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_inplace_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_inplace_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_out_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_out_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/lib/libaoti_custom_ops.so /usr/lib64/python3.15/site-packages/torch/lib/libbackend_with_compiler.so /usr/lib64/python3.15/site-packages/torch/lib/libjitbackend_test.so /usr/lib64/python3.15/site-packages/torch/lib/libtorchbind_test.so /usr/lib64/python3.15/site-packages/torch/test/CppSignature_test /usr/lib64/python3.15/site-packages/torch/test/Dict_test /usr/lib64/python3.15/site-packages/torch/test/IListRef_test /usr/lib64/python3.15/site-packages/torch/test/KernelFunction_test /usr/lib64/python3.15/site-packages/torch/test/List_test /usr/lib64/python3.15/site-packages/torch/test/MaybeOwned_test /usr/lib64/python3.15/site-packages/torch/test/StorageUtils_test /usr/lib64/python3.15/site-packages/torch/test/accelerator_graph_test /usr/lib64/python3.15/site-packages/torch/test/apply_utils_test /usr/lib64/python3.15/site-packages/torch/test/atest /usr/lib64/python3.15/site-packages/torch/test/backend_fallback_test /usr/lib64/python3.15/site-packages/torch/test/basic /usr/lib64/python3.15/site-packages/torch/test/broadcast_test /usr/lib64/python3.15/site-packages/torch/test/c10_AllocatorConfig_test /usr/lib64/python3.15/site-packages/torch/test/c10_ArrayRef_test /usr/lib64/python3.15/site-packages/torch/test/c10_Bitset_test /usr/lib64/python3.15/site-packages/torch/test/c10_CPUCachingAllocator_test /usr/lib64/python3.15/site-packages/torch/test/c10_CompileTimeFunctionPointer_test /usr/lib64/python3.15/site-packages/torch/test/c10_ConstexprCrc_test /usr/lib64/python3.15/site-packages/torch/test/c10_DeadlockDetection_test /usr/lib64/python3.15/site-packages/torch/test/c10_DeviceGuard_test /usr/lib64/python3.15/site-packages/torch/test/c10_Device_test /usr/lib64/python3.15/site-packages/torch/test/c10_DispatchKeySet_test /usr/lib64/python3.15/site-packages/torch/test/c10_Enumerate_test /usr/lib64/python3.15/site-packages/torch/test/c10_Half_test /usr/lib64/python3.15/site-packages/torch/test/c10_InlineDeviceGuard_test /usr/lib64/python3.15/site-packages/torch/test/c10_InlineStreamGuard_test /usr/lib64/python3.15/site-packages/torch/test/c10_IntrusiveList_test /usr/lib64/python3.15/site-packages/torch/test/c10_LeftRight_test /usr/lib64/python3.15/site-packages/torch/test/c10_NetworkFlow_test /usr/lib64/python3.15/site-packages/torch/test/c10_Scalar_test /usr/lib64/python3.15/site-packages/torch/test/c10_Semaphore_test /usr/lib64/python3.15/site-packages/torch/test/c10_SizesAndStrides_test /usr/lib64/python3.15/site-packages/torch/test/c10_StreamGuard_test /usr/lib64/python3.15/site-packages/torch/test/c10_SymInt_test /usr/lib64/python3.15/site-packages/torch/test/c10_Synchronized_test /usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocalDebugInfo_test /usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocal_test /usr/lib64/python3.15/site-packages/torch/test/c10_TypeIndex_test /usr/lib64/python3.15/site-packages/torch/test/c10_TypeSafeSignMath_test /usr/lib64/python3.15/site-packages/torch/test/c10_WaitCounter_test /usr/lib64/python3.15/site-packages/torch/test/c10_accumulate_test /usr/lib64/python3.15/site-packages/torch/test/c10_bfloat16_test /usr/lib64/python3.15/site-packages/torch/test/c10_bit_cast_test /usr/lib64/python3.15/site-packages/torch/test/c10_complex_math_test /usr/lib64/python3.15/site-packages/torch/test/c10_complex_test /usr/lib64/python3.15/site-packages/torch/test/c10_cow_test /usr/lib64/python3.15/site-packages/torch/test/c10_error_test /usr/lib64/python3.15/site-packages/torch/test/c10_exception_test /usr/lib64/python3.15/site-packages/torch/test/c10_flags_test /usr/lib64/python3.15/site-packages/torch/test/c10_generic_math_test /usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_benchmark /usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_test /usr/lib64/python3.15/site-packages/torch/test/c10_irange_test /usr/lib64/python3.15/site-packages/torch/test/c10_lazy_test /usr/lib64/python3.15/site-packages/torch/test/c10_logging_test /usr/lib64/python3.15/site-packages/torch/test/c10_nofatal_test /usr/lib64/python3.15/site-packages/torch/test/c10_optional_test /usr/lib64/python3.15/site-packages/torch/test/c10_ordered_preserving_dict_test /usr/lib64/python3.15/site-packages/torch/test/c10_overflows_test /usr/lib64/python3.15/site-packages/torch/test/c10_registry_test /usr/lib64/python3.15/site-packages/torch/test/c10_safe_conv_test /usr/lib64/python3.15/site-packages/torch/test/c10_small_vector_test /usr/lib64/python3.15/site-packages/torch/test/c10_ssize_test
```

Exit: 0.

```text
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
… 28 output lines omitted here; the complete original log is linked below …
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
```

#### owners-001

```sh
rpm -qf --qf '%{NAME}
' /usr/lib64/python3.15/site-packages/torch/test/c10_string_util_test /usr/lib64/python3.15/site-packages/torch/test/c10_string_view_test /usr/lib64/python3.15/site-packages/torch/test/c10_tempfile_test /usr/lib64/python3.15/site-packages/torch/test/c10_typeid_test /usr/lib64/python3.15/site-packages/torch/test/cpu_allocator_test /usr/lib64/python3.15/site-packages/torch/test/cpu_generator_test /usr/lib64/python3.15/site-packages/torch/test/cpu_profiling_allocator_test /usr/lib64/python3.15/site-packages/torch/test/cpu_rng_test /usr/lib64/python3.15/site-packages/torch/test/dlconvertor_test /usr/lib64/python3.15/site-packages/torch/test/extension_backend_test /usr/lib64/python3.15/site-packages/torch/test/functional_test /usr/lib64/python3.15/site-packages/torch/test/half_test /usr/lib64/python3.15/site-packages/torch/test/index_kernel_utils_test /usr/lib64/python3.15/site-packages/torch/test/inline_container_test /usr/lib64/python3.15/site-packages/torch/test/ivalue_test /usr/lib64/python3.15/site-packages/torch/test/kernel_function_legacy_test /usr/lib64/python3.15/site-packages/torch/test/kernel_function_test /usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_legacy_test /usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_test /usr/lib64/python3.15/site-packages/torch/test/kernel_stackbased_test /usr/lib64/python3.15/site-packages/torch/test/lazy_tensor_test /usr/lib64/python3.15/site-packages/torch/test/legacy_vmap_test /usr/lib64/python3.15/site-packages/torch/test/make_boxed_from_unboxed_functor_test /usr/lib64/python3.15/site-packages/torch/test/math_kernel_test /usr/lib64/python3.15/site-packages/torch/test/memory_format_test /usr/lib64/python3.15/site-packages/torch/test/memory_overlapping_test /usr/lib64/python3.15/site-packages/torch/test/mobile_memory_cleanup /usr/lib64/python3.15/site-packages/torch/test/native_test /usr/lib64/python3.15/site-packages/torch/test/op_allowlist_test /usr/lib64/python3.15/site-packages/torch/test/op_registration_test /usr/lib64/python3.15/site-packages/torch/test/operator_name_test /usr/lib64/python3.15/site-packages/torch/test/operators_test /usr/lib64/python3.15/site-packages/torch/test/packedtensoraccessor_test /usr/lib64/python3.15/site-packages/torch/test/pow_test /usr/lib64/python3.15/site-packages/torch/test/quantized_test /usr/lib64/python3.15/site-packages/torch/test/reduce_ops_test /usr/lib64/python3.15/site-packages/torch/test/reportMemoryUsage_test /usr/lib64/python3.15/site-packages/torch/test/scalar_tensor_test /usr/lib64/python3.15/site-packages/torch/test/scalar_test /usr/lib64/python3.15/site-packages/torch/test/stride_properties_test /usr/lib64/python3.15/site-packages/torch/test/tensor_iterator_test /usr/lib64/python3.15/site-packages/torch/test/test_parallel /usr/lib64/python3.15/site-packages/torch/test/thread_init_test /usr/lib64/python3.15/site-packages/torch/test/type_ptr_test /usr/lib64/python3.15/site-packages/torch/test/type_test /usr/lib64/python3.15/site-packages/torch/test/undefined_tensor_test /usr/lib64/python3.15/site-packages/torch/test/verify_api_visibility /usr/lib64/python3.15/site-packages/torch/test/weakref_test /usr/lib64/python3.15/site-packages/torch/test/wrapdim_test /usr/lib64/python3.15/site-packages/torch/test/xla_tensor_test
```

Exit: 0.

```text
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
```

#### rpm-verify

```sh
rpm -V python-torch-ruyiai
```

Exit: 0.

```text

```

#### smoke-0

```sh
python3 -c 'import torch; torch.set_num_threads(2); x=torch.tensor([[1.,2.],[3.,4.]]); y=x@x; assert torch.equal(y,torch.tensor([[7.,10.],[15.,22.]])); print(torch.__version__); print(y)'
```

Exit: 0.

```text
/usr/lib64/python3.15/site-packages/torch/_subclasses/functional_tensor.py:377: UserWarning: Failed to initialize NumPy: No module named 'numpy' (Triggered internally at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/torch/csrc/utils/tensor_numpy.cpp:82.)
  cpu = _conversion_method_template(device=torch.device("cpu"))
2.15.0a0+git6d667e1
tensor([[ 7., 10.],
        [15., 22.]])
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib64/python3.15/site-packages/torch/bin/FileStoreTest /usr/lib64/python3.15/site-packages/torch/bin/HashStoreTest /usr/lib64/python3.15/site-packages/torch/bin/TCPStoreTest /usr/lib64/python3.15/site-packages/torch/bin/script_module_v4.ptl /usr/lib64/python3.15/site-packages/torch/bin/test_aoti_abi_check /usr/lib64/python3.15/site-packages/torch/bin/test_api /usr/lib64/python3.15/site-packages/torch/bin/test_cpp_rpc /usr/lib64/python3.15/site-packages/torch/bin/test_dist_autograd /usr/lib64/python3.15/site-packages/torch/bin/test_interpreter_async.pt /usr/lib64/python3.15/site-packages/torch/bin/test_jit /usr/lib64/python3.15/site-packages/torch/bin/test_lazy /usr/lib64/python3.15/site-packages/torch/bin/test_shim /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_float_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_float_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_float_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_float_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_int_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_int_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_int_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_int_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_float_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_float_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_int_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_int_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_scalar_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_scalar_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_inplace_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_inplace_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_out_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_out_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_v2.ptl /usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_v2.ptl.ff /usr/lib64/python3.15/site-packages/torch/fx/passes/tests/__init__.py /usr/lib64/python3.15/site-packages/torch/fx/passes/tests/__pycache__/__init__.cpython-315.pyc /usr/lib64/python3.15/site-packages/torch/fx/passes/tests/__pycache__/_test_split_utils.cpython-315.pyc /usr/lib64/python3.15/site-packages/torch/fx/passes/tests/__pycache__/test_pass_manager.cpython-315.pyc /usr/lib64/python3.15/site-packages/torch/fx/passes/tests/_test_split_utils.py /usr/lib64/python3.15/site-packages/torch/fx/passes/tests/test_pass_manager.py /usr/lib64/python3.15/site-packages/torch/lib/libaoti_custom_ops.so /usr/lib64/python3.15/site-packages/torch/lib/libbackend_with_compiler.so /usr/lib64/python3.15/site-packages/torch/lib/libjitbackend_test.so /usr/lib64/python3.15/site-packages/torch/lib/libtorchbind_test.so /usr/lib64/python3.15/site-packages/torch/test/CppSignature_test /usr/lib64/python3.15/site-packages/torch/test/Dict_test /usr/lib64/python3.15/site-packages/torch/test/IListRef_test /usr/lib64/python3.15/site-packages/torch/test/KernelFunction_test /usr/lib64/python3.15/site-packages/torch/test/List_test /usr/lib64/python3.15/site-packages/torch/test/MaybeOwned_test /usr/lib64/python3.15/site-packages/torch/test/StorageUtils_test /usr/lib64/python3.15/site-packages/torch/test/accelerator_graph_test /usr/lib64/python3.15/site-packages/torch/test/apply_utils_test /usr/lib64/python3.15/site-packages/torch/test/atest /usr/lib64/python3.15/site-packages/torch/test/backend_fallback_test /usr/lib64/python3.15/site-packages/torch/test/basic /usr/lib64/python3.15/site-packages/torch/test/broadcast_test /usr/lib64/python3.15/site-packages/torch/test/c10_AllocatorConfig_test /usr/lib64/python3.15/site-packages/torch/test/c10_ArrayRef_test /usr/lib64/python3.15/site-packages/torch/test/c10_Bitset_test /usr/lib64/python3.15/site-packages/torch/test/c10_CPUCachingAllocator_test /usr/lib64/python3.15/site-packages/torch/test/c10_CompileTimeFunctionPointer_test /usr/lib64/python3.15/site-packages/torch/test/c10_ConstexprCrc_test /usr/lib64/python3.15/site-packages/torch/test/c10_DeadlockDetection_test /usr/lib64/python3.15/site-packages/torch/test/c10_DeviceGuard_test /usr/lib64/python3.15/site-packages/torch/test/c10_Device_test /usr/lib64/python3.15/site-packages/torch/test/c10_DispatchKeySet_test /usr/lib64/python3.15/site-packages/torch/test/c10_Enumerate_test /usr/lib64/python3.15/site-packages/torch/test/c10_Half_test /usr/lib64/python3.15/site-packages/torch/test/c10_InlineDeviceGuard_test /usr/lib64/python3.15/site-packages/torch/test/c10_InlineStreamGuard_test /usr/lib64/python3.15/site-packages/torch/test/c10_IntrusiveList_test /usr/lib64/python3.15/site-packages/torch/test/c10_LeftRight_test /usr/lib64/python3.15/site-packages/torch/test/c10_NetworkFlow_test /usr/lib64/python3.15/site-packages/torch/test/c10_Scalar_test /usr/lib64/python3.15/site-packages/torch/test/c10_Semaphore_test /usr/lib64/python3.15/site-packages/torch/test/c10_SizesAndStrides_test /usr/lib64/python3.15/site-packages/torch/test/c10_StreamGuard_test /usr/lib64/python3.15/site-packages/torch/test/c10_SymInt_test /usr/lib64/python3.15/site-packages/torch/test/c10_Synchronized_test /usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocalDebugInfo_test /usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocal_test /usr/lib64/python3.15/site-packages/torch/test/c10_TypeIndex_test /usr/lib64/python3.15/site-packages/torch/test/c10_TypeSafeSignMath_test /usr/lib64/python3.15/site-packages/torch/test/c10_WaitCounter_test /usr/lib64/python3.15/site-packages/torch/test/c10_accumulate_test /usr/lib64/python3.15/site-packages/torch/test/c10_bfloat16_test /usr/lib64/python3.15/site-packages/torch/test/c10_bit_cast_test /usr/lib64/python3.15/site-packages/torch/test/c10_complex_math_test /usr/lib64/python3.15/site-packages/torch/test/c10_complex_test /usr/lib64/python3.15/site-packages/torch/test/c10_cow_test /usr/lib64/python3.15/site-packages/torch/test/c10_error_test /usr/lib64/python3.15/site-packages/torch/test/c10_exception_test /usr/lib64/python3.15/site-packages/torch/test/c10_flags_test /usr/lib64/python3.15/site-packages/torch/test/c10_generic_math_test /usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_benchmark /usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_test /usr/lib64/python3.15/site-packages/torch/test/c10_irange_test /usr/lib64/python3.15/site-packages/torch/test/c10_lazy_test /usr/lib64/python3.15/site-packages/torch/test/c10_logging_test /usr/lib64/python3.15/site-packages/torch/test/c10_nofatal_test /usr/lib64/python3.15/site-packages/torch/test/c10_optional_test
```

Exit: 0.

```text
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
… 28 output lines omitted here; the complete original log is linked below …
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
```

#### inventory-owners-001

```sh
rpm -qf --qf '%{NAME}
' /usr/lib64/python3.15/site-packages/torch/test/c10_ordered_preserving_dict_test /usr/lib64/python3.15/site-packages/torch/test/c10_overflows_test /usr/lib64/python3.15/site-packages/torch/test/c10_registry_test /usr/lib64/python3.15/site-packages/torch/test/c10_safe_conv_test /usr/lib64/python3.15/site-packages/torch/test/c10_small_vector_test /usr/lib64/python3.15/site-packages/torch/test/c10_ssize_test /usr/lib64/python3.15/site-packages/torch/test/c10_string_util_test /usr/lib64/python3.15/site-packages/torch/test/c10_string_view_test /usr/lib64/python3.15/site-packages/torch/test/c10_tempfile_test /usr/lib64/python3.15/site-packages/torch/test/c10_typeid_test /usr/lib64/python3.15/site-packages/torch/test/cpu_allocator_test /usr/lib64/python3.15/site-packages/torch/test/cpu_generator_test /usr/lib64/python3.15/site-packages/torch/test/cpu_profiling_allocator_test /usr/lib64/python3.15/site-packages/torch/test/cpu_rng_test /usr/lib64/python3.15/site-packages/torch/test/dlconvertor_test /usr/lib64/python3.15/site-packages/torch/test/extension_backend_test /usr/lib64/python3.15/site-packages/torch/test/functional_test /usr/lib64/python3.15/site-packages/torch/test/half_test /usr/lib64/python3.15/site-packages/torch/test/index_kernel_utils_test /usr/lib64/python3.15/site-packages/torch/test/inline_container_test /usr/lib64/python3.15/site-packages/torch/test/ivalue_test /usr/lib64/python3.15/site-packages/torch/test/kernel_function_legacy_test /usr/lib64/python3.15/site-packages/torch/test/kernel_function_test /usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_legacy_test /usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_test /usr/lib64/python3.15/site-packages/torch/test/kernel_stackbased_test /usr/lib64/python3.15/site-packages/torch/test/lazy_tensor_test /usr/lib64/python3.15/site-packages/torch/test/legacy_vmap_test /usr/lib64/python3.15/site-packages/torch/test/make_boxed_from_unboxed_functor_test /usr/lib64/python3.15/site-packages/torch/test/math_kernel_test /usr/lib64/python3.15/site-packages/torch/test/memory_format_test /usr/lib64/python3.15/site-packages/torch/test/memory_overlapping_test /usr/lib64/python3.15/site-packages/torch/test/mobile_memory_cleanup /usr/lib64/python3.15/site-packages/torch/test/native_test /usr/lib64/python3.15/site-packages/torch/test/op_allowlist_test /usr/lib64/python3.15/site-packages/torch/test/op_registration_test /usr/lib64/python3.15/site-packages/torch/test/operator_name_test /usr/lib64/python3.15/site-packages/torch/test/operators_test /usr/lib64/python3.15/site-packages/torch/test/packedtensoraccessor_test /usr/lib64/python3.15/site-packages/torch/test/pow_test /usr/lib64/python3.15/site-packages/torch/test/quantized_test /usr/lib64/python3.15/site-packages/torch/test/reduce_ops_test /usr/lib64/python3.15/site-packages/torch/test/reportMemoryUsage_test /usr/lib64/python3.15/site-packages/torch/test/scalar_tensor_test /usr/lib64/python3.15/site-packages/torch/test/scalar_test /usr/lib64/python3.15/site-packages/torch/test/stride_properties_test /usr/lib64/python3.15/site-packages/torch/test/tensor_iterator_test /usr/lib64/python3.15/site-packages/torch/test/test_parallel /usr/lib64/python3.15/site-packages/torch/test/thread_init_test /usr/lib64/python3.15/site-packages/torch/test/type_ptr_test /usr/lib64/python3.15/site-packages/torch/test/type_test /usr/lib64/python3.15/site-packages/torch/test/undefined_tensor_test /usr/lib64/python3.15/site-packages/torch/test/verify_api_visibility /usr/lib64/python3.15/site-packages/torch/test/weakref_test /usr/lib64/python3.15/site-packages/torch/test/wrapdim_test /usr/lib64/python3.15/site-packages/torch/test/xla_tensor_test
```

Exit: 0.

```text
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
python-torch-ruyiai
```

#### inventory-rpm-integrity

```sh
rpm -V python-torch-ruyiai
```

Exit: 0.

```text

```

#### entry-00000

```sh
/usr/lib64/python3.15/site-packages/torch/bin/FileStoreTest
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from FileStoreTest
[ RUN      ] FileStoreTest.testGetAndSet
[       OK ] FileStoreTest.testGetAndSet (0 ms)
[ RUN      ] FileStoreTest.testGetAndSetWithPrefix
[       OK ] FileStoreTest.testGetAndSetWithPrefix (0 ms)
[ RUN      ] FileStoreTest.testStressStore
[       OK ] FileStoreTest.testStressStore (17 ms)
[ RUN      ] FileStoreTest.testStressStoreWithPrefix
[       OK ] FileStoreTest.testStressStoreWithPrefix (22 ms)
[----------] 4 tests from FileStoreTest (42 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (42 ms total)
[  PASSED  ] 4 tests.
```

#### entry-00001

```sh
/usr/lib64/python3.15/site-packages/torch/bin/HashStoreTest
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from HashStoreTest
[ RUN      ] HashStoreTest.testGetAndSet
[       OK ] HashStoreTest.testGetAndSet (103 ms)
[ RUN      ] HashStoreTest.testGetAndSetWithPrefix
[       OK ] HashStoreTest.testGetAndSetWithPrefix (103 ms)
[ RUN      ] HashStoreTest.testStressStore
[       OK ] HashStoreTest.testStressStore (2 ms)
[ RUN      ] HashStoreTest.testStressStoreWithPrefix
[       OK ] HashStoreTest.testStressStoreWithPrefix (1 ms)
[----------] 4 tests from HashStoreTest (212 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (212 ms total)
[  PASSED  ] 4 tests.
```

#### entry-00002

```sh
/usr/lib64/python3.15/site-packages/torch/bin/TCPStoreTest
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 13 tests from TCPStoreTest
[ RUN      ] TCPStoreTest.testHelper
[W1216 17:38:52.700595976 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=6, addr=[localhost]:42128, remote=[localhost]:39933) returned 0, likely a timeout
[W1216 17:38:52.700853469 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=6, addr=[localhost]:42128, remote=[localhost]:39933) timed out after 100ms
[       OK ] TCPStoreTest.testHelper (1198 ms)
[ RUN      ] TCPStoreTest.testHelperUV
[W1216 17:38:53.905513030 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=12, addr=[localhost]:50158, remote=[localhost]:43289) returned 0, likely a timeout
[W1216 17:38:53.905639900 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=12, addr=[localhost]:50158, remote=[localhost]:43289) timed out after 100ms
[       OK ] TCPStoreTest.testHelperUV (1098 ms)
[ RUN      ] TCPStoreTest.testHelperPrefix
[W1216 17:38:54.978947439 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=8, addr=[localhost]:56700, remote=[localhost]:40083) returned 0, likely a timeout
[W1216 17:38:54.979231733 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=8, addr=[localhost]:56700, remote=[localhost]:40083) timed out after 100ms
[       OK ] TCPStoreTest.testHelperPrefix (1139 ms)
[ RUN      ] TCPStoreTest.testHelperPrefixUV
[W1216 17:38:55.115189043 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=12, addr=[localhost]:53796, remote=[localhost]:32777) returned 0, likely a timeout
[W1216 17:38:55.116477118 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=12, addr=[localhost]:53796, remote=[localhost]:32777) timed out after 100ms
[       OK ] TCPStoreTest.testHelperPrefixUV (1084 ms)
[ RUN      ] TCPStoreTest.testCleanShutdown
[W1216 17:38:56.086145757 TCPStore.cpp:139] [c10d] recvValueWithTimeout failed on SocketImpl(fd=14, addr=[localhost]:44822, remote=[localhost]:34591): Connection reset by peer
Exception raised from recvBytes at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/torch/csrc/distributed/c10d/Utils.hpp:788 (most recent call first):
frame #0: c10::DistNetworkError::DistNetworkError(c10::SourceLocation, std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> >) + 0xd3 (0x7f5bafffe883 in /usr/lib64/python3.15/site-packages/torch/lib/libc10.so)
frame #1: <unknown function> + 0x7b50831 (0x7f5bb816c831 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #2: <unknown function> + 0x7b50214 (0x7f5bb816c214 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #3: c10d::TCPStore::doWait(c10::ArrayRef<std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > >, std::chrono::duration<long, std::ratio<1l, 1000l> >) + 0x15d (0x7f5bb8167c1d in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #4: c10d::TCPStore::doGet(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&) + 0x37 (0x7f5bb8167777 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #5: c10d::TCPStore::get(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&) + 0x9a (0x7f5bb8160cda in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #6: <unknown function> + 0x2533d (0x55e8934f133d in /usr/lib64/python3.15/site-packages/torch/bin/TCPStoreTest)
frame #7: <unknown function> + 0xed049 (0x7f5bafd78049 in /usr/lib64/libstdc++.so.6)
frame #8: <unknown function> + 0x95dba (0x7f5baf9d9dba in /usr/lib64/libc.so.6)
frame #9: <unknown function> + 0x11c218 (0x7f5bafa60218 in /usr/lib64/libc.so.6)

[       OK ] TCPStoreTest.testCleanShutdown (5 ms)
[ RUN      ] TCPStoreTest.testLibUVPartialRead
[       OK ] TCPStoreTest.testLibUVPartialRead (10017 ms)
[ RUN      ] TCPStoreTest.testLibUVSetAndWait
[       OK ] TCPStoreTest.testLibUVSetAndWait (85 ms)
[ RUN      ] TCPStoreTest.testMultiTenantStores
[       OK ] TCPStoreTest.testMultiTenantStores (6 ms)
[ RUN      ] TCPStoreTest.testMultiTenantStoresUV
[       OK ] TCPStoreTest.testMultiTenantStoresUV (3 ms)
[ RUN      ] TCPStoreTest.testBarrier
[       OK ] TCPStoreTest.testBarrier (2 ms)
[ RUN      ] TCPStoreTest.testBarrierUV
[       OK ] TCPStoreTest.testBarrierUV (3 ms)
[ RUN      ] TCPStoreTest.testBarrierTimeout
[W1216 17:39:07.310378735 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=8, addr=[localhost]:42546, remote=[localhost]:34899) returned 0, likely a timeout
[W1216 17:39:07.310577632 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=8, addr=[localhost]:42546, remote=[localhost]:34899) timed out after 100ms
[       OK ] TCPStoreTest.testBarrierTimeout (102 ms)
[ RUN      ] TCPStoreTest.testBarrierTimeoutUV
[W1216 17:39:07.414302790 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=12, addr=[localhost]:56730, remote=[localhost]:35041) returned 0, likely a timeout
[W1216 17:39:07.414752149 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=12, addr=[localhost]:56730, remote=[localhost]:35041) timed out after 100ms
[       OK ] TCPStoreTest.testBarrierTimeoutUV (104 ms)
[----------] 13 tests from TCPStoreTest (14853 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 1 test suite ran. (14854 ms total)
[  PASSED  ] 13 tests.
```

#### entry-00003

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_aoti_abi_check
```

Exit: 0.

```text
[==========] Running 104 tests from 21 test suites.
[----------] Global test environment set-up.
[----------] 2 tests from TestAccessor
[ RUN      ] TestAccessor.HeaderOnlyTensorAccessor
[       OK ] TestAccessor.HeaderOnlyTensorAccessor (0 ms)
[ RUN      ] TestAccessor.HeaderOnlyGenericPackedTensorAccessor
[       OK ] TestAccessor.HeaderOnlyGenericPackedTensorAccessor (0 ms)
[----------] 2 tests from TestAccessor (0 ms total)

[----------] 2 tests from TestCast
[ RUN      ] TestCast.TestConvert
[       OK ] TestCast.TestConvert (0 ms)
[ RUN      ] TestCast.TestBitcast
[       OK ] TestCast.TestBitcast (0 ms)
[----------] 2 tests from TestCast (0 ms total)

[----------] 2 tests from TestCopysign
[ RUN      ] TestCopysign.TestFloatingPoint
[       OK ] TestCopysign.TestFloatingPoint (0 ms)
[ RUN      ] TestCopysign.TestHalfAndBFloat16
[       OK ] TestCopysign.TestHalfAndBFloat16 (0 ms)
[----------] 2 tests from TestCopysign (0 ms total)

[----------] 1 test from TestDeviceType
… 204 output lines omitted here; the complete original log is linked below …
[       OK ] TestScalarType.AT_FORALL_INT_TYPES (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND2
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND2 (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND3
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND3 (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND7
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND7 (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_QINT_TYPES
[       OK ] TestScalarType.AT_FORALL_QINT_TYPES (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_FLOAT8_TYPES
[       OK ] TestScalarType.AT_FORALL_FLOAT8_TYPES (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_COMPLEX_TYPES
[       OK ] TestScalarType.AT_FORALL_COMPLEX_TYPES (0 ms)
[ RUN      ] TestScalarType.toString
[       OK ] TestScalarType.toString (0 ms)
[ RUN      ] TestScalarType.operator_left_shift
[       OK ] TestScalarType.operator_left_shift (0 ms)
[ RUN      ] TestScalarType.toUnderlying
[       OK ] TestScalarType.toUnderlying (0 ms)
[ RUN      ] TestScalarType.isQIntType
[       OK ] TestScalarType.isQIntType (0 ms)
[----------] 18 tests from TestScalarType (0 ms total)

[----------] 5 tests from TestVec
[ RUN      ] TestVec.TestAdd
[       OK ] TestVec.TestAdd (0 ms)
[ RUN      ] TestVec.TestMax
[       OK ] TestVec.TestMax (0 ms)
[ RUN      ] TestVec.TestMin
[       OK ] TestVec.TestMin (0 ms)
[ RUN      ] TestVec.TestConvert
[       OK ] TestVec.TestConvert (0 ms)
[ RUN      ] TestVec.TestClampMin
[       OK ] TestVec.TestClampMin (0 ms)
[----------] 5 tests from TestVec (0 ms total)

[----------] 1 test from TestVecHalf
[ RUN      ] TestVecHalf.TestConversion
[       OK ] TestVecHalf.TestConversion (0 ms)
[----------] 1 test from TestVecHalf (0 ms total)

[----------] Global test environment tear-down
[==========] 104 tests from 21 test suites ran. (3 ms total)
[  PASSED  ] 104 tests.
```

#### entry-00004

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_api
```

Exit: 0.

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = *-*_CUDA:*_MultiCUDA
[==========] Running 1024 tests from 51 test suites.
[----------] Global test environment set-up.
[----------] 11 tests from AutogradAPITests
[ RUN      ] AutogradAPITests.RegisterHookVoidReturnAcceptsUndefinedTensor
[       OK ] AutogradAPITests.RegisterHookVoidReturnAcceptsUndefinedTensor (3 ms)
[ RUN      ] AutogradAPITests.RegisterHookTensorReturnAcceptsUndefinedTensor
[       OK ] AutogradAPITests.RegisterHookTensorReturnAcceptsUndefinedTensor (0 ms)
[ RUN      ] AutogradAPITests.BackwardSimpleTest
[       OK ] AutogradAPITests.BackwardSimpleTest (2 ms)
[ RUN      ] AutogradAPITests.BackwardTest
[W1216 17:39:07.865981781 engine.cpp:1450] Warning: Using backward() with create_graph=True will create a reference cycle between the parameter and its gradient which can cause a memory leak. We recommend using autograd.grad when creating the graph to avoid this. If you have to use this function, make sure to reset the .grad fields of your parameters to None after use to break the cycle and avoid the leak. (function operator())
[       OK ] AutogradAPITests.BackwardTest (0 ms)
[ RUN      ] AutogradAPITests.GradSimpleTest
[       OK ] AutogradAPITests.GradSimpleTest (0 ms)
[ RUN      ] AutogradAPITests.GradTest
[       OK ] AutogradAPITests.GradTest (0 ms)
[ RUN      ] AutogradAPITests.GradNonLeafTest
[W1216 17:39:07.868578568 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[W1216 17:39:07.871072769 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[W1216 17:39:07.871539232 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[W1216 17:39:07.872710532 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[       OK ] AutogradAPITests.GradNonLeafTest (9 ms)
… 2175 output lines omitted here; the complete original log is linked below …
[       OK ] InferenceModeTest.TestSetRequiresGradInNormalMode (0 ms)
[ RUN      ] InferenceModeTest.TestAccessVersionCounter
[       OK ] InferenceModeTest.TestAccessVersionCounter (0 ms)
[ RUN      ] InferenceModeTest.TestInplaceUpdateInferenceTensorWithNormalTensor
[       OK ] InferenceModeTest.TestInplaceUpdateInferenceTensorWithNormalTensor (0 ms)
[ RUN      ] InferenceModeTest.TestComplexViewInInferenceMode
[       OK ] InferenceModeTest.TestComplexViewInInferenceMode (0 ms)
[ RUN      ] InferenceModeTest.TestComplexViewInNormalMode
[       OK ] InferenceModeTest.TestComplexViewInNormalMode (0 ms)
[ RUN      ] InferenceModeTest.TestCustomFunction
[       OK ] InferenceModeTest.TestCustomFunction (0 ms)
[ RUN      ] InferenceModeTest.TestLegacyAutoNonVariableTypeModeWarning
[       OK ] InferenceModeTest.TestLegacyAutoNonVariableTypeModeWarning (0 ms)
[----------] 28 tests from InferenceModeTest (2 ms total)

[----------] 4 tests from GradModeTest
[ RUN      ] GradModeTest.TestRequiresGradFunctionalOp
[       OK ] GradModeTest.TestRequiresGradFunctionalOp (0 ms)
[ RUN      ] GradModeTest.TestRequiresGradInplaceOp
[       OK ] GradModeTest.TestRequiresGradInplaceOp (0 ms)
[ RUN      ] GradModeTest.TestRequiresGradViewOp
[       OK ] GradModeTest.TestRequiresGradViewOp (0 ms)
[ RUN      ] GradModeTest.TestRequiresGradViewOpExiting
[       OK ] GradModeTest.TestRequiresGradViewOpExiting (0 ms)
[----------] 4 tests from GradModeTest (0 ms total)

[----------] 3 tests from OperationTest
[ RUN      ] OperationTest.Lerp
[       OK ] OperationTest.Lerp (0 ms)
[ RUN      ] OperationTest.Cross
[W1216 17:39:45.754357488 Cross.cpp:65] Warning: Using torch.cross without specifying the dim arg is deprecated.
Please either pass the dim explicitly or simply use torch.linalg.cross.
The default value of dim will change to agree with that of linalg.cross in a future release. (function operator())
[       OK ] OperationTest.Cross (2 ms)
[ RUN      ] OperationTest.Linear_out
[       OK ] OperationTest.Linear_out (0 ms)
[----------] 3 tests from OperationTest (3 ms total)

[----------] 2 tests from NestedIntTest
[ RUN      ] NestedIntTest.Comparisons
[       OK ] NestedIntTest.Comparisons (0 ms)
[ RUN      ] NestedIntTest.WithFactor
[       OK ] NestedIntTest.WithFactor (0 ms)
[----------] 2 tests from NestedIntTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1024 tests from 51 test suites ran. (37898 ms total)
[  PASSED  ] 1024 tests.
```

#### entry-00005

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_cpp_rpc
```

Exit: 0.

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = *-*_CUDA:*_MultiCUDA
[==========] Running 8 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 4 tests from WireSerialize
[ RUN      ] WireSerialize.Base
[       OK ] WireSerialize.Base (1 ms)
[ RUN      ] WireSerialize.RecopySparseTensors
[       OK ] WireSerialize.RecopySparseTensors (7 ms)
[ RUN      ] WireSerialize.CloneSparseTensors
[       OK ] WireSerialize.CloneSparseTensors (6 ms)
[ RUN      ] WireSerialize.Errors
[       OK ] WireSerialize.Errors (1 ms)
[ DISABLED ] WireSerialize.DISABLED_Sparse
[----------] 4 tests from WireSerialize (17 ms total)

[----------] 1 test from TestE2ETensorPipe
[ RUN      ] TestE2ETensorPipe.TestTrainingLoop
[W1216 17:39:46.049421991 tensorpipe_agent.cpp:723] RPC agent for worker encountered error when reading incoming request from worker: pipe closed (this error originated at tensorpipe/core/pipe_impl.cc:356)
[       OK ] TestE2ETensorPipe.TestTrainingLoop (863 ms)
[----------] 1 test from TestE2ETensorPipe (863 ms total)

[----------] 3 tests from TensorpipeSerialize
[ RUN      ] TensorpipeSerialize.Base
[       OK ] TensorpipeSerialize.Base (0 ms)
[ RUN      ] TensorpipeSerialize.RecopySparseTensors
[       OK ] TensorpipeSerialize.RecopySparseTensors (9 ms)
[ RUN      ] TensorpipeSerialize.NoDeleterTensors
[       OK ] TensorpipeSerialize.NoDeleterTensors (0 ms)
[----------] 3 tests from TensorpipeSerialize (9 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 3 test suites ran. (890 ms total)
[  PASSED  ] 8 tests.

  YOU HAVE 1 DISABLED TEST
```

#### entry-00006

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_dist_autograd
```

Exit: 0.

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = *-*_CUDA:*_MultiCUDA
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from DistAutogradTest
[ RUN      ] DistAutogradTest.TestSendFunctionInvalidInputs
[       OK ] DistAutogradTest.TestSendFunctionInvalidInputs (4 ms)
[ RUN      ] DistAutogradTest.TestInitializedContextCleanup
[       OK ] DistAutogradTest.TestInitializedContextCleanup (4 ms)
[ RUN      ] DistAutogradTest.TestInitializedContextCleanupSendFunction
[       OK ] DistAutogradTest.TestInitializedContextCleanupSendFunction (1 ms)
[----------] 3 tests from DistAutogradTest (11 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (11 ms total)
[  PASSED  ] 3 tests.
```

#### entry-00007

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_jit
```

Exit: 0.

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = *-*_CUDA:*_MultiCUDA
[==========] Running 588 tests from 124 test suites.
[----------] Global test environment set-up.
[----------] 5 tests from SourceRangeTest
[ RUN      ] SourceRangeTest.test_find
[       OK ] SourceRangeTest.test_find (0 ms)
[ RUN      ] SourceRangeTest.test_substr
[       OK ] SourceRangeTest.test_substr (0 ms)
[ RUN      ] SourceRangeTest.test_iter_simple
[       OK ] SourceRangeTest.test_iter_simple (0 ms)
[ RUN      ] SourceRangeTest.test_iter
[       OK ] SourceRangeTest.test_iter (0 ms)
[ RUN      ] SourceRangeTest.SimpleString
[       OK ] SourceRangeTest.SimpleString (0 ms)
[----------] 5 tests from SourceRangeTest (0 ms total)

[----------] 2 tests from AddIfThenElseOpTest
[ RUN      ] AddIfThenElseOpTest.AddIfThenElseOpSimple
[       OK ] AddIfThenElseOpTest.AddIfThenElseOpSimple (7 ms)
[ RUN      ] AddIfThenElseOpTest.NoIfThenElseOpMultipleOutputs
[       OK ] AddIfThenElseOpTest.NoIfThenElseOpMultipleOutputs (0 ms)
[----------] 2 tests from AddIfThenElseOpTest (7 ms total)

… 943 output lines omitted here; the complete original log is linked below …

[  SKIPPED ] RecordDebugHandles.Basic (0 ms)
[ RUN      ] RecordDebugHandles.ScopedCallbacks
… 561 output lines omitted here; the complete original log is linked below …
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/3
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/3 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/0
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/0 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/1
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/1 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/2
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/2 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/3
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/3 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/0
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/0 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/1
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/1 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/2
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/2 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/3
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/3 (0 ms)
[----------] 12 tests from AliasAnalysisTest/BatchAndInstanceNormFixture (1 ms total)

[----------] 10 tests from PyTorch/LiteInterpreterDynamicTypeTestFixture
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/0
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/0 (1644 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/1
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/1 (1469 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/2
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/2 (1319 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/3
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/3 (1232 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/4
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/4 (1249 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/5
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/5 (1244 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/6
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/6 (1244 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/7
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/7 (1222 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/8
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/8 (1135 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/9
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/9 (1147 ms)
[----------] 10 tests from PyTorch/LiteInterpreterDynamicTypeTestFixture (12921 ms total)

[----------] Global test environment tear-down
[==========] 588 tests from 124 test suites ran. (13837 ms total)
[  PASSED  ] 587 tests.
[  SKIPPED ] 1 test, listed below:
[  SKIPPED ] RecordDebugHandles.Basic
```

#### entry-00008

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy
```

Exit: -11.

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = *-*_CUDA:*_MultiCUDA
[==========] Running 610 tests from 11 test suites.
[----------] Global test environment set-up.
[----------] 11 tests from BackendDeviceTest
[ RUN      ] BackendDeviceTest.BackendDeviceType
[       OK ] BackendDeviceTest.BackendDeviceType (0 ms)
[ RUN      ] BackendDeviceTest.Basic1
[       OK ] BackendDeviceTest.Basic1 (0 ms)
[ RUN      ] BackendDeviceTest.Basic2
[       OK ] BackendDeviceTest.Basic2 (0 ms)
[ RUN      ] BackendDeviceTest.Basic3
[       OK ] BackendDeviceTest.Basic3 (0 ms)
[ RUN      ] BackendDeviceTest.Basic4
[       OK ] BackendDeviceTest.Basic4 (0 ms)
[ RUN      ] BackendDeviceTest.Compare
[       OK ] BackendDeviceTest.Compare (0 ms)
[ RUN      ] BackendDeviceTest.Ostream
[       OK ] BackendDeviceTest.Ostream (0 ms)
[ RUN      ] BackendDeviceTest.FromAten
[       OK ] BackendDeviceTest.FromAten (0 ms)
[ RUN      ] BackendDeviceTest.ToAten
[       OK ] BackendDeviceTest.ToAten (0 ms)
[ RUN      ] BackendDeviceTest.GetBackendDevice1
… 36 output lines omitted here; the complete original log is linked below …

[  SKIPPED ] HashTest.Scalar (0 ms)
[ RUN      ] HashTest.Sanity
… 49 output lines omitted here; the complete original log is linked below …

[  FAILED  ] LazyGraphExecutorTest.TestClearComputationCache (3 ms)
[ RUN      ] LazyGraphExecutorTest.TestRemoveSpecificCacheEntry
… 2 output lines omitted here; the complete original log is linked below …

[  FAILED  ] LazyGraphExecutorTest.TestRemoveSpecificCacheEntry (0 ms)
[----------] 2 tests from LazyGraphExecutorTest (3 ms total)
… 5 output lines omitted here; the complete original log is linked below …

[  FAILED  ] LazyOpsTest.TestScalarTensor (0 ms)
[ RUN      ] LazyOpsTest.TestClone
… 2 output lines omitted here; the complete original log is linked below …

[  FAILED  ] LazyOpsTest.TestClone (0 ms)
[ RUN      ] LazyOpsTest.TestTo
… 4 output lines omitted here; the complete original log is linked below …
[       OK ] LazyOpsTest.TestIsSigned (0 ms)
[ RUN      ] LazyOpsTest.TestCastByte
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestCastByte (0 ms)
[ RUN      ] LazyOpsTest.TestCastChar
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestCastChar (0 ms)
[ RUN      ] LazyOpsTest.TestCastShort
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestCastShort (0 ms)
[ RUN      ] LazyOpsTest.TestCastInt
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestCastInt (0 ms)
[ RUN      ] LazyOpsTest.TestCastLong
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestCastLong (0 ms)
[ RUN      ] LazyOpsTest.TestCastFloat
[       OK ] LazyOpsTest.TestCastFloat (0 ms)
[ RUN      ] LazyOpsTest.TestRetainType
[       OK ] LazyOpsTest.TestRetainType (0 ms)
[ RUN      ] LazyOpsTest.TestLogicalTypeWithInterop
[       OK ] LazyOpsTest.TestLogicalTypeWithInterop (0 ms)
[ RUN      ] LazyOpsTest.TestAdd
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestAdd (0 ms)
[ RUN      ] LazyOpsTest.TestAddHalf
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestAddHalf (0 ms)
[ RUN      ] LazyOpsTest.TestAddMixedPrecision
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestAddMixedPrecision (2 ms)
[ RUN      ] LazyOpsTest.TestAddInPlace
```

#### entry-00009

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_shim
```

Exit: 0.

```text
[==========] Running 4 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 3 tests from TorchStableIValue
[ RUN      ] TorchStableIValue.TestStableIValueUse
[       OK ] TorchStableIValue.TestStableIValueUse (0 ms)
[ RUN      ] TorchStableIValue.TestStableIValueLargeAmount
[       OK ] TorchStableIValue.TestStableIValueLargeAmount (24 ms)
[ RUN      ] TorchStableIValue.TestStringRoundtrip
[       OK ] TorchStableIValue.TestStringRoundtrip (0 ms)
[----------] 3 tests from TorchStableIValue (24 ms total)

[----------] 1 test from TorchPyObjectConversion
[ RUN      ] TorchPyObjectConversion.NoopErrorsWithoutLibtorchPython
[       OK ] TorchPyObjectConversion.NoopErrorsWithoutLibtorchPython (2 ms)
[----------] 1 test from TorchPyObjectConversion (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 2 test suites ran. (26 ms total)
[  PASSED  ] 4 tests.
```

#### entry-00010

```sh
/usr/lib64/python3.15/site-packages/torch/test/CppSignature_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 5 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 5 tests from CppSignatureTest
[ RUN      ] CppSignatureTest.given_equalSignature_then_areEqual
[       OK ] CppSignatureTest.given_equalSignature_then_areEqual (0 ms)
[ RUN      ] CppSignatureTest.given_differentSignature_then_areDifferent
[       OK ] CppSignatureTest.given_differentSignature_then_areDifferent (0 ms)
[ RUN      ] CppSignatureTest.given_equalFunctorAndFunction_then_areEqual
[       OK ] CppSignatureTest.given_equalFunctorAndFunction_then_areEqual (0 ms)
[ RUN      ] CppSignatureTest.given_differentFunctorAndFunction_then_areDifferent
[       OK ] CppSignatureTest.given_differentFunctorAndFunction_then_areDifferent (0 ms)
[ RUN      ] CppSignatureTest.given_cppSignature_then_canQueryNameWithoutCrashing
[       OK ] CppSignatureTest.given_cppSignature_then_canQueryNameWithoutCrashing (0 ms)
[----------] 5 tests from CppSignatureTest (0 ms total)

[----------] Global test environment tear-down
[==========] 5 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 5 tests.
```

#### entry-00011

```sh
/usr/lib64/python3.15/site-packages/torch/test/Dict_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 47 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 46 tests from DictTest
[ RUN      ] DictTest.givenEmptyDict_whenCallingEmpty_thenReturnsTrue
[       OK ] DictTest.givenEmptyDict_whenCallingEmpty_thenReturnsTrue (0 ms)
[ RUN      ] DictTest.givenNonemptyDict_whenCallingEmpty_thenReturnsFalse
[       OK ] DictTest.givenNonemptyDict_whenCallingEmpty_thenReturnsFalse (0 ms)
[ RUN      ] DictTest.givenEmptyDict_whenCallingSize_thenReturnsZero
[       OK ] DictTest.givenEmptyDict_whenCallingSize_thenReturnsZero (0 ms)
[ RUN      ] DictTest.givenNonemptyDict_whenCallingSize_thenReturnsNumberOfElements
[       OK ] DictTest.givenNonemptyDict_whenCallingSize_thenReturnsNumberOfElements (0 ms)
[ RUN      ] DictTest.givenNonemptyDict_whenCallingClear_thenIsEmpty
[       OK ] DictTest.givenNonemptyDict_whenCallingClear_thenIsEmpty (0 ms)
[ RUN      ] DictTest.whenInsertingNewKey_thenReturnsTrueAndIteratorToNewElement
[       OK ] DictTest.whenInsertingNewKey_thenReturnsTrueAndIteratorToNewElement (0 ms)
[ RUN      ] DictTest.whenInsertingExistingKey_thenReturnsFalseAndIteratorToExistingElement
[       OK ] DictTest.whenInsertingExistingKey_thenReturnsFalseAndIteratorToExistingElement (0 ms)
[ RUN      ] DictTest.whenInsertingExistingKey_thenDoesNotModifyDict
[       OK ] DictTest.whenInsertingExistingKey_thenDoesNotModifyDict (0 ms)
[ RUN      ] DictTest.whenInsertOrAssigningNewKey_thenReturnsTrueAndIteratorToNewElement
[       OK ] DictTest.whenInsertOrAssigningNewKey_thenReturnsTrueAndIteratorToNewElement (0 ms)
[ RUN      ] DictTest.whenInsertOrAssigningExistingKey_thenReturnsFalseAndIteratorToChangedElement
[       OK ] DictTest.whenInsertOrAssigningExistingKey_thenReturnsFalseAndIteratorToChangedElement (0 ms)
… 34 output lines omitted here; the complete original log is linked below …
[ RUN      ] DictTest.whenCallingContainsWithNonExistingKey_thenReturnsFalse
[       OK ] DictTest.whenCallingContainsWithNonExistingKey_thenReturnsFalse (0 ms)
[ RUN      ] DictTest.whenCallingReserve_thenDoesntCrash
[       OK ] DictTest.whenCallingReserve_thenDoesntCrash (0 ms)
[ RUN      ] DictTest.whenCopyConstructingDict_thenAreEqual
[       OK ] DictTest.whenCopyConstructingDict_thenAreEqual (0 ms)
[ RUN      ] DictTest.whenCopyAssigningDict_thenAreEqual
[       OK ] DictTest.whenCopyAssigningDict_thenAreEqual (0 ms)
[ RUN      ] DictTest.whenCopyingDict_thenAreEqual
[       OK ] DictTest.whenCopyingDict_thenAreEqual (0 ms)
[ RUN      ] DictTest.whenMoveConstructingDict_thenNewIsCorrect
[       OK ] DictTest.whenMoveConstructingDict_thenNewIsCorrect (0 ms)
[ RUN      ] DictTest.whenMoveAssigningDict_thenNewIsCorrect
[       OK ] DictTest.whenMoveAssigningDict_thenNewIsCorrect (0 ms)
[ RUN      ] DictTest.whenMoveConstructingDict_thenOldIsUnchanged
[       OK ] DictTest.whenMoveConstructingDict_thenOldIsUnchanged (0 ms)
[ RUN      ] DictTest.whenMoveAssigningDict_thenOldIsUnchanged
[       OK ] DictTest.whenMoveAssigningDict_thenOldIsUnchanged (0 ms)
[ RUN      ] DictTest.givenIterator_whenPostfixIncrementing_thenMovesToNextAndReturnsOldPosition
[       OK ] DictTest.givenIterator_whenPostfixIncrementing_thenMovesToNextAndReturnsOldPosition (0 ms)
[ RUN      ] DictTest.givenIterator_whenPrefixIncrementing_thenMovesToNextAndReturnsNewPosition
[       OK ] DictTest.givenIterator_whenPrefixIncrementing_thenMovesToNextAndReturnsNewPosition (0 ms)
[ RUN      ] DictTest.givenEqualIterators_thenAreEqual
[       OK ] DictTest.givenEqualIterators_thenAreEqual (0 ms)
[ RUN      ] DictTest.givenDifferentIterators_thenAreNotEqual
[       OK ] DictTest.givenDifferentIterators_thenAreNotEqual (0 ms)
[ RUN      ] DictTest.givenIterator_whenDereferencing_thenPointsToCorrectElement
[       OK ] DictTest.givenIterator_whenDereferencing_thenPointsToCorrectElement (0 ms)
[ RUN      ] DictTest.givenIterator_whenWritingToValue_thenChangesValue
[       OK ] DictTest.givenIterator_whenWritingToValue_thenChangesValue (0 ms)
[ RUN      ] DictTest.isReferenceType
[       OK ] DictTest.isReferenceType (0 ms)
[ RUN      ] DictTest.copyHasSeparateStorage
[       OK ] DictTest.copyHasSeparateStorage (0 ms)
[ RUN      ] DictTest.dictTensorAsKey
[       OK ] DictTest.dictTensorAsKey (0 ms)
[ RUN      ] DictTest.dictEquality
[       OK ] DictTest.dictEquality (0 ms)
[----------] 46 tests from DictTest (0 ms total)

[----------] 1 test from ListTestIValueBasedList
[ RUN      ] ListTestIValueBasedList.givenIterator_whenWritingToValueFromIterator_thenChangesValue
[       OK ] ListTestIValueBasedList.givenIterator_whenWritingToValueFromIterator_thenChangesValue (0 ms)
[----------] 1 test from ListTestIValueBasedList (0 ms total)

[----------] Global test environment tear-down
[==========] 47 tests from 2 test suites ran. (1 ms total)
[  PASSED  ] 47 tests.
```

#### entry-00012

```sh
/usr/lib64/python3.15/site-packages/torch/test/IListRef_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 21 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 12 tests from ITensorListRefTest
[ RUN      ] ITensorListRefTest.CtorEmpty_IsNone_Throws
[       OK ] ITensorListRefTest.CtorEmpty_IsNone_Throws (0 ms)
[ RUN      ] ITensorListRefTest.CtorBoxed_IsBoxed
[       OK ] ITensorListRefTest.CtorBoxed_IsBoxed (0 ms)
[ RUN      ] ITensorListRefTest.CtorUnboxed_IsUnboxed
[       OK ] ITensorListRefTest.CtorUnboxed_IsUnboxed (0 ms)
[ RUN      ] ITensorListRefTest.CtorUnboxedIndirect_IsUnboxed
[       OK ] ITensorListRefTest.CtorUnboxedIndirect_IsUnboxed (0 ms)
[ RUN      ] ITensorListRefTest.CtorTemp_IsUnboxed
[       OK ] ITensorListRefTest.CtorTemp_IsUnboxed (0 ms)
[ RUN      ] ITensorListRefTest.Boxed_GetConstRefTensor
[       OK ] ITensorListRefTest.Boxed_GetConstRefTensor (0 ms)
[ RUN      ] ITensorListRefTest.Unboxed_GetConstRefTensor
[       OK ] ITensorListRefTest.Unboxed_GetConstRefTensor (0 ms)
[ RUN      ] ITensorListRefTest.Boxed_Equal
[       OK ] ITensorListRefTest.Boxed_Equal (0 ms)
[ RUN      ] ITensorListRefTest.Unboxed_Equal
[       OK ] ITensorListRefTest.Unboxed_Equal (0 ms)
[ RUN      ] ITensorListRefTest.UnboxedIndirect_Equal
[       OK ] ITensorListRefTest.UnboxedIndirect_Equal (0 ms)
[ RUN      ] ITensorListRefTest.BoxedMaterialize_Equal
[       OK ] ITensorListRefTest.BoxedMaterialize_Equal (0 ms)
[ RUN      ] ITensorListRefTest.UnboxedMaterialize_Equal
[       OK ] ITensorListRefTest.UnboxedMaterialize_Equal (0 ms)
[----------] 12 tests from ITensorListRefTest (0 ms total)

[----------] 7 tests from ITensorListRefIteratorTest
[ RUN      ] ITensorListRefIteratorTest.CtorEmpty_ThrowsError
[       OK ] ITensorListRefIteratorTest.CtorEmpty_ThrowsError (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Boxed_GetFirstElement
[       OK ] ITensorListRefIteratorTest.Boxed_GetFirstElement (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Unboxed_GetFirstElement
[       OK ] ITensorListRefIteratorTest.Unboxed_GetFirstElement (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Boxed_Equality
[       OK ] ITensorListRefIteratorTest.Boxed_Equality (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Unboxed_Equality
[       OK ] ITensorListRefIteratorTest.Unboxed_Equality (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Boxed_Iterate
[       OK ] ITensorListRefIteratorTest.Boxed_Iterate (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Unboxed_Iterate
[       OK ] ITensorListRefIteratorTest.Unboxed_Iterate (0 ms)
[----------] 7 tests from ITensorListRefIteratorTest (0 ms total)

[----------] 2 tests from IOptTensorListRefTest
[ RUN      ] IOptTensorListRefTest.Boxed_Iterate
[       OK ] IOptTensorListRefTest.Boxed_Iterate (0 ms)
[ RUN      ] IOptTensorListRefTest.Unboxed_Iterate
[       OK ] IOptTensorListRefTest.Unboxed_Iterate (0 ms)
[----------] 2 tests from IOptTensorListRefTest (0 ms total)

[----------] Global test environment tear-down
[==========] 21 tests from 3 test suites ran. (0 ms total)
[  PASSED  ] 21 tests.
```

#### entry-00013

```sh
/usr/lib64/python3.15/site-packages/torch/test/KernelFunction_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 28 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 28 tests from KernelFunctionTest
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingBoxed_thenWorks (1 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingUnboxed_thenWorks (0 ms)
[----------] 28 tests from KernelFunctionTest (1 ms total)

[----------] Global test environment tear-down
[==========] 28 tests from 1 test suite ran. (1 ms total)
[  PASSED  ] 28 tests.
```

#### entry-00014

```sh
/usr/lib64/python3.15/site-packages/torch/test/List_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 142 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 68 tests from ListTestIValueBasedList
[ RUN      ] ListTestIValueBasedList.givenEmptyList_whenCallingEmpty_thenReturnsTrue
[       OK ] ListTestIValueBasedList.givenEmptyList_whenCallingEmpty_thenReturnsTrue (0 ms)
[ RUN      ] ListTestIValueBasedList.givenNonemptyList_whenCallingEmpty_thenReturnsFalse
[       OK ] ListTestIValueBasedList.givenNonemptyList_whenCallingEmpty_thenReturnsFalse (0 ms)
[ RUN      ] ListTestIValueBasedList.givenEmptyList_whenCallingSize_thenReturnsZero
[       OK ] ListTestIValueBasedList.givenEmptyList_whenCallingSize_thenReturnsZero (0 ms)
[ RUN      ] ListTestIValueBasedList.givenNonemptyList_whenCallingSize_thenReturnsNumberOfElements
[       OK ] ListTestIValueBasedList.givenNonemptyList_whenCallingSize_thenReturnsNumberOfElements (0 ms)
[ RUN      ] ListTestIValueBasedList.givenNonemptyList_whenCallingClear_thenIsEmpty
[       OK ] ListTestIValueBasedList.givenNonemptyList_whenCallingClear_thenIsEmpty (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingGetWithExistingPosition_thenReturnsElement
[       OK ] ListTestIValueBasedList.whenCallingGetWithExistingPosition_thenReturnsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingGetWithNonExistingPosition_thenThrowsException
[       OK ] ListTestIValueBasedList.whenCallingGetWithNonExistingPosition_thenThrowsException (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingExtractWithExistingPosition_thenReturnsElement
[       OK ] ListTestIValueBasedList.whenCallingExtractWithExistingPosition_thenReturnsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingExtractWithExistingPosition_thenListElementBecomesInvalid
[       OK ] ListTestIValueBasedList.whenCallingExtractWithExistingPosition_thenListElementBecomesInvalid (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingExtractWithNonExistingPosition_thenThrowsException
[       OK ] ListTestIValueBasedList.whenCallingExtractWithNonExistingPosition_thenThrowsException (0 ms)
… 227 output lines omitted here; the complete original log is linked below …
[ RUN      ] ListTestNonIValueBasedList.givenDifferentIterators_thenAreNotEqual
[       OK ] ListTestNonIValueBasedList.givenDifferentIterators_thenAreNotEqual (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenDereferencing_thenPointsToCorrectElement
[       OK ] ListTestNonIValueBasedList.givenIterator_whenDereferencing_thenPointsToCorrectElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenAssigningNewValue_thenChangesValue
[       OK ] ListTestNonIValueBasedList.givenIterator_whenAssigningNewValue_thenChangesValue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenAssigningNewValueFromIterator_thenChangesValue
[       OK ] ListTestNonIValueBasedList.givenIterator_whenAssigningNewValueFromIterator_thenChangesValue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenSwappingValuesFromIterator_thenChangesValue
[       OK ] ListTestNonIValueBasedList.givenIterator_whenSwappingValuesFromIterator_thenChangesValue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenOneElementList_whenCallingPopBack_thenIsEmpty
[       OK ] ListTestNonIValueBasedList.givenOneElementList_whenCallingPopBack_thenIsEmpty (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenEmptyList_whenCallingResize_thenResizesAndSetsEmptyValue
[       OK ] ListTestNonIValueBasedList.givenEmptyList_whenCallingResize_thenResizesAndSetsEmptyValue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenEmptyList_whenCallingResizeWithValue_thenResizesAndSetsValue
[       OK ] ListTestNonIValueBasedList.givenEmptyList_whenCallingResizeWithValue_thenResizesAndSetsValue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.isReferenceType
[       OK ] ListTestNonIValueBasedList.isReferenceType (0 ms)
[ RUN      ] ListTestNonIValueBasedList.useCountCountsSharedStorage
[       OK ] ListTestNonIValueBasedList.useCountCountsSharedStorage (0 ms)
[ RUN      ] ListTestNonIValueBasedList.emplaceConvertsToTheElementType
[       OK ] ListTestNonIValueBasedList.emplaceConvertsToTheElementType (0 ms)
[ RUN      ] ListTestNonIValueBasedList.copyHasSeparateStorage
[       OK ] ListTestNonIValueBasedList.copyHasSeparateStorage (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenEqualLists_thenIsEqual
[       OK ] ListTestNonIValueBasedList.givenEqualLists_thenIsEqual (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenDifferentLists_thenIsNotEqual
[       OK ] ListTestNonIValueBasedList.givenDifferentLists_thenIsNotEqual (0 ms)
[ RUN      ] ListTestNonIValueBasedList.isChecksIdentity
[       OK ] ListTestNonIValueBasedList.isChecksIdentity (0 ms)
[ RUN      ] ListTestNonIValueBasedList.sameValueDifferentStorage_thenIsReturnsFalse
[       OK ] ListTestNonIValueBasedList.sameValueDifferentStorage_thenIsReturnsFalse (0 ms)
[----------] 70 tests from ListTestNonIValueBasedList (0 ms total)

[----------] 4 tests from ListTest
[ RUN      ] ListTest.canAccessStringByReference
[       OK ] ListTest.canAccessStringByReference (0 ms)
[ RUN      ] ListTest.canAccessOptionalStringByReference
[       OK ] ListTest.canAccessOptionalStringByReference (0 ms)
[ RUN      ] ListTest.canAccessTensorByReference
[       OK ] ListTest.canAccessTensorByReference (0 ms)
[ RUN      ] ListTest.toTypedList
[       OK ] ListTest.toTypedList (0 ms)
[----------] 4 tests from ListTest (0 ms total)

[----------] Global test environment tear-down
[==========] 142 tests from 3 test suites ran. (1 ms total)
[  PASSED  ] 142 tests.
```

#### entry-00015

```sh
/usr/lib64/python3.15/site-packages/torch/test/MaybeOwned_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 30 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 10 tests from MaybeOwnedTest/0, where TypeParam = c10::intrusive_ptr<(anonymous namespace)::MyString,c10::detail::intrusive_target_default_null_type<(anonymous namespace)::MyString> >
[ RUN      ] MaybeOwnedTest/0.SimpleDereferencingString
[       OK ] MaybeOwnedTest/0.SimpleDereferencingString (0 ms)
[ RUN      ] MaybeOwnedTest/0.DefaultCtor
[       OK ] MaybeOwnedTest/0.DefaultCtor (0 ms)
[ RUN      ] MaybeOwnedTest/0.CopyConstructor
[       OK ] MaybeOwnedTest/0.CopyConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/0.MoveDereferencing
[       OK ] MaybeOwnedTest/0.MoveDereferencing (0 ms)
[ RUN      ] MaybeOwnedTest/0.MoveConstructor
[       OK ] MaybeOwnedTest/0.MoveConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/0.CopyAssignmentIntoOwned
[       OK ] MaybeOwnedTest/0.CopyAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/0.CopyAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/0.CopyAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/0.MoveAssignmentIntoOwned
[       OK ] MaybeOwnedTest/0.MoveAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/0.MoveAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/0.MoveAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/0.SelfAssignment
[       OK ] MaybeOwnedTest/0.SelfAssignment (0 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ RUN      ] MaybeOwnedTest/1.SimpleDereferencingString
[       OK ] MaybeOwnedTest/1.SimpleDereferencingString (0 ms)
[ RUN      ] MaybeOwnedTest/1.DefaultCtor
[       OK ] MaybeOwnedTest/1.DefaultCtor (0 ms)
[ RUN      ] MaybeOwnedTest/1.CopyConstructor
[       OK ] MaybeOwnedTest/1.CopyConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/1.MoveDereferencing
[       OK ] MaybeOwnedTest/1.MoveDereferencing (1 ms)
[ RUN      ] MaybeOwnedTest/1.MoveConstructor
[       OK ] MaybeOwnedTest/1.MoveConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/1.CopyAssignmentIntoOwned
[       OK ] MaybeOwnedTest/1.CopyAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/1.CopyAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/1.CopyAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/1.MoveAssignmentIntoOwned
[       OK ] MaybeOwnedTest/1.MoveAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/1.MoveAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/1.MoveAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/1.SelfAssignment
[       OK ] MaybeOwnedTest/1.SelfAssignment (0 ms)
[----------] 10 tests from MaybeOwnedTest/1 (2 ms total)

[----------] 10 tests from MaybeOwnedTest/2, where TypeParam = c10::IValue
[ RUN      ] MaybeOwnedTest/2.SimpleDereferencingString
[       OK ] MaybeOwnedTest/2.SimpleDereferencingString (0 ms)
[ RUN      ] MaybeOwnedTest/2.DefaultCtor
[       OK ] MaybeOwnedTest/2.DefaultCtor (0 ms)
[ RUN      ] MaybeOwnedTest/2.CopyConstructor
[       OK ] MaybeOwnedTest/2.CopyConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/2.MoveDereferencing
[       OK ] MaybeOwnedTest/2.MoveDereferencing (0 ms)
[ RUN      ] MaybeOwnedTest/2.MoveConstructor
[       OK ] MaybeOwnedTest/2.MoveConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/2.CopyAssignmentIntoOwned
[       OK ] MaybeOwnedTest/2.CopyAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/2.CopyAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/2.CopyAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/2.MoveAssignmentIntoOwned
[       OK ] MaybeOwnedTest/2.MoveAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/2.MoveAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/2.MoveAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/2.SelfAssignment
[       OK ] MaybeOwnedTest/2.SelfAssignment (0 ms)
[----------] 10 tests from MaybeOwnedTest/2 (0 ms total)

[----------] Global test environment tear-down
[==========] 30 tests from 3 test suites ran. (2 ms total)
[  PASSED  ] 30 tests.
```

#### entry-00016

```sh
/usr/lib64/python3.15/site-packages/torch/test/StorageUtils_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from StorageUtilsTest
[ RUN      ] StorageUtilsTest.shm_storage_refcount
[       OK ] StorageUtilsTest.shm_storage_refcount (1 ms)
[----------] 1 test from StorageUtilsTest (1 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (1 ms total)
[  PASSED  ] 1 test.
```

#### entry-00017

```sh
/usr/lib64/python3.15/site-packages/torch/test/accelerator_graph_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from AcceleratorGraphTest
[ RUN      ] AcceleratorGraphTest.graphRegistrationAndCapture
[       OK ] AcceleratorGraphTest.graphRegistrationAndCapture (0 ms)
[----------] 1 test from AcceleratorGraphTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00018

```sh
/usr/lib64/python3.15/site-packages/torch/test/apply_utils_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 6 tests from ApplyUtilsTest
[ RUN      ] ApplyUtilsTest.Contiguous2D
[       OK ] ApplyUtilsTest.Contiguous2D (3 ms)
[ RUN      ] ApplyUtilsTest.Small2D
[       OK ] ApplyUtilsTest.Small2D (0 ms)
[ RUN      ] ApplyUtilsTest._2D
[       OK ] ApplyUtilsTest._2D (1 ms)
[ RUN      ] ApplyUtilsTest._3D
[       OK ] ApplyUtilsTest._3D (0 ms)
[ RUN      ] ApplyUtilsTest.Medium3D
[       OK ] ApplyUtilsTest.Medium3D (0 ms)
[ RUN      ] ApplyUtilsTest._10D
[       OK ] ApplyUtilsTest._10D (68 ms)
[----------] 6 tests from ApplyUtilsTest (74 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (74 ms total)
[  PASSED  ] 6 tests.
```

#### entry-00019

```sh
/usr/lib64/python3.15/site-packages/torch/test/atest
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 16 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 16 tests from atest
[ RUN      ] atest.operators
[       OK ] atest.operators (0 ms)
[ RUN      ] atest.logical_and_operators
[       OK ] atest.logical_and_operators (0 ms)
[ RUN      ] atest.logical_or_operators
[       OK ] atest.logical_or_operators (0 ms)
[ RUN      ] atest.logical_xor_operators
[       OK ] atest.logical_xor_operators (0 ms)
[ RUN      ] atest.lt_operators
[       OK ] atest.lt_operators (0 ms)
[ RUN      ] atest.le_operators
[       OK ] atest.le_operators (0 ms)
[ RUN      ] atest.gt_operators
[       OK ] atest.gt_operators (0 ms)
[ RUN      ] atest.ge_operators
[       OK ] atest.ge_operators (0 ms)
[ RUN      ] atest.eq_operators
[       OK ] atest.eq_operators (0 ms)
[ RUN      ] atest.ne_operators
[       OK ] atest.ne_operators (0 ms)
[ RUN      ] atest.add_operators
[       OK ] atest.add_operators (0 ms)
[ RUN      ] atest.max_operators
[       OK ] atest.max_operators (0 ms)
[ RUN      ] atest.min_operators
[       OK ] atest.min_operators (0 ms)
[ RUN      ] atest.sigmoid_backward_operator
[       OK ] atest.sigmoid_backward_operator (0 ms)
[ RUN      ] atest.fmod_tensor_operators
[       OK ] atest.fmod_tensor_operators (0 ms)
[ RUN      ] atest.atest
[       OK ] atest.atest (0 ms)
[----------] 16 tests from atest (3 ms total)

[----------] Global test environment tear-down
[==========] 16 tests from 1 test suite ran. (3 ms total)
[  PASSED  ] 16 tests.
```

#### entry-00020

```sh
/usr/lib64/python3.15/site-packages/torch/test/backend_fallback_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from BackendFallbackTest
[ RUN      ] BackendFallbackTest.TestBackendFallbackWithMode
[       OK ] BackendFallbackTest.TestBackendFallbackWithMode (11 ms)
[ RUN      ] BackendFallbackTest.TestBackendFallbackWithWrapper
[       OK ] BackendFallbackTest.TestBackendFallbackWithWrapper (4 ms)
[ RUN      ] BackendFallbackTest.TestFallthroughBackendFallback
[       OK ] BackendFallbackTest.TestFallthroughBackendFallback (4 ms)
[----------] 3 tests from BackendFallbackTest (19 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (19 ms total)
[  PASSED  ] 3 tests.
```

#### entry-00021

```sh
/usr/lib64/python3.15/site-packages/torch/test/basic
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 8 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 8 tests from BasicTest
[ RUN      ] BasicTest.BasicTestCPU
   5 ms
   0 ms
   1 ms
[       OK ] BasicTest.BasicTestCPU (16 ms)
[ RUN      ] BasicTest.BasicTestHalfCPU
   2 ms
   0 ms
   0 ms
[       OK ] BasicTest.BasicTestHalfCPU (5 ms)
[ RUN      ] BasicTest.BasicTestCUDA
[       OK ] BasicTest.BasicTestCUDA (0 ms)
[ RUN      ] BasicTest.FactoryMethodsTest
[       OK ] BasicTest.FactoryMethodsTest (0 ms)
[ RUN      ] BasicTest.BasicStdTestCPU
Simple example: called once
throw: call_once will retry
Didn't throw, call_once will not attempt again
[       OK ] BasicTest.BasicStdTestCPU (2 ms)
[ RUN      ] BasicTest.TestForBlobResizeCPU
[       OK ] BasicTest.TestForBlobResizeCPU (0 ms)
[ RUN      ] BasicTest.TestForBlobStridesResizeCPU
[       OK ] BasicTest.TestForBlobStridesResizeCPU (0 ms)
[ RUN      ] BasicTest.TestForBlobStridesOverflow
[       OK ] BasicTest.TestForBlobStridesOverflow (2 ms)
[----------] 8 tests from BasicTest (25 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 1 test suite ran. (26 ms total)
[  PASSED  ] 8 tests.
```

#### entry-00022

```sh
/usr/lib64/python3.15/site-packages/torch/test/broadcast_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from BroadcastTest
[ RUN      ] BroadcastTest.Broadcast
[       OK ] BroadcastTest.Broadcast (1 ms)
[----------] 1 test from BroadcastTest (1 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

#### entry-00023

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_AllocatorConfig_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from AllocatorConfigTest
[ RUN      ] AllocatorConfigTest.allocator_config_test
[       OK ] AllocatorConfigTest.allocator_config_test (0 ms)
[----------] 1 test from AllocatorConfigTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00024

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ArrayRef_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from ArrayRefTest
[ RUN      ] ArrayRefTest.ctor_from_container_test
[       OK ] ArrayRefTest.ctor_from_container_test (0 ms)
[----------] 1 test from ArrayRefTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00025

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Bitset_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 12 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 12 tests from BitsetTest
[ RUN      ] BitsetTest.givenEmptyBitset_whenGettingBit_thenIsZero
[       OK ] BitsetTest.givenEmptyBitset_whenGettingBit_thenIsZero (0 ms)
[ RUN      ] BitsetTest.givenEmptyBitset_whenUnsettingBit_thenIsZero
[       OK ] BitsetTest.givenEmptyBitset_whenUnsettingBit_thenIsZero (0 ms)
[ RUN      ] BitsetTest.givenEmptyBitset_whenSettingAndUnsettingBit_thenIsZero
[       OK ] BitsetTest.givenEmptyBitset_whenSettingAndUnsettingBit_thenIsZero (0 ms)
[ RUN      ] BitsetTest.givenEmptyBitset_whenSettingBit_thenIsSet
[       OK ] BitsetTest.givenEmptyBitset_whenSettingBit_thenIsSet (0 ms)
[ RUN      ] BitsetTest.givenEmptyBitset_whenSettingBit_thenOthersStayUnset
[       OK ] BitsetTest.givenEmptyBitset_whenSettingBit_thenOthersStayUnset (0 ms)
[ RUN      ] BitsetTest.givenNonemptyBitset_whenSettingBit_thenIsSet
[       OK ] BitsetTest.givenNonemptyBitset_whenSettingBit_thenIsSet (0 ms)
[ RUN      ] BitsetTest.givenNonemptyBitset_whenSettingBit_thenOthersStayAtOldValue
[       OK ] BitsetTest.givenNonemptyBitset_whenSettingBit_thenOthersStayAtOldValue (0 ms)
[ RUN      ] BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenIsUnset
[       OK ] BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenIsUnset (0 ms)
[ RUN      ] BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenOthersStayAtOldValue
[       OK ] BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenOthersStayAtOldValue (0 ms)
[ RUN      ] BitsetTest.givenEmptyBitset_whenCallingForEachBit_thenDoesntCall
[       OK ] BitsetTest.givenEmptyBitset_whenCallingForEachBit_thenDoesntCall (0 ms)
[ RUN      ] BitsetTest.givenBitsetWithOneBitSet_whenCallingForEachBit_thenCallsForEachBit
[       OK ] BitsetTest.givenBitsetWithOneBitSet_whenCallingForEachBit_thenCallsForEachBit (0 ms)
[ RUN      ] BitsetTest.givenBitsetWithMultipleBitsSet_whenCallingForEachBit_thenCallsForEachBit
[       OK ] BitsetTest.givenBitsetWithMultipleBitsSet_whenCallingForEachBit_thenCallsForEachBit (0 ms)
[----------] 12 tests from BitsetTest (0 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 12 tests.
```

#### entry-00026

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_CPUCachingAllocator_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from CPUCachingAllocatorTest
[ RUN      ] CPUCachingAllocatorTest.LiveAllocationSurvivesAllocatorDestruction
[       OK ] CPUCachingAllocatorTest.LiveAllocationSurvivesAllocatorDestruction (0 ms)
[----------] 1 test from CPUCachingAllocatorTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00027

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_CompileTimeFunctionPointer_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from CompileTimeFunctionPointerTest
[ RUN      ] CompileTimeFunctionPointerTest.runFunctionThroughType
[       OK ] CompileTimeFunctionPointerTest.runFunctionThroughType (0 ms)
[ RUN      ] CompileTimeFunctionPointerTest.runFunctionThroughValue
[       OK ] CompileTimeFunctionPointerTest.runFunctionThroughValue (0 ms)
[----------] 2 tests from CompileTimeFunctionPointerTest (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 2 tests.
```

#### entry-00028

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ConstexprCrc_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
This test program does NOT link in any test case. Please make sure this is intended.
[==========] Running 0 tests from 0 test suites.
[==========] 0 tests from 0 test suites ran. (0 ms total)
[  PASSED  ] 0 tests.
```

#### entry-00029

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_DeadlockDetection_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from DeadlockDetection
[ RUN      ] DeadlockDetection.basic
[       OK ] DeadlockDetection.basic (0 ms)
[ RUN      ] DeadlockDetection.disable
[       OK ] DeadlockDetection.disable (0 ms)
[----------] 2 tests from DeadlockDetection (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 2 tests.
```

#### entry-00030

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_DeviceGuard_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 1 test from DeviceGuard
[ RUN      ] DeviceGuard.ResetDeviceDifferentDeviceType
[       OK ] DeviceGuard.ResetDeviceDifferentDeviceType (0 ms)
[----------] 1 test from DeviceGuard (0 ms total)

[----------] 1 test from OptionalDeviceGuard
[ RUN      ] OptionalDeviceGuard.ResetDeviceDifferentDeviceType
[       OK ] OptionalDeviceGuard.ResetDeviceDifferentDeviceType (0 ms)
[----------] 1 test from OptionalDeviceGuard (0 ms total)

[----------] 1 test from EnsureCUDADeviceGuard
[ RUN      ] EnsureCUDADeviceGuard.NoUseAfterFreeWhenThreadsExit
[       OK ] EnsureCUDADeviceGuard.NoUseAfterFreeWhenThreadsExit (0 ms)
[----------] 1 test from EnsureCUDADeviceGuard (0 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 3 test suites ran. (1 ms total)
[  PASSED  ] 3 tests.
```

#### entry-00031

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Device_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from DeviceTest
[ RUN      ] DeviceTest.BasicConstruction
[       OK ] DeviceTest.BasicConstruction (0 ms)
[----------] 1 test from DeviceTest (0 ms total)

[----------] 2 tests from DeviceTypeTest
[ RUN      ] DeviceTypeTest.PrivateUseOneDeviceType
[       OK ] DeviceTypeTest.PrivateUseOneDeviceType (0 ms)
[ RUN      ] DeviceTypeTest.PrivateUseOneRegister
[       OK ] DeviceTypeTest.PrivateUseOneRegister (0 ms)
[----------] 2 tests from DeviceTypeTest (0 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 3 tests.
```

#### entry-00032

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_DispatchKeySet_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 17 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 17 tests from DispatchKeySet
[ RUN      ] DispatchKeySet.ShowSemantics
[       OK ] DispatchKeySet.ShowSemantics (0 ms)
[ RUN      ] DispatchKeySet.Empty
[       OK ] DispatchKeySet.Empty (0 ms)
[ RUN      ] DispatchKeySet.SingletonBackendComponent
[       OK ] DispatchKeySet.SingletonBackendComponent (0 ms)
[ RUN      ] DispatchKeySet.SingletonFunctionalityKeys
[       OK ] DispatchKeySet.SingletonFunctionalityKeys (0 ms)
[ RUN      ] DispatchKeySet.SingletonPerBackendFunctionalityKeys
[       OK ] DispatchKeySet.SingletonPerBackendFunctionalityKeys (0 ms)
[ RUN      ] DispatchKeySet.DoubletonPerBackend
[       OK ] DispatchKeySet.DoubletonPerBackend (1 ms)
[ RUN      ] DispatchKeySet.Full
[       OK ] DispatchKeySet.Full (0 ms)
[ RUN      ] DispatchKeySet.IteratorBasicOps
[       OK ] DispatchKeySet.IteratorBasicOps (0 ms)
[ RUN      ] DispatchKeySet.getHighestPriorityBackendTypeId
[       OK ] DispatchKeySet.getHighestPriorityBackendTypeId (0 ms)
[ RUN      ] DispatchKeySet.IteratorEmpty
[       OK ] DispatchKeySet.IteratorEmpty (0 ms)
[ RUN      ] DispatchKeySet.IteratorCrossProduct
[       OK ] DispatchKeySet.IteratorCrossProduct (0 ms)
[ RUN      ] DispatchKeySet.IteratorFull
[       OK ] DispatchKeySet.IteratorFull (0 ms)
[ RUN      ] DispatchKeySet.FailAtEndIterator
[       OK ] DispatchKeySet.FailAtEndIterator (0 ms)
[ RUN      ] DispatchKeySet.TestBackendComponentToString
[       OK ] DispatchKeySet.TestBackendComponentToString (0 ms)
[ RUN      ] DispatchKeySet.TestEndOfRuntimeBackendKeysAccurate
[       OK ] DispatchKeySet.TestEndOfRuntimeBackendKeysAccurate (0 ms)
[ RUN      ] DispatchKeySet.TestFunctionalityDispatchKeyToString
[       OK ] DispatchKeySet.TestFunctionalityDispatchKeyToString (0 ms)
[ RUN      ] DispatchKeySet.TestGetRuntimeDispatchKeySet
[       OK ] DispatchKeySet.TestGetRuntimeDispatchKeySet (0 ms)
[----------] 17 tests from DispatchKeySet (2 ms total)

[----------] Global test environment tear-down
[==========] 17 tests from 1 test suite ran. (2 ms total)
[  PASSED  ] 17 tests.
```

#### entry-00033

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Enumerate_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 18 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 18 tests from Enumerate
[ RUN      ] Enumerate.Basic
[       OK ] Enumerate.Basic (0 ms)
[ RUN      ] Enumerate.BasicRRef
[       OK ] Enumerate.BasicRRef (0 ms)
[ RUN      ] Enumerate.BasicConst
[       OK ] Enumerate.BasicConst (0 ms)
[ RUN      ] Enumerate.BasicConstRef
[       OK ] Enumerate.BasicConstRef (0 ms)
[ RUN      ] Enumerate.BasicConstRRef
[       OK ] Enumerate.BasicConstRRef (0 ms)
[ RUN      ] Enumerate.BasicVecBool
[       OK ] Enumerate.BasicVecBool (0 ms)
[ RUN      ] Enumerate.BasicVecBoolRRef
[       OK ] Enumerate.BasicVecBoolRRef (0 ms)
[ RUN      ] Enumerate.Temporary
[       OK ] Enumerate.Temporary (0 ms)
[ RUN      ] Enumerate.BasicConstArg
[       OK ] Enumerate.BasicConstArg (0 ms)
[ RUN      ] Enumerate.TemporaryConstEnumerate
[       OK ] Enumerate.TemporaryConstEnumerate (0 ms)
[ RUN      ] Enumerate.EmptyRange
[       OK ] Enumerate.EmptyRange (0 ms)
[ RUN      ] Enumerate.Cpp17Support
[       OK ] Enumerate.Cpp17Support (0 ms)
[ RUN      ] Enumerate.Cpp17StructuredBindingConstRef
[       OK ] Enumerate.Cpp17StructuredBindingConstRef (0 ms)
[ RUN      ] Enumerate.Cpp17StructuredBindingConstRRef
[       OK ] Enumerate.Cpp17StructuredBindingConstRRef (0 ms)
[ RUN      ] Enumerate.Cpp17StructuredBindingConstVector
[       OK ] Enumerate.Cpp17StructuredBindingConstVector (0 ms)
[ RUN      ] Enumerate.Cpp17StructuredBindingModify
[       OK ] Enumerate.Cpp17StructuredBindingModify (0 ms)
[ RUN      ] Enumerate.BasicConstexpr
[       OK ] Enumerate.BasicConstexpr (0 ms)
[ RUN      ] Enumerate.Cpp17StructuredBindingConstexpr
[       OK ] Enumerate.Cpp17StructuredBindingConstexpr (0 ms)
[----------] 18 tests from Enumerate (0 ms total)

[----------] Global test environment tear-down
[==========] 18 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 18 tests.
```

#### entry-00034

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Half_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from HalfConversionTest
[ RUN      ] HalfConversionTest.TestPorableConversion
[       OK ] HalfConversionTest.TestPorableConversion (0 ms)
[----------] 1 test from HalfConversionTest (0 ms total)

[----------] 2 tests from HalfConversion
[ RUN      ] HalfConversion.TestNativeConversionToFloat
[       OK ] HalfConversion.TestNativeConversionToFloat (0 ms)
[ RUN      ] HalfConversion.TestNativeConversionToHalf
[       OK ] HalfConversion.TestNativeConversionToHalf (0 ms)
[----------] 2 tests from HalfConversion (1 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 2 test suites ran. (1 ms total)
[  PASSED  ] 3 tests.
```

#### entry-00035

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_InlineDeviceGuard_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 9 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 5 tests from InlineDeviceGuard
[ RUN      ] InlineDeviceGuard.Constructor
[       OK ] InlineDeviceGuard.Constructor (0 ms)
[ RUN      ] InlineDeviceGuard.ConstructorError
[       OK ] InlineDeviceGuard.ConstructorError (0 ms)
[ RUN      ] InlineDeviceGuard.SetDevice
[       OK ] InlineDeviceGuard.SetDevice (0 ms)
[ RUN      ] InlineDeviceGuard.ResetDevice
[       OK ] InlineDeviceGuard.ResetDevice (0 ms)
[ RUN      ] InlineDeviceGuard.SetIndex
[       OK ] InlineDeviceGuard.SetIndex (0 ms)
[----------] 5 tests from InlineDeviceGuard (0 ms total)

[----------] 4 tests from InlineOptionalDeviceGuard
[ RUN      ] InlineOptionalDeviceGuard.Constructor
[       OK ] InlineOptionalDeviceGuard.Constructor (0 ms)
[ RUN      ] InlineOptionalDeviceGuard.NullaryConstructor
[       OK ] InlineOptionalDeviceGuard.NullaryConstructor (0 ms)
[ RUN      ] InlineOptionalDeviceGuard.SetDevice
[       OK ] InlineOptionalDeviceGuard.SetDevice (0 ms)
[ RUN      ] InlineOptionalDeviceGuard.SetIndex
[       OK ] InlineOptionalDeviceGuard.SetIndex (0 ms)
[----------] 4 tests from InlineOptionalDeviceGuard (0 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 9 tests.
```

#### entry-00036

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_InlineStreamGuard_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 8 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 4 tests from InlineStreamGuard
[ RUN      ] InlineStreamGuard.Constructor
[       OK ] InlineStreamGuard.Constructor (0 ms)
[ RUN      ] InlineStreamGuard.ResetStreamSameSameDevice
[       OK ] InlineStreamGuard.ResetStreamSameSameDevice (0 ms)
[ RUN      ] InlineStreamGuard.ResetStreamDifferentSameDevice
[       OK ] InlineStreamGuard.ResetStreamDifferentSameDevice (0 ms)
[ RUN      ] InlineStreamGuard.ResetStreamDifferentDevice
[       OK ] InlineStreamGuard.ResetStreamDifferentDevice (0 ms)
[----------] 4 tests from InlineStreamGuard (0 ms total)

[----------] 3 tests from InlineOptionalStreamGuard
[ RUN      ] InlineOptionalStreamGuard.Constructor
[       OK ] InlineOptionalStreamGuard.Constructor (0 ms)
[ RUN      ] InlineOptionalStreamGuard.ResetStreamSameDevice
[       OK ] InlineOptionalStreamGuard.ResetStreamSameDevice (0 ms)
[ RUN      ] InlineOptionalStreamGuard.ResetStreamDifferentDevice
[       OK ] InlineOptionalStreamGuard.ResetStreamDifferentDevice (0 ms)
[----------] 3 tests from InlineOptionalStreamGuard (0 ms total)

[----------] 1 test from InlineMultiStreamGuard
[ RUN      ] InlineMultiStreamGuard.Constructor
[       OK ] InlineMultiStreamGuard.Constructor (0 ms)
[----------] 1 test from InlineMultiStreamGuard (0 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 3 test suites ran. (0 ms total)
[  PASSED  ] 8 tests.
```

#### entry-00037

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_IntrusiveList_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 7 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 7 tests from IntrusiveList
[ RUN      ] IntrusiveList.TestInsert
[       OK ] IntrusiveList.TestInsert (0 ms)
[ RUN      ] IntrusiveList.TestUnlink
[       OK ] IntrusiveList.TestUnlink (0 ms)
[ RUN      ] IntrusiveList.TestMoveElement
[       OK ] IntrusiveList.TestMoveElement (0 ms)
[ RUN      ] IntrusiveList.TestEmpty
[       OK ] IntrusiveList.TestEmpty (0 ms)
[ RUN      ] IntrusiveList.TestUnlinkUnlinked
[       OK ] IntrusiveList.TestUnlinkUnlinked (0 ms)
[ RUN      ] IntrusiveList.TestInitializerListCtro
[       OK ] IntrusiveList.TestInitializerListCtro (0 ms)
[ RUN      ] IntrusiveList.TestNullListIterator
[       OK ] IntrusiveList.TestNullListIterator (0 ms)
[----------] 7 tests from IntrusiveList (0 ms total)

[----------] Global test environment tear-down
[==========] 7 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 7 tests.
```

#### entry-00038

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_LeftRight_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 12 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 12 tests from LeftRightTest
[ RUN      ] LeftRightTest.givenInt_whenWritingAndReading_thenChangesArePresent
[       OK ] LeftRightTest.givenInt_whenWritingAndReading_thenChangesArePresent (0 ms)
[ RUN      ] LeftRightTest.givenVector_whenWritingAndReading_thenChangesArePresent
[       OK ] LeftRightTest.givenVector_whenWritingAndReading_thenChangesArePresent (0 ms)
[ RUN      ] LeftRightTest.givenVector_whenWritingReturnsValue_thenValueIsReturned
[       OK ] LeftRightTest.givenVector_whenWritingReturnsValue_thenValueIsReturned (0 ms)
[ RUN      ] LeftRightTest.readsCanBeConcurrent
[       OK ] LeftRightTest.readsCanBeConcurrent (0 ms)
[ RUN      ] LeftRightTest.writesCanBeConcurrentWithReads_readThenWrite
[       OK ] LeftRightTest.writesCanBeConcurrentWithReads_readThenWrite (0 ms)
[ RUN      ] LeftRightTest.writesCanBeConcurrentWithReads_writeThenRead
[       OK ] LeftRightTest.writesCanBeConcurrentWithReads_writeThenRead (0 ms)
[ RUN      ] LeftRightTest.writesCannotBeConcurrentWithWrites
[       OK ] LeftRightTest.writesCannotBeConcurrentWithWrites (101 ms)
[ RUN      ] LeftRightTest.whenReadThrowsException_thenThrowsThrough
[       OK ] LeftRightTest.whenReadThrowsException_thenThrowsThrough (0 ms)
[ RUN      ] LeftRightTest.whenWriteThrowsException_thenThrowsThrough
[       OK ] LeftRightTest.whenWriteThrowsException_thenThrowsThrough (0 ms)
[ RUN      ] LeftRightTest.givenInt_whenWriteThrowsExceptionOnFirstCall_thenResetsToOldState
[       OK ] LeftRightTest.givenInt_whenWriteThrowsExceptionOnFirstCall_thenResetsToOldState (0 ms)
[ RUN      ] LeftRightTest.givenInt_whenWriteThrowsExceptionOnSecondCall_thenKeepsNewState
[       OK ] LeftRightTest.givenInt_whenWriteThrowsExceptionOnSecondCall_thenKeepsNewState (0 ms)
[ RUN      ] LeftRightTest.givenVector_whenWriteThrowsException_thenResetsToOldState
[       OK ] LeftRightTest.givenVector_whenWriteThrowsException_thenResetsToOldState (0 ms)
[----------] 12 tests from LeftRightTest (104 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 1 test suite ran. (104 ms total)
[  PASSED  ] 12 tests.
```

#### entry-00039

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_NetworkFlow_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 7 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 7 tests from NetworkFlowTest
[ RUN      ] NetworkFlowTest.basic
[       OK ] NetworkFlowTest.basic (0 ms)
[ RUN      ] NetworkFlowTest.loop
[       OK ] NetworkFlowTest.loop (0 ms)
[ RUN      ] NetworkFlowTest.disconnected_vertices
[       OK ] NetworkFlowTest.disconnected_vertices (0 ms)
[ RUN      ] NetworkFlowTest.invalid_endpoints
[       OK ] NetworkFlowTest.invalid_endpoints (0 ms)
[ RUN      ] NetworkFlowTest.unbounded
[       OK ] NetworkFlowTest.unbounded (0 ms)
[ RUN      ] NetworkFlowTest.overflow
[       OK ] NetworkFlowTest.overflow (0 ms)
[ RUN      ] NetworkFlowTest.reverse_edge
[       OK ] NetworkFlowTest.reverse_edge (0 ms)
[----------] 7 tests from NetworkFlowTest (0 ms total)

[----------] Global test environment tear-down
[==========] 7 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 7 tests.
```

#### entry-00040

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Scalar_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from ScalarTest
[ RUN      ] ScalarTest.UnsignedConstructor
[       OK ] ScalarTest.UnsignedConstructor (0 ms)
[ RUN      ] ScalarTest.Equality
[       OK ] ScalarTest.Equality (0 ms)
[ RUN      ] ScalarTest.LongsAndLongLongs
[       OK ] ScalarTest.LongsAndLongLongs (0 ms)
[----------] 3 tests from ScalarTest (0 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 3 tests.
```

#### entry-00041

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Semaphore_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from SemaphoreTest
[ RUN      ] SemaphoreTest.TestConcurrency
[       OK ] SemaphoreTest.TestConcurrency (5 ms)
[----------] 1 test from SemaphoreTest (5 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (5 ms total)
[  PASSED  ] 1 test.
```

#### entry-00042

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_SizesAndStrides_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 18 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 18 tests from SizesAndStridesTest
[ RUN      ] SizesAndStridesTest.DefaultConstructor
[       OK ] SizesAndStridesTest.DefaultConstructor (0 ms)
[ RUN      ] SizesAndStridesTest.SetSizes
[       OK ] SizesAndStridesTest.SetSizes (0 ms)
[ RUN      ] SizesAndStridesTest.Resize
[       OK ] SizesAndStridesTest.Resize (0 ms)
[ RUN      ] SizesAndStridesTest.SetAtIndex
[       OK ] SizesAndStridesTest.SetAtIndex (0 ms)
[ RUN      ] SizesAndStridesTest.SetAtIterator
[       OK ] SizesAndStridesTest.SetAtIterator (0 ms)
[ RUN      ] SizesAndStridesTest.SetViaData
[       OK ] SizesAndStridesTest.SetViaData (0 ms)
[ RUN      ] SizesAndStridesTest.MoveConstructor
[       OK ] SizesAndStridesTest.MoveConstructor (0 ms)
[ RUN      ] SizesAndStridesTest.CopyConstructor
[       OK ] SizesAndStridesTest.CopyConstructor (0 ms)
[ RUN      ] SizesAndStridesTest.CopyAssignmentSmallToSmall
[       OK ] SizesAndStridesTest.CopyAssignmentSmallToSmall (0 ms)
[ RUN      ] SizesAndStridesTest.MoveAssignmentSmallToSmall
[       OK ] SizesAndStridesTest.MoveAssignmentSmallToSmall (0 ms)
[ RUN      ] SizesAndStridesTest.CopyAssignmentSmallToBig
[       OK ] SizesAndStridesTest.CopyAssignmentSmallToBig (0 ms)
[ RUN      ] SizesAndStridesTest.MoveAssignmentSmallToBig
[       OK ] SizesAndStridesTest.MoveAssignmentSmallToBig (0 ms)
[ RUN      ] SizesAndStridesTest.CopyAssignmentBigToBig
[       OK ] SizesAndStridesTest.CopyAssignmentBigToBig (0 ms)
[ RUN      ] SizesAndStridesTest.MoveAssignmentBigToBig
[       OK ] SizesAndStridesTest.MoveAssignmentBigToBig (0 ms)
[ RUN      ] SizesAndStridesTest.CopyAssignmentBigToSmall
[       OK ] SizesAndStridesTest.CopyAssignmentBigToSmall (0 ms)
[ RUN      ] SizesAndStridesTest.MoveAssignmentBigToSmall
[       OK ] SizesAndStridesTest.MoveAssignmentBigToSmall (0 ms)
[ RUN      ] SizesAndStridesTest.CopyAssignmentSelf
[       OK ] SizesAndStridesTest.CopyAssignmentSelf (0 ms)
[ RUN      ] SizesAndStridesTest.MoveAssignmentSelf
[       OK ] SizesAndStridesTest.MoveAssignmentSelf (0 ms)
[----------] 18 tests from SizesAndStridesTest (0 ms total)

[----------] Global test environment tear-down
[==========] 18 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 18 tests.
```

#### entry-00043

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_StreamGuard_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
This test program does NOT link in any test case. Please make sure this is intended.
[==========] Running 0 tests from 0 test suites.
[==========] 0 tests from 0 test suites ran. (0 ms total)
[  PASSED  ] 0 tests.
```

#### entry-00044

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_SymInt_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 11 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 11 tests from SymIntTest
[ RUN      ] SymIntTest.ConcreteInts
[       OK ] SymIntTest.ConcreteInts (0 ms)
[ RUN      ] SymIntTest.CheckRange
[       OK ] SymIntTest.CheckRange (0 ms)
[ RUN      ] SymIntTest.Overflows
[       OK ] SymIntTest.Overflows (0 ms)
[ RUN      ] SymIntTest.BinaryPlus
[       OK ] SymIntTest.BinaryPlus (0 ms)
[ RUN      ] SymIntTest.BinaryMinus
[       OK ] SymIntTest.BinaryMinus (0 ms)
[ RUN      ] SymIntTest.BinaryMultiplies
[       OK ] SymIntTest.BinaryMultiplies (0 ms)
[ RUN      ] SymIntTest.BinaryDivides
[       OK ] SymIntTest.BinaryDivides (0 ms)
[ RUN      ] SymIntTest.BinaryModulus
[       OK ] SymIntTest.BinaryModulus (0 ms)
[ RUN      ] SymIntTest.BinaryComparisonOperators
[       OK ] SymIntTest.BinaryComparisonOperators (0 ms)
[ RUN      ] SymIntTest.MinMax
[       OK ] SymIntTest.MinMax (0 ms)
[ RUN      ] SymIntTest.MaterializedShapeSurvivesTensorImplCopy
[       OK ] SymIntTest.MaterializedShapeSurvivesTensorImplCopy (0 ms)
[----------] 11 tests from SymIntTest (0 ms total)

[----------] Global test environment tear-down
[==========] 11 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 11 tests.
```

#### entry-00045

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Synchronized_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from Synchronized
[ RUN      ] Synchronized.TestSingleThreadExecution
[       OK ] Synchronized.TestSingleThreadExecution (0 ms)
[ RUN      ] Synchronized.TestMultiThreadedExecution
[       OK ] Synchronized.TestMultiThreadedExecution (4 ms)
[----------] 2 tests from Synchronized (4 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (4 ms total)
[  PASSED  ] 2 tests.
```

#### entry-00046

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocalDebugInfo_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 8 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 5 tests from ThreadLocalDebugInfo
[ RUN      ] ThreadLocalDebugInfo.GetCustomKind
[       OK ] ThreadLocalDebugInfo.GetCustomKind (0 ms)
[ RUN      ] ThreadLocalDebugInfo.PeekCustomKind
[       OK ] ThreadLocalDebugInfo.PeekCustomKind (0 ms)
[ RUN      ] ThreadLocalDebugInfo.PopCustomKind
[       OK ] ThreadLocalDebugInfo.PopCustomKind (0 ms)
[ RUN      ] ThreadLocalDebugInfo.PopThrowsOnMismatch
[       OK ] ThreadLocalDebugInfo.PopThrowsOnMismatch (0 ms)
[ RUN      ] ThreadLocalDebugInfo.PeekThrowsOnMismatch
[       OK ] ThreadLocalDebugInfo.PeekThrowsOnMismatch (0 ms)
[----------] 5 tests from ThreadLocalDebugInfo (0 ms total)

[----------] 3 tests from DebugInfoKind
[ RUN      ] DebugInfoKind.CtorThrowsOnNull
[       OK ] DebugInfoKind.CtorThrowsOnNull (0 ms)
[ RUN      ] DebugInfoKind.DifferentPointersWithSameStringAreDifferentKinds
[       OK ] DebugInfoKind.DifferentPointersWithSameStringAreDifferentKinds (0 ms)
[ RUN      ] DebugInfoKind.CanBePutInSet
[       OK ] DebugInfoKind.CanBePutInSet (0 ms)
[----------] 3 tests from DebugInfoKind (0 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 8 tests.
```

#### entry-00047

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocal_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 12 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from ThreadLocal
[ RUN      ] ThreadLocal.TestNoOpScopeWithOneVar
[       OK ] ThreadLocal.TestNoOpScopeWithOneVar (0 ms)
[----------] 1 test from ThreadLocal (0 ms total)

[----------] 11 tests from ThreadLocalTest
[ RUN      ] ThreadLocalTest.TestNoOpScopeWithTwoVars
[       OK ] ThreadLocalTest.TestNoOpScopeWithTwoVars (0 ms)
[ RUN      ] ThreadLocalTest.TestScopeWithOneVar
[       OK ] ThreadLocalTest.TestScopeWithOneVar (0 ms)
[ RUN      ] ThreadLocalTest.TestScopeWithTwoVars
[       OK ] ThreadLocalTest.TestScopeWithTwoVars (0 ms)
[ RUN      ] ThreadLocalTest.TestInnerScopeWithTwoVars
[       OK ] ThreadLocalTest.TestInnerScopeWithTwoVars (0 ms)
[ RUN      ] ThreadLocalTest.TestClassScope
[       OK ] ThreadLocalTest.TestClassScope (0 ms)
[ RUN      ] ThreadLocalTest.TestTwoGlobalScopeVars
[       OK ] ThreadLocalTest.TestTwoGlobalScopeVars (0 ms)
[ RUN      ] ThreadLocalTest.TestGlobalWithLocalScopeVars
[       OK ] ThreadLocalTest.TestGlobalWithLocalScopeVars (0 ms)
[ RUN      ] ThreadLocalTest.TestThreadWithLocalScopeVar
[       OK ] ThreadLocalTest.TestThreadWithLocalScopeVar (0 ms)
[ RUN      ] ThreadLocalTest.TestThreadWithGlobalScopeVar
[       OK ] ThreadLocalTest.TestThreadWithGlobalScopeVar (0 ms)
[ RUN      ] ThreadLocalTest.TestObjectsAreReleased
[       OK ] ThreadLocalTest.TestObjectsAreReleased (0 ms)
[ RUN      ] ThreadLocalTest.TestObjectsAreReleasedByNonstaticThreadLocal
[       OK ] ThreadLocalTest.TestObjectsAreReleasedByNonstaticThreadLocal (0 ms)
[----------] 11 tests from ThreadLocalTest (1 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 2 test suites ran. (1 ms total)
[  PASSED  ] 12 tests.
```

#### entry-00048

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_TypeIndex_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 7 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 7 tests from TypeIndex
[ RUN      ] TypeIndex.TopLevelName
[       OK ] TypeIndex.TopLevelName (0 ms)
[ RUN      ] TypeIndex.NestedName
[       OK ] TypeIndex.NestedName (0 ms)
[ RUN      ] TypeIndex.TypeTemplateParameter
[       OK ] TypeIndex.TypeTemplateParameter (0 ms)
[ RUN      ] TypeIndex.NonTypeTemplateParameter
[       OK ] TypeIndex.NonTypeTemplateParameter (0 ms)
[ RUN      ] TypeIndex.TypeComputationsAreResolved
[       OK ] TypeIndex.TypeComputationsAreResolved (0 ms)
[ RUN      ] TypeIndex.FunctionTypeComputationsAreResolved
[       OK ] TypeIndex.FunctionTypeComputationsAreResolved (0 ms)
[ RUN      ] TypeIndex.FunctionArgumentsAndReturns
[       OK ] TypeIndex.FunctionArgumentsAndReturns (0 ms)
[----------] 7 tests from TypeIndex (0 ms total)

[----------] Global test environment tear-down
[==========] 7 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 7 tests.
```

#### entry-00049

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_TypeSafeSignMath_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from TypeSafeSignMathTest
[ RUN      ] TypeSafeSignMathTest.ExhaustiveEightAndSixteenBitSources
[       OK ] TypeSafeSignMathTest.ExhaustiveEightAndSixteenBitSources (1 ms)
[ RUN      ] TypeSafeSignMathTest.BoundarySeedsWideSources
[       OK ] TypeSafeSignMathTest.BoundarySeedsWideSources (0 ms)
[ RUN      ] TypeSafeSignMathTest.CriticalRows
[       OK ] TypeSafeSignMathTest.CriticalRows (0 ms)
[----------] 3 tests from TypeSafeSignMathTest (2 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (2 ms total)
[  PASSED  ] 3 tests.
```

#### entry-00050

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_WaitCounter_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 13 tests from WaitCounter
[ RUN      ] WaitCounter.BackendRegistration
[       OK ] WaitCounter.BackendRegistration (0 ms)
[ RUN      ] WaitCounter.WaitGuardStartStop
[       OK ] WaitCounter.WaitGuardStartStop (0 ms)
[ RUN      ] WaitCounter.WaitGuardExplicitStop
[       OK ] WaitCounter.WaitGuardExplicitStop (0 ms)
[ RUN      ] WaitCounter.WaitGuardMoveConstruction
[       OK ] WaitCounter.WaitGuardMoveConstruction (0 ms)
[ RUN      ] WaitCounter.StaticWaitCounterMacro
[       OK ] WaitCounter.StaticWaitCounterMacro (0 ms)
[ RUN      ] WaitCounter.StaticScopedWaitCounterMacro
[       OK ] WaitCounter.StaticScopedWaitCounterMacro (0 ms)
[ RUN      ] WaitCounter.WithWaitCounterMacroAssign
[       OK ] WaitCounter.WithWaitCounterMacroAssign (0 ms)
[ RUN      ] WaitCounter.WithWaitCounterMacroReturn
[       OK ] WaitCounter.WithWaitCounterMacroReturn (0 ms)
[ RUN      ] WaitCounter.SameHandleMultipleTimes
[       OK ] WaitCounter.SameHandleMultipleTimes (0 ms)
[ RUN      ] WaitCounter.ConcurrentUsage
[       OK ] WaitCounter.ConcurrentUsage (1 ms)
[ RUN      ] WaitCounter.StaticHandlePerCallSite
[       OK ] WaitCounter.StaticHandlePerCallSite (0 ms)
[ RUN      ] WaitCounter.FactoryReturnsNullptr
[       OK ] WaitCounter.FactoryReturnsNullptr (0 ms)
[ RUN      ] WaitCounter.TimeMeasurement
[       OK ] WaitCounter.TimeMeasurement (10 ms)
[----------] 13 tests from WaitCounter (11 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 1 test suite ran. (12 ms total)
[  PASSED  ] 13 tests.
```

#### entry-00051

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_accumulate_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from accumulateTest
[ RUN      ] accumulateTest.vector_test
[       OK ] accumulateTest.vector_test (0 ms)
[ RUN      ] accumulateTest.list_test
[       OK ] accumulateTest.list_test (0 ms)
[ RUN      ] accumulateTest.base_cases
[       OK ] accumulateTest.base_cases (0 ms)
[ RUN      ] accumulateTest.errors
[       OK ] accumulateTest.errors (0 ms)
[----------] 4 tests from accumulateTest (0 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 4 tests.
```

#### entry-00052

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_bfloat16_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 5 tests from BFloat16Conversion
[ RUN      ] BFloat16Conversion.FloatToBFloat16AndBack
[       OK ] BFloat16Conversion.FloatToBFloat16AndBack (0 ms)
[ RUN      ] BFloat16Conversion.FloatToBFloat16RNEAndBack
[       OK ] BFloat16Conversion.FloatToBFloat16RNEAndBack (0 ms)
[ RUN      ] BFloat16Conversion.NaN
[       OK ] BFloat16Conversion.NaN (0 ms)
[ RUN      ] BFloat16Conversion.Inf
[       OK ] BFloat16Conversion.Inf (0 ms)
[ RUN      ] BFloat16Conversion.SmallestDenormal
[       OK ] BFloat16Conversion.SmallestDenormal (0 ms)
[----------] 5 tests from BFloat16Conversion (0 ms total)

[----------] 3 tests from BFloat16Math
[ RUN      ] BFloat16Math.Addition
[       OK ] BFloat16Math.Addition (0 ms)
[ RUN      ] BFloat16Math.Subtraction
[       OK ] BFloat16Math.Subtraction (0 ms)
[ RUN      ] BFloat16Math.NextAfterZero
[       OK ] BFloat16Math.NextAfterZero (0 ms)
[----------] 3 tests from BFloat16Math (0 ms total)

[----------] 5 tests from BFloat16TestInstantiation/BFloat16Test
[ RUN      ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/0
[       OK ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/0 (0 ms)
[ RUN      ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/1
[       OK ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/1 (0 ms)
[ RUN      ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/2
[       OK ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/2 (0 ms)
[ RUN      ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/3
[       OK ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/3 (0 ms)
[ RUN      ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/4
[       OK ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/4 (0 ms)
[----------] 5 tests from BFloat16TestInstantiation/BFloat16Test (0 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 3 test suites ran. (0 ms total)
[  PASSED  ] 13 tests.
```

#### entry-00053

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_bit_cast_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from bitCastTest
[ RUN      ] bitCastTest.basic
[       OK ] bitCastTest.basic (0 ms)
[----------] 1 test from bitCastTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00054

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_complex_math_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 17 tests from 13 test suites.
[----------] Global test environment set-up.
[----------] 2 tests from TestExponential
[ RUN      ] TestExponential.IPi
[       OK ] TestExponential.IPi (0 ms)
[ RUN      ] TestExponential.EulerFormula
[       OK ] TestExponential.EulerFormula (0 ms)
[----------] 2 tests from TestExponential (0 ms total)

[----------] 2 tests from TestExpm1
[ RUN      ] TestExpm1.Normal
[       OK ] TestExpm1.Normal (0 ms)
[ RUN      ] TestExpm1.Small
[       OK ] TestExpm1.Small (0 ms)
[----------] 2 tests from TestExpm1 (0 ms total)

[----------] 1 test from TestLog
[ RUN      ] TestLog.Definition
[       OK ] TestLog.Definition (2 ms)
[----------] 1 test from TestLog (2 ms total)

[----------] 1 test from TestLog10
[ RUN      ] TestLog10.Rev
… 7 output lines omitted here; the complete original log is linked below …

[----------] 3 tests from TestLog1p
[ RUN      ] TestLog1p.Normal
[       OK ] TestLog1p.Normal (0 ms)
[ RUN      ] TestLog1p.Small
[       OK ] TestLog1p.Small (0 ms)
[ RUN      ] TestLog1p.Extreme
[       OK ] TestLog1p.Extreme (0 ms)
[----------] 3 tests from TestLog1p (0 ms total)

[----------] 1 test from TestPowSqrt
[ RUN      ] TestPowSqrt.Equal
[       OK ] TestPowSqrt.Equal (2 ms)
[----------] 1 test from TestPowSqrt (2 ms total)

[----------] 1 test from TestPow
[ RUN      ] TestPow.Square
[       OK ] TestPow.Square (0 ms)
[----------] 1 test from TestPow (0 ms total)

[----------] 1 test from TestSinCosSinhCosh
[ RUN      ] TestSinCosSinhCosh.Identity
[       OK ] TestSinCosSinhCosh.Identity (0 ms)
[----------] 1 test from TestSinCosSinhCosh (0 ms total)

[----------] 1 test from TestTan
[ RUN      ] TestTan.Identity
[       OK ] TestTan.Identity (0 ms)
[----------] 1 test from TestTan (0 ms total)

[----------] 1 test from TestTanh
[ RUN      ] TestTanh.Identity
[       OK ] TestTanh.Identity (0 ms)
[----------] 1 test from TestTanh (0 ms total)

[----------] 1 test from TestRevTrigonometric
[ RUN      ] TestRevTrigonometric.Rev
[       OK ] TestRevTrigonometric.Rev (0 ms)
[----------] 1 test from TestRevTrigonometric (0 ms total)

[----------] 1 test from TestRevHyperbolic
[ RUN      ] TestRevHyperbolic.Rev
[       OK ] TestRevHyperbolic.Rev (0 ms)
[----------] 1 test from TestRevHyperbolic (0 ms total)

[----------] Global test environment tear-down
[==========] 17 tests from 13 test suites ran. (6 ms total)
[  PASSED  ] 17 tests.
```

#### entry-00055

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_complex_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 5 tests from 5 test suites.
[----------] Global test environment set-up.
[----------] 1 test from TestMemory
[ RUN      ] TestMemory.ReinterpretCast
[       OK ] TestMemory.ReinterpretCast (0 ms)
[----------] 1 test from TestMemory (0 ms total)

[----------] 1 test from TestConstructors
[ RUN      ] TestConstructors.UnorderedMap
[       OK ] TestConstructors.UnorderedMap (0 ms)
[----------] 1 test from TestConstructors (0 ms total)

[----------] 1 test from TestArithmeticIntScalar
[ RUN      ] TestArithmeticIntScalar.All
[       OK ] TestArithmeticIntScalar.All (0 ms)
[----------] 1 test from TestArithmeticIntScalar (0 ms total)

[----------] 1 test from TestIO
[ RUN      ] TestIO.All
[       OK ] TestIO.All (0 ms)
[----------] 1 test from TestIO (0 ms total)

[----------] 1 test from TestStd
[ RUN      ] TestStd.BasicFunctions
[       OK ] TestStd.BasicFunctions (0 ms)
[----------] 1 test from TestStd (0 ms total)

[----------] Global test environment tear-down
[==========] 5 tests from 5 test suites ran. (0 ms total)
[  PASSED  ] 5 tests.
```

#### entry-00056

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_cow_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 2 tests from ContextTest
[ RUN      ] ContextTest.Basic
[       OK ] ContextTest.Basic (0 ms)
[ RUN      ] ContextTest.cow_deleter
[       OK ] ContextTest.cow_deleter (0 ms)
[----------] 2 tests from ContextTest (0 ms total)

[----------] 4 tests from lazy_clone_storage_test
[ RUN      ] lazy_clone_storage_test.no_context
[       OK ] lazy_clone_storage_test.no_context (0 ms)
[ RUN      ] lazy_clone_storage_test.different_context
[       OK ] lazy_clone_storage_test.different_context (0 ms)
[ RUN      ] lazy_clone_storage_test.already_copy_on_write
[       OK ] lazy_clone_storage_test.already_copy_on_write (0 ms)
[ RUN      ] lazy_clone_storage_test.sets_materializer
[       OK ] lazy_clone_storage_test.sets_materializer (0 ms)
[----------] 4 tests from lazy_clone_storage_test (0 ms total)

[----------] 7 tests from materialize_test
[ RUN      ] materialize_test.not_copy_on_write_context
[       OK ] materialize_test.not_copy_on_write_context (0 ms)
[ RUN      ] materialize_test.copy_on_write_single_reference
[       OK ] materialize_test.copy_on_write_single_reference (0 ms)
[ RUN      ] materialize_test.copy_on_write
[       OK ] materialize_test.copy_on_write (0 ms)
[ RUN      ] materialize_test.one_shot_materializer
[       OK ] materialize_test.one_shot_materializer (0 ms)
[ RUN      ] materialize_test.read_does_not_materialize_cow
[       OK ] materialize_test.read_does_not_materialize_cow (0 ms)
[ RUN      ] materialize_test.set_data_ptr_materializes
[       OK ] materialize_test.set_data_ptr_materializes (0 ms)
[ RUN      ] materialize_test.swap_data_ptr_materializes_both
[       OK ] materialize_test.swap_data_ptr_materializes_both (0 ms)
[----------] 7 tests from materialize_test (0 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 3 test suites ran. (0 ms total)
[  PASSED  ] 13 tests.
```

#### entry-00057

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_error_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from StrErrorTest
[ RUN      ] StrErrorTest.cmp_test
[       OK ] StrErrorTest.cmp_test (0 ms)
[----------] 1 test from StrErrorTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00058

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_exception_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 5 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 4 tests from ExceptionTest
[ RUN      ] ExceptionTest.TORCH_INTERNAL_ASSERT_DEBUG_ONLY
[       OK ] ExceptionTest.TORCH_INTERNAL_ASSERT_DEBUG_ONLY (0 ms)
[ RUN      ] ExceptionTest.CUDA_KERNEL_ASSERT
[       OK ] ExceptionTest.CUDA_KERNEL_ASSERT (122 ms)
[ RUN      ] ExceptionTest.ErrorFormatting
[       OK ] ExceptionTest.ErrorFormatting (0 ms)
[ RUN      ] ExceptionTest.DontCallArgumentFunctionsTwiceOnFailure
[       OK ] ExceptionTest.DontCallArgumentFunctionsTwiceOnFailure (0 ms)
[----------] 4 tests from ExceptionTest (122 ms total)

[----------] 1 test from WarningTest
[ RUN      ] WarningTest.JustPrintWarning
[W1216 17:40:09.430013539 exception_test.cpp:46] Warning: I'm a warning (function TestBody)
[       OK ] WarningTest.JustPrintWarning (0 ms)
[----------] 1 test from WarningTest (0 ms total)

[----------] Global test environment tear-down
[==========] 5 tests from 2 test suites ran. (122 ms total)
[  PASSED  ] 5 tests.
```

#### entry-00059

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_flags_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from FlagsTest
[ RUN      ] FlagsTest.TestGflagsCorrectness
Caffe2 is not built with gflags. Nothing to test here.
[       OK ] FlagsTest.TestGflagsCorrectness (0 ms)
[----------] 1 test from FlagsTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00060

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_generic_math_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from GenericMathTest
[ RUN      ] GenericMathTest.div_floor_test
[       OK ] GenericMathTest.div_floor_test (0 ms)
[----------] 1 test from GenericMathTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00061

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_benchmark
```

Exit: 0.

```text
2026-12-16T17:40:09+00:00
Running /usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_benchmark
Run on (4 X 1996.8 MHz CPU s)
CPU Caches:
  L1 Data 48 KiB (x4)
  L1 Instruction 32 KiB (x4)
  L2 Unified 512 KiB (x4)
  L3 Unified 6144 KiB (x4)
Load Average: 1.45, 1.73, 1.69
----------------------------------------------------------------------------
Benchmark                                  Time             CPU   Iterations
----------------------------------------------------------------------------
BM_IntrusivePtrCtorDtor                 19.1 ns         18.4 ns     37746129
BM_SharedPtrCtorDtor                    7.42 ns         7.21 ns     97222577
BM_IntrusivePtrArray/16                  306 ns          299 ns      2366720
BM_IntrusivePtrArray/32                  595 ns          584 ns      1218026
BM_IntrusivePtrArray/64                 1222 ns         1190 ns       601031
BM_IntrusivePtrArray/128                2390 ns         2343 ns       298297
BM_IntrusivePtrArray/256                4869 ns         4740 ns       146671
BM_IntrusivePtrArray/512                9764 ns         9465 ns        73833
BM_IntrusivePtrArray/1024              19908 ns        19333 ns        37000
BM_IntrusivePtrArray/2048              39470 ns        38143 ns        18303
BM_IntrusivePtrArray/4096              79162 ns        76827 ns         8974
BM_SharedPtrArray/16                     130 ns          126 ns      5547139
BM_SharedPtrArray/32                     270 ns          262 ns      2572758
BM_SharedPtrArray/64                     547 ns          532 ns      1329079
BM_SharedPtrArray/128                   1143 ns         1108 ns       653071
BM_SharedPtrArray/256                   2244 ns         2179 ns       324600
BM_SharedPtrArray/512                   4465 ns         4339 ns       161584
BM_SharedPtrArray/1024                  8999 ns         8751 ns        79905
BM_SharedPtrArray/2048                 18226 ns        17666 ns        40377
BM_SharedPtrArray/4096                 36606 ns        35663 ns        19817
BM_IntrusivePtrExclusiveOwnership       10.5 ns         10.2 ns     66959671
BM_SharedPtrExclusiveOwnership          11.9 ns         11.5 ns     60508860
```

#### entry-00062

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 324 tests from 4 test suites.
[----------] Global test environment set-up.
[----------] 5 tests from MakeIntrusiveTest
[ RUN      ] MakeIntrusiveTest.ClassWith0Parameters
[       OK ] MakeIntrusiveTest.ClassWith0Parameters (0 ms)
[ RUN      ] MakeIntrusiveTest.ClassWith1Parameter
[       OK ] MakeIntrusiveTest.ClassWith1Parameter (0 ms)
[ RUN      ] MakeIntrusiveTest.ClassWith2Parameters
[       OK ] MakeIntrusiveTest.ClassWith2Parameters (0 ms)
[ RUN      ] MakeIntrusiveTest.TypeIsAutoDeductible
[       OK ] MakeIntrusiveTest.TypeIsAutoDeductible (0 ms)
[ RUN      ] MakeIntrusiveTest.CanAssignToBaseClassPtr
[       OK ] MakeIntrusiveTest.CanAssignToBaseClassPtr (0 ms)
[----------] 5 tests from MakeIntrusiveTest (0 ms total)

[----------] 1 test from IntrusivePtrTargetTest
[ RUN      ] IntrusivePtrTargetTest.whenAllocatedOnStack_thenDoesntCrash
[       OK ] IntrusivePtrTargetTest.whenAllocatedOnStack_thenDoesntCrash (0 ms)
[----------] 1 test from IntrusivePtrTargetTest (0 ms total)

[----------] 146 tests from IntrusivePtrTest
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenCallingGet_thenReturnsObject
[       OK ] IntrusivePtrTest.givenValidPtr_whenCallingGet_thenReturnsObject (0 ms)
… 594 output lines omitted here; the complete original log is linked below …
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedAndDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedAndDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssigned_thenDestructsOldObject
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssigned_thenDestructsOldObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClass_thenDestructsOldObject
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClass_thenDestructsOldObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithBaseClassCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithBaseClassCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCopyAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCopyAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCallingReset_thenDestructs
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCallingReset_thenDestructs (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCallingReset_thenDestructsAfterCopyDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCallingReset_thenDestructsAfterCopyDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCallingResetOnCopy_thenDestructsAfterOriginalDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCallingResetOnCopy_thenDestructsAfterOriginalDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithMoved_whenCallingReset_thenDestructsAfterMovedDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithMoved_whenCallingReset_thenDestructsAfterMovedDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithMoved_whenCallingResetOnMoved_thenDestructsImmediately
[       OK ] WeakIntrusivePtrTest.givenPtrWithMoved_whenCallingResetOnMoved_thenDestructsImmediately (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenDoesntCrash
[       OK ] WeakIntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenDoesntCrash (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenReleasedAndReclaimed_thenDoesntCrash
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenReleasedAndReclaimed_thenDoesntCrash (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd
[       OK ] WeakIntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenStackObject_whenReclaimed_thenCrashes
[       OK ] WeakIntrusivePtrTest.givenStackObject_whenReclaimed_thenCrashes (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenObjectWithWeakReferenceToSelf_whenDestroyed_thenDoesNotCrash
[       OK ] WeakIntrusivePtrTest.givenObjectWithWeakReferenceToSelf_whenDestroyed_thenDoesNotCrash (0 ms)
[----------] 172 tests from WeakIntrusivePtrTest (1 ms total)

[----------] Global test environment tear-down
[==========] 324 tests from 4 test suites ran. (3 ms total)
[  PASSED  ] 324 tests.
```

#### entry-00063

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_irange_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 3 tests from irangeTest
[ RUN      ] irangeTest.range_test
[       OK ] irangeTest.range_test (0 ms)
[ RUN      ] irangeTest.end_test
[       OK ] irangeTest.end_test (0 ms)
[ RUN      ] irangeTest.neg_range_test
[       OK ] irangeTest.neg_range_test (0 ms)
[----------] 3 tests from irangeTest (0 ms total)

[----------] 3 tests from irange
[ RUN      ] irange.empty_reverse_range_two_inputs
[       OK ] irange.empty_reverse_range_two_inputs (0 ms)
[ RUN      ] irange.empty_reverse_range_one_input
[       OK ] irange.empty_reverse_range_one_input (0 ms)
[ RUN      ] irange.constexpr_ok
[       OK ] irange.constexpr_ok (0 ms)
[----------] 3 tests from irange (0 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 6 tests.
```

#### entry-00064

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_lazy_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from LazyTest
[ RUN      ] LazyTest.OptimisticLazy
[       OK ] LazyTest.OptimisticLazy (3 ms)
[ RUN      ] LazyTest.PrecomputedLazyValue
[       OK ] LazyTest.PrecomputedLazyValue (0 ms)
[ RUN      ] LazyTest.OptimisticLazyValue
[       OK ] LazyTest.OptimisticLazyValue (0 ms)
[----------] 3 tests from LazyTest (3 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (3 ms total)
[  PASSED  ] 3 tests.
```

#### entry-00065

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_logging_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 11 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from LoggingDeathTest
[ RUN      ] LoggingDeathTest.TestEnforceUsingFatal
[       OK ] LoggingDeathTest.TestEnforceUsingFatal (106 ms)
[----------] 1 test from LoggingDeathTest (106 ms total)

[----------] 10 tests from LoggingTest
[ RUN      ] LoggingTest.TestEnforceTrue
[       OK ] LoggingTest.TestEnforceTrue (0 ms)
[ RUN      ] LoggingTest.TestEnforceFalse
[       OK ] LoggingTest.TestEnforceFalse (0 ms)
[ RUN      ] LoggingTest.TestEnforceEquals
[       OK ] LoggingTest.TestEnforceEquals (0 ms)
[ RUN      ] LoggingTest.TestEnforceMessageVariables
[       OK ] LoggingTest.TestEnforceMessageVariables (0 ms)
[ RUN      ] LoggingTest.EnforceEqualsObjectWithReferenceToTemporaryWithoutUseOutOfScope
[       OK ] LoggingTest.EnforceEqualsObjectWithReferenceToTemporaryWithoutUseOutOfScope (0 ms)
[ RUN      ] LoggingTest.DoesntCopyComparedObjects
[       OK ] LoggingTest.DoesntCopyComparedObjects (0 ms)
[ RUN      ] LoggingTest.EnforceShowcase
[       OK ] LoggingTest.EnforceShowcase (0 ms)
[ RUN      ] LoggingTest.Join
[       OK ] LoggingTest.Join (0 ms)
[ RUN      ] LoggingTest.TestDanglingElse
[       OK ] LoggingTest.TestDanglingElse (0 ms)
[ RUN      ] LoggingTest.LazyBacktrace
[       OK ] LoggingTest.LazyBacktrace (0 ms)
[----------] 10 tests from LoggingTest (0 ms total)

[----------] Global test environment tear-down
[==========] 11 tests from 2 test suites ran. (106 ms total)
[  PASSED  ] 11 tests.
```

#### entry-00066

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_nofatal_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from NofatalTest
[ RUN      ] NofatalTest.TorchCheckComparisons
[F1216 17:40:30.559838797 nofatal_test.cpp:26] Check failed: 1 == 2 (1 vs. 2). i am a silly message 1
[F1216 17:40:30.559924058 nofatal_test.cpp:29] Check failed: 2 != 2 (2 vs. 2). 
[F1216 17:40:30.559939938 nofatal_test.cpp:31] Check failed: 2 < 2 (2 vs. 2). 
[F1216 17:40:30.559950184 nofatal_test.cpp:33] Check failed: 3 <= 2 (3 vs. 2). 
[F1216 17:40:30.559960345 nofatal_test.cpp:35] Check failed: 2 > 2 (2 vs. 2). 
[F1216 17:40:30.559970032 nofatal_test.cpp:37] Check failed: 2 >= 3 (2 vs. 3). 
[F1216 17:40:30.559979956 nofatal_test.cpp:41] Check failed: 'p' must be non NULL. 
[       OK ] NofatalTest.TorchCheckComparisons (0 ms)
[----------] 1 test from NofatalTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00067

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_optional_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 16 tests from 12 test suites.
[----------] Global test environment set-up.
[----------] 2 tests from OptionalTest/0, where TypeParam = bool
[ RUN      ] OptionalTest/0.Empty
[       OK ] OptionalTest/0.Empty (0 ms)
[ RUN      ] OptionalTest/0.Initialized
[       OK ] OptionalTest/0.Initialized (0 ms)
[----------] 2 tests from OptionalTest/0 (0 ms total)

[----------] 2 tests from OptionalTest/1, where TypeParam = unsigned long
[ RUN      ] OptionalTest/1.Empty
[       OK ] OptionalTest/1.Empty (0 ms)
[ RUN      ] OptionalTest/1.Initialized
[       OK ] OptionalTest/1.Initialized (0 ms)
[----------] 2 tests from OptionalTest/1 (0 ms total)

[----------] 2 tests from OptionalTest/2, where TypeParam = c10::ArrayRef<long>
[ RUN      ] OptionalTest/2.Empty
[       OK ] OptionalTest/2.Empty (0 ms)
[ RUN      ] OptionalTest/2.Initialized
[       OK ] OptionalTest/2.Initialized (0 ms)
[----------] 2 tests from OptionalTest/2 (0 ms total)

… 2 output lines omitted here; the complete original log is linked below …
[       OK ] OptionalTest/3.Empty (0 ms)
[ RUN      ] OptionalTest/3.Initialized
[       OK ] OptionalTest/3.Initialized (0 ms)
[----------] 2 tests from OptionalTest/3 (0 ms total)

[----------] 1 test from OptionalTest
[ RUN      ] OptionalTest.Nullopt
[       OK ] OptionalTest.Nullopt (0 ms)
[----------] 1 test from OptionalTest (0 ms total)

[----------] 1 test from CmpTest/0, where TypeParam = std::pair<std::optional<int>,std::optional<int> >
[ RUN      ] CmpTest/0.Cmp
[       OK ] CmpTest/0.Cmp (0 ms)
[----------] 1 test from CmpTest/0 (0 ms total)

[----------] 1 test from CmpTest/1, where TypeParam = std::pair<std::optional<int>,int>
[ RUN      ] CmpTest/1.Cmp
[       OK ] CmpTest/1.Cmp (0 ms)
[----------] 1 test from CmpTest/1 (0 ms total)

[----------] 1 test from CmpTest/2, where TypeParam = std::pair<int,std::optional<int> >
[ RUN      ] CmpTest/2.Cmp
[       OK ] CmpTest/2.Cmp (0 ms)
[----------] 1 test from CmpTest/2 (0 ms total)

[----------] 1 test from CmpTest/3, where TypeParam = std::pair<std::optional<int>,long>
[ RUN      ] CmpTest/3.Cmp
[       OK ] CmpTest/3.Cmp (0 ms)
[----------] 1 test from CmpTest/3 (0 ms total)

[----------] 1 test from CmpTest/4, where TypeParam = std::pair<long,std::optional<int> >
[ RUN      ] CmpTest/4.Cmp
[       OK ] CmpTest/4.Cmp (0 ms)
[----------] 1 test from CmpTest/4 (0 ms total)

[----------] 1 test from nullopt/SelfCompareTest
[ RUN      ] nullopt/SelfCompareTest.SelfCompare/0
[       OK ] nullopt/SelfCompareTest.SelfCompare/0 (0 ms)
[----------] 1 test from nullopt/SelfCompareTest (0 ms total)

[----------] 1 test from int/SelfCompareTest
[ RUN      ] int/SelfCompareTest.SelfCompare/0
[       OK ] int/SelfCompareTest.SelfCompare/0 (0 ms)
[----------] 1 test from int/SelfCompareTest (0 ms total)

[----------] Global test environment tear-down
[==========] 16 tests from 12 test suites ran. (0 ms total)
[  PASSED  ] 16 tests.
```

#### entry-00068

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ordered_preserving_dict_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 19 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 19 tests from OrderedPreservingDictTest
[ RUN      ] OrderedPreservingDictTest.InsertAndDeleteBasic
[       OK ] OrderedPreservingDictTest.InsertAndDeleteBasic (0 ms)
[ RUN      ] OrderedPreservingDictTest.InsertExistingDoesntAffectOrder
[       OK ] OrderedPreservingDictTest.InsertExistingDoesntAffectOrder (0 ms)
[ RUN      ] OrderedPreservingDictTest.testRefType
[       OK ] OrderedPreservingDictTest.testRefType (0 ms)
[ RUN      ] OrderedPreservingDictTest.DictCollisions
[       OK ] OrderedPreservingDictTest.DictCollisions (87 ms)
[ RUN      ] OrderedPreservingDictTest.test_range_insert
[       OK ] OrderedPreservingDictTest.test_range_insert (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_range_erase_all
[       OK ] OrderedPreservingDictTest.test_range_erase_all (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_range_erase
[       OK ] OrderedPreservingDictTest.test_range_erase (1 ms)
[ RUN      ] OrderedPreservingDictTest.test_move_constructor_empty
[       OK ] OrderedPreservingDictTest.test_move_constructor_empty (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_move_operator_empty
[       OK ] OrderedPreservingDictTest.test_move_operator_empty (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_reassign_moved_object_move_constructor
[       OK ] OrderedPreservingDictTest.test_reassign_moved_object_move_constructor (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_reassign_moved_object_move_operator
[       OK ] OrderedPreservingDictTest.test_reassign_moved_object_move_operator (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_copy_constructor_and_operator
[       OK ] OrderedPreservingDictTest.test_copy_constructor_and_operator (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_copy_constructor_empty
[       OK ] OrderedPreservingDictTest.test_copy_constructor_empty (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_copy_operator_empty
[       OK ] OrderedPreservingDictTest.test_copy_operator_empty (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_at
[       OK ] OrderedPreservingDictTest.test_at (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_equal_range
[       OK ] OrderedPreservingDictTest.test_equal_range (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_access_operator
[       OK ] OrderedPreservingDictTest.test_access_operator (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_swap
[       OK ] OrderedPreservingDictTest.test_swap (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_swap_empty
[       OK ] OrderedPreservingDictTest.test_swap_empty (0 ms)
[----------] 19 tests from OrderedPreservingDictTest (90 ms total)

[----------] Global test environment tear-down
[==========] 19 tests from 1 test suite ran. (90 ms total)
[  PASSED  ] 19 tests.
```

#### entry-00069

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_overflows_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 6 tests from overflowsTest
[ RUN      ] overflowsTest.FloatToWideIntBoundaryHigh
[       OK ] overflowsTest.FloatToWideIntBoundaryHigh (0 ms)
[ RUN      ] overflowsTest.FloatToInt32Boundary
[       OK ] overflowsTest.FloatToInt32Boundary (0 ms)
[ RUN      ] overflowsTest.FloatToNarrowIntBoundary
[       OK ] overflowsTest.FloatToNarrowIntBoundary (0 ms)
[ RUN      ] overflowsTest.FloatNanAndInf
[       OK ] overflowsTest.FloatNanAndInf (0 ms)
[ RUN      ] overflowsTest.InRangeFloatStaticCastIsExact
[       OK ] overflowsTest.InRangeFloatStaticCastIsExact (0 ms)
[ RUN      ] overflowsTest.NoSilentWrapSweep
[       OK ] overflowsTest.NoSilentWrapSweep (1 ms)
[----------] 6 tests from overflowsTest (1 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (1 ms total)
[  PASSED  ] 6 tests.
```

#### entry-00070

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_registry_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from RegistryTest
[ RUN      ] RegistryTest.CanRunCreator
[       OK ] RegistryTest.CanRunCreator (0 ms)
[ RUN      ] RegistryTest.ReturnNullOnNonExistingCreator
[       OK ] RegistryTest.ReturnNullOnNonExistingCreator (0 ms)
[ RUN      ] RegistryTest.RegistryPriorities
Key already registered with the same priority: FooWithPriority
Higher priority item already registered, skipping registration of FooWithPriority
[       OK ] RegistryTest.RegistryPriorities (0 ms)
[----------] 3 tests from RegistryTest (0 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 3 tests.
```

#### entry-00071

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_safe_conv_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 8 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 8 tests from safeConvTest
[ RUN      ] safeConvTest.InRangePassesThrough
[       OK ] safeConvTest.InRangePassesThrough (0 ms)
[ RUN      ] safeConvTest.SameTypeIsNoOp
[       OK ] safeConvTest.SameTypeIsNoOp (0 ms)
[ RUN      ] safeConvTest.OverflowHighThrows
[       OK ] safeConvTest.OverflowHighThrows (0 ms)
[ RUN      ] safeConvTest.OverflowLowThrows
[       OK ] safeConvTest.OverflowLowThrows (0 ms)
[ RUN      ] safeConvTest.NegativeToUnsignedThrows
[       OK ] safeConvTest.NegativeToUnsignedThrows (0 ms)
[ RUN      ] safeConvTest.UnsignedToUnsignedBoundary
[       OK ] safeConvTest.UnsignedToUnsignedBoundary (0 ms)
[ RUN      ] safeConvTest.UnsignedToSignedOverflowThrows
[       OK ] safeConvTest.UnsignedToSignedOverflowThrows (0 ms)
[ RUN      ] safeConvTest.UnsafeWrappingConvertPreservesWrap
[       OK ] safeConvTest.UnsafeWrappingConvertPreservesWrap (0 ms)
[----------] 8 tests from safeConvTest (0 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 8 tests.
```

#### entry-00072

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_small_vector_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 221 tests from 15 test suites.
[----------] Global test environment set-up.
[----------] 37 tests from SmallVectorTest/0, where TypeParam = c10::SmallVector<(anonymous namespace)::Constructable,0u>
[ RUN      ] SmallVectorTest/0.ConstructorNonIterTest
[       OK ] SmallVectorTest/0.ConstructorNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/0.ConstructorIterTest
[       OK ] SmallVectorTest/0.ConstructorIterTest (0 ms)
[ RUN      ] SmallVectorTest/0.EmptyVectorTest
[       OK ] SmallVectorTest/0.EmptyVectorTest (0 ms)
[ RUN      ] SmallVectorTest/0.PushPopTest
[       OK ] SmallVectorTest/0.PushPopTest (0 ms)
[ RUN      ] SmallVectorTest/0.ClearTest
[       OK ] SmallVectorTest/0.ClearTest (0 ms)
[ RUN      ] SmallVectorTest/0.ResizeShrinkTest
[       OK ] SmallVectorTest/0.ResizeShrinkTest (0 ms)
[ RUN      ] SmallVectorTest/0.ResizeGrowTest
[       OK ] SmallVectorTest/0.ResizeGrowTest (0 ms)
[ RUN      ] SmallVectorTest/0.ResizeWithElementsTest
[       OK ] SmallVectorTest/0.ResizeWithElementsTest (0 ms)
[ RUN      ] SmallVectorTest/0.ResizeFillTest
[       OK ] SmallVectorTest/0.ResizeFillTest (0 ms)
[ RUN      ] SmallVectorTest/0.OverflowTest
[       OK ] SmallVectorTest/0.OverflowTest (0 ms)
… 421 output lines omitted here; the complete original log is linked below …
[ RUN      ] SmallVectorReferenceInvalidationTest/0.InsertN
[       OK ] SmallVectorReferenceInvalidationTest/0.InsertN (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/0.InsertRange
[       OK ] SmallVectorReferenceInvalidationTest/0.InsertRange (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/0.EmplaceBack
[       OK ] SmallVectorReferenceInvalidationTest/0.EmplaceBack (0 ms)
[----------] 12 tests from SmallVectorReferenceInvalidationTest/0 (0 ms total)

[----------] 12 tests from SmallVectorReferenceInvalidationTest/1, where TypeParam = c10::SmallVector<(anonymous namespace)::Constructable,3u>
[ RUN      ] SmallVectorReferenceInvalidationTest/1.PushBack
[       OK ] SmallVectorReferenceInvalidationTest/1.PushBack (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.PushBackMoved
[       OK ] SmallVectorReferenceInvalidationTest/1.PushBackMoved (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.Resize
[       OK ] SmallVectorReferenceInvalidationTest/1.Resize (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.Append
[       OK ] SmallVectorReferenceInvalidationTest/1.Append (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.AppendRange
[       OK ] SmallVectorReferenceInvalidationTest/1.AppendRange (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.Assign
[       OK ] SmallVectorReferenceInvalidationTest/1.Assign (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.AssignRange
[       OK ] SmallVectorReferenceInvalidationTest/1.AssignRange (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.Insert
[       OK ] SmallVectorReferenceInvalidationTest/1.Insert (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.InsertMoved
[       OK ] SmallVectorReferenceInvalidationTest/1.InsertMoved (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.InsertN
[       OK ] SmallVectorReferenceInvalidationTest/1.InsertN (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.InsertRange
[       OK ] SmallVectorReferenceInvalidationTest/1.InsertRange (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.EmplaceBack
[       OK ] SmallVectorReferenceInvalidationTest/1.EmplaceBack (0 ms)
[----------] 12 tests from SmallVectorReferenceInvalidationTest/1 (0 ms total)

[----------] 1 test from SmallVectorInternalReferenceInvalidationTest/0, where TypeParam = c10::SmallVector<std::pair<int,int>,3u>
[ RUN      ] SmallVectorInternalReferenceInvalidationTest/0.EmplaceBack
[       OK ] SmallVectorInternalReferenceInvalidationTest/0.EmplaceBack (0 ms)
[----------] 1 test from SmallVectorInternalReferenceInvalidationTest/0 (0 ms total)

[----------] 1 test from SmallVectorInternalReferenceInvalidationTest/1, where TypeParam = c10::SmallVector<std::pair<(anonymous namespace)::Constructable,(anonymous namespace)::Constructable>,3u>
[ RUN      ] SmallVectorInternalReferenceInvalidationTest/1.EmplaceBack
[       OK ] SmallVectorInternalReferenceInvalidationTest/1.EmplaceBack (0 ms)
[----------] 1 test from SmallVectorInternalReferenceInvalidationTest/1 (0 ms total)

[----------] Global test environment tear-down
[==========] 221 tests from 15 test suites ran. (2 ms total)
[  PASSED  ] 221 tests.
```

#### entry-00073

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ssize_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from ssizeTest
[ RUN      ] ssizeTest.size_t
[       OK ] ssizeTest.size_t (0 ms)
[ RUN      ] ssizeTest.size_t_overflow
/home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/c10/test/util/ssize_test.cpp:33: Skipped
Only valid if assert is enabled.


[  SKIPPED ] ssizeTest.size_t_overflow (0 ms)
[ RUN      ] ssizeTest.small_container_promotes_to_ptrdiff_t
[       OK ] ssizeTest.small_container_promotes_to_ptrdiff_t (0 ms)
[ RUN      ] ssizeTest.promotes_to_64_bit_on_32_bit_platform
/home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/c10/test/util/ssize_test.cpp:50: Skipped
Only valid in 64-bits.


[  SKIPPED ] ssizeTest.promotes_to_64_bit_on_32_bit_platform (0 ms)
[----------] 4 tests from ssizeTest (0 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 2 tests.
[  SKIPPED ] 2 tests, listed below:
[  SKIPPED ] ssizeTest.size_t_overflow
[  SKIPPED ] ssizeTest.promotes_to_64_bit_on_32_bit_platform
```

#### entry-00074

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_string_util_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 12 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 6 tests from StringUtilTest
[ RUN      ] StringUtilTest.testStrNarrowSingle
[       OK ] StringUtilTest.testStrNarrowSingle (0 ms)
[ RUN      ] StringUtilTest.testStrWideSingle
[       OK ] StringUtilTest.testStrWideSingle (0 ms)
[ RUN      ] StringUtilTest.testStrWideSingleMultibyte
[       OK ] StringUtilTest.testStrWideSingleMultibyte (0 ms)
[ RUN      ] StringUtilTest.testStrWideEmpty
[       OK ] StringUtilTest.testStrWideEmpty (0 ms)
[ RUN      ] StringUtilTest.testStrMulti
[       OK ] StringUtilTest.testStrMulti (0 ms)
[ RUN      ] StringUtilTest.testStrEnum
[       OK ] StringUtilTest.testStrEnum (0 ms)
[----------] 6 tests from StringUtilTest (0 ms total)

[----------] 2 tests from tryToTest
[ RUN      ] tryToTest.Int64T
[       OK ] tryToTest.Int64T (0 ms)
[ RUN      ] tryToTest.Double
[       OK ] tryToTest.Double (0 ms)
[----------] 2 tests from tryToTest (0 ms total)

[----------] 4 tests from SplitTest
[ RUN      ] SplitTest.NormalCase
[       OK ] SplitTest.NormalCase (0 ms)
[ RUN      ] SplitTest.EmptyString
[       OK ] SplitTest.EmptyString (0 ms)
[ RUN      ] SplitTest.NoDelimiter
[       OK ] SplitTest.NoDelimiter (0 ms)
[ RUN      ] SplitTest.ConsecutiveDelimiters
[       OK ] SplitTest.ConsecutiveDelimiters (0 ms)
[----------] 4 tests from SplitTest (0 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 3 test suites ran. (1 ms total)
[  PASSED  ] 12 tests.
```

#### entry-00075

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_string_view_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from StringViewTest
[ RUN      ] StringViewTest.TransparentStringHash
[       OK ] StringViewTest.TransparentStringHash (0 ms)
[----------] 1 test from StringViewTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00076

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_tempfile_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from TempFileTest
[ RUN      ] TempFileTest.MatchesExpectedPattern
[       OK ] TempFileTest.MatchesExpectedPattern (0 ms)
[----------] 1 test from TempFileTest (0 ms total)

[----------] 1 test from TempDirTest
[ RUN      ] TempDirTest.tryMakeTempdir
[       OK ] TempDirTest.tryMakeTempdir (0 ms)
[----------] 1 test from TempDirTest (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 2 tests.
```

#### entry-00077

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_typeid_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 5 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 5 tests from TypeMetaTest
[ RUN      ] TypeMetaTest.TypeMetaStatic
[       OK ] TypeMetaTest.TypeMetaStatic (0 ms)
[ RUN      ] TypeMetaTest.Names
[       OK ] TypeMetaTest.Names (0 ms)
[ RUN      ] TypeMetaTest.TypeMeta
[       OK ] TypeMetaTest.TypeMeta (0 ms)
[ RUN      ] TypeMetaTest.CtorDtorAndCopy
[       OK ] TypeMetaTest.CtorDtorAndCopy (0 ms)
[ RUN      ] TypeMetaTest.Float16IsNotUint16
[       OK ] TypeMetaTest.Float16IsNotUint16 (0 ms)
[----------] 5 tests from TypeMetaTest (0 ms total)

[----------] Global test environment tear-down
[==========] 5 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 5 tests.
```

#### entry-00078

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_allocator_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from AllocatorTestCPU
[ RUN      ] AllocatorTestCPU.test_clone
[       OK ] AllocatorTestCPU.test_clone (3 ms)
[----------] 1 test from AllocatorTestCPU (3 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

#### entry-00079

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_generator_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 16 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 16 tests from CPUGeneratorImpl
[ RUN      ] CPUGeneratorImpl.TestGeneratorDynamicCast
[       OK ] CPUGeneratorImpl.TestGeneratorDynamicCast (0 ms)
[ RUN      ] CPUGeneratorImpl.TestDefaultGenerator
[       OK ] CPUGeneratorImpl.TestDefaultGenerator (0 ms)
[ RUN      ] CPUGeneratorImpl.TestCloning
[       OK ] CPUGeneratorImpl.TestCloning (0 ms)
[ RUN      ] CPUGeneratorImpl.TestMultithreadingGetEngineOperator
[       OK ] CPUGeneratorImpl.TestMultithreadingGetEngineOperator (1 ms)
[ RUN      ] CPUGeneratorImpl.TestGetSetCurrentSeed
[       OK ] CPUGeneratorImpl.TestGetSetCurrentSeed (0 ms)
[ RUN      ] CPUGeneratorImpl.TestMultithreadingGetSetCurrentSeed
[       OK ] CPUGeneratorImpl.TestMultithreadingGetSetCurrentSeed (0 ms)
[ RUN      ] CPUGeneratorImpl.TestRNGForking
[       OK ] CPUGeneratorImpl.TestRNGForking (3 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineReproducibility
[       OK ] CPUGeneratorImpl.TestPhiloxEngineReproducibility (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineOffset1
[       OK ] CPUGeneratorImpl.TestPhiloxEngineOffset1 (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineOffset2
[       OK ] CPUGeneratorImpl.TestPhiloxEngineOffset2 (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineOffset3
[       OK ] CPUGeneratorImpl.TestPhiloxEngineOffset3 (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineIndex
[       OK ] CPUGeneratorImpl.TestPhiloxEngineIndex (0 ms)
[ RUN      ] CPUGeneratorImpl.TestMT19937EngineReproducibility
[       OK ] CPUGeneratorImpl.TestMT19937EngineReproducibility (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineReproducibilityRandN
[       OK ] CPUGeneratorImpl.TestPhiloxEngineReproducibilityRandN (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineSeedRandN
[       OK ] CPUGeneratorImpl.TestPhiloxEngineSeedRandN (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxDeterministic
[       OK ] CPUGeneratorImpl.TestPhiloxDeterministic (0 ms)
[----------] 16 tests from CPUGeneratorImpl (5 ms total)

[----------] Global test environment tear-down
[==========] 16 tests from 1 test suite ran. (5 ms total)
[  PASSED  ] 16 tests.
```

#### entry-00080

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_profiling_allocator_test
```

Exit: 0.

```text
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from CPUAllocationPlanTest
[ RUN      ] CPUAllocationPlanTest.with_control_flow
[       OK ] CPUAllocationPlanTest.with_control_flow (32 ms)
[ RUN      ] CPUAllocationPlanTest.with_profiling_alloc
[       OK ] CPUAllocationPlanTest.with_profiling_alloc (29 ms)
[----------] 2 tests from CPUAllocationPlanTest (62 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (62 ms total)
[  PASSED  ] 2 tests.
```

#### entry-00081

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_rng_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 22 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 22 tests from RNGTest
[ RUN      ] RNGTest.RandomFromTo
[       OK ] RNGTest.RandomFromTo (12 ms)
[ RUN      ] RNGTest.Random
[       OK ] RNGTest.Random (0 ms)
[ RUN      ] RNGTest.Random64bits
[       OK ] RNGTest.Random64bits (0 ms)
[ RUN      ] RNGTest.Normal
[       OK ] RNGTest.Normal (0 ms)
[ RUN      ] RNGTest.Normal_float_Tensor_out
[       OK ] RNGTest.Normal_float_Tensor_out (3 ms)
[ RUN      ] RNGTest.Normal_Tensor_float_out
[       OK ] RNGTest.Normal_Tensor_float_out (0 ms)
[ RUN      ] RNGTest.Normal_Tensor_Tensor_out
[       OK ] RNGTest.Normal_Tensor_Tensor_out (0 ms)
[ RUN      ] RNGTest.Normal_float_Tensor
[       OK ] RNGTest.Normal_float_Tensor (0 ms)
[ RUN      ] RNGTest.Normal_Tensor_float
[       OK ] RNGTest.Normal_Tensor_float (0 ms)
[ RUN      ] RNGTest.Normal_Tensor_Tensor
[       OK ] RNGTest.Normal_Tensor_Tensor (0 ms)
[ RUN      ] RNGTest.Uniform
[       OK ] RNGTest.Uniform (0 ms)
[ RUN      ] RNGTest.Cauchy
[       OK ] RNGTest.Cauchy (0 ms)
[ RUN      ] RNGTest.LogNormal
[       OK ] RNGTest.LogNormal (0 ms)
[ RUN      ] RNGTest.Geometric
[       OK ] RNGTest.Geometric (0 ms)
[ RUN      ] RNGTest.Exponential
[       OK ] RNGTest.Exponential (0 ms)
[ RUN      ] RNGTest.Bernoulli_Tensor
[       OK ] RNGTest.Bernoulli_Tensor (0 ms)
[ RUN      ] RNGTest.Bernoulli_scalar
[       OK ] RNGTest.Bernoulli_scalar (0 ms)
[ RUN      ] RNGTest.Bernoulli
[       OK ] RNGTest.Bernoulli (0 ms)
[ RUN      ] RNGTest.Bernoulli_2
[       OK ] RNGTest.Bernoulli_2 (0 ms)
[ RUN      ] RNGTest.Bernoulli_p
[       OK ] RNGTest.Bernoulli_p (0 ms)
[ RUN      ] RNGTest.Bernoulli_p_2
[       OK ] RNGTest.Bernoulli_p_2 (0 ms)
[ RUN      ] RNGTest.Bernoulli_out
[       OK ] RNGTest.Bernoulli_out (0 ms)
[----------] 22 tests from RNGTest (18 ms total)

[----------] Global test environment tear-down
[==========] 22 tests from 1 test suite ran. (18 ms total)
[  PASSED  ] 22 tests.
```

#### entry-00082

```sh
/usr/lib64/python3.15/site-packages/torch/test/dlconvertor_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 2 tests from TestDlconvertor
[ RUN      ] TestDlconvertor.TestDlconvertor
[       OK ] TestDlconvertor.TestDlconvertor (0 ms)
[ RUN      ] TestDlconvertor.TestDlconvertorNoStrides
[       OK ] TestDlconvertor.TestDlconvertorNoStrides (0 ms)
[----------] 2 tests from TestDlconvertor (0 ms total)

[----------] 2 tests from TestDlconvertorUnversioned
[ RUN      ] TestDlconvertorUnversioned.TestDlconvertor
[       OK ] TestDlconvertorUnversioned.TestDlconvertor (0 ms)
[ RUN      ] TestDlconvertorUnversioned.TestDlconvertorNoStrides
[       OK ] TestDlconvertorUnversioned.TestDlconvertorNoStrides (0 ms)
[----------] 2 tests from TestDlconvertorUnversioned (0 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 4 tests.
```

#### entry-00083

```sh
/usr/lib64/python3.15/site-packages/torch/test/extension_backend_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from BackendExtensionTest
[ RUN      ] BackendExtensionTest.TestRegisterOp
[       OK ] BackendExtensionTest.TestRegisterOp (0 ms)
[----------] 1 test from BackendExtensionTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00084

```sh
/usr/lib64/python3.15/site-packages/torch/test/functional_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 9 tests from FMapTest
[ RUN      ] FMapTest.RvalueVectorReusesStorageForSameType
[       OK ] FMapTest.RvalueVectorReusesStorageForSameType (0 ms)
[ RUN      ] FMapTest.RvalueBoolVectorSupportsProxyReferences
[       OK ] FMapTest.RvalueBoolVectorSupportsProxyReferences (0 ms)
[ RUN      ] FMapTest.RvalueVectorConsumesElementsWhenCallableAcceptsValue
[       OK ] FMapTest.RvalueVectorConsumesElementsWhenCallableAcceptsValue (0 ms)
[ RUN      ] FMapTest.RvalueVectorSupportsConstReferenceCallable
[       OK ] FMapTest.RvalueVectorSupportsConstReferenceCallable (0 ms)
[ RUN      ] FMapTest.RvalueVectorFallsBackToLvalueCallable
[       OK ] FMapTest.RvalueVectorFallsBackToLvalueCallable (0 ms)
[ RUN      ] FMapTest.RvalueVectorPrefersRvalueOverload
[       OK ] FMapTest.RvalueVectorPrefersRvalueOverload (0 ms)
[ RUN      ] FMapTest.RvalueVectorFallsBackForCopyOnlyByValueCallable
[       OK ] FMapTest.RvalueVectorFallsBackForCopyOnlyByValueCallable (0 ms)
[ RUN      ] FMapTest.RvalueVectorConstructorConsumesElements
[       OK ] FMapTest.RvalueVectorConstructorConsumesElements (0 ms)
[ RUN      ] FMapTest.RvalueVectorConstructorReusesStorageForSameType
[       OK ] FMapTest.RvalueVectorConstructorReusesStorageForSameType (0 ms)
[----------] 9 tests from FMapTest (0 ms total)

[----------] 4 tests from FilterTest
[ RUN      ] FilterTest.RvalueVectorReusesStorage
[       OK ] FilterTest.RvalueVectorReusesStorage (0 ms)
[ RUN      ] FilterTest.RvalueVectorSupportsMoveOnlyElements
[       OK ] FilterTest.RvalueVectorSupportsMoveOnlyElements (0 ms)
[ RUN      ] FilterTest.RvalueVectorFallsBackForCopyOnlyElements
[       OK ] FilterTest.RvalueVectorFallsBackForCopyOnlyElements (0 ms)
[ RUN      ] FilterTest.RvalueBoolVectorSupportsProxyReferences
[       OK ] FilterTest.RvalueBoolVectorSupportsProxyReferences (0 ms)
[----------] 4 tests from FilterTest (0 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 13 tests.
```

#### entry-00085

```sh
/usr/lib64/python3.15/site-packages/torch/test/half_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 9 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 8 tests from TestHalf
[ RUN      ] TestHalf.Arithmetic
[       OK ] TestHalf.Arithmetic (0 ms)
[ RUN      ] TestHalf.Comparisons
[       OK ] TestHalf.Comparisons (0 ms)
[ RUN      ] TestHalf.Cast
[       OK ] TestHalf.Cast (0 ms)
[ RUN      ] TestHalf.Construction
[       OK ] TestHalf.Construction (0 ms)
[ RUN      ] TestHalf.Half2String
[       OK ] TestHalf.Half2String (0 ms)
[ RUN      ] TestHalf.HalfNumericLimits
[       OK ] TestHalf.HalfNumericLimits (0 ms)
[ RUN      ] TestHalf.CommonMath
[       OK ] TestHalf.CommonMath (0 ms)
[ RUN      ] TestHalf.ComplexHalf
[       OK ] TestHalf.ComplexHalf (0 ms)
[----------] 8 tests from TestHalf (0 ms total)

[----------] 1 test from TestBFloat16
[ RUN      ] TestBFloat16.BFloat16NumericLimits
[       OK ] TestBFloat16.BFloat16NumericLimits (0 ms)
[----------] 1 test from TestBFloat16 (0 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 9 tests.
```

#### entry-00086

```sh
/usr/lib64/python3.15/site-packages/torch/test/index_kernel_utils_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from IndexerTest
[ RUN      ] IndexerTest.GathersExpectedElements
[       OK ] IndexerTest.GathersExpectedElements (0 ms)
[----------] 1 test from IndexerTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00087

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test
```

Exit: -9 (timeout).

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 4 test suites.
[----------] Global test environment set-up.
[----------] 4 tests from PyTorchStreamWriterAndReader
[ RUN      ] PyTorchStreamWriterAndReader.SaveAndLoad
[       OK ] PyTorchStreamWriterAndReader.SaveAndLoad (0 ms)
[ RUN      ] PyTorchStreamWriterAndReader.LoadWithMultiThreads
[       OK ] PyTorchStreamWriterAndReader.LoadWithMultiThreads (19 ms)
[ RUN      ] PyTorchStreamWriterAndReader.SaveAndLoadWithAllocator
[       OK ] PyTorchStreamWriterAndReader.SaveAndLoadWithAllocator (0 ms)
[ RUN      ] PyTorchStreamWriterAndReader.LoadWithMultiThreadsWithAllocator
```

#### entry-00088

```sh
/usr/lib64/python3.15/site-packages/torch/test/ivalue_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 41 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 37 tests from IValueTest
[ RUN      ] IValueTest.Basic
[       OK ] IValueTest.Basic (3 ms)
[ RUN      ] IValueTest.BasicStorage
[       OK ] IValueTest.BasicStorage (0 ms)
[ RUN      ] IValueTest.ComplexDict
[       OK ] IValueTest.ComplexDict (0 ms)
[ RUN      ] IValueTest.Swap
[       OK ] IValueTest.Swap (0 ms)
[ RUN      ] IValueTest.CopyConstruct
[       OK ] IValueTest.CopyConstruct (0 ms)
[ RUN      ] IValueTest.MoveConstruct
[       OK ] IValueTest.MoveConstruct (0 ms)
[ RUN      ] IValueTest.CopyAssign
[       OK ] IValueTest.CopyAssign (0 ms)
[ RUN      ] IValueTest.MoveAssign
[       OK ] IValueTest.MoveAssign (0 ms)
[ RUN      ] IValueTest.Tuple
[       OK ] IValueTest.Tuple (0 ms)
[ RUN      ] IValueTest.unsafeRemoveAttr
[       OK ] IValueTest.unsafeRemoveAttr (0 ms)
… 22 output lines omitted here; the complete original log is linked below …
[ RUN      ] IValueTest.DictEqualityDifferentOrder
[       OK ] IValueTest.DictEqualityDifferentOrder (0 ms)
[ RUN      ] IValueTest.ListNestedEquality
[       OK ] IValueTest.ListNestedEquality (0 ms)
[ RUN      ] IValueTest.StreamEquality
[       OK ] IValueTest.StreamEquality (0 ms)
[ RUN      ] IValueTest.EnumEquality
[       OK ] IValueTest.EnumEquality (0 ms)
[ RUN      ] IValueTest.isPtrType
[       OK ] IValueTest.isPtrType (0 ms)
[ RUN      ] IValueTest.isAliasOf
[       OK ] IValueTest.isAliasOf (0 ms)
[ RUN      ] IValueTest.toSymIntList
[       OK ] IValueTest.toSymIntList (0 ms)
[ RUN      ] IValueTest.toSymIntListTemplate
[       OK ] IValueTest.toSymIntListTemplate (0 ms)
[ RUN      ] IValueTest.toSymIntVector
[       OK ] IValueTest.toSymIntVector (0 ms)
[ RUN      ] IValueTest.internalToPointer
[       OK ] IValueTest.internalToPointer (0 ms)
[ RUN      ] IValueTest.IdentityComparisonAndHashing
[       OK ] IValueTest.IdentityComparisonAndHashing (0 ms)
[ RUN      ] IValueTest.IdentityAndHashing_SparseCOO
[       OK ] IValueTest.IdentityAndHashing_SparseCOO (3 ms)
[ RUN      ] IValueTest.getSubValues
[       OK ] IValueTest.getSubValues (0 ms)
[ RUN      ] IValueTest.ScalarBool
[       OK ] IValueTest.ScalarBool (0 ms)
[ RUN      ] IValueTest.ToWeakAndBack
[       OK ] IValueTest.ToWeakAndBack (0 ms)
[ RUN      ] IValueTest.UseCountCornerCases
[       OK ] IValueTest.UseCountCornerCases (0 ms)
[----------] 37 tests from IValueTest (9 ms total)

[----------] 4 tests from TupleElementsTest
[ RUN      ] TupleElementsTest.Basic
[       OK ] TupleElementsTest.Basic (0 ms)
[ RUN      ] TupleElementsTest.Resize
[       OK ] TupleElementsTest.Resize (0 ms)
[ RUN      ] TupleElementsTest.CopyAndMoveConstruct
[       OK ] TupleElementsTest.CopyAndMoveConstruct (0 ms)
[ RUN      ] TupleElementsTest.CopyAndMoveAssign
[       OK ] TupleElementsTest.CopyAndMoveAssign (0 ms)
[----------] 4 tests from TupleElementsTest (0 ms total)

[----------] Global test environment tear-down
[==========] 41 tests from 2 test suites ran. (9 ms total)
[  PASSED  ] 41 tests.
```

#### entry-00089

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_function_legacy_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 48 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 48 tests from OperatorRegistrationTestLegacyFunctionBasedKernel
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled (0 ms)
… 33 output lines omitted here; the complete original log is linked below …
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithStringListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (6 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (3 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (16 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (8 ms)
[----------] 48 tests from OperatorRegistrationTestLegacyFunctionBasedKernel (46 ms total)

[----------] Global test environment tear-down
[==========] 48 tests from 1 test suite ran. (46 ms total)
[  PASSED  ] 48 tests.
```

#### entry-00090

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_function_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 37 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 36 tests from OperatorRegistrationTestFunctionBasedKernel
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenCatchAllKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenCatchAllKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled (0 ms)
… 14 output lines omitted here; the complete original log is linked below …
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (6 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (4 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (10 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (8 ms)
[----------] 36 tests from OperatorRegistrationTestFunctionBasedKernel (37 ms total)

[----------] 1 test from NewOperatorRegistrationTestFunctionBasedKernel
[ RUN      ] NewOperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] NewOperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (0 ms)
[----------] 1 test from NewOperatorRegistrationTestFunctionBasedKernel (0 ms total)

[----------] Global test environment tear-down
[==========] 37 tests from 2 test suites ran. (38 ms total)
[  PASSED  ] 37 tests.
```

#### entry-00091

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_legacy_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 48 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 48 tests from OperatorRegistrationTestLegacyLambdaBasedKernel
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled (0 ms)
… 33 output lines omitted here; the complete original log is linked below …
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithStringListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (3 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (10 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (8 ms)
[----------] 48 tests from OperatorRegistrationTestLegacyLambdaBasedKernel (39 ms total)

[----------] Global test environment tear-down
[==========] 48 tests from 1 test suite ran. (39 ms total)
[  PASSED  ] 48 tests.
```

#### entry-00092

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 36 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 36 tests from OperatorRegistrationTestLambdaBasedKernel
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenOutOfLineKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenOutOfLineKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled (0 ms)
… 9 output lines omitted here; the complete original log is linked below …
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (4 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (2 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (10 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (7 ms)
[----------] 36 tests from OperatorRegistrationTestLambdaBasedKernel (34 ms total)

[----------] Global test environment tear-down
[==========] 36 tests from 1 test suite ran. (34 ms total)
[  PASSED  ] 36 tests.
```

#### entry-00093

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_stackbased_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 9 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 9 tests from OperatorRegistrationTestStackBasedKernel
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenFailsBecauseItCannotInferFromStackBasedKernel
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenFailsBecauseItCannotInferFromStackBasedKernel (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanAlsoBeCalledUnboxed
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanAlsoBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.callKernelsWithDispatchKeySetConvention_redispatchesToLowerPriorityKernels
[       OK ] OperatorRegistrationTestStackBasedKernel.callKernelsWithDispatchKeySetConvention_redispatchesToLowerPriorityKernels (9 ms)
[----------] 9 tests from OperatorRegistrationTestStackBasedKernel (12 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 1 test suite ran. (12 ms total)
[  PASSED  ] 9 tests.
```

#### entry-00094

```sh
/usr/lib64/python3.15/site-packages/torch/test/lazy_tensor_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from XlaTensorTest
[ RUN      ] XlaTensorTest.TestNoStorage
[       OK ] XlaTensorTest.TestNoStorage (0 ms)
[----------] 1 test from XlaTensorTest (0 ms total)

[----------] 1 test from LazyTensorTest
[ RUN      ] LazyTensorTest.TestNoStorage
[       OK ] LazyTensorTest.TestNoStorage (0 ms)
[----------] 1 test from LazyTensorTest (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 2 tests.
```

#### entry-00095

```sh
/usr/lib64/python3.15/site-packages/torch/test/legacy_vmap_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 23 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 23 tests from VmapTest
[ RUN      ] VmapTest.TestBatchedTensor
[       OK ] VmapTest.TestBatchedTensor (2 ms)
[ RUN      ] VmapTest.TestBatchedTensorMaxLevel
[       OK ] VmapTest.TestBatchedTensorMaxLevel (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorActualDim
[       OK ] VmapTest.TestBatchedTensorActualDim (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransform
[       OK ] VmapTest.TestMultiBatchVmapTransform (0 ms)
[ RUN      ] VmapTest.TestVmapPhysicalViewGetPhysicalDim
[       OK ] VmapTest.TestVmapPhysicalViewGetPhysicalDim (0 ms)
[ RUN      ] VmapTest.TestVmapPhysicalViewGetPhysicalDims
[       OK ] VmapTest.TestVmapPhysicalViewGetPhysicalDims (0 ms)
[ RUN      ] VmapTest.TestVmapPhysicalViewNewLogicalFromPhysical
[       OK ] VmapTest.TestVmapPhysicalViewNewLogicalFromPhysical (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorSum
[       OK ] VmapTest.TestBatchedTensorSum (0 ms)
[ RUN      ] VmapTest.TestBroadcastingVmapTransformBatchedBatched
[       OK ] VmapTest.TestBroadcastingVmapTransformBatchedBatched (0 ms)
[ RUN      ] VmapTest.TestBroadcastingVmapTransformBatchedUnbatched
[       OK ] VmapTest.TestBroadcastingVmapTransformBatchedUnbatched (0 ms)
[ RUN      ] VmapTest.TestBroadcastingVmapTransformMaxLevels
[       OK ] VmapTest.TestBroadcastingVmapTransformMaxLevels (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorMul
[       OK ] VmapTest.TestBatchedTensorMul (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorSize
[       OK ] VmapTest.TestBatchedTensorSize (0 ms)
[ RUN      ] VmapTest.TestVmapPhysicalViewGetPhysicalShape
[       OK ] VmapTest.TestVmapPhysicalViewGetPhysicalShape (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorExpand
[       OK ] VmapTest.TestBatchedTensorExpand (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorUnsqueeze
[       OK ] VmapTest.TestBatchedTensorUnsqueeze (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorSqueeze
[       OK ] VmapTest.TestBatchedTensorSqueeze (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorTranspose
[       OK ] VmapTest.TestBatchedTensorTranspose (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorPermute
[       OK ] VmapTest.TestBatchedTensorPermute (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformBatchedBatched
[       OK ] VmapTest.TestMultiBatchVmapTransformBatchedBatched (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformBatchedUnbatched
[       OK ] VmapTest.TestMultiBatchVmapTransformBatchedUnbatched (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformMaxLevels
[       OK ] VmapTest.TestMultiBatchVmapTransformMaxLevels (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformMultipleTensors
[       OK ] VmapTest.TestMultiBatchVmapTransformMultipleTensors (0 ms)
[----------] 23 tests from VmapTest (9 ms total)

[----------] Global test environment tear-down
[==========] 23 tests from 1 test suite ran. (9 ms total)
[  PASSED  ] 23 tests.
```

#### entry-00096

```sh
/usr/lib64/python3.15/site-packages/torch/test/make_boxed_from_unboxed_functor_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 39 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 39 tests from OperatorRegistrationTestFunctorBasedKernel
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
… 15 output lines omitted here; the complete original log is linked below …
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTupleInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTupleInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithCache_thenCacheIsKeptCorrectly
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithCache_thenCacheIsKeptCorrectly (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithConstructorArg_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithConstructorArg_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleConstructorArgs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleConstructorArgs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredCatchAllWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredCatchAllWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (2 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (9 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (8 ms)
[----------] 39 tests from OperatorRegistrationTestFunctorBasedKernel (33 ms total)

[----------] Global test environment tear-down
[==========] 39 tests from 1 test suite ran. (33 ms total)
[  PASSED  ] 39 tests.
```

#### entry-00097

```sh
/usr/lib64/python3.15/site-packages/torch/test/math_kernel_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 6 tests from MathKernelTest
[ RUN      ] MathKernelTest.NativeGroupNorm
[       OK ] MathKernelTest.NativeGroupNorm (10 ms)
[ RUN      ] MathKernelTest.NativeLayerNorm
[       OK ] MathKernelTest.NativeLayerNorm (3 ms)
[ RUN      ] MathKernelTest.Addr
[       OK ] MathKernelTest.Addr (1 ms)
[ RUN      ] MathKernelTest.SiluBackward
[       OK ] MathKernelTest.SiluBackward (0 ms)
[ RUN      ] MathKernelTest.MishBackward
[       OK ] MathKernelTest.MishBackward (0 ms)
[ RUN      ] MathKernelTest.Bmm
[       OK ] MathKernelTest.Bmm (0 ms)
[----------] 6 tests from MathKernelTest (17 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (18 ms total)
[  PASSED  ] 6 tests.
```

#### entry-00098

```sh
/usr/lib64/python3.15/site-packages/torch/test/memory_format_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from MemoryFormatTest
[ RUN      ] MemoryFormatTest.SetMemoryFormat
[       OK ] MemoryFormatTest.SetMemoryFormat (2 ms)
[ RUN      ] MemoryFormatTest.TransposeMemoryFormat
[       OK ] MemoryFormatTest.TransposeMemoryFormat (0 ms)
[ RUN      ] MemoryFormatTest.SliceStepTwoMemoryFormat
[       OK ] MemoryFormatTest.SliceStepTwoMemoryFormat (0 ms)
[ RUN      ] MemoryFormatTest.SliceFirstMemoryFormat
[       OK ] MemoryFormatTest.SliceFirstMemoryFormat (0 ms)
[----------] 4 tests from MemoryFormatTest (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (2 ms total)
[  PASSED  ] 4 tests.
```

#### entry-00099

```sh
/usr/lib64/python3.15/site-packages/torch/test/memory_overlapping_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 6 tests from MemoryOverlapTest
[ RUN      ] MemoryOverlapTest.TensorExpanded
[       OK ] MemoryOverlapTest.TensorExpanded (0 ms)
[ RUN      ] MemoryOverlapTest.ScalarExpanded
[       OK ] MemoryOverlapTest.ScalarExpanded (0 ms)
[ RUN      ] MemoryOverlapTest.NonContiguousTensor
[       OK ] MemoryOverlapTest.NonContiguousTensor (2 ms)
[ RUN      ] MemoryOverlapTest.NonContiguousExpandedTensor
[       OK ] MemoryOverlapTest.NonContiguousExpandedTensor (0 ms)
[ RUN      ] MemoryOverlapTest.ContiguousTensor
[       OK ] MemoryOverlapTest.ContiguousTensor (0 ms)
[ RUN      ] MemoryOverlapTest.ContiguousExpandedTensor
[       OK ] MemoryOverlapTest.ContiguousExpandedTensor (0 ms)
[----------] 6 tests from MemoryOverlapTest (3 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (3 ms total)
[  PASSED  ] 6 tests.
```

#### entry-00100

```sh
/usr/lib64/python3.15/site-packages/torch/test/mobile_memory_cleanup
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
This test program does NOT link in any test case. Please make sure this is intended.
[==========] Running 0 tests from 0 test suites.
[==========] 0 tests from 0 test suites ran. (0 ms total)
[  PASSED  ] 0 tests.
```

#### entry-00101

```sh
/usr/lib64/python3.15/site-packages/torch/test/native_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from TestNative
[ RUN      ] TestNative.NativeTestCPU
[W1216 17:50:39.049106608 TensorCompare.cpp:691] Warning: where received a uint8 condition tensor. This behavior is deprecated and will be removed in a future version of PyTorch. Use a boolean condition instead. (function operator())
[       OK ] TestNative.NativeTestCPU (6 ms)
[ RUN      ] TestNative.NativeTestGPU
[       OK ] TestNative.NativeTestGPU (0 ms)
[----------] 2 tests from TestNative (6 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (7 ms total)
[  PASSED  ] 2 tests.
```

#### entry-00102

```sh
/usr/lib64/python3.15/site-packages/torch/test/op_allowlist_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
This test program does NOT link in any test case. Please make sure this is intended.
[==========] Running 0 tests from 0 test suites.
[==========] 0 tests from 0 test suites ran. (0 ms total)
[  PASSED  ] 0 tests.
```

#### entry-00103

```sh
/usr/lib64/python3.15/site-packages/torch/test/op_registration_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 79 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 51 tests from OperatorRegistrationTest
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithSchemaBeforeKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithSchemaBeforeKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithSchemaAfterKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithSchemaAfterKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithNameBeforeKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithNameBeforeKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithNameAfterKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithNameAfterKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithoutSchema_thenFails
[       OK ] OperatorRegistrationTest.whenRegisteringWithoutSchema_thenFails (0 ms)
[ RUN      ] OperatorRegistrationTest.whenCallingOpWithWrongDispatchKey_thenFails
[       OK ] OperatorRegistrationTest.whenCallingOpWithWrongDispatchKey_thenFails (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithCatchallKernel_whenCallingOp_thenCallsCatchallKernel
[       OK ] OperatorRegistrationTest.givenOpWithCatchallKernel_whenCallingOp_thenCallsCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithDispatchedKernelOutOfScope_whenRegisteringCatchallKernelAndCallingOp_thenCallsCatchallKernel
[       OK ] OperatorRegistrationTest.givenOpWithDispatchedKernelOutOfScope_whenRegisteringCatchallKernelAndCallingOp_thenCallsCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithCatchallKernelOutOfScope_whenRegisteringDispatchedKernelAndCallingOp_thenCallsCatchallKernel
[       OK ] OperatorRegistrationTest.givenOpWithCatchallKernelOutOfScope_whenRegisteringDispatchedKernelAndCallingOp_thenCallsCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithSchema_thenOnlyRegistersSchema
[       OK ] OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithSchema_thenOnlyRegistersSchema (0 ms)
… 105 output lines omitted here; the complete original log is linked below …
[ RUN      ] NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradAndCatchAllKernel
[W1216 17:50:40.971209576 OperatorEntry.cpp:215] Warning: Warning only once for all operators,  other operators may also be overridden.
  Overriding a previously registered kernel for the same operator and the same dispatch key
  operator: test::fn(Tensor _0) -> Tensor _0
    registered at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/aten/src/ATen/core/op_registration/op_registration_test.cpp:1456
  dispatch key: (catch all)
  previous kernel: registered at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/aten/src/ATen/core/op_registration/op_registration_test.cpp:1456
       new kernel: registered at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/aten/src/ATen/core/op_registration/op_registration_test.cpp:1456 (function operator())
[       OK ] NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradAndCatchAllKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.AutogradBackendOverridesCompositeImplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.AutogradBackendOverridesCompositeImplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.BackendOverridesCompositeImplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.BackendOverridesCompositeImplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradAndCompositeImplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradAndCompositeImplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.BackendOverridesCompositeExplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.BackendOverridesCompositeExplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatch
[       OK ] NewOperatorRegistrationTest.dispatch (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchAutogradPrecedence
[       OK ] NewOperatorRegistrationTest.dispatchAutogradPrecedence (0 ms)
[ RUN      ] NewOperatorRegistrationTest.throwsWhenRegisterToBackendMapsToAutogradOther
[       OK ] NewOperatorRegistrationTest.throwsWhenRegisterToBackendMapsToAutogradOther (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchMultipleTensors
[       OK ] NewOperatorRegistrationTest.dispatchMultipleTensors (4 ms)
[ RUN      ] NewOperatorRegistrationTest.registerCompositeImplicitAutogradWithCPUKernel_andCallAutogradOtherKernel_callsComposite
[       OK ] NewOperatorRegistrationTest.registerCompositeImplicitAutogradWithCPUKernel_andCallAutogradOtherKernel_callsComposite (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchMultiple
[       OK ] NewOperatorRegistrationTest.dispatchMultiple (0 ms)
[ RUN      ] NewOperatorRegistrationTest.fallback
[       OK ] NewOperatorRegistrationTest.fallback (6 ms)
[ RUN      ] NewOperatorRegistrationTest.BackendSelectRedispatchesToCPU
[       OK ] NewOperatorRegistrationTest.BackendSelectRedispatchesToCPU (0 ms)
[ RUN      ] NewOperatorRegistrationTest.TorchLibraryTwiceIsError
[       OK ] NewOperatorRegistrationTest.TorchLibraryTwiceIsError (1 ms)
[ RUN      ] NewOperatorRegistrationTest.CppFunction
[       OK ] NewOperatorRegistrationTest.CppFunction (1 ms)
[ RUN      ] NewOperatorRegistrationTest.testDelayedListener
[       OK ] NewOperatorRegistrationTest.testDelayedListener (0 ms)
[ RUN      ] NewOperatorRegistrationTest.testImplNoDefGetsCaught
[       OK ] NewOperatorRegistrationTest.testImplNoDefGetsCaught (0 ms)
[----------] 28 tests from NewOperatorRegistrationTest (31 ms total)

[----------] Global test environment tear-down
[==========] 79 tests from 2 test suites ran. (208 ms total)
[  PASSED  ] 79 tests.
```

#### entry-00104

```sh
/usr/lib64/python3.15/site-packages/torch/test/operator_name_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from OperatorNameTest
[ RUN      ] OperatorNameTest.SetNamespaceIfNotSetWithoutExistingNamespace
[       OK ] OperatorNameTest.SetNamespaceIfNotSetWithoutExistingNamespace (0 ms)
[ RUN      ] OperatorNameTest.SetNamespaceIfNotSetWithExistingNamespace
[       OK ] OperatorNameTest.SetNamespaceIfNotSetWithExistingNamespace (0 ms)
[----------] 2 tests from OperatorNameTest (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 2 tests.
```

#### entry-00105

```sh
/usr/lib64/python3.15/site-packages/torch/test/operators_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from OperatorsTest
[ RUN      ] OperatorsTest.TestFunctionDecltype
[       OK ] OperatorsTest.TestFunctionDecltype (1 ms)
[ RUN      ] OperatorsTest.TestMethodOnlyDecltype
[       OK ] OperatorsTest.TestMethodOnlyDecltype (0 ms)
[ RUN      ] OperatorsTest.Test_ATEN_FN
[       OK ] OperatorsTest.Test_ATEN_FN (0 ms)
[ RUN      ] OperatorsTest.TestOutVariantIsFaithful
[       OK ] OperatorsTest.TestOutVariantIsFaithful (0 ms)
[----------] 4 tests from OperatorsTest (1 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (1 ms total)
[  PASSED  ] 4 tests.
```

#### entry-00106

```sh
/usr/lib64/python3.15/site-packages/torch/test/packedtensoraccessor_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from PackedtensoraccessorTest
[ RUN      ] PackedtensoraccessorTest.TransposeTest
[       OK ] PackedtensoraccessorTest.TransposeTest (2 ms)
[----------] 1 test from PackedtensoraccessorTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

#### entry-00107

```sh
/usr/lib64/python3.15/site-packages/torch/test/pow_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 13 tests from PowTest
[ RUN      ] PowTest.IntTensorPowAllScalars
[       OK ] PowTest.IntTensorPowAllScalars (9 ms)
[ RUN      ] PowTest.LongTensorPowAllScalars
[       OK ] PowTest.LongTensorPowAllScalars (8 ms)
[ RUN      ] PowTest.FloatTensorPowAllScalars
[       OK ] PowTest.FloatTensorPowAllScalars (13 ms)
[ RUN      ] PowTest.DoubleTensorPowAllScalars
[       OK ] PowTest.DoubleTensorPowAllScalars (5 ms)
[ RUN      ] PowTest.IntScalarPowAllTensors
[       OK ] PowTest.IntScalarPowAllTensors (2 ms)
[ RUN      ] PowTest.LongScalarPowAllTensors
[       OK ] PowTest.LongScalarPowAllTensors (2 ms)
[ RUN      ] PowTest.FloatScalarPowAllTensors
[       OK ] PowTest.FloatScalarPowAllTensors (1 ms)
[ RUN      ] PowTest.DoubleScalarPowAllTensors
[       OK ] PowTest.DoubleScalarPowAllTensors (0 ms)
[ RUN      ] PowTest.IntTensorPowIntTensor
[       OK ] PowTest.IntTensorPowIntTensor (1 ms)
[ RUN      ] PowTest.LongTensorPowLongTensor
[       OK ] PowTest.LongTensorPowLongTensor (0 ms)
[ RUN      ] PowTest.FloatTensorPowFloatTensor
[       OK ] PowTest.FloatTensorPowFloatTensor (0 ms)
[ RUN      ] PowTest.DoubleTensorPowDoubleTensor
[       OK ] PowTest.DoubleTensorPowDoubleTensor (0 ms)
[ RUN      ] PowTest.TestIntegralPow
[       OK ] PowTest.TestIntegralPow (0 ms)
[----------] 13 tests from PowTest (48 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 1 test suite ran. (48 ms total)
[  PASSED  ] 13 tests.
```

#### entry-00108

```sh
/usr/lib64/python3.15/site-packages/torch/test/quantized_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 9 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 9 tests from TestQTensor
[ RUN      ] TestQTensor.QuantDequantAPIs
[W1216 17:50:42.861583479 Quantizer.cpp:116] Warning: torch.quantize_per_tensor, torch.quantize_per_channel and other quantized tensor creation functions that produce tensors with dtype torch.quint8, torch.qint8, and torch.qint32 are deprecated and will be removed in a future PyTorch release. Please see https://github.com/pytorch/pytorch/issues/184982 for more information. (function operator())
[       OK ] TestQTensor.QuantDequantAPIs (2 ms)
[ RUN      ] TestQTensor.RoundingMode
[       OK ] TestQTensor.RoundingMode (0 ms)
[ RUN      ] TestQTensor.Item
[       OK ] TestQTensor.Item (0 ms)
[ RUN      ] TestQTensor.EmptyQuantized
[       OK ] TestQTensor.EmptyQuantized (0 ms)
[ RUN      ] TestQTensor.EmptyPerchannelQuantized
[       OK ] TestQTensor.EmptyPerchannelQuantized (0 ms)
[ RUN      ] TestQTensor.QuantizePerChannel4d
[       OK ] TestQTensor.QuantizePerChannel4d (0 ms)
[ RUN      ] TestQTensor.QuantizePerChannel4dChannelsLast
[       OK ] TestQTensor.QuantizePerChannel4dChannelsLast (8 ms)
[ RUN      ] TestQTensor.FromBlobQuantizedPerTensor
[       OK ] TestQTensor.FromBlobQuantizedPerTensor (0 ms)
[ RUN      ] TestQTensor.FromBlobQuantizedPerChannel
[       OK ] TestQTensor.FromBlobQuantizedPerChannel (0 ms)
[----------] 9 tests from TestQTensor (11 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 1 test suite ran. (11 ms total)
[  PASSED  ] 9 tests.
```

#### entry-00109

```sh
/usr/lib64/python3.15/site-packages/torch/test/reduce_ops_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from ReduceOpsTest
[ RUN      ] ReduceOpsTest.MaxValuesAndMinValues
[       OK ] ReduceOpsTest.MaxValuesAndMinValues (0 ms)
[----------] 1 test from ReduceOpsTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00110

```sh
/usr/lib64/python3.15/site-packages/torch/test/reportMemoryUsage_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from DefaultCPUAllocator
[ RUN      ] DefaultCPUAllocator.check_reporter
[       OK ] DefaultCPUAllocator.check_reporter (0 ms)
[----------] 1 test from DefaultCPUAllocator (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00111

```sh
/usr/lib64/python3.15/site-packages/torch/test/scalar_tensor_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from TestScalarTensor
[ RUN      ] TestScalarTensor.TestScalarTensorCPU
[       OK ] TestScalarTensor.TestScalarTensorCPU (10 ms)
[ RUN      ] TestScalarTensor.TestScalarTensorCUDA
[       OK ] TestScalarTensor.TestScalarTensorCUDA (0 ms)
[ RUN      ] TestScalarTensor.TestScalarTensorMPS
[       OK ] TestScalarTensor.TestScalarTensorMPS (0 ms)
[----------] 3 tests from TestScalarTensor (10 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (11 ms total)
[  PASSED  ] 3 tests.
```

#### entry-00112

```sh
/usr/lib64/python3.15/site-packages/torch/test/scalar_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from TestScalar
[ RUN      ] TestScalar.TestScalar
H2: 3 257 3 1
[       OK ] TestScalar.TestScalar (3 ms)
[ RUN      ] TestScalar.TestConj
[       OK ] TestScalar.TestConj (0 ms)
[ RUN      ] TestScalar.TestEqual
[       OK ] TestScalar.TestEqual (0 ms)
[ RUN      ] TestScalar.TestFormatting
[       OK ] TestScalar.TestFormatting (0 ms)
[----------] 4 tests from TestScalar (4 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (4 ms total)
[  PASSED  ] 4 tests.
```

#### entry-00113

```sh
/usr/lib64/python3.15/site-packages/torch/test/stride_properties_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from StridePropertiesTest
[ RUN      ] StridePropertiesTest.StrideIndicesTest
[       OK ] StridePropertiesTest.StrideIndicesTest (2 ms)
[ RUN      ] StridePropertiesTest.ZeroStrideIndicesEagerConsistencyTest
[       OK ] StridePropertiesTest.ZeroStrideIndicesEagerConsistencyTest (0 ms)
[ RUN      ] StridePropertiesTest.ExpandedStrideIndicesTest
[       OK ] StridePropertiesTest.ExpandedStrideIndicesTest (0 ms)
[ RUN      ] StridePropertiesTest.SlicedStrideIndicesTest
[       OK ] StridePropertiesTest.SlicedStrideIndicesTest (0 ms)
[----------] 4 tests from StridePropertiesTest (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (3 ms total)
[  PASSED  ] 4 tests.
```

#### entry-00114

```sh
/usr/lib64/python3.15/site-packages/torch/test/tensor_iterator_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 67 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 67 tests from TensorIteratorTest
[ RUN      ] TensorIteratorTest.CPUScalar
[       OK ] TensorIteratorTest.CPUScalar (0 ms)
[ RUN      ] TensorIteratorTest.CPUScalarInputs
[       OK ] TensorIteratorTest.CPUScalarInputs (0 ms)
[ RUN      ] TensorIteratorTest.MixedDevices
[       OK ] TensorIteratorTest.MixedDevices (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Byte
[       OK ] TensorIteratorTest.SerialLoopUnary_Byte (2 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Char
[       OK ] TensorIteratorTest.SerialLoopUnary_Char (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Short
[       OK ] TensorIteratorTest.SerialLoopUnary_Short (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Int
[       OK ] TensorIteratorTest.SerialLoopUnary_Int (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Long
[       OK ] TensorIteratorTest.SerialLoopUnary_Long (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Float
[       OK ] TensorIteratorTest.SerialLoopUnary_Float (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Double
[       OK ] TensorIteratorTest.SerialLoopUnary_Double (0 ms)
… 71 output lines omitted here; the complete original log is linked below …
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Byte (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Char
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Char (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Short
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Short (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Int
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Int (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Long
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Long (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Float
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Float (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Double
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Double (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Bool
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Bool (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopSingleThread
[       OK ] TensorIteratorTest.SerialLoopSingleThread (3 ms)
[ RUN      ] TensorIteratorTest.InputDType
[       OK ] TensorIteratorTest.InputDType (0 ms)
[ RUN      ] TensorIteratorTest.ComputeCommonDTypeInputOnly
[       OK ] TensorIteratorTest.ComputeCommonDTypeInputOnly (0 ms)
[ RUN      ] TensorIteratorTest.DoNotComputeCommonDTypeInputOnly
[       OK ] TensorIteratorTest.DoNotComputeCommonDTypeInputOnly (0 ms)
[ RUN      ] TensorIteratorTest.FailNonPromotingBinaryOp
[       OK ] TensorIteratorTest.FailNonPromotingBinaryOp (0 ms)
[ RUN      ] TensorIteratorTest.ForEachConstInput
[       OK ] TensorIteratorTest.ForEachConstInput (0 ms)
[ RUN      ] TensorIteratorTest.FastSetupChannelsLast
[       OK ] TensorIteratorTest.FastSetupChannelsLast (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Byte
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Byte (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Char
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Char (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Short
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Short (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Int
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Int (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Long
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Long (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Float
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Float (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Double
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Double (0 ms)
[----------] 67 tests from TensorIteratorTest (10 ms total)

[----------] Global test environment tear-down
[==========] 67 tests from 1 test suite ran. (11 ms total)
[  PASSED  ] 67 tests.
```

#### entry-00115

```sh
/usr/lib64/python3.15/site-packages/torch/test/test_parallel
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 6 tests from TestParallel
[ RUN      ] TestParallel.TestParallel
[       OK ] TestParallel.TestParallel (3 ms)
[ RUN      ] TestParallel.NestedParallel
[       OK ] TestParallel.NestedParallel (2 ms)
[ RUN      ] TestParallel.NestedParallelThreadId
[       OK ] TestParallel.NestedParallelThreadId (0 ms)
[ RUN      ] TestParallel.Exceptions
[       OK ] TestParallel.Exceptions (0 ms)
[ RUN      ] TestParallel.InvokeParallelNoUseAfterFree
[       OK ] TestParallel.InvokeParallelNoUseAfterFree (33 ms)
[ RUN      ] TestParallel.IntraOpLaunchFuture
[       OK ] TestParallel.IntraOpLaunchFuture (0 ms)
[----------] 6 tests from TestParallel (39 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (40 ms total)
[  PASSED  ] 6 tests.
```

#### entry-00116

```sh
/usr/lib64/python3.15/site-packages/torch/test/thread_init_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from ThreadInitTest
[ RUN      ] ThreadInitTest.ThreadInit
[       OK ] ThreadInitTest.ThreadInit (238 ms)
[----------] 1 test from ThreadInitTest (239 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (239 ms total)
[  PASSED  ] 1 test.
```

#### entry-00117

```sh
/usr/lib64/python3.15/site-packages/torch/test/type_ptr_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from SingletonOrSharedTypePtr
[ RUN      ] SingletonOrSharedTypePtr.Empty
[       OK ] SingletonOrSharedTypePtr.Empty (0 ms)
[ RUN      ] SingletonOrSharedTypePtr.NonEmpty
[       OK ] SingletonOrSharedTypePtr.NonEmpty (0 ms)
[ RUN      ] SingletonOrSharedTypePtr.Comparison
[       OK ] SingletonOrSharedTypePtr.Comparison (0 ms)
[ RUN      ] SingletonOrSharedTypePtr.SingletonComparison
[       OK ] SingletonOrSharedTypePtr.SingletonComparison (0 ms)
[----------] 4 tests from SingletonOrSharedTypePtr (0 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 4 tests.
```

#### entry-00118

```sh
/usr/lib64/python3.15/site-packages/torch/test/type_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 9 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 3 tests from TypeCustomPrinter
[ RUN      ] TypeCustomPrinter.Basic
[       OK ] TypeCustomPrinter.Basic (0 ms)
[ RUN      ] TypeCustomPrinter.ContainedTypes
[       OK ] TypeCustomPrinter.ContainedTypes (0 ms)
[ RUN      ] TypeCustomPrinter.NamedTuples
[       OK ] TypeCustomPrinter.NamedTuples (0 ms)
[----------] 3 tests from TypeCustomPrinter (0 ms total)

[----------] 6 tests from TypeEquality
[ RUN      ] TypeEquality.ClassBasic
[       OK ] TypeEquality.ClassBasic (6 ms)
[ RUN      ] TypeEquality.ClassInequality
[       OK ] TypeEquality.ClassInequality (0 ms)
[ RUN      ] TypeEquality.InterfaceEquality
[       OK ] TypeEquality.InterfaceEquality (0 ms)
[ RUN      ] TypeEquality.InterfaceInequality
[       OK ] TypeEquality.InterfaceInequality (0 ms)
[ RUN      ] TypeEquality.TupleEquality
[       OK ] TypeEquality.TupleEquality (0 ms)
[ RUN      ] TypeEquality.NamedTupleEquality
[       OK ] TypeEquality.NamedTupleEquality (0 ms)
[----------] 6 tests from TypeEquality (7 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 2 test suites ran. (8 ms total)
[  PASSED  ] 9 tests.
```

#### entry-00119

```sh
/usr/lib64/python3.15/site-packages/torch/test/undefined_tensor_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from TestUndefined
[ RUN      ] TestUndefined.UndefinedTest
[       OK ] TestUndefined.UndefinedTest (0 ms)
[----------] 1 test from TestUndefined (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00120

```sh
/usr/lib64/python3.15/site-packages/torch/test/verify_api_visibility
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from VerifyApiVisibility
[ RUN      ] VerifyApiVisibility.Test
[       OK ] VerifyApiVisibility.Test (0 ms)
[----------] 1 test from VerifyApiVisibility (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

#### entry-00121

```sh
/usr/lib64/python3.15/site-packages/torch/test/weakref_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from TestWeakPointer
[ RUN      ] TestWeakPointer.WeakPointerGetsInvalidated
[       OK ] TestWeakPointer.WeakPointerGetsInvalidated (0 ms)
[ RUN      ] TestWeakPointer.WeakPointerLock
[       OK ] TestWeakPointer.WeakPointerLock (0 ms)
[ RUN      ] TestWeakPointer.WeakUpdatesRefcountsTest
[       OK ] TestWeakPointer.WeakUpdatesRefcountsTest (0 ms)
[----------] 3 tests from TestWeakPointer (0 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 3 tests.
```

#### entry-00122

```sh
/usr/lib64/python3.15/site-packages/torch/test/wrapdim_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from TestWrapdim
[ RUN      ] TestWrapdim.TestWrapdim
[       OK ] TestWrapdim.TestWrapdim (1 ms)
[----------] 1 test from TestWrapdim (1 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (1 ms total)
[  PASSED  ] 1 test.
```

#### entry-00123

```sh
/usr/lib64/python3.15/site-packages/torch/test/xla_tensor_test
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from XlaTensorTest
[ RUN      ] XlaTensorTest.TestNoStorage
[       OK ] XlaTensorTest.TestNoStorage (0 ms)
[ RUN      ] XlaTensorTest.test_allocator_clone
[       OK ] XlaTensorTest.test_allocator_clone (0 ms)
[----------] 2 tests from XlaTensorTest (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 2 tests.
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/python-torch-ruyiai/x86_64-tests-on/manifest.json).

## tests ON — skipped, prerequisite-limited and failed entries

<details open>
<summary>/usr/lib64/python3.15/site-packages/torch/bin/test_jit — Passed with upstream skips (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_jit
```

Exit: 0.

**Output:**

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = *-*_CUDA:*_MultiCUDA
[==========] Running 588 tests from 124 test suites.
[----------] Global test environment set-up.
[----------] 5 tests from SourceRangeTest
[ RUN      ] SourceRangeTest.test_find
[       OK ] SourceRangeTest.test_find (0 ms)
[ RUN      ] SourceRangeTest.test_substr
[       OK ] SourceRangeTest.test_substr (0 ms)
[ RUN      ] SourceRangeTest.test_iter_simple
[       OK ] SourceRangeTest.test_iter_simple (0 ms)
[ RUN      ] SourceRangeTest.test_iter
[       OK ] SourceRangeTest.test_iter (0 ms)
[ RUN      ] SourceRangeTest.SimpleString
[       OK ] SourceRangeTest.SimpleString (0 ms)
[----------] 5 tests from SourceRangeTest (0 ms total)

[----------] 2 tests from AddIfThenElseOpTest
[ RUN      ] AddIfThenElseOpTest.AddIfThenElseOpSimple
[       OK ] AddIfThenElseOpTest.AddIfThenElseOpSimple (7 ms)
[ RUN      ] AddIfThenElseOpTest.NoIfThenElseOpMultipleOutputs
[       OK ] AddIfThenElseOpTest.NoIfThenElseOpMultipleOutputs (0 ms)
[----------] 2 tests from AddIfThenElseOpTest (7 ms total)

… 943 output lines omitted here; the complete original log is linked below …

[  SKIPPED ] RecordDebugHandles.Basic (0 ms)
[ RUN      ] RecordDebugHandles.ScopedCallbacks
… 561 output lines omitted here; the complete original log is linked below …
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/3
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/3 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/0
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/0 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/1
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/1 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/2
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/2 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/3
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/3 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/0
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/0 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/1
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/1 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/2
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/2 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/3
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/3 (0 ms)
[----------] 12 tests from AliasAnalysisTest/BatchAndInstanceNormFixture (1 ms total)

[----------] 10 tests from PyTorch/LiteInterpreterDynamicTypeTestFixture
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/0
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/0 (1644 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/1
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/1 (1469 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/2
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/2 (1319 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/3
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/3 (1232 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/4
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/4 (1249 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/5
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/5 (1244 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/6
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/6 (1244 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/7
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/7 (1222 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/8
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/8 (1135 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/9
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/9 (1147 ms)
[----------] 10 tests from PyTorch/LiteInterpreterDynamicTypeTestFixture (12921 ms total)

[----------] Global test environment tear-down
[==========] 588 tests from 124 test suites ran. (13837 ms total)
[  PASSED  ] 587 tests.
[  SKIPPED ] 1 test, listed below:
[  SKIPPED ] RecordDebugHandles.Basic
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details open>
<summary>/usr/lib64/python3.15/site-packages/torch/bin/test_lazy — Failed (exit -11)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy
```

Exit: -11.

**Output:**

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = *-*_CUDA:*_MultiCUDA
[==========] Running 610 tests from 11 test suites.
[----------] Global test environment set-up.
[----------] 11 tests from BackendDeviceTest
[ RUN      ] BackendDeviceTest.BackendDeviceType
[       OK ] BackendDeviceTest.BackendDeviceType (0 ms)
[ RUN      ] BackendDeviceTest.Basic1
[       OK ] BackendDeviceTest.Basic1 (0 ms)
[ RUN      ] BackendDeviceTest.Basic2
[       OK ] BackendDeviceTest.Basic2 (0 ms)
[ RUN      ] BackendDeviceTest.Basic3
[       OK ] BackendDeviceTest.Basic3 (0 ms)
[ RUN      ] BackendDeviceTest.Basic4
[       OK ] BackendDeviceTest.Basic4 (0 ms)
[ RUN      ] BackendDeviceTest.Compare
[       OK ] BackendDeviceTest.Compare (0 ms)
[ RUN      ] BackendDeviceTest.Ostream
[       OK ] BackendDeviceTest.Ostream (0 ms)
[ RUN      ] BackendDeviceTest.FromAten
[       OK ] BackendDeviceTest.FromAten (0 ms)
[ RUN      ] BackendDeviceTest.ToAten
[       OK ] BackendDeviceTest.ToAten (0 ms)
[ RUN      ] BackendDeviceTest.GetBackendDevice1
… 36 output lines omitted here; the complete original log is linked below …

[  SKIPPED ] HashTest.Scalar (0 ms)
[ RUN      ] HashTest.Sanity
… 49 output lines omitted here; the complete original log is linked below …

[  FAILED  ] LazyGraphExecutorTest.TestClearComputationCache (3 ms)
[ RUN      ] LazyGraphExecutorTest.TestRemoveSpecificCacheEntry
… 2 output lines omitted here; the complete original log is linked below …

[  FAILED  ] LazyGraphExecutorTest.TestRemoveSpecificCacheEntry (0 ms)
[----------] 2 tests from LazyGraphExecutorTest (3 ms total)
… 5 output lines omitted here; the complete original log is linked below …

[  FAILED  ] LazyOpsTest.TestScalarTensor (0 ms)
[ RUN      ] LazyOpsTest.TestClone
… 2 output lines omitted here; the complete original log is linked below …

[  FAILED  ] LazyOpsTest.TestClone (0 ms)
[ RUN      ] LazyOpsTest.TestTo
… 4 output lines omitted here; the complete original log is linked below …
[       OK ] LazyOpsTest.TestIsSigned (0 ms)
[ RUN      ] LazyOpsTest.TestCastByte
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestCastByte (0 ms)
[ RUN      ] LazyOpsTest.TestCastChar
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestCastChar (0 ms)
[ RUN      ] LazyOpsTest.TestCastShort
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestCastShort (0 ms)
[ RUN      ] LazyOpsTest.TestCastInt
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestCastInt (0 ms)
[ RUN      ] LazyOpsTest.TestCastLong
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestCastLong (0 ms)
[ RUN      ] LazyOpsTest.TestCastFloat
[       OK ] LazyOpsTest.TestCastFloat (0 ms)
[ RUN      ] LazyOpsTest.TestRetainType
[       OK ] LazyOpsTest.TestRetainType (0 ms)
[ RUN      ] LazyOpsTest.TestLogicalTypeWithInterop
[       OK ] LazyOpsTest.TestLogicalTypeWithInterop (0 ms)
[ RUN      ] LazyOpsTest.TestAdd
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestAdd (0 ms)
[ RUN      ] LazyOpsTest.TestAddHalf
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestAddHalf (0 ms)
[ RUN      ] LazyOpsTest.TestAddMixedPrecision
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestAddMixedPrecision (2 ms)
[ RUN      ] LazyOpsTest.TestAddInPlace
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details open>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_ssize_test — Passed with upstream skips (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ssize_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from ssizeTest
[ RUN      ] ssizeTest.size_t
[       OK ] ssizeTest.size_t (0 ms)
[ RUN      ] ssizeTest.size_t_overflow
/home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/c10/test/util/ssize_test.cpp:33: Skipped
Only valid if assert is enabled.


[  SKIPPED ] ssizeTest.size_t_overflow (0 ms)
[ RUN      ] ssizeTest.small_container_promotes_to_ptrdiff_t
[       OK ] ssizeTest.small_container_promotes_to_ptrdiff_t (0 ms)
[ RUN      ] ssizeTest.promotes_to_64_bit_on_32_bit_platform
/home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/c10/test/util/ssize_test.cpp:50: Skipped
Only valid in 64-bits.


[  SKIPPED ] ssizeTest.promotes_to_64_bit_on_32_bit_platform (0 ms)
[----------] 4 tests from ssizeTest (0 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 2 tests.
[  SKIPPED ] 2 tests, listed below:
[  SKIPPED ] ssizeTest.size_t_overflow
[  SKIPPED ] ssizeTest.promotes_to_64_bit_on_32_bit_platform
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details open>
<summary>/usr/lib64/python3.15/site-packages/torch/test/inline_container_test — Timed out (exit -9)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test
```

Exit: -9 (timeout).

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 4 test suites.
[----------] Global test environment set-up.
[----------] 4 tests from PyTorchStreamWriterAndReader
[ RUN      ] PyTorchStreamWriterAndReader.SaveAndLoad
[       OK ] PyTorchStreamWriterAndReader.SaveAndLoad (0 ms)
[ RUN      ] PyTorchStreamWriterAndReader.LoadWithMultiThreads
[       OK ] PyTorchStreamWriterAndReader.LoadWithMultiThreads (19 ms)
[ RUN      ] PyTorchStreamWriterAndReader.SaveAndLoadWithAllocator
[       OK ] PyTorchStreamWriterAndReader.SaveAndLoadWithAllocator (0 ms)
[ RUN      ] PyTorchStreamWriterAndReader.LoadWithMultiThreadsWithAllocator
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

## tests ON — passed entries

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/bin/FileStoreTest — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/bin/FileStoreTest
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from FileStoreTest
[ RUN      ] FileStoreTest.testGetAndSet
[       OK ] FileStoreTest.testGetAndSet (0 ms)
[ RUN      ] FileStoreTest.testGetAndSetWithPrefix
[       OK ] FileStoreTest.testGetAndSetWithPrefix (0 ms)
[ RUN      ] FileStoreTest.testStressStore
[       OK ] FileStoreTest.testStressStore (17 ms)
[ RUN      ] FileStoreTest.testStressStoreWithPrefix
[       OK ] FileStoreTest.testStressStoreWithPrefix (22 ms)
[----------] 4 tests from FileStoreTest (42 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (42 ms total)
[  PASSED  ] 4 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/bin/HashStoreTest — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/bin/HashStoreTest
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from HashStoreTest
[ RUN      ] HashStoreTest.testGetAndSet
[       OK ] HashStoreTest.testGetAndSet (103 ms)
[ RUN      ] HashStoreTest.testGetAndSetWithPrefix
[       OK ] HashStoreTest.testGetAndSetWithPrefix (103 ms)
[ RUN      ] HashStoreTest.testStressStore
[       OK ] HashStoreTest.testStressStore (2 ms)
[ RUN      ] HashStoreTest.testStressStoreWithPrefix
[       OK ] HashStoreTest.testStressStoreWithPrefix (1 ms)
[----------] 4 tests from HashStoreTest (212 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (212 ms total)
[  PASSED  ] 4 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/bin/TCPStoreTest — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/bin/TCPStoreTest
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 13 tests from TCPStoreTest
[ RUN      ] TCPStoreTest.testHelper
[W1216 17:38:52.700595976 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=6, addr=[localhost]:42128, remote=[localhost]:39933) returned 0, likely a timeout
[W1216 17:38:52.700853469 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=6, addr=[localhost]:42128, remote=[localhost]:39933) timed out after 100ms
[       OK ] TCPStoreTest.testHelper (1198 ms)
[ RUN      ] TCPStoreTest.testHelperUV
[W1216 17:38:53.905513030 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=12, addr=[localhost]:50158, remote=[localhost]:43289) returned 0, likely a timeout
[W1216 17:38:53.905639900 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=12, addr=[localhost]:50158, remote=[localhost]:43289) timed out after 100ms
[       OK ] TCPStoreTest.testHelperUV (1098 ms)
[ RUN      ] TCPStoreTest.testHelperPrefix
[W1216 17:38:54.978947439 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=8, addr=[localhost]:56700, remote=[localhost]:40083) returned 0, likely a timeout
[W1216 17:38:54.979231733 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=8, addr=[localhost]:56700, remote=[localhost]:40083) timed out after 100ms
[       OK ] TCPStoreTest.testHelperPrefix (1139 ms)
[ RUN      ] TCPStoreTest.testHelperPrefixUV
[W1216 17:38:55.115189043 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=12, addr=[localhost]:53796, remote=[localhost]:32777) returned 0, likely a timeout
[W1216 17:38:55.116477118 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=12, addr=[localhost]:53796, remote=[localhost]:32777) timed out after 100ms
[       OK ] TCPStoreTest.testHelperPrefixUV (1084 ms)
[ RUN      ] TCPStoreTest.testCleanShutdown
[W1216 17:38:56.086145757 TCPStore.cpp:139] [c10d] recvValueWithTimeout failed on SocketImpl(fd=14, addr=[localhost]:44822, remote=[localhost]:34591): Connection reset by peer
Exception raised from recvBytes at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/torch/csrc/distributed/c10d/Utils.hpp:788 (most recent call first):
frame #0: c10::DistNetworkError::DistNetworkError(c10::SourceLocation, std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> >) + 0xd3 (0x7f5bafffe883 in /usr/lib64/python3.15/site-packages/torch/lib/libc10.so)
frame #1: <unknown function> + 0x7b50831 (0x7f5bb816c831 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #2: <unknown function> + 0x7b50214 (0x7f5bb816c214 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #3: c10d::TCPStore::doWait(c10::ArrayRef<std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > >, std::chrono::duration<long, std::ratio<1l, 1000l> >) + 0x15d (0x7f5bb8167c1d in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #4: c10d::TCPStore::doGet(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&) + 0x37 (0x7f5bb8167777 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #5: c10d::TCPStore::get(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&) + 0x9a (0x7f5bb8160cda in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #6: <unknown function> + 0x2533d (0x55e8934f133d in /usr/lib64/python3.15/site-packages/torch/bin/TCPStoreTest)
frame #7: <unknown function> + 0xed049 (0x7f5bafd78049 in /usr/lib64/libstdc++.so.6)
frame #8: <unknown function> + 0x95dba (0x7f5baf9d9dba in /usr/lib64/libc.so.6)
frame #9: <unknown function> + 0x11c218 (0x7f5bafa60218 in /usr/lib64/libc.so.6)

[       OK ] TCPStoreTest.testCleanShutdown (5 ms)
[ RUN      ] TCPStoreTest.testLibUVPartialRead
[       OK ] TCPStoreTest.testLibUVPartialRead (10017 ms)
[ RUN      ] TCPStoreTest.testLibUVSetAndWait
[       OK ] TCPStoreTest.testLibUVSetAndWait (85 ms)
[ RUN      ] TCPStoreTest.testMultiTenantStores
[       OK ] TCPStoreTest.testMultiTenantStores (6 ms)
[ RUN      ] TCPStoreTest.testMultiTenantStoresUV
[       OK ] TCPStoreTest.testMultiTenantStoresUV (3 ms)
[ RUN      ] TCPStoreTest.testBarrier
[       OK ] TCPStoreTest.testBarrier (2 ms)
[ RUN      ] TCPStoreTest.testBarrierUV
[       OK ] TCPStoreTest.testBarrierUV (3 ms)
[ RUN      ] TCPStoreTest.testBarrierTimeout
[W1216 17:39:07.310378735 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=8, addr=[localhost]:42546, remote=[localhost]:34899) returned 0, likely a timeout
[W1216 17:39:07.310577632 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=8, addr=[localhost]:42546, remote=[localhost]:34899) timed out after 100ms
[       OK ] TCPStoreTest.testBarrierTimeout (102 ms)
[ RUN      ] TCPStoreTest.testBarrierTimeoutUV
[W1216 17:39:07.414302790 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=12, addr=[localhost]:56730, remote=[localhost]:35041) returned 0, likely a timeout
[W1216 17:39:07.414752149 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=12, addr=[localhost]:56730, remote=[localhost]:35041) timed out after 100ms
[       OK ] TCPStoreTest.testBarrierTimeoutUV (104 ms)
[----------] 13 tests from TCPStoreTest (14853 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 1 test suite ran. (14854 ms total)
[  PASSED  ] 13 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/bin/test_aoti_abi_check — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_aoti_abi_check
```

Exit: 0.

**Output:**

```text
[==========] Running 104 tests from 21 test suites.
[----------] Global test environment set-up.
[----------] 2 tests from TestAccessor
[ RUN      ] TestAccessor.HeaderOnlyTensorAccessor
[       OK ] TestAccessor.HeaderOnlyTensorAccessor (0 ms)
[ RUN      ] TestAccessor.HeaderOnlyGenericPackedTensorAccessor
[       OK ] TestAccessor.HeaderOnlyGenericPackedTensorAccessor (0 ms)
[----------] 2 tests from TestAccessor (0 ms total)

[----------] 2 tests from TestCast
[ RUN      ] TestCast.TestConvert
[       OK ] TestCast.TestConvert (0 ms)
[ RUN      ] TestCast.TestBitcast
[       OK ] TestCast.TestBitcast (0 ms)
[----------] 2 tests from TestCast (0 ms total)

[----------] 2 tests from TestCopysign
[ RUN      ] TestCopysign.TestFloatingPoint
[       OK ] TestCopysign.TestFloatingPoint (0 ms)
[ RUN      ] TestCopysign.TestHalfAndBFloat16
[       OK ] TestCopysign.TestHalfAndBFloat16 (0 ms)
[----------] 2 tests from TestCopysign (0 ms total)

[----------] 1 test from TestDeviceType
… 204 output lines omitted here; the complete original log is linked below …
[       OK ] TestScalarType.AT_FORALL_INT_TYPES (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND2
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND2 (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND3
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND3 (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND7
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND7 (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_QINT_TYPES
[       OK ] TestScalarType.AT_FORALL_QINT_TYPES (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_FLOAT8_TYPES
[       OK ] TestScalarType.AT_FORALL_FLOAT8_TYPES (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_COMPLEX_TYPES
[       OK ] TestScalarType.AT_FORALL_COMPLEX_TYPES (0 ms)
[ RUN      ] TestScalarType.toString
[       OK ] TestScalarType.toString (0 ms)
[ RUN      ] TestScalarType.operator_left_shift
[       OK ] TestScalarType.operator_left_shift (0 ms)
[ RUN      ] TestScalarType.toUnderlying
[       OK ] TestScalarType.toUnderlying (0 ms)
[ RUN      ] TestScalarType.isQIntType
[       OK ] TestScalarType.isQIntType (0 ms)
[----------] 18 tests from TestScalarType (0 ms total)

[----------] 5 tests from TestVec
[ RUN      ] TestVec.TestAdd
[       OK ] TestVec.TestAdd (0 ms)
[ RUN      ] TestVec.TestMax
[       OK ] TestVec.TestMax (0 ms)
[ RUN      ] TestVec.TestMin
[       OK ] TestVec.TestMin (0 ms)
[ RUN      ] TestVec.TestConvert
[       OK ] TestVec.TestConvert (0 ms)
[ RUN      ] TestVec.TestClampMin
[       OK ] TestVec.TestClampMin (0 ms)
[----------] 5 tests from TestVec (0 ms total)

[----------] 1 test from TestVecHalf
[ RUN      ] TestVecHalf.TestConversion
[       OK ] TestVecHalf.TestConversion (0 ms)
[----------] 1 test from TestVecHalf (0 ms total)

[----------] Global test environment tear-down
[==========] 104 tests from 21 test suites ran. (3 ms total)
[  PASSED  ] 104 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/bin/test_api — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_api
```

Exit: 0.

**Output:**

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = *-*_CUDA:*_MultiCUDA
[==========] Running 1024 tests from 51 test suites.
[----------] Global test environment set-up.
[----------] 11 tests from AutogradAPITests
[ RUN      ] AutogradAPITests.RegisterHookVoidReturnAcceptsUndefinedTensor
[       OK ] AutogradAPITests.RegisterHookVoidReturnAcceptsUndefinedTensor (3 ms)
[ RUN      ] AutogradAPITests.RegisterHookTensorReturnAcceptsUndefinedTensor
[       OK ] AutogradAPITests.RegisterHookTensorReturnAcceptsUndefinedTensor (0 ms)
[ RUN      ] AutogradAPITests.BackwardSimpleTest
[       OK ] AutogradAPITests.BackwardSimpleTest (2 ms)
[ RUN      ] AutogradAPITests.BackwardTest
[W1216 17:39:07.865981781 engine.cpp:1450] Warning: Using backward() with create_graph=True will create a reference cycle between the parameter and its gradient which can cause a memory leak. We recommend using autograd.grad when creating the graph to avoid this. If you have to use this function, make sure to reset the .grad fields of your parameters to None after use to break the cycle and avoid the leak. (function operator())
[       OK ] AutogradAPITests.BackwardTest (0 ms)
[ RUN      ] AutogradAPITests.GradSimpleTest
[       OK ] AutogradAPITests.GradSimpleTest (0 ms)
[ RUN      ] AutogradAPITests.GradTest
[       OK ] AutogradAPITests.GradTest (0 ms)
[ RUN      ] AutogradAPITests.GradNonLeafTest
[W1216 17:39:07.868578568 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[W1216 17:39:07.871072769 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[W1216 17:39:07.871539232 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[W1216 17:39:07.872710532 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[       OK ] AutogradAPITests.GradNonLeafTest (9 ms)
… 2175 output lines omitted here; the complete original log is linked below …
[       OK ] InferenceModeTest.TestSetRequiresGradInNormalMode (0 ms)
[ RUN      ] InferenceModeTest.TestAccessVersionCounter
[       OK ] InferenceModeTest.TestAccessVersionCounter (0 ms)
[ RUN      ] InferenceModeTest.TestInplaceUpdateInferenceTensorWithNormalTensor
[       OK ] InferenceModeTest.TestInplaceUpdateInferenceTensorWithNormalTensor (0 ms)
[ RUN      ] InferenceModeTest.TestComplexViewInInferenceMode
[       OK ] InferenceModeTest.TestComplexViewInInferenceMode (0 ms)
[ RUN      ] InferenceModeTest.TestComplexViewInNormalMode
[       OK ] InferenceModeTest.TestComplexViewInNormalMode (0 ms)
[ RUN      ] InferenceModeTest.TestCustomFunction
[       OK ] InferenceModeTest.TestCustomFunction (0 ms)
[ RUN      ] InferenceModeTest.TestLegacyAutoNonVariableTypeModeWarning
[       OK ] InferenceModeTest.TestLegacyAutoNonVariableTypeModeWarning (0 ms)
[----------] 28 tests from InferenceModeTest (2 ms total)

[----------] 4 tests from GradModeTest
[ RUN      ] GradModeTest.TestRequiresGradFunctionalOp
[       OK ] GradModeTest.TestRequiresGradFunctionalOp (0 ms)
[ RUN      ] GradModeTest.TestRequiresGradInplaceOp
[       OK ] GradModeTest.TestRequiresGradInplaceOp (0 ms)
[ RUN      ] GradModeTest.TestRequiresGradViewOp
[       OK ] GradModeTest.TestRequiresGradViewOp (0 ms)
[ RUN      ] GradModeTest.TestRequiresGradViewOpExiting
[       OK ] GradModeTest.TestRequiresGradViewOpExiting (0 ms)
[----------] 4 tests from GradModeTest (0 ms total)

[----------] 3 tests from OperationTest
[ RUN      ] OperationTest.Lerp
[       OK ] OperationTest.Lerp (0 ms)
[ RUN      ] OperationTest.Cross
[W1216 17:39:45.754357488 Cross.cpp:65] Warning: Using torch.cross without specifying the dim arg is deprecated.
Please either pass the dim explicitly or simply use torch.linalg.cross.
The default value of dim will change to agree with that of linalg.cross in a future release. (function operator())
[       OK ] OperationTest.Cross (2 ms)
[ RUN      ] OperationTest.Linear_out
[       OK ] OperationTest.Linear_out (0 ms)
[----------] 3 tests from OperationTest (3 ms total)

[----------] 2 tests from NestedIntTest
[ RUN      ] NestedIntTest.Comparisons
[       OK ] NestedIntTest.Comparisons (0 ms)
[ RUN      ] NestedIntTest.WithFactor
[       OK ] NestedIntTest.WithFactor (0 ms)
[----------] 2 tests from NestedIntTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1024 tests from 51 test suites ran. (37898 ms total)
[  PASSED  ] 1024 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/bin/test_cpp_rpc — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_cpp_rpc
```

Exit: 0.

**Output:**

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = *-*_CUDA:*_MultiCUDA
[==========] Running 8 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 4 tests from WireSerialize
[ RUN      ] WireSerialize.Base
[       OK ] WireSerialize.Base (1 ms)
[ RUN      ] WireSerialize.RecopySparseTensors
[       OK ] WireSerialize.RecopySparseTensors (7 ms)
[ RUN      ] WireSerialize.CloneSparseTensors
[       OK ] WireSerialize.CloneSparseTensors (6 ms)
[ RUN      ] WireSerialize.Errors
[       OK ] WireSerialize.Errors (1 ms)
[ DISABLED ] WireSerialize.DISABLED_Sparse
[----------] 4 tests from WireSerialize (17 ms total)

[----------] 1 test from TestE2ETensorPipe
[ RUN      ] TestE2ETensorPipe.TestTrainingLoop
[W1216 17:39:46.049421991 tensorpipe_agent.cpp:723] RPC agent for worker encountered error when reading incoming request from worker: pipe closed (this error originated at tensorpipe/core/pipe_impl.cc:356)
[       OK ] TestE2ETensorPipe.TestTrainingLoop (863 ms)
[----------] 1 test from TestE2ETensorPipe (863 ms total)

[----------] 3 tests from TensorpipeSerialize
[ RUN      ] TensorpipeSerialize.Base
[       OK ] TensorpipeSerialize.Base (0 ms)
[ RUN      ] TensorpipeSerialize.RecopySparseTensors
[       OK ] TensorpipeSerialize.RecopySparseTensors (9 ms)
[ RUN      ] TensorpipeSerialize.NoDeleterTensors
[       OK ] TensorpipeSerialize.NoDeleterTensors (0 ms)
[----------] 3 tests from TensorpipeSerialize (9 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 3 test suites ran. (890 ms total)
[  PASSED  ] 8 tests.

  YOU HAVE 1 DISABLED TEST
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/bin/test_dist_autograd — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_dist_autograd
```

Exit: 0.

**Output:**

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = *-*_CUDA:*_MultiCUDA
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from DistAutogradTest
[ RUN      ] DistAutogradTest.TestSendFunctionInvalidInputs
[       OK ] DistAutogradTest.TestSendFunctionInvalidInputs (4 ms)
[ RUN      ] DistAutogradTest.TestInitializedContextCleanup
[       OK ] DistAutogradTest.TestInitializedContextCleanup (4 ms)
[ RUN      ] DistAutogradTest.TestInitializedContextCleanupSendFunction
[       OK ] DistAutogradTest.TestInitializedContextCleanupSendFunction (1 ms)
[----------] 3 tests from DistAutogradTest (11 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (11 ms total)
[  PASSED  ] 3 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/bin/test_shim — Passed (exit 0)</summary>

Prerequisites: LD_LIBRARY_PATH=/usr/lib64/python3.14/site-packages/torch/lib; the installed test_shim has no working libtorch RUNPATH by itself.

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_shim
```

Exit: 0.

**Output:**

```text
[==========] Running 4 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 3 tests from TorchStableIValue
[ RUN      ] TorchStableIValue.TestStableIValueUse
[       OK ] TorchStableIValue.TestStableIValueUse (0 ms)
[ RUN      ] TorchStableIValue.TestStableIValueLargeAmount
[       OK ] TorchStableIValue.TestStableIValueLargeAmount (24 ms)
[ RUN      ] TorchStableIValue.TestStringRoundtrip
[       OK ] TorchStableIValue.TestStringRoundtrip (0 ms)
[----------] 3 tests from TorchStableIValue (24 ms total)

[----------] 1 test from TorchPyObjectConversion
[ RUN      ] TorchPyObjectConversion.NoopErrorsWithoutLibtorchPython
[       OK ] TorchPyObjectConversion.NoopErrorsWithoutLibtorchPython (2 ms)
[----------] 1 test from TorchPyObjectConversion (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 2 test suites ran. (26 ms total)
[  PASSED  ] 4 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/CppSignature_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/CppSignature_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 5 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 5 tests from CppSignatureTest
[ RUN      ] CppSignatureTest.given_equalSignature_then_areEqual
[       OK ] CppSignatureTest.given_equalSignature_then_areEqual (0 ms)
[ RUN      ] CppSignatureTest.given_differentSignature_then_areDifferent
[       OK ] CppSignatureTest.given_differentSignature_then_areDifferent (0 ms)
[ RUN      ] CppSignatureTest.given_equalFunctorAndFunction_then_areEqual
[       OK ] CppSignatureTest.given_equalFunctorAndFunction_then_areEqual (0 ms)
[ RUN      ] CppSignatureTest.given_differentFunctorAndFunction_then_areDifferent
[       OK ] CppSignatureTest.given_differentFunctorAndFunction_then_areDifferent (0 ms)
[ RUN      ] CppSignatureTest.given_cppSignature_then_canQueryNameWithoutCrashing
[       OK ] CppSignatureTest.given_cppSignature_then_canQueryNameWithoutCrashing (0 ms)
[----------] 5 tests from CppSignatureTest (0 ms total)

[----------] Global test environment tear-down
[==========] 5 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 5 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/Dict_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/Dict_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 47 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 46 tests from DictTest
[ RUN      ] DictTest.givenEmptyDict_whenCallingEmpty_thenReturnsTrue
[       OK ] DictTest.givenEmptyDict_whenCallingEmpty_thenReturnsTrue (0 ms)
[ RUN      ] DictTest.givenNonemptyDict_whenCallingEmpty_thenReturnsFalse
[       OK ] DictTest.givenNonemptyDict_whenCallingEmpty_thenReturnsFalse (0 ms)
[ RUN      ] DictTest.givenEmptyDict_whenCallingSize_thenReturnsZero
[       OK ] DictTest.givenEmptyDict_whenCallingSize_thenReturnsZero (0 ms)
[ RUN      ] DictTest.givenNonemptyDict_whenCallingSize_thenReturnsNumberOfElements
[       OK ] DictTest.givenNonemptyDict_whenCallingSize_thenReturnsNumberOfElements (0 ms)
[ RUN      ] DictTest.givenNonemptyDict_whenCallingClear_thenIsEmpty
[       OK ] DictTest.givenNonemptyDict_whenCallingClear_thenIsEmpty (0 ms)
[ RUN      ] DictTest.whenInsertingNewKey_thenReturnsTrueAndIteratorToNewElement
[       OK ] DictTest.whenInsertingNewKey_thenReturnsTrueAndIteratorToNewElement (0 ms)
[ RUN      ] DictTest.whenInsertingExistingKey_thenReturnsFalseAndIteratorToExistingElement
[       OK ] DictTest.whenInsertingExistingKey_thenReturnsFalseAndIteratorToExistingElement (0 ms)
[ RUN      ] DictTest.whenInsertingExistingKey_thenDoesNotModifyDict
[       OK ] DictTest.whenInsertingExistingKey_thenDoesNotModifyDict (0 ms)
[ RUN      ] DictTest.whenInsertOrAssigningNewKey_thenReturnsTrueAndIteratorToNewElement
[       OK ] DictTest.whenInsertOrAssigningNewKey_thenReturnsTrueAndIteratorToNewElement (0 ms)
[ RUN      ] DictTest.whenInsertOrAssigningExistingKey_thenReturnsFalseAndIteratorToChangedElement
[       OK ] DictTest.whenInsertOrAssigningExistingKey_thenReturnsFalseAndIteratorToChangedElement (0 ms)
… 34 output lines omitted here; the complete original log is linked below …
[ RUN      ] DictTest.whenCallingContainsWithNonExistingKey_thenReturnsFalse
[       OK ] DictTest.whenCallingContainsWithNonExistingKey_thenReturnsFalse (0 ms)
[ RUN      ] DictTest.whenCallingReserve_thenDoesntCrash
[       OK ] DictTest.whenCallingReserve_thenDoesntCrash (0 ms)
[ RUN      ] DictTest.whenCopyConstructingDict_thenAreEqual
[       OK ] DictTest.whenCopyConstructingDict_thenAreEqual (0 ms)
[ RUN      ] DictTest.whenCopyAssigningDict_thenAreEqual
[       OK ] DictTest.whenCopyAssigningDict_thenAreEqual (0 ms)
[ RUN      ] DictTest.whenCopyingDict_thenAreEqual
[       OK ] DictTest.whenCopyingDict_thenAreEqual (0 ms)
[ RUN      ] DictTest.whenMoveConstructingDict_thenNewIsCorrect
[       OK ] DictTest.whenMoveConstructingDict_thenNewIsCorrect (0 ms)
[ RUN      ] DictTest.whenMoveAssigningDict_thenNewIsCorrect
[       OK ] DictTest.whenMoveAssigningDict_thenNewIsCorrect (0 ms)
[ RUN      ] DictTest.whenMoveConstructingDict_thenOldIsUnchanged
[       OK ] DictTest.whenMoveConstructingDict_thenOldIsUnchanged (0 ms)
[ RUN      ] DictTest.whenMoveAssigningDict_thenOldIsUnchanged
[       OK ] DictTest.whenMoveAssigningDict_thenOldIsUnchanged (0 ms)
[ RUN      ] DictTest.givenIterator_whenPostfixIncrementing_thenMovesToNextAndReturnsOldPosition
[       OK ] DictTest.givenIterator_whenPostfixIncrementing_thenMovesToNextAndReturnsOldPosition (0 ms)
[ RUN      ] DictTest.givenIterator_whenPrefixIncrementing_thenMovesToNextAndReturnsNewPosition
[       OK ] DictTest.givenIterator_whenPrefixIncrementing_thenMovesToNextAndReturnsNewPosition (0 ms)
[ RUN      ] DictTest.givenEqualIterators_thenAreEqual
[       OK ] DictTest.givenEqualIterators_thenAreEqual (0 ms)
[ RUN      ] DictTest.givenDifferentIterators_thenAreNotEqual
[       OK ] DictTest.givenDifferentIterators_thenAreNotEqual (0 ms)
[ RUN      ] DictTest.givenIterator_whenDereferencing_thenPointsToCorrectElement
[       OK ] DictTest.givenIterator_whenDereferencing_thenPointsToCorrectElement (0 ms)
[ RUN      ] DictTest.givenIterator_whenWritingToValue_thenChangesValue
[       OK ] DictTest.givenIterator_whenWritingToValue_thenChangesValue (0 ms)
[ RUN      ] DictTest.isReferenceType
[       OK ] DictTest.isReferenceType (0 ms)
[ RUN      ] DictTest.copyHasSeparateStorage
[       OK ] DictTest.copyHasSeparateStorage (0 ms)
[ RUN      ] DictTest.dictTensorAsKey
[       OK ] DictTest.dictTensorAsKey (0 ms)
[ RUN      ] DictTest.dictEquality
[       OK ] DictTest.dictEquality (0 ms)
[----------] 46 tests from DictTest (0 ms total)

[----------] 1 test from ListTestIValueBasedList
[ RUN      ] ListTestIValueBasedList.givenIterator_whenWritingToValueFromIterator_thenChangesValue
[       OK ] ListTestIValueBasedList.givenIterator_whenWritingToValueFromIterator_thenChangesValue (0 ms)
[----------] 1 test from ListTestIValueBasedList (0 ms total)

[----------] Global test environment tear-down
[==========] 47 tests from 2 test suites ran. (1 ms total)
[  PASSED  ] 47 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/IListRef_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/IListRef_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 21 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 12 tests from ITensorListRefTest
[ RUN      ] ITensorListRefTest.CtorEmpty_IsNone_Throws
[       OK ] ITensorListRefTest.CtorEmpty_IsNone_Throws (0 ms)
[ RUN      ] ITensorListRefTest.CtorBoxed_IsBoxed
[       OK ] ITensorListRefTest.CtorBoxed_IsBoxed (0 ms)
[ RUN      ] ITensorListRefTest.CtorUnboxed_IsUnboxed
[       OK ] ITensorListRefTest.CtorUnboxed_IsUnboxed (0 ms)
[ RUN      ] ITensorListRefTest.CtorUnboxedIndirect_IsUnboxed
[       OK ] ITensorListRefTest.CtorUnboxedIndirect_IsUnboxed (0 ms)
[ RUN      ] ITensorListRefTest.CtorTemp_IsUnboxed
[       OK ] ITensorListRefTest.CtorTemp_IsUnboxed (0 ms)
[ RUN      ] ITensorListRefTest.Boxed_GetConstRefTensor
[       OK ] ITensorListRefTest.Boxed_GetConstRefTensor (0 ms)
[ RUN      ] ITensorListRefTest.Unboxed_GetConstRefTensor
[       OK ] ITensorListRefTest.Unboxed_GetConstRefTensor (0 ms)
[ RUN      ] ITensorListRefTest.Boxed_Equal
[       OK ] ITensorListRefTest.Boxed_Equal (0 ms)
[ RUN      ] ITensorListRefTest.Unboxed_Equal
[       OK ] ITensorListRefTest.Unboxed_Equal (0 ms)
[ RUN      ] ITensorListRefTest.UnboxedIndirect_Equal
[       OK ] ITensorListRefTest.UnboxedIndirect_Equal (0 ms)
[ RUN      ] ITensorListRefTest.BoxedMaterialize_Equal
[       OK ] ITensorListRefTest.BoxedMaterialize_Equal (0 ms)
[ RUN      ] ITensorListRefTest.UnboxedMaterialize_Equal
[       OK ] ITensorListRefTest.UnboxedMaterialize_Equal (0 ms)
[----------] 12 tests from ITensorListRefTest (0 ms total)

[----------] 7 tests from ITensorListRefIteratorTest
[ RUN      ] ITensorListRefIteratorTest.CtorEmpty_ThrowsError
[       OK ] ITensorListRefIteratorTest.CtorEmpty_ThrowsError (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Boxed_GetFirstElement
[       OK ] ITensorListRefIteratorTest.Boxed_GetFirstElement (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Unboxed_GetFirstElement
[       OK ] ITensorListRefIteratorTest.Unboxed_GetFirstElement (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Boxed_Equality
[       OK ] ITensorListRefIteratorTest.Boxed_Equality (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Unboxed_Equality
[       OK ] ITensorListRefIteratorTest.Unboxed_Equality (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Boxed_Iterate
[       OK ] ITensorListRefIteratorTest.Boxed_Iterate (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Unboxed_Iterate
[       OK ] ITensorListRefIteratorTest.Unboxed_Iterate (0 ms)
[----------] 7 tests from ITensorListRefIteratorTest (0 ms total)

[----------] 2 tests from IOptTensorListRefTest
[ RUN      ] IOptTensorListRefTest.Boxed_Iterate
[       OK ] IOptTensorListRefTest.Boxed_Iterate (0 ms)
[ RUN      ] IOptTensorListRefTest.Unboxed_Iterate
[       OK ] IOptTensorListRefTest.Unboxed_Iterate (0 ms)
[----------] 2 tests from IOptTensorListRefTest (0 ms total)

[----------] Global test environment tear-down
[==========] 21 tests from 3 test suites ran. (0 ms total)
[  PASSED  ] 21 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/KernelFunction_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/KernelFunction_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 28 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 28 tests from KernelFunctionTest
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingBoxed_thenWorks (1 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingUnboxed_thenWorks (0 ms)
[----------] 28 tests from KernelFunctionTest (1 ms total)

[----------] Global test environment tear-down
[==========] 28 tests from 1 test suite ran. (1 ms total)
[  PASSED  ] 28 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/List_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/List_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 142 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 68 tests from ListTestIValueBasedList
[ RUN      ] ListTestIValueBasedList.givenEmptyList_whenCallingEmpty_thenReturnsTrue
[       OK ] ListTestIValueBasedList.givenEmptyList_whenCallingEmpty_thenReturnsTrue (0 ms)
[ RUN      ] ListTestIValueBasedList.givenNonemptyList_whenCallingEmpty_thenReturnsFalse
[       OK ] ListTestIValueBasedList.givenNonemptyList_whenCallingEmpty_thenReturnsFalse (0 ms)
[ RUN      ] ListTestIValueBasedList.givenEmptyList_whenCallingSize_thenReturnsZero
[       OK ] ListTestIValueBasedList.givenEmptyList_whenCallingSize_thenReturnsZero (0 ms)
[ RUN      ] ListTestIValueBasedList.givenNonemptyList_whenCallingSize_thenReturnsNumberOfElements
[       OK ] ListTestIValueBasedList.givenNonemptyList_whenCallingSize_thenReturnsNumberOfElements (0 ms)
[ RUN      ] ListTestIValueBasedList.givenNonemptyList_whenCallingClear_thenIsEmpty
[       OK ] ListTestIValueBasedList.givenNonemptyList_whenCallingClear_thenIsEmpty (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingGetWithExistingPosition_thenReturnsElement
[       OK ] ListTestIValueBasedList.whenCallingGetWithExistingPosition_thenReturnsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingGetWithNonExistingPosition_thenThrowsException
[       OK ] ListTestIValueBasedList.whenCallingGetWithNonExistingPosition_thenThrowsException (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingExtractWithExistingPosition_thenReturnsElement
[       OK ] ListTestIValueBasedList.whenCallingExtractWithExistingPosition_thenReturnsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingExtractWithExistingPosition_thenListElementBecomesInvalid
[       OK ] ListTestIValueBasedList.whenCallingExtractWithExistingPosition_thenListElementBecomesInvalid (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingExtractWithNonExistingPosition_thenThrowsException
[       OK ] ListTestIValueBasedList.whenCallingExtractWithNonExistingPosition_thenThrowsException (0 ms)
… 227 output lines omitted here; the complete original log is linked below …
[ RUN      ] ListTestNonIValueBasedList.givenDifferentIterators_thenAreNotEqual
[       OK ] ListTestNonIValueBasedList.givenDifferentIterators_thenAreNotEqual (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenDereferencing_thenPointsToCorrectElement
[       OK ] ListTestNonIValueBasedList.givenIterator_whenDereferencing_thenPointsToCorrectElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenAssigningNewValue_thenChangesValue
[       OK ] ListTestNonIValueBasedList.givenIterator_whenAssigningNewValue_thenChangesValue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenAssigningNewValueFromIterator_thenChangesValue
[       OK ] ListTestNonIValueBasedList.givenIterator_whenAssigningNewValueFromIterator_thenChangesValue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenSwappingValuesFromIterator_thenChangesValue
[       OK ] ListTestNonIValueBasedList.givenIterator_whenSwappingValuesFromIterator_thenChangesValue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenOneElementList_whenCallingPopBack_thenIsEmpty
[       OK ] ListTestNonIValueBasedList.givenOneElementList_whenCallingPopBack_thenIsEmpty (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenEmptyList_whenCallingResize_thenResizesAndSetsEmptyValue
[       OK ] ListTestNonIValueBasedList.givenEmptyList_whenCallingResize_thenResizesAndSetsEmptyValue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenEmptyList_whenCallingResizeWithValue_thenResizesAndSetsValue
[       OK ] ListTestNonIValueBasedList.givenEmptyList_whenCallingResizeWithValue_thenResizesAndSetsValue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.isReferenceType
[       OK ] ListTestNonIValueBasedList.isReferenceType (0 ms)
[ RUN      ] ListTestNonIValueBasedList.useCountCountsSharedStorage
[       OK ] ListTestNonIValueBasedList.useCountCountsSharedStorage (0 ms)
[ RUN      ] ListTestNonIValueBasedList.emplaceConvertsToTheElementType
[       OK ] ListTestNonIValueBasedList.emplaceConvertsToTheElementType (0 ms)
[ RUN      ] ListTestNonIValueBasedList.copyHasSeparateStorage
[       OK ] ListTestNonIValueBasedList.copyHasSeparateStorage (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenEqualLists_thenIsEqual
[       OK ] ListTestNonIValueBasedList.givenEqualLists_thenIsEqual (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenDifferentLists_thenIsNotEqual
[       OK ] ListTestNonIValueBasedList.givenDifferentLists_thenIsNotEqual (0 ms)
[ RUN      ] ListTestNonIValueBasedList.isChecksIdentity
[       OK ] ListTestNonIValueBasedList.isChecksIdentity (0 ms)
[ RUN      ] ListTestNonIValueBasedList.sameValueDifferentStorage_thenIsReturnsFalse
[       OK ] ListTestNonIValueBasedList.sameValueDifferentStorage_thenIsReturnsFalse (0 ms)
[----------] 70 tests from ListTestNonIValueBasedList (0 ms total)

[----------] 4 tests from ListTest
[ RUN      ] ListTest.canAccessStringByReference
[       OK ] ListTest.canAccessStringByReference (0 ms)
[ RUN      ] ListTest.canAccessOptionalStringByReference
[       OK ] ListTest.canAccessOptionalStringByReference (0 ms)
[ RUN      ] ListTest.canAccessTensorByReference
[       OK ] ListTest.canAccessTensorByReference (0 ms)
[ RUN      ] ListTest.toTypedList
[       OK ] ListTest.toTypedList (0 ms)
[----------] 4 tests from ListTest (0 ms total)

[----------] Global test environment tear-down
[==========] 142 tests from 3 test suites ran. (1 ms total)
[  PASSED  ] 142 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/MaybeOwned_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/MaybeOwned_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 30 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 10 tests from MaybeOwnedTest/0, where TypeParam = c10::intrusive_ptr<(anonymous namespace)::MyString,c10::detail::intrusive_target_default_null_type<(anonymous namespace)::MyString> >
[ RUN      ] MaybeOwnedTest/0.SimpleDereferencingString
[       OK ] MaybeOwnedTest/0.SimpleDereferencingString (0 ms)
[ RUN      ] MaybeOwnedTest/0.DefaultCtor
[       OK ] MaybeOwnedTest/0.DefaultCtor (0 ms)
[ RUN      ] MaybeOwnedTest/0.CopyConstructor
[       OK ] MaybeOwnedTest/0.CopyConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/0.MoveDereferencing
[       OK ] MaybeOwnedTest/0.MoveDereferencing (0 ms)
[ RUN      ] MaybeOwnedTest/0.MoveConstructor
[       OK ] MaybeOwnedTest/0.MoveConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/0.CopyAssignmentIntoOwned
[       OK ] MaybeOwnedTest/0.CopyAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/0.CopyAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/0.CopyAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/0.MoveAssignmentIntoOwned
[       OK ] MaybeOwnedTest/0.MoveAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/0.MoveAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/0.MoveAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/0.SelfAssignment
[       OK ] MaybeOwnedTest/0.SelfAssignment (0 ms)
… 3 output lines omitted here; the complete original log is linked below …
[ RUN      ] MaybeOwnedTest/1.SimpleDereferencingString
[       OK ] MaybeOwnedTest/1.SimpleDereferencingString (0 ms)
[ RUN      ] MaybeOwnedTest/1.DefaultCtor
[       OK ] MaybeOwnedTest/1.DefaultCtor (0 ms)
[ RUN      ] MaybeOwnedTest/1.CopyConstructor
[       OK ] MaybeOwnedTest/1.CopyConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/1.MoveDereferencing
[       OK ] MaybeOwnedTest/1.MoveDereferencing (1 ms)
[ RUN      ] MaybeOwnedTest/1.MoveConstructor
[       OK ] MaybeOwnedTest/1.MoveConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/1.CopyAssignmentIntoOwned
[       OK ] MaybeOwnedTest/1.CopyAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/1.CopyAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/1.CopyAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/1.MoveAssignmentIntoOwned
[       OK ] MaybeOwnedTest/1.MoveAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/1.MoveAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/1.MoveAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/1.SelfAssignment
[       OK ] MaybeOwnedTest/1.SelfAssignment (0 ms)
[----------] 10 tests from MaybeOwnedTest/1 (2 ms total)

[----------] 10 tests from MaybeOwnedTest/2, where TypeParam = c10::IValue
[ RUN      ] MaybeOwnedTest/2.SimpleDereferencingString
[       OK ] MaybeOwnedTest/2.SimpleDereferencingString (0 ms)
[ RUN      ] MaybeOwnedTest/2.DefaultCtor
[       OK ] MaybeOwnedTest/2.DefaultCtor (0 ms)
[ RUN      ] MaybeOwnedTest/2.CopyConstructor
[       OK ] MaybeOwnedTest/2.CopyConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/2.MoveDereferencing
[       OK ] MaybeOwnedTest/2.MoveDereferencing (0 ms)
[ RUN      ] MaybeOwnedTest/2.MoveConstructor
[       OK ] MaybeOwnedTest/2.MoveConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/2.CopyAssignmentIntoOwned
[       OK ] MaybeOwnedTest/2.CopyAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/2.CopyAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/2.CopyAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/2.MoveAssignmentIntoOwned
[       OK ] MaybeOwnedTest/2.MoveAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/2.MoveAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/2.MoveAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/2.SelfAssignment
[       OK ] MaybeOwnedTest/2.SelfAssignment (0 ms)
[----------] 10 tests from MaybeOwnedTest/2 (0 ms total)

[----------] Global test environment tear-down
[==========] 30 tests from 3 test suites ran. (2 ms total)
[  PASSED  ] 30 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/StorageUtils_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/StorageUtils_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from StorageUtilsTest
[ RUN      ] StorageUtilsTest.shm_storage_refcount
[       OK ] StorageUtilsTest.shm_storage_refcount (1 ms)
[----------] 1 test from StorageUtilsTest (1 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (1 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/accelerator_graph_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/accelerator_graph_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from AcceleratorGraphTest
[ RUN      ] AcceleratorGraphTest.graphRegistrationAndCapture
[       OK ] AcceleratorGraphTest.graphRegistrationAndCapture (0 ms)
[----------] 1 test from AcceleratorGraphTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/apply_utils_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/apply_utils_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 6 tests from ApplyUtilsTest
[ RUN      ] ApplyUtilsTest.Contiguous2D
[       OK ] ApplyUtilsTest.Contiguous2D (3 ms)
[ RUN      ] ApplyUtilsTest.Small2D
[       OK ] ApplyUtilsTest.Small2D (0 ms)
[ RUN      ] ApplyUtilsTest._2D
[       OK ] ApplyUtilsTest._2D (1 ms)
[ RUN      ] ApplyUtilsTest._3D
[       OK ] ApplyUtilsTest._3D (0 ms)
[ RUN      ] ApplyUtilsTest.Medium3D
[       OK ] ApplyUtilsTest.Medium3D (0 ms)
[ RUN      ] ApplyUtilsTest._10D
[       OK ] ApplyUtilsTest._10D (68 ms)
[----------] 6 tests from ApplyUtilsTest (74 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (74 ms total)
[  PASSED  ] 6 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/atest — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/atest
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 16 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 16 tests from atest
[ RUN      ] atest.operators
[       OK ] atest.operators (0 ms)
[ RUN      ] atest.logical_and_operators
[       OK ] atest.logical_and_operators (0 ms)
[ RUN      ] atest.logical_or_operators
[       OK ] atest.logical_or_operators (0 ms)
[ RUN      ] atest.logical_xor_operators
[       OK ] atest.logical_xor_operators (0 ms)
[ RUN      ] atest.lt_operators
[       OK ] atest.lt_operators (0 ms)
[ RUN      ] atest.le_operators
[       OK ] atest.le_operators (0 ms)
[ RUN      ] atest.gt_operators
[       OK ] atest.gt_operators (0 ms)
[ RUN      ] atest.ge_operators
[       OK ] atest.ge_operators (0 ms)
[ RUN      ] atest.eq_operators
[       OK ] atest.eq_operators (0 ms)
[ RUN      ] atest.ne_operators
[       OK ] atest.ne_operators (0 ms)
[ RUN      ] atest.add_operators
[       OK ] atest.add_operators (0 ms)
[ RUN      ] atest.max_operators
[       OK ] atest.max_operators (0 ms)
[ RUN      ] atest.min_operators
[       OK ] atest.min_operators (0 ms)
[ RUN      ] atest.sigmoid_backward_operator
[       OK ] atest.sigmoid_backward_operator (0 ms)
[ RUN      ] atest.fmod_tensor_operators
[       OK ] atest.fmod_tensor_operators (0 ms)
[ RUN      ] atest.atest
[       OK ] atest.atest (0 ms)
[----------] 16 tests from atest (3 ms total)

[----------] Global test environment tear-down
[==========] 16 tests from 1 test suite ran. (3 ms total)
[  PASSED  ] 16 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/backend_fallback_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/backend_fallback_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from BackendFallbackTest
[ RUN      ] BackendFallbackTest.TestBackendFallbackWithMode
[       OK ] BackendFallbackTest.TestBackendFallbackWithMode (11 ms)
[ RUN      ] BackendFallbackTest.TestBackendFallbackWithWrapper
[       OK ] BackendFallbackTest.TestBackendFallbackWithWrapper (4 ms)
[ RUN      ] BackendFallbackTest.TestFallthroughBackendFallback
[       OK ] BackendFallbackTest.TestFallthroughBackendFallback (4 ms)
[----------] 3 tests from BackendFallbackTest (19 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (19 ms total)
[  PASSED  ] 3 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/basic — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/basic
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 8 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 8 tests from BasicTest
[ RUN      ] BasicTest.BasicTestCPU
   5 ms
   0 ms
   1 ms
[       OK ] BasicTest.BasicTestCPU (16 ms)
[ RUN      ] BasicTest.BasicTestHalfCPU
   2 ms
   0 ms
   0 ms
[       OK ] BasicTest.BasicTestHalfCPU (5 ms)
[ RUN      ] BasicTest.BasicTestCUDA
[       OK ] BasicTest.BasicTestCUDA (0 ms)
[ RUN      ] BasicTest.FactoryMethodsTest
[       OK ] BasicTest.FactoryMethodsTest (0 ms)
[ RUN      ] BasicTest.BasicStdTestCPU
Simple example: called once
throw: call_once will retry
Didn't throw, call_once will not attempt again
[       OK ] BasicTest.BasicStdTestCPU (2 ms)
[ RUN      ] BasicTest.TestForBlobResizeCPU
[       OK ] BasicTest.TestForBlobResizeCPU (0 ms)
[ RUN      ] BasicTest.TestForBlobStridesResizeCPU
[       OK ] BasicTest.TestForBlobStridesResizeCPU (0 ms)
[ RUN      ] BasicTest.TestForBlobStridesOverflow
[       OK ] BasicTest.TestForBlobStridesOverflow (2 ms)
[----------] 8 tests from BasicTest (25 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 1 test suite ran. (26 ms total)
[  PASSED  ] 8 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/broadcast_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/broadcast_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from BroadcastTest
[ RUN      ] BroadcastTest.Broadcast
[       OK ] BroadcastTest.Broadcast (1 ms)
[----------] 1 test from BroadcastTest (1 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_AllocatorConfig_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_AllocatorConfig_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from AllocatorConfigTest
[ RUN      ] AllocatorConfigTest.allocator_config_test
[       OK ] AllocatorConfigTest.allocator_config_test (0 ms)
[----------] 1 test from AllocatorConfigTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_ArrayRef_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ArrayRef_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from ArrayRefTest
[ RUN      ] ArrayRefTest.ctor_from_container_test
[       OK ] ArrayRefTest.ctor_from_container_test (0 ms)
[----------] 1 test from ArrayRefTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_Bitset_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Bitset_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 12 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 12 tests from BitsetTest
[ RUN      ] BitsetTest.givenEmptyBitset_whenGettingBit_thenIsZero
[       OK ] BitsetTest.givenEmptyBitset_whenGettingBit_thenIsZero (0 ms)
[ RUN      ] BitsetTest.givenEmptyBitset_whenUnsettingBit_thenIsZero
[       OK ] BitsetTest.givenEmptyBitset_whenUnsettingBit_thenIsZero (0 ms)
[ RUN      ] BitsetTest.givenEmptyBitset_whenSettingAndUnsettingBit_thenIsZero
[       OK ] BitsetTest.givenEmptyBitset_whenSettingAndUnsettingBit_thenIsZero (0 ms)
[ RUN      ] BitsetTest.givenEmptyBitset_whenSettingBit_thenIsSet
[       OK ] BitsetTest.givenEmptyBitset_whenSettingBit_thenIsSet (0 ms)
[ RUN      ] BitsetTest.givenEmptyBitset_whenSettingBit_thenOthersStayUnset
[       OK ] BitsetTest.givenEmptyBitset_whenSettingBit_thenOthersStayUnset (0 ms)
[ RUN      ] BitsetTest.givenNonemptyBitset_whenSettingBit_thenIsSet
[       OK ] BitsetTest.givenNonemptyBitset_whenSettingBit_thenIsSet (0 ms)
[ RUN      ] BitsetTest.givenNonemptyBitset_whenSettingBit_thenOthersStayAtOldValue
[       OK ] BitsetTest.givenNonemptyBitset_whenSettingBit_thenOthersStayAtOldValue (0 ms)
[ RUN      ] BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenIsUnset
[       OK ] BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenIsUnset (0 ms)
[ RUN      ] BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenOthersStayAtOldValue
[       OK ] BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenOthersStayAtOldValue (0 ms)
[ RUN      ] BitsetTest.givenEmptyBitset_whenCallingForEachBit_thenDoesntCall
[       OK ] BitsetTest.givenEmptyBitset_whenCallingForEachBit_thenDoesntCall (0 ms)
[ RUN      ] BitsetTest.givenBitsetWithOneBitSet_whenCallingForEachBit_thenCallsForEachBit
[       OK ] BitsetTest.givenBitsetWithOneBitSet_whenCallingForEachBit_thenCallsForEachBit (0 ms)
[ RUN      ] BitsetTest.givenBitsetWithMultipleBitsSet_whenCallingForEachBit_thenCallsForEachBit
[       OK ] BitsetTest.givenBitsetWithMultipleBitsSet_whenCallingForEachBit_thenCallsForEachBit (0 ms)
[----------] 12 tests from BitsetTest (0 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 12 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_CPUCachingAllocator_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_CPUCachingAllocator_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from CPUCachingAllocatorTest
[ RUN      ] CPUCachingAllocatorTest.LiveAllocationSurvivesAllocatorDestruction
[       OK ] CPUCachingAllocatorTest.LiveAllocationSurvivesAllocatorDestruction (0 ms)
[----------] 1 test from CPUCachingAllocatorTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_CompileTimeFunctionPointer_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_CompileTimeFunctionPointer_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from CompileTimeFunctionPointerTest
[ RUN      ] CompileTimeFunctionPointerTest.runFunctionThroughType
[       OK ] CompileTimeFunctionPointerTest.runFunctionThroughType (0 ms)
[ RUN      ] CompileTimeFunctionPointerTest.runFunctionThroughValue
[       OK ] CompileTimeFunctionPointerTest.runFunctionThroughValue (0 ms)
[----------] 2 tests from CompileTimeFunctionPointerTest (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 2 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_ConstexprCrc_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ConstexprCrc_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
This test program does NOT link in any test case. Please make sure this is intended.
[==========] Running 0 tests from 0 test suites.
[==========] 0 tests from 0 test suites ran. (0 ms total)
[  PASSED  ] 0 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_DeadlockDetection_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_DeadlockDetection_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from DeadlockDetection
[ RUN      ] DeadlockDetection.basic
[       OK ] DeadlockDetection.basic (0 ms)
[ RUN      ] DeadlockDetection.disable
[       OK ] DeadlockDetection.disable (0 ms)
[----------] 2 tests from DeadlockDetection (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 2 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_DeviceGuard_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_DeviceGuard_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 1 test from DeviceGuard
[ RUN      ] DeviceGuard.ResetDeviceDifferentDeviceType
[       OK ] DeviceGuard.ResetDeviceDifferentDeviceType (0 ms)
[----------] 1 test from DeviceGuard (0 ms total)

[----------] 1 test from OptionalDeviceGuard
[ RUN      ] OptionalDeviceGuard.ResetDeviceDifferentDeviceType
[       OK ] OptionalDeviceGuard.ResetDeviceDifferentDeviceType (0 ms)
[----------] 1 test from OptionalDeviceGuard (0 ms total)

[----------] 1 test from EnsureCUDADeviceGuard
[ RUN      ] EnsureCUDADeviceGuard.NoUseAfterFreeWhenThreadsExit
[       OK ] EnsureCUDADeviceGuard.NoUseAfterFreeWhenThreadsExit (0 ms)
[----------] 1 test from EnsureCUDADeviceGuard (0 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 3 test suites ran. (1 ms total)
[  PASSED  ] 3 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_Device_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Device_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from DeviceTest
[ RUN      ] DeviceTest.BasicConstruction
[       OK ] DeviceTest.BasicConstruction (0 ms)
[----------] 1 test from DeviceTest (0 ms total)

[----------] 2 tests from DeviceTypeTest
[ RUN      ] DeviceTypeTest.PrivateUseOneDeviceType
[       OK ] DeviceTypeTest.PrivateUseOneDeviceType (0 ms)
[ RUN      ] DeviceTypeTest.PrivateUseOneRegister
[       OK ] DeviceTypeTest.PrivateUseOneRegister (0 ms)
[----------] 2 tests from DeviceTypeTest (0 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 3 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_DispatchKeySet_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_DispatchKeySet_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 17 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 17 tests from DispatchKeySet
[ RUN      ] DispatchKeySet.ShowSemantics
[       OK ] DispatchKeySet.ShowSemantics (0 ms)
[ RUN      ] DispatchKeySet.Empty
[       OK ] DispatchKeySet.Empty (0 ms)
[ RUN      ] DispatchKeySet.SingletonBackendComponent
[       OK ] DispatchKeySet.SingletonBackendComponent (0 ms)
[ RUN      ] DispatchKeySet.SingletonFunctionalityKeys
[       OK ] DispatchKeySet.SingletonFunctionalityKeys (0 ms)
[ RUN      ] DispatchKeySet.SingletonPerBackendFunctionalityKeys
[       OK ] DispatchKeySet.SingletonPerBackendFunctionalityKeys (0 ms)
[ RUN      ] DispatchKeySet.DoubletonPerBackend
[       OK ] DispatchKeySet.DoubletonPerBackend (1 ms)
[ RUN      ] DispatchKeySet.Full
[       OK ] DispatchKeySet.Full (0 ms)
[ RUN      ] DispatchKeySet.IteratorBasicOps
[       OK ] DispatchKeySet.IteratorBasicOps (0 ms)
[ RUN      ] DispatchKeySet.getHighestPriorityBackendTypeId
[       OK ] DispatchKeySet.getHighestPriorityBackendTypeId (0 ms)
[ RUN      ] DispatchKeySet.IteratorEmpty
[       OK ] DispatchKeySet.IteratorEmpty (0 ms)
[ RUN      ] DispatchKeySet.IteratorCrossProduct
[       OK ] DispatchKeySet.IteratorCrossProduct (0 ms)
[ RUN      ] DispatchKeySet.IteratorFull
[       OK ] DispatchKeySet.IteratorFull (0 ms)
[ RUN      ] DispatchKeySet.FailAtEndIterator
[       OK ] DispatchKeySet.FailAtEndIterator (0 ms)
[ RUN      ] DispatchKeySet.TestBackendComponentToString
[       OK ] DispatchKeySet.TestBackendComponentToString (0 ms)
[ RUN      ] DispatchKeySet.TestEndOfRuntimeBackendKeysAccurate
[       OK ] DispatchKeySet.TestEndOfRuntimeBackendKeysAccurate (0 ms)
[ RUN      ] DispatchKeySet.TestFunctionalityDispatchKeyToString
[       OK ] DispatchKeySet.TestFunctionalityDispatchKeyToString (0 ms)
[ RUN      ] DispatchKeySet.TestGetRuntimeDispatchKeySet
[       OK ] DispatchKeySet.TestGetRuntimeDispatchKeySet (0 ms)
[----------] 17 tests from DispatchKeySet (2 ms total)

[----------] Global test environment tear-down
[==========] 17 tests from 1 test suite ran. (2 ms total)
[  PASSED  ] 17 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_Enumerate_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Enumerate_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 18 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 18 tests from Enumerate
[ RUN      ] Enumerate.Basic
[       OK ] Enumerate.Basic (0 ms)
[ RUN      ] Enumerate.BasicRRef
[       OK ] Enumerate.BasicRRef (0 ms)
[ RUN      ] Enumerate.BasicConst
[       OK ] Enumerate.BasicConst (0 ms)
[ RUN      ] Enumerate.BasicConstRef
[       OK ] Enumerate.BasicConstRef (0 ms)
[ RUN      ] Enumerate.BasicConstRRef
[       OK ] Enumerate.BasicConstRRef (0 ms)
[ RUN      ] Enumerate.BasicVecBool
[       OK ] Enumerate.BasicVecBool (0 ms)
[ RUN      ] Enumerate.BasicVecBoolRRef
[       OK ] Enumerate.BasicVecBoolRRef (0 ms)
[ RUN      ] Enumerate.Temporary
[       OK ] Enumerate.Temporary (0 ms)
[ RUN      ] Enumerate.BasicConstArg
[       OK ] Enumerate.BasicConstArg (0 ms)
[ RUN      ] Enumerate.TemporaryConstEnumerate
[       OK ] Enumerate.TemporaryConstEnumerate (0 ms)
[ RUN      ] Enumerate.EmptyRange
[       OK ] Enumerate.EmptyRange (0 ms)
[ RUN      ] Enumerate.Cpp17Support
[       OK ] Enumerate.Cpp17Support (0 ms)
[ RUN      ] Enumerate.Cpp17StructuredBindingConstRef
[       OK ] Enumerate.Cpp17StructuredBindingConstRef (0 ms)
[ RUN      ] Enumerate.Cpp17StructuredBindingConstRRef
[       OK ] Enumerate.Cpp17StructuredBindingConstRRef (0 ms)
[ RUN      ] Enumerate.Cpp17StructuredBindingConstVector
[       OK ] Enumerate.Cpp17StructuredBindingConstVector (0 ms)
[ RUN      ] Enumerate.Cpp17StructuredBindingModify
[       OK ] Enumerate.Cpp17StructuredBindingModify (0 ms)
[ RUN      ] Enumerate.BasicConstexpr
[       OK ] Enumerate.BasicConstexpr (0 ms)
[ RUN      ] Enumerate.Cpp17StructuredBindingConstexpr
[       OK ] Enumerate.Cpp17StructuredBindingConstexpr (0 ms)
[----------] 18 tests from Enumerate (0 ms total)

[----------] Global test environment tear-down
[==========] 18 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 18 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_Half_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Half_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from HalfConversionTest
[ RUN      ] HalfConversionTest.TestPorableConversion
[       OK ] HalfConversionTest.TestPorableConversion (0 ms)
[----------] 1 test from HalfConversionTest (0 ms total)

[----------] 2 tests from HalfConversion
[ RUN      ] HalfConversion.TestNativeConversionToFloat
[       OK ] HalfConversion.TestNativeConversionToFloat (0 ms)
[ RUN      ] HalfConversion.TestNativeConversionToHalf
[       OK ] HalfConversion.TestNativeConversionToHalf (0 ms)
[----------] 2 tests from HalfConversion (1 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 2 test suites ran. (1 ms total)
[  PASSED  ] 3 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_InlineDeviceGuard_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_InlineDeviceGuard_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 9 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 5 tests from InlineDeviceGuard
[ RUN      ] InlineDeviceGuard.Constructor
[       OK ] InlineDeviceGuard.Constructor (0 ms)
[ RUN      ] InlineDeviceGuard.ConstructorError
[       OK ] InlineDeviceGuard.ConstructorError (0 ms)
[ RUN      ] InlineDeviceGuard.SetDevice
[       OK ] InlineDeviceGuard.SetDevice (0 ms)
[ RUN      ] InlineDeviceGuard.ResetDevice
[       OK ] InlineDeviceGuard.ResetDevice (0 ms)
[ RUN      ] InlineDeviceGuard.SetIndex
[       OK ] InlineDeviceGuard.SetIndex (0 ms)
[----------] 5 tests from InlineDeviceGuard (0 ms total)

[----------] 4 tests from InlineOptionalDeviceGuard
[ RUN      ] InlineOptionalDeviceGuard.Constructor
[       OK ] InlineOptionalDeviceGuard.Constructor (0 ms)
[ RUN      ] InlineOptionalDeviceGuard.NullaryConstructor
[       OK ] InlineOptionalDeviceGuard.NullaryConstructor (0 ms)
[ RUN      ] InlineOptionalDeviceGuard.SetDevice
[       OK ] InlineOptionalDeviceGuard.SetDevice (0 ms)
[ RUN      ] InlineOptionalDeviceGuard.SetIndex
[       OK ] InlineOptionalDeviceGuard.SetIndex (0 ms)
[----------] 4 tests from InlineOptionalDeviceGuard (0 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 9 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_InlineStreamGuard_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_InlineStreamGuard_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 8 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 4 tests from InlineStreamGuard
[ RUN      ] InlineStreamGuard.Constructor
[       OK ] InlineStreamGuard.Constructor (0 ms)
[ RUN      ] InlineStreamGuard.ResetStreamSameSameDevice
[       OK ] InlineStreamGuard.ResetStreamSameSameDevice (0 ms)
[ RUN      ] InlineStreamGuard.ResetStreamDifferentSameDevice
[       OK ] InlineStreamGuard.ResetStreamDifferentSameDevice (0 ms)
[ RUN      ] InlineStreamGuard.ResetStreamDifferentDevice
[       OK ] InlineStreamGuard.ResetStreamDifferentDevice (0 ms)
[----------] 4 tests from InlineStreamGuard (0 ms total)

[----------] 3 tests from InlineOptionalStreamGuard
[ RUN      ] InlineOptionalStreamGuard.Constructor
[       OK ] InlineOptionalStreamGuard.Constructor (0 ms)
[ RUN      ] InlineOptionalStreamGuard.ResetStreamSameDevice
[       OK ] InlineOptionalStreamGuard.ResetStreamSameDevice (0 ms)
[ RUN      ] InlineOptionalStreamGuard.ResetStreamDifferentDevice
[       OK ] InlineOptionalStreamGuard.ResetStreamDifferentDevice (0 ms)
[----------] 3 tests from InlineOptionalStreamGuard (0 ms total)

[----------] 1 test from InlineMultiStreamGuard
[ RUN      ] InlineMultiStreamGuard.Constructor
[       OK ] InlineMultiStreamGuard.Constructor (0 ms)
[----------] 1 test from InlineMultiStreamGuard (0 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 3 test suites ran. (0 ms total)
[  PASSED  ] 8 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_IntrusiveList_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_IntrusiveList_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 7 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 7 tests from IntrusiveList
[ RUN      ] IntrusiveList.TestInsert
[       OK ] IntrusiveList.TestInsert (0 ms)
[ RUN      ] IntrusiveList.TestUnlink
[       OK ] IntrusiveList.TestUnlink (0 ms)
[ RUN      ] IntrusiveList.TestMoveElement
[       OK ] IntrusiveList.TestMoveElement (0 ms)
[ RUN      ] IntrusiveList.TestEmpty
[       OK ] IntrusiveList.TestEmpty (0 ms)
[ RUN      ] IntrusiveList.TestUnlinkUnlinked
[       OK ] IntrusiveList.TestUnlinkUnlinked (0 ms)
[ RUN      ] IntrusiveList.TestInitializerListCtro
[       OK ] IntrusiveList.TestInitializerListCtro (0 ms)
[ RUN      ] IntrusiveList.TestNullListIterator
[       OK ] IntrusiveList.TestNullListIterator (0 ms)
[----------] 7 tests from IntrusiveList (0 ms total)

[----------] Global test environment tear-down
[==========] 7 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 7 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_LeftRight_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_LeftRight_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 12 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 12 tests from LeftRightTest
[ RUN      ] LeftRightTest.givenInt_whenWritingAndReading_thenChangesArePresent
[       OK ] LeftRightTest.givenInt_whenWritingAndReading_thenChangesArePresent (0 ms)
[ RUN      ] LeftRightTest.givenVector_whenWritingAndReading_thenChangesArePresent
[       OK ] LeftRightTest.givenVector_whenWritingAndReading_thenChangesArePresent (0 ms)
[ RUN      ] LeftRightTest.givenVector_whenWritingReturnsValue_thenValueIsReturned
[       OK ] LeftRightTest.givenVector_whenWritingReturnsValue_thenValueIsReturned (0 ms)
[ RUN      ] LeftRightTest.readsCanBeConcurrent
[       OK ] LeftRightTest.readsCanBeConcurrent (0 ms)
[ RUN      ] LeftRightTest.writesCanBeConcurrentWithReads_readThenWrite
[       OK ] LeftRightTest.writesCanBeConcurrentWithReads_readThenWrite (0 ms)
[ RUN      ] LeftRightTest.writesCanBeConcurrentWithReads_writeThenRead
[       OK ] LeftRightTest.writesCanBeConcurrentWithReads_writeThenRead (0 ms)
[ RUN      ] LeftRightTest.writesCannotBeConcurrentWithWrites
[       OK ] LeftRightTest.writesCannotBeConcurrentWithWrites (101 ms)
[ RUN      ] LeftRightTest.whenReadThrowsException_thenThrowsThrough
[       OK ] LeftRightTest.whenReadThrowsException_thenThrowsThrough (0 ms)
[ RUN      ] LeftRightTest.whenWriteThrowsException_thenThrowsThrough
[       OK ] LeftRightTest.whenWriteThrowsException_thenThrowsThrough (0 ms)
[ RUN      ] LeftRightTest.givenInt_whenWriteThrowsExceptionOnFirstCall_thenResetsToOldState
[       OK ] LeftRightTest.givenInt_whenWriteThrowsExceptionOnFirstCall_thenResetsToOldState (0 ms)
[ RUN      ] LeftRightTest.givenInt_whenWriteThrowsExceptionOnSecondCall_thenKeepsNewState
[       OK ] LeftRightTest.givenInt_whenWriteThrowsExceptionOnSecondCall_thenKeepsNewState (0 ms)
[ RUN      ] LeftRightTest.givenVector_whenWriteThrowsException_thenResetsToOldState
[       OK ] LeftRightTest.givenVector_whenWriteThrowsException_thenResetsToOldState (0 ms)
[----------] 12 tests from LeftRightTest (104 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 1 test suite ran. (104 ms total)
[  PASSED  ] 12 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_NetworkFlow_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_NetworkFlow_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 7 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 7 tests from NetworkFlowTest
[ RUN      ] NetworkFlowTest.basic
[       OK ] NetworkFlowTest.basic (0 ms)
[ RUN      ] NetworkFlowTest.loop
[       OK ] NetworkFlowTest.loop (0 ms)
[ RUN      ] NetworkFlowTest.disconnected_vertices
[       OK ] NetworkFlowTest.disconnected_vertices (0 ms)
[ RUN      ] NetworkFlowTest.invalid_endpoints
[       OK ] NetworkFlowTest.invalid_endpoints (0 ms)
[ RUN      ] NetworkFlowTest.unbounded
[       OK ] NetworkFlowTest.unbounded (0 ms)
[ RUN      ] NetworkFlowTest.overflow
[       OK ] NetworkFlowTest.overflow (0 ms)
[ RUN      ] NetworkFlowTest.reverse_edge
[       OK ] NetworkFlowTest.reverse_edge (0 ms)
[----------] 7 tests from NetworkFlowTest (0 ms total)

[----------] Global test environment tear-down
[==========] 7 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 7 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_Scalar_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Scalar_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from ScalarTest
[ RUN      ] ScalarTest.UnsignedConstructor
[       OK ] ScalarTest.UnsignedConstructor (0 ms)
[ RUN      ] ScalarTest.Equality
[       OK ] ScalarTest.Equality (0 ms)
[ RUN      ] ScalarTest.LongsAndLongLongs
[       OK ] ScalarTest.LongsAndLongLongs (0 ms)
[----------] 3 tests from ScalarTest (0 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 3 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_Semaphore_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Semaphore_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from SemaphoreTest
[ RUN      ] SemaphoreTest.TestConcurrency
[       OK ] SemaphoreTest.TestConcurrency (5 ms)
[----------] 1 test from SemaphoreTest (5 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (5 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_SizesAndStrides_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_SizesAndStrides_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 18 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 18 tests from SizesAndStridesTest
[ RUN      ] SizesAndStridesTest.DefaultConstructor
[       OK ] SizesAndStridesTest.DefaultConstructor (0 ms)
[ RUN      ] SizesAndStridesTest.SetSizes
[       OK ] SizesAndStridesTest.SetSizes (0 ms)
[ RUN      ] SizesAndStridesTest.Resize
[       OK ] SizesAndStridesTest.Resize (0 ms)
[ RUN      ] SizesAndStridesTest.SetAtIndex
[       OK ] SizesAndStridesTest.SetAtIndex (0 ms)
[ RUN      ] SizesAndStridesTest.SetAtIterator
[       OK ] SizesAndStridesTest.SetAtIterator (0 ms)
[ RUN      ] SizesAndStridesTest.SetViaData
[       OK ] SizesAndStridesTest.SetViaData (0 ms)
[ RUN      ] SizesAndStridesTest.MoveConstructor
[       OK ] SizesAndStridesTest.MoveConstructor (0 ms)
[ RUN      ] SizesAndStridesTest.CopyConstructor
[       OK ] SizesAndStridesTest.CopyConstructor (0 ms)
[ RUN      ] SizesAndStridesTest.CopyAssignmentSmallToSmall
[       OK ] SizesAndStridesTest.CopyAssignmentSmallToSmall (0 ms)
[ RUN      ] SizesAndStridesTest.MoveAssignmentSmallToSmall
[       OK ] SizesAndStridesTest.MoveAssignmentSmallToSmall (0 ms)
[ RUN      ] SizesAndStridesTest.CopyAssignmentSmallToBig
[       OK ] SizesAndStridesTest.CopyAssignmentSmallToBig (0 ms)
[ RUN      ] SizesAndStridesTest.MoveAssignmentSmallToBig
[       OK ] SizesAndStridesTest.MoveAssignmentSmallToBig (0 ms)
[ RUN      ] SizesAndStridesTest.CopyAssignmentBigToBig
[       OK ] SizesAndStridesTest.CopyAssignmentBigToBig (0 ms)
[ RUN      ] SizesAndStridesTest.MoveAssignmentBigToBig
[       OK ] SizesAndStridesTest.MoveAssignmentBigToBig (0 ms)
[ RUN      ] SizesAndStridesTest.CopyAssignmentBigToSmall
[       OK ] SizesAndStridesTest.CopyAssignmentBigToSmall (0 ms)
[ RUN      ] SizesAndStridesTest.MoveAssignmentBigToSmall
[       OK ] SizesAndStridesTest.MoveAssignmentBigToSmall (0 ms)
[ RUN      ] SizesAndStridesTest.CopyAssignmentSelf
[       OK ] SizesAndStridesTest.CopyAssignmentSelf (0 ms)
[ RUN      ] SizesAndStridesTest.MoveAssignmentSelf
[       OK ] SizesAndStridesTest.MoveAssignmentSelf (0 ms)
[----------] 18 tests from SizesAndStridesTest (0 ms total)

[----------] Global test environment tear-down
[==========] 18 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 18 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_StreamGuard_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_StreamGuard_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
This test program does NOT link in any test case. Please make sure this is intended.
[==========] Running 0 tests from 0 test suites.
[==========] 0 tests from 0 test suites ran. (0 ms total)
[  PASSED  ] 0 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_SymInt_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_SymInt_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 11 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 11 tests from SymIntTest
[ RUN      ] SymIntTest.ConcreteInts
[       OK ] SymIntTest.ConcreteInts (0 ms)
[ RUN      ] SymIntTest.CheckRange
[       OK ] SymIntTest.CheckRange (0 ms)
[ RUN      ] SymIntTest.Overflows
[       OK ] SymIntTest.Overflows (0 ms)
[ RUN      ] SymIntTest.BinaryPlus
[       OK ] SymIntTest.BinaryPlus (0 ms)
[ RUN      ] SymIntTest.BinaryMinus
[       OK ] SymIntTest.BinaryMinus (0 ms)
[ RUN      ] SymIntTest.BinaryMultiplies
[       OK ] SymIntTest.BinaryMultiplies (0 ms)
[ RUN      ] SymIntTest.BinaryDivides
[       OK ] SymIntTest.BinaryDivides (0 ms)
[ RUN      ] SymIntTest.BinaryModulus
[       OK ] SymIntTest.BinaryModulus (0 ms)
[ RUN      ] SymIntTest.BinaryComparisonOperators
[       OK ] SymIntTest.BinaryComparisonOperators (0 ms)
[ RUN      ] SymIntTest.MinMax
[       OK ] SymIntTest.MinMax (0 ms)
[ RUN      ] SymIntTest.MaterializedShapeSurvivesTensorImplCopy
[       OK ] SymIntTest.MaterializedShapeSurvivesTensorImplCopy (0 ms)
[----------] 11 tests from SymIntTest (0 ms total)

[----------] Global test environment tear-down
[==========] 11 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 11 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_Synchronized_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Synchronized_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from Synchronized
[ RUN      ] Synchronized.TestSingleThreadExecution
[       OK ] Synchronized.TestSingleThreadExecution (0 ms)
[ RUN      ] Synchronized.TestMultiThreadedExecution
[       OK ] Synchronized.TestMultiThreadedExecution (4 ms)
[----------] 2 tests from Synchronized (4 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (4 ms total)
[  PASSED  ] 2 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocalDebugInfo_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocalDebugInfo_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 8 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 5 tests from ThreadLocalDebugInfo
[ RUN      ] ThreadLocalDebugInfo.GetCustomKind
[       OK ] ThreadLocalDebugInfo.GetCustomKind (0 ms)
[ RUN      ] ThreadLocalDebugInfo.PeekCustomKind
[       OK ] ThreadLocalDebugInfo.PeekCustomKind (0 ms)
[ RUN      ] ThreadLocalDebugInfo.PopCustomKind
[       OK ] ThreadLocalDebugInfo.PopCustomKind (0 ms)
[ RUN      ] ThreadLocalDebugInfo.PopThrowsOnMismatch
[       OK ] ThreadLocalDebugInfo.PopThrowsOnMismatch (0 ms)
[ RUN      ] ThreadLocalDebugInfo.PeekThrowsOnMismatch
[       OK ] ThreadLocalDebugInfo.PeekThrowsOnMismatch (0 ms)
[----------] 5 tests from ThreadLocalDebugInfo (0 ms total)

[----------] 3 tests from DebugInfoKind
[ RUN      ] DebugInfoKind.CtorThrowsOnNull
[       OK ] DebugInfoKind.CtorThrowsOnNull (0 ms)
[ RUN      ] DebugInfoKind.DifferentPointersWithSameStringAreDifferentKinds
[       OK ] DebugInfoKind.DifferentPointersWithSameStringAreDifferentKinds (0 ms)
[ RUN      ] DebugInfoKind.CanBePutInSet
[       OK ] DebugInfoKind.CanBePutInSet (0 ms)
[----------] 3 tests from DebugInfoKind (0 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 8 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocal_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocal_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 12 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from ThreadLocal
[ RUN      ] ThreadLocal.TestNoOpScopeWithOneVar
[       OK ] ThreadLocal.TestNoOpScopeWithOneVar (0 ms)
[----------] 1 test from ThreadLocal (0 ms total)

[----------] 11 tests from ThreadLocalTest
[ RUN      ] ThreadLocalTest.TestNoOpScopeWithTwoVars
[       OK ] ThreadLocalTest.TestNoOpScopeWithTwoVars (0 ms)
[ RUN      ] ThreadLocalTest.TestScopeWithOneVar
[       OK ] ThreadLocalTest.TestScopeWithOneVar (0 ms)
[ RUN      ] ThreadLocalTest.TestScopeWithTwoVars
[       OK ] ThreadLocalTest.TestScopeWithTwoVars (0 ms)
[ RUN      ] ThreadLocalTest.TestInnerScopeWithTwoVars
[       OK ] ThreadLocalTest.TestInnerScopeWithTwoVars (0 ms)
[ RUN      ] ThreadLocalTest.TestClassScope
[       OK ] ThreadLocalTest.TestClassScope (0 ms)
[ RUN      ] ThreadLocalTest.TestTwoGlobalScopeVars
[       OK ] ThreadLocalTest.TestTwoGlobalScopeVars (0 ms)
[ RUN      ] ThreadLocalTest.TestGlobalWithLocalScopeVars
[       OK ] ThreadLocalTest.TestGlobalWithLocalScopeVars (0 ms)
[ RUN      ] ThreadLocalTest.TestThreadWithLocalScopeVar
[       OK ] ThreadLocalTest.TestThreadWithLocalScopeVar (0 ms)
[ RUN      ] ThreadLocalTest.TestThreadWithGlobalScopeVar
[       OK ] ThreadLocalTest.TestThreadWithGlobalScopeVar (0 ms)
[ RUN      ] ThreadLocalTest.TestObjectsAreReleased
[       OK ] ThreadLocalTest.TestObjectsAreReleased (0 ms)
[ RUN      ] ThreadLocalTest.TestObjectsAreReleasedByNonstaticThreadLocal
[       OK ] ThreadLocalTest.TestObjectsAreReleasedByNonstaticThreadLocal (0 ms)
[----------] 11 tests from ThreadLocalTest (1 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 2 test suites ran. (1 ms total)
[  PASSED  ] 12 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_TypeIndex_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_TypeIndex_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 7 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 7 tests from TypeIndex
[ RUN      ] TypeIndex.TopLevelName
[       OK ] TypeIndex.TopLevelName (0 ms)
[ RUN      ] TypeIndex.NestedName
[       OK ] TypeIndex.NestedName (0 ms)
[ RUN      ] TypeIndex.TypeTemplateParameter
[       OK ] TypeIndex.TypeTemplateParameter (0 ms)
[ RUN      ] TypeIndex.NonTypeTemplateParameter
[       OK ] TypeIndex.NonTypeTemplateParameter (0 ms)
[ RUN      ] TypeIndex.TypeComputationsAreResolved
[       OK ] TypeIndex.TypeComputationsAreResolved (0 ms)
[ RUN      ] TypeIndex.FunctionTypeComputationsAreResolved
[       OK ] TypeIndex.FunctionTypeComputationsAreResolved (0 ms)
[ RUN      ] TypeIndex.FunctionArgumentsAndReturns
[       OK ] TypeIndex.FunctionArgumentsAndReturns (0 ms)
[----------] 7 tests from TypeIndex (0 ms total)

[----------] Global test environment tear-down
[==========] 7 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 7 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_TypeSafeSignMath_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_TypeSafeSignMath_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from TypeSafeSignMathTest
[ RUN      ] TypeSafeSignMathTest.ExhaustiveEightAndSixteenBitSources
[       OK ] TypeSafeSignMathTest.ExhaustiveEightAndSixteenBitSources (1 ms)
[ RUN      ] TypeSafeSignMathTest.BoundarySeedsWideSources
[       OK ] TypeSafeSignMathTest.BoundarySeedsWideSources (0 ms)
[ RUN      ] TypeSafeSignMathTest.CriticalRows
[       OK ] TypeSafeSignMathTest.CriticalRows (0 ms)
[----------] 3 tests from TypeSafeSignMathTest (2 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (2 ms total)
[  PASSED  ] 3 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_WaitCounter_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_WaitCounter_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 13 tests from WaitCounter
[ RUN      ] WaitCounter.BackendRegistration
[       OK ] WaitCounter.BackendRegistration (0 ms)
[ RUN      ] WaitCounter.WaitGuardStartStop
[       OK ] WaitCounter.WaitGuardStartStop (0 ms)
[ RUN      ] WaitCounter.WaitGuardExplicitStop
[       OK ] WaitCounter.WaitGuardExplicitStop (0 ms)
[ RUN      ] WaitCounter.WaitGuardMoveConstruction
[       OK ] WaitCounter.WaitGuardMoveConstruction (0 ms)
[ RUN      ] WaitCounter.StaticWaitCounterMacro
[       OK ] WaitCounter.StaticWaitCounterMacro (0 ms)
[ RUN      ] WaitCounter.StaticScopedWaitCounterMacro
[       OK ] WaitCounter.StaticScopedWaitCounterMacro (0 ms)
[ RUN      ] WaitCounter.WithWaitCounterMacroAssign
[       OK ] WaitCounter.WithWaitCounterMacroAssign (0 ms)
[ RUN      ] WaitCounter.WithWaitCounterMacroReturn
[       OK ] WaitCounter.WithWaitCounterMacroReturn (0 ms)
[ RUN      ] WaitCounter.SameHandleMultipleTimes
[       OK ] WaitCounter.SameHandleMultipleTimes (0 ms)
[ RUN      ] WaitCounter.ConcurrentUsage
[       OK ] WaitCounter.ConcurrentUsage (1 ms)
[ RUN      ] WaitCounter.StaticHandlePerCallSite
[       OK ] WaitCounter.StaticHandlePerCallSite (0 ms)
[ RUN      ] WaitCounter.FactoryReturnsNullptr
[       OK ] WaitCounter.FactoryReturnsNullptr (0 ms)
[ RUN      ] WaitCounter.TimeMeasurement
[       OK ] WaitCounter.TimeMeasurement (10 ms)
[----------] 13 tests from WaitCounter (11 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 1 test suite ran. (12 ms total)
[  PASSED  ] 13 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_accumulate_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_accumulate_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from accumulateTest
[ RUN      ] accumulateTest.vector_test
[       OK ] accumulateTest.vector_test (0 ms)
[ RUN      ] accumulateTest.list_test
[       OK ] accumulateTest.list_test (0 ms)
[ RUN      ] accumulateTest.base_cases
[       OK ] accumulateTest.base_cases (0 ms)
[ RUN      ] accumulateTest.errors
[       OK ] accumulateTest.errors (0 ms)
[----------] 4 tests from accumulateTest (0 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 4 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_bfloat16_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_bfloat16_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 5 tests from BFloat16Conversion
[ RUN      ] BFloat16Conversion.FloatToBFloat16AndBack
[       OK ] BFloat16Conversion.FloatToBFloat16AndBack (0 ms)
[ RUN      ] BFloat16Conversion.FloatToBFloat16RNEAndBack
[       OK ] BFloat16Conversion.FloatToBFloat16RNEAndBack (0 ms)
[ RUN      ] BFloat16Conversion.NaN
[       OK ] BFloat16Conversion.NaN (0 ms)
[ RUN      ] BFloat16Conversion.Inf
[       OK ] BFloat16Conversion.Inf (0 ms)
[ RUN      ] BFloat16Conversion.SmallestDenormal
[       OK ] BFloat16Conversion.SmallestDenormal (0 ms)
[----------] 5 tests from BFloat16Conversion (0 ms total)

[----------] 3 tests from BFloat16Math
[ RUN      ] BFloat16Math.Addition
[       OK ] BFloat16Math.Addition (0 ms)
[ RUN      ] BFloat16Math.Subtraction
[       OK ] BFloat16Math.Subtraction (0 ms)
[ RUN      ] BFloat16Math.NextAfterZero
[       OK ] BFloat16Math.NextAfterZero (0 ms)
[----------] 3 tests from BFloat16Math (0 ms total)

[----------] 5 tests from BFloat16TestInstantiation/BFloat16Test
[ RUN      ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/0
[       OK ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/0 (0 ms)
[ RUN      ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/1
[       OK ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/1 (0 ms)
[ RUN      ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/2
[       OK ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/2 (0 ms)
[ RUN      ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/3
[       OK ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/3 (0 ms)
[ RUN      ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/4
[       OK ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/4 (0 ms)
[----------] 5 tests from BFloat16TestInstantiation/BFloat16Test (0 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 3 test suites ran. (0 ms total)
[  PASSED  ] 13 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_bit_cast_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_bit_cast_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from bitCastTest
[ RUN      ] bitCastTest.basic
[       OK ] bitCastTest.basic (0 ms)
[----------] 1 test from bitCastTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_complex_math_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_complex_math_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 17 tests from 13 test suites.
[----------] Global test environment set-up.
[----------] 2 tests from TestExponential
[ RUN      ] TestExponential.IPi
[       OK ] TestExponential.IPi (0 ms)
[ RUN      ] TestExponential.EulerFormula
[       OK ] TestExponential.EulerFormula (0 ms)
[----------] 2 tests from TestExponential (0 ms total)

[----------] 2 tests from TestExpm1
[ RUN      ] TestExpm1.Normal
[       OK ] TestExpm1.Normal (0 ms)
[ RUN      ] TestExpm1.Small
[       OK ] TestExpm1.Small (0 ms)
[----------] 2 tests from TestExpm1 (0 ms total)

[----------] 1 test from TestLog
[ RUN      ] TestLog.Definition
[       OK ] TestLog.Definition (2 ms)
[----------] 1 test from TestLog (2 ms total)

[----------] 1 test from TestLog10
[ RUN      ] TestLog10.Rev
… 7 output lines omitted here; the complete original log is linked below …

[----------] 3 tests from TestLog1p
[ RUN      ] TestLog1p.Normal
[       OK ] TestLog1p.Normal (0 ms)
[ RUN      ] TestLog1p.Small
[       OK ] TestLog1p.Small (0 ms)
[ RUN      ] TestLog1p.Extreme
[       OK ] TestLog1p.Extreme (0 ms)
[----------] 3 tests from TestLog1p (0 ms total)

[----------] 1 test from TestPowSqrt
[ RUN      ] TestPowSqrt.Equal
[       OK ] TestPowSqrt.Equal (2 ms)
[----------] 1 test from TestPowSqrt (2 ms total)

[----------] 1 test from TestPow
[ RUN      ] TestPow.Square
[       OK ] TestPow.Square (0 ms)
[----------] 1 test from TestPow (0 ms total)

[----------] 1 test from TestSinCosSinhCosh
[ RUN      ] TestSinCosSinhCosh.Identity
[       OK ] TestSinCosSinhCosh.Identity (0 ms)
[----------] 1 test from TestSinCosSinhCosh (0 ms total)

[----------] 1 test from TestTan
[ RUN      ] TestTan.Identity
[       OK ] TestTan.Identity (0 ms)
[----------] 1 test from TestTan (0 ms total)

[----------] 1 test from TestTanh
[ RUN      ] TestTanh.Identity
[       OK ] TestTanh.Identity (0 ms)
[----------] 1 test from TestTanh (0 ms total)

[----------] 1 test from TestRevTrigonometric
[ RUN      ] TestRevTrigonometric.Rev
[       OK ] TestRevTrigonometric.Rev (0 ms)
[----------] 1 test from TestRevTrigonometric (0 ms total)

[----------] 1 test from TestRevHyperbolic
[ RUN      ] TestRevHyperbolic.Rev
[       OK ] TestRevHyperbolic.Rev (0 ms)
[----------] 1 test from TestRevHyperbolic (0 ms total)

[----------] Global test environment tear-down
[==========] 17 tests from 13 test suites ran. (6 ms total)
[  PASSED  ] 17 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_complex_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_complex_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 5 tests from 5 test suites.
[----------] Global test environment set-up.
[----------] 1 test from TestMemory
[ RUN      ] TestMemory.ReinterpretCast
[       OK ] TestMemory.ReinterpretCast (0 ms)
[----------] 1 test from TestMemory (0 ms total)

[----------] 1 test from TestConstructors
[ RUN      ] TestConstructors.UnorderedMap
[       OK ] TestConstructors.UnorderedMap (0 ms)
[----------] 1 test from TestConstructors (0 ms total)

[----------] 1 test from TestArithmeticIntScalar
[ RUN      ] TestArithmeticIntScalar.All
[       OK ] TestArithmeticIntScalar.All (0 ms)
[----------] 1 test from TestArithmeticIntScalar (0 ms total)

[----------] 1 test from TestIO
[ RUN      ] TestIO.All
[       OK ] TestIO.All (0 ms)
[----------] 1 test from TestIO (0 ms total)

[----------] 1 test from TestStd
[ RUN      ] TestStd.BasicFunctions
[       OK ] TestStd.BasicFunctions (0 ms)
[----------] 1 test from TestStd (0 ms total)

[----------] Global test environment tear-down
[==========] 5 tests from 5 test suites ran. (0 ms total)
[  PASSED  ] 5 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_cow_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_cow_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 2 tests from ContextTest
[ RUN      ] ContextTest.Basic
[       OK ] ContextTest.Basic (0 ms)
[ RUN      ] ContextTest.cow_deleter
[       OK ] ContextTest.cow_deleter (0 ms)
[----------] 2 tests from ContextTest (0 ms total)

[----------] 4 tests from lazy_clone_storage_test
[ RUN      ] lazy_clone_storage_test.no_context
[       OK ] lazy_clone_storage_test.no_context (0 ms)
[ RUN      ] lazy_clone_storage_test.different_context
[       OK ] lazy_clone_storage_test.different_context (0 ms)
[ RUN      ] lazy_clone_storage_test.already_copy_on_write
[       OK ] lazy_clone_storage_test.already_copy_on_write (0 ms)
[ RUN      ] lazy_clone_storage_test.sets_materializer
[       OK ] lazy_clone_storage_test.sets_materializer (0 ms)
[----------] 4 tests from lazy_clone_storage_test (0 ms total)

[----------] 7 tests from materialize_test
[ RUN      ] materialize_test.not_copy_on_write_context
[       OK ] materialize_test.not_copy_on_write_context (0 ms)
[ RUN      ] materialize_test.copy_on_write_single_reference
[       OK ] materialize_test.copy_on_write_single_reference (0 ms)
[ RUN      ] materialize_test.copy_on_write
[       OK ] materialize_test.copy_on_write (0 ms)
[ RUN      ] materialize_test.one_shot_materializer
[       OK ] materialize_test.one_shot_materializer (0 ms)
[ RUN      ] materialize_test.read_does_not_materialize_cow
[       OK ] materialize_test.read_does_not_materialize_cow (0 ms)
[ RUN      ] materialize_test.set_data_ptr_materializes
[       OK ] materialize_test.set_data_ptr_materializes (0 ms)
[ RUN      ] materialize_test.swap_data_ptr_materializes_both
[       OK ] materialize_test.swap_data_ptr_materializes_both (0 ms)
[----------] 7 tests from materialize_test (0 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 3 test suites ran. (0 ms total)
[  PASSED  ] 13 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_error_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_error_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from StrErrorTest
[ RUN      ] StrErrorTest.cmp_test
[       OK ] StrErrorTest.cmp_test (0 ms)
[----------] 1 test from StrErrorTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_exception_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_exception_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 5 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 4 tests from ExceptionTest
[ RUN      ] ExceptionTest.TORCH_INTERNAL_ASSERT_DEBUG_ONLY
[       OK ] ExceptionTest.TORCH_INTERNAL_ASSERT_DEBUG_ONLY (0 ms)
[ RUN      ] ExceptionTest.CUDA_KERNEL_ASSERT
[       OK ] ExceptionTest.CUDA_KERNEL_ASSERT (122 ms)
[ RUN      ] ExceptionTest.ErrorFormatting
[       OK ] ExceptionTest.ErrorFormatting (0 ms)
[ RUN      ] ExceptionTest.DontCallArgumentFunctionsTwiceOnFailure
[       OK ] ExceptionTest.DontCallArgumentFunctionsTwiceOnFailure (0 ms)
[----------] 4 tests from ExceptionTest (122 ms total)

[----------] 1 test from WarningTest
[ RUN      ] WarningTest.JustPrintWarning
[W1216 17:40:09.430013539 exception_test.cpp:46] Warning: I'm a warning (function TestBody)
[       OK ] WarningTest.JustPrintWarning (0 ms)
[----------] 1 test from WarningTest (0 ms total)

[----------] Global test environment tear-down
[==========] 5 tests from 2 test suites ran. (122 ms total)
[  PASSED  ] 5 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_flags_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_flags_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from FlagsTest
[ RUN      ] FlagsTest.TestGflagsCorrectness
Caffe2 is not built with gflags. Nothing to test here.
[       OK ] FlagsTest.TestGflagsCorrectness (0 ms)
[----------] 1 test from FlagsTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_generic_math_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_generic_math_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from GenericMathTest
[ RUN      ] GenericMathTest.div_floor_test
[       OK ] GenericMathTest.div_floor_test (0 ms)
[----------] 1 test from GenericMathTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_benchmark — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_benchmark
```

Exit: 0.

**Output:**

```text
2026-12-16T17:40:09+00:00
Running /usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_benchmark
Run on (4 X 1996.8 MHz CPU s)
CPU Caches:
  L1 Data 48 KiB (x4)
  L1 Instruction 32 KiB (x4)
  L2 Unified 512 KiB (x4)
  L3 Unified 6144 KiB (x4)
Load Average: 1.45, 1.73, 1.69
----------------------------------------------------------------------------
Benchmark                                  Time             CPU   Iterations
----------------------------------------------------------------------------
BM_IntrusivePtrCtorDtor                 19.1 ns         18.4 ns     37746129
BM_SharedPtrCtorDtor                    7.42 ns         7.21 ns     97222577
BM_IntrusivePtrArray/16                  306 ns          299 ns      2366720
BM_IntrusivePtrArray/32                  595 ns          584 ns      1218026
BM_IntrusivePtrArray/64                 1222 ns         1190 ns       601031
BM_IntrusivePtrArray/128                2390 ns         2343 ns       298297
BM_IntrusivePtrArray/256                4869 ns         4740 ns       146671
BM_IntrusivePtrArray/512                9764 ns         9465 ns        73833
BM_IntrusivePtrArray/1024              19908 ns        19333 ns        37000
BM_IntrusivePtrArray/2048              39470 ns        38143 ns        18303
BM_IntrusivePtrArray/4096              79162 ns        76827 ns         8974
BM_SharedPtrArray/16                     130 ns          126 ns      5547139
BM_SharedPtrArray/32                     270 ns          262 ns      2572758
BM_SharedPtrArray/64                     547 ns          532 ns      1329079
BM_SharedPtrArray/128                   1143 ns         1108 ns       653071
BM_SharedPtrArray/256                   2244 ns         2179 ns       324600
BM_SharedPtrArray/512                   4465 ns         4339 ns       161584
BM_SharedPtrArray/1024                  8999 ns         8751 ns        79905
BM_SharedPtrArray/2048                 18226 ns        17666 ns        40377
BM_SharedPtrArray/4096                 36606 ns        35663 ns        19817
BM_IntrusivePtrExclusiveOwnership       10.5 ns         10.2 ns     66959671
BM_SharedPtrExclusiveOwnership          11.9 ns         11.5 ns     60508860
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 324 tests from 4 test suites.
[----------] Global test environment set-up.
[----------] 5 tests from MakeIntrusiveTest
[ RUN      ] MakeIntrusiveTest.ClassWith0Parameters
[       OK ] MakeIntrusiveTest.ClassWith0Parameters (0 ms)
[ RUN      ] MakeIntrusiveTest.ClassWith1Parameter
[       OK ] MakeIntrusiveTest.ClassWith1Parameter (0 ms)
[ RUN      ] MakeIntrusiveTest.ClassWith2Parameters
[       OK ] MakeIntrusiveTest.ClassWith2Parameters (0 ms)
[ RUN      ] MakeIntrusiveTest.TypeIsAutoDeductible
[       OK ] MakeIntrusiveTest.TypeIsAutoDeductible (0 ms)
[ RUN      ] MakeIntrusiveTest.CanAssignToBaseClassPtr
[       OK ] MakeIntrusiveTest.CanAssignToBaseClassPtr (0 ms)
[----------] 5 tests from MakeIntrusiveTest (0 ms total)

[----------] 1 test from IntrusivePtrTargetTest
[ RUN      ] IntrusivePtrTargetTest.whenAllocatedOnStack_thenDoesntCrash
[       OK ] IntrusivePtrTargetTest.whenAllocatedOnStack_thenDoesntCrash (0 ms)
[----------] 1 test from IntrusivePtrTargetTest (0 ms total)

[----------] 146 tests from IntrusivePtrTest
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenCallingGet_thenReturnsObject
[       OK ] IntrusivePtrTest.givenValidPtr_whenCallingGet_thenReturnsObject (0 ms)
… 594 output lines omitted here; the complete original log is linked below …
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedAndDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedAndDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssigned_thenDestructsOldObject
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssigned_thenDestructsOldObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClass_thenDestructsOldObject
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClass_thenDestructsOldObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithBaseClassCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithBaseClassCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCopyAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCopyAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCallingReset_thenDestructs
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCallingReset_thenDestructs (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCallingReset_thenDestructsAfterCopyDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCallingReset_thenDestructsAfterCopyDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCallingResetOnCopy_thenDestructsAfterOriginalDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCallingResetOnCopy_thenDestructsAfterOriginalDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithMoved_whenCallingReset_thenDestructsAfterMovedDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithMoved_whenCallingReset_thenDestructsAfterMovedDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithMoved_whenCallingResetOnMoved_thenDestructsImmediately
[       OK ] WeakIntrusivePtrTest.givenPtrWithMoved_whenCallingResetOnMoved_thenDestructsImmediately (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenDoesntCrash
[       OK ] WeakIntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenDoesntCrash (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenReleasedAndReclaimed_thenDoesntCrash
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenReleasedAndReclaimed_thenDoesntCrash (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd
[       OK ] WeakIntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenStackObject_whenReclaimed_thenCrashes
[       OK ] WeakIntrusivePtrTest.givenStackObject_whenReclaimed_thenCrashes (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenObjectWithWeakReferenceToSelf_whenDestroyed_thenDoesNotCrash
[       OK ] WeakIntrusivePtrTest.givenObjectWithWeakReferenceToSelf_whenDestroyed_thenDoesNotCrash (0 ms)
[----------] 172 tests from WeakIntrusivePtrTest (1 ms total)

[----------] Global test environment tear-down
[==========] 324 tests from 4 test suites ran. (3 ms total)
[  PASSED  ] 324 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_irange_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_irange_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 3 tests from irangeTest
[ RUN      ] irangeTest.range_test
[       OK ] irangeTest.range_test (0 ms)
[ RUN      ] irangeTest.end_test
[       OK ] irangeTest.end_test (0 ms)
[ RUN      ] irangeTest.neg_range_test
[       OK ] irangeTest.neg_range_test (0 ms)
[----------] 3 tests from irangeTest (0 ms total)

[----------] 3 tests from irange
[ RUN      ] irange.empty_reverse_range_two_inputs
[       OK ] irange.empty_reverse_range_two_inputs (0 ms)
[ RUN      ] irange.empty_reverse_range_one_input
[       OK ] irange.empty_reverse_range_one_input (0 ms)
[ RUN      ] irange.constexpr_ok
[       OK ] irange.constexpr_ok (0 ms)
[----------] 3 tests from irange (0 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 6 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_lazy_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_lazy_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from LazyTest
[ RUN      ] LazyTest.OptimisticLazy
[       OK ] LazyTest.OptimisticLazy (3 ms)
[ RUN      ] LazyTest.PrecomputedLazyValue
[       OK ] LazyTest.PrecomputedLazyValue (0 ms)
[ RUN      ] LazyTest.OptimisticLazyValue
[       OK ] LazyTest.OptimisticLazyValue (0 ms)
[----------] 3 tests from LazyTest (3 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (3 ms total)
[  PASSED  ] 3 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_logging_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_logging_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 11 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from LoggingDeathTest
[ RUN      ] LoggingDeathTest.TestEnforceUsingFatal
[       OK ] LoggingDeathTest.TestEnforceUsingFatal (106 ms)
[----------] 1 test from LoggingDeathTest (106 ms total)

[----------] 10 tests from LoggingTest
[ RUN      ] LoggingTest.TestEnforceTrue
[       OK ] LoggingTest.TestEnforceTrue (0 ms)
[ RUN      ] LoggingTest.TestEnforceFalse
[       OK ] LoggingTest.TestEnforceFalse (0 ms)
[ RUN      ] LoggingTest.TestEnforceEquals
[       OK ] LoggingTest.TestEnforceEquals (0 ms)
[ RUN      ] LoggingTest.TestEnforceMessageVariables
[       OK ] LoggingTest.TestEnforceMessageVariables (0 ms)
[ RUN      ] LoggingTest.EnforceEqualsObjectWithReferenceToTemporaryWithoutUseOutOfScope
[       OK ] LoggingTest.EnforceEqualsObjectWithReferenceToTemporaryWithoutUseOutOfScope (0 ms)
[ RUN      ] LoggingTest.DoesntCopyComparedObjects
[       OK ] LoggingTest.DoesntCopyComparedObjects (0 ms)
[ RUN      ] LoggingTest.EnforceShowcase
[       OK ] LoggingTest.EnforceShowcase (0 ms)
[ RUN      ] LoggingTest.Join
[       OK ] LoggingTest.Join (0 ms)
[ RUN      ] LoggingTest.TestDanglingElse
[       OK ] LoggingTest.TestDanglingElse (0 ms)
[ RUN      ] LoggingTest.LazyBacktrace
[       OK ] LoggingTest.LazyBacktrace (0 ms)
[----------] 10 tests from LoggingTest (0 ms total)

[----------] Global test environment tear-down
[==========] 11 tests from 2 test suites ran. (106 ms total)
[  PASSED  ] 11 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_nofatal_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_nofatal_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from NofatalTest
[ RUN      ] NofatalTest.TorchCheckComparisons
[F1216 17:40:30.559838797 nofatal_test.cpp:26] Check failed: 1 == 2 (1 vs. 2). i am a silly message 1
[F1216 17:40:30.559924058 nofatal_test.cpp:29] Check failed: 2 != 2 (2 vs. 2). 
[F1216 17:40:30.559939938 nofatal_test.cpp:31] Check failed: 2 < 2 (2 vs. 2). 
[F1216 17:40:30.559950184 nofatal_test.cpp:33] Check failed: 3 <= 2 (3 vs. 2). 
[F1216 17:40:30.559960345 nofatal_test.cpp:35] Check failed: 2 > 2 (2 vs. 2). 
[F1216 17:40:30.559970032 nofatal_test.cpp:37] Check failed: 2 >= 3 (2 vs. 3). 
[F1216 17:40:30.559979956 nofatal_test.cpp:41] Check failed: 'p' must be non NULL. 
[       OK ] NofatalTest.TorchCheckComparisons (0 ms)
[----------] 1 test from NofatalTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_optional_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_optional_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 16 tests from 12 test suites.
[----------] Global test environment set-up.
[----------] 2 tests from OptionalTest/0, where TypeParam = bool
[ RUN      ] OptionalTest/0.Empty
[       OK ] OptionalTest/0.Empty (0 ms)
[ RUN      ] OptionalTest/0.Initialized
[       OK ] OptionalTest/0.Initialized (0 ms)
[----------] 2 tests from OptionalTest/0 (0 ms total)

[----------] 2 tests from OptionalTest/1, where TypeParam = unsigned long
[ RUN      ] OptionalTest/1.Empty
[       OK ] OptionalTest/1.Empty (0 ms)
[ RUN      ] OptionalTest/1.Initialized
[       OK ] OptionalTest/1.Initialized (0 ms)
[----------] 2 tests from OptionalTest/1 (0 ms total)

[----------] 2 tests from OptionalTest/2, where TypeParam = c10::ArrayRef<long>
[ RUN      ] OptionalTest/2.Empty
[       OK ] OptionalTest/2.Empty (0 ms)
[ RUN      ] OptionalTest/2.Initialized
[       OK ] OptionalTest/2.Initialized (0 ms)
[----------] 2 tests from OptionalTest/2 (0 ms total)

… 2 output lines omitted here; the complete original log is linked below …
[       OK ] OptionalTest/3.Empty (0 ms)
[ RUN      ] OptionalTest/3.Initialized
[       OK ] OptionalTest/3.Initialized (0 ms)
[----------] 2 tests from OptionalTest/3 (0 ms total)

[----------] 1 test from OptionalTest
[ RUN      ] OptionalTest.Nullopt
[       OK ] OptionalTest.Nullopt (0 ms)
[----------] 1 test from OptionalTest (0 ms total)

[----------] 1 test from CmpTest/0, where TypeParam = std::pair<std::optional<int>,std::optional<int> >
[ RUN      ] CmpTest/0.Cmp
[       OK ] CmpTest/0.Cmp (0 ms)
[----------] 1 test from CmpTest/0 (0 ms total)

[----------] 1 test from CmpTest/1, where TypeParam = std::pair<std::optional<int>,int>
[ RUN      ] CmpTest/1.Cmp
[       OK ] CmpTest/1.Cmp (0 ms)
[----------] 1 test from CmpTest/1 (0 ms total)

[----------] 1 test from CmpTest/2, where TypeParam = std::pair<int,std::optional<int> >
[ RUN      ] CmpTest/2.Cmp
[       OK ] CmpTest/2.Cmp (0 ms)
[----------] 1 test from CmpTest/2 (0 ms total)

[----------] 1 test from CmpTest/3, where TypeParam = std::pair<std::optional<int>,long>
[ RUN      ] CmpTest/3.Cmp
[       OK ] CmpTest/3.Cmp (0 ms)
[----------] 1 test from CmpTest/3 (0 ms total)

[----------] 1 test from CmpTest/4, where TypeParam = std::pair<long,std::optional<int> >
[ RUN      ] CmpTest/4.Cmp
[       OK ] CmpTest/4.Cmp (0 ms)
[----------] 1 test from CmpTest/4 (0 ms total)

[----------] 1 test from nullopt/SelfCompareTest
[ RUN      ] nullopt/SelfCompareTest.SelfCompare/0
[       OK ] nullopt/SelfCompareTest.SelfCompare/0 (0 ms)
[----------] 1 test from nullopt/SelfCompareTest (0 ms total)

[----------] 1 test from int/SelfCompareTest
[ RUN      ] int/SelfCompareTest.SelfCompare/0
[       OK ] int/SelfCompareTest.SelfCompare/0 (0 ms)
[----------] 1 test from int/SelfCompareTest (0 ms total)

[----------] Global test environment tear-down
[==========] 16 tests from 12 test suites ran. (0 ms total)
[  PASSED  ] 16 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_ordered_preserving_dict_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ordered_preserving_dict_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 19 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 19 tests from OrderedPreservingDictTest
[ RUN      ] OrderedPreservingDictTest.InsertAndDeleteBasic
[       OK ] OrderedPreservingDictTest.InsertAndDeleteBasic (0 ms)
[ RUN      ] OrderedPreservingDictTest.InsertExistingDoesntAffectOrder
[       OK ] OrderedPreservingDictTest.InsertExistingDoesntAffectOrder (0 ms)
[ RUN      ] OrderedPreservingDictTest.testRefType
[       OK ] OrderedPreservingDictTest.testRefType (0 ms)
[ RUN      ] OrderedPreservingDictTest.DictCollisions
[       OK ] OrderedPreservingDictTest.DictCollisions (87 ms)
[ RUN      ] OrderedPreservingDictTest.test_range_insert
[       OK ] OrderedPreservingDictTest.test_range_insert (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_range_erase_all
[       OK ] OrderedPreservingDictTest.test_range_erase_all (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_range_erase
[       OK ] OrderedPreservingDictTest.test_range_erase (1 ms)
[ RUN      ] OrderedPreservingDictTest.test_move_constructor_empty
[       OK ] OrderedPreservingDictTest.test_move_constructor_empty (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_move_operator_empty
[       OK ] OrderedPreservingDictTest.test_move_operator_empty (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_reassign_moved_object_move_constructor
[       OK ] OrderedPreservingDictTest.test_reassign_moved_object_move_constructor (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_reassign_moved_object_move_operator
[       OK ] OrderedPreservingDictTest.test_reassign_moved_object_move_operator (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_copy_constructor_and_operator
[       OK ] OrderedPreservingDictTest.test_copy_constructor_and_operator (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_copy_constructor_empty
[       OK ] OrderedPreservingDictTest.test_copy_constructor_empty (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_copy_operator_empty
[       OK ] OrderedPreservingDictTest.test_copy_operator_empty (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_at
[       OK ] OrderedPreservingDictTest.test_at (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_equal_range
[       OK ] OrderedPreservingDictTest.test_equal_range (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_access_operator
[       OK ] OrderedPreservingDictTest.test_access_operator (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_swap
[       OK ] OrderedPreservingDictTest.test_swap (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_swap_empty
[       OK ] OrderedPreservingDictTest.test_swap_empty (0 ms)
[----------] 19 tests from OrderedPreservingDictTest (90 ms total)

[----------] Global test environment tear-down
[==========] 19 tests from 1 test suite ran. (90 ms total)
[  PASSED  ] 19 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_overflows_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_overflows_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 6 tests from overflowsTest
[ RUN      ] overflowsTest.FloatToWideIntBoundaryHigh
[       OK ] overflowsTest.FloatToWideIntBoundaryHigh (0 ms)
[ RUN      ] overflowsTest.FloatToInt32Boundary
[       OK ] overflowsTest.FloatToInt32Boundary (0 ms)
[ RUN      ] overflowsTest.FloatToNarrowIntBoundary
[       OK ] overflowsTest.FloatToNarrowIntBoundary (0 ms)
[ RUN      ] overflowsTest.FloatNanAndInf
[       OK ] overflowsTest.FloatNanAndInf (0 ms)
[ RUN      ] overflowsTest.InRangeFloatStaticCastIsExact
[       OK ] overflowsTest.InRangeFloatStaticCastIsExact (0 ms)
[ RUN      ] overflowsTest.NoSilentWrapSweep
[       OK ] overflowsTest.NoSilentWrapSweep (1 ms)
[----------] 6 tests from overflowsTest (1 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (1 ms total)
[  PASSED  ] 6 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_registry_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_registry_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from RegistryTest
[ RUN      ] RegistryTest.CanRunCreator
[       OK ] RegistryTest.CanRunCreator (0 ms)
[ RUN      ] RegistryTest.ReturnNullOnNonExistingCreator
[       OK ] RegistryTest.ReturnNullOnNonExistingCreator (0 ms)
[ RUN      ] RegistryTest.RegistryPriorities
Key already registered with the same priority: FooWithPriority
Higher priority item already registered, skipping registration of FooWithPriority
[       OK ] RegistryTest.RegistryPriorities (0 ms)
[----------] 3 tests from RegistryTest (0 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 3 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_safe_conv_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_safe_conv_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 8 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 8 tests from safeConvTest
[ RUN      ] safeConvTest.InRangePassesThrough
[       OK ] safeConvTest.InRangePassesThrough (0 ms)
[ RUN      ] safeConvTest.SameTypeIsNoOp
[       OK ] safeConvTest.SameTypeIsNoOp (0 ms)
[ RUN      ] safeConvTest.OverflowHighThrows
[       OK ] safeConvTest.OverflowHighThrows (0 ms)
[ RUN      ] safeConvTest.OverflowLowThrows
[       OK ] safeConvTest.OverflowLowThrows (0 ms)
[ RUN      ] safeConvTest.NegativeToUnsignedThrows
[       OK ] safeConvTest.NegativeToUnsignedThrows (0 ms)
[ RUN      ] safeConvTest.UnsignedToUnsignedBoundary
[       OK ] safeConvTest.UnsignedToUnsignedBoundary (0 ms)
[ RUN      ] safeConvTest.UnsignedToSignedOverflowThrows
[       OK ] safeConvTest.UnsignedToSignedOverflowThrows (0 ms)
[ RUN      ] safeConvTest.UnsafeWrappingConvertPreservesWrap
[       OK ] safeConvTest.UnsafeWrappingConvertPreservesWrap (0 ms)
[----------] 8 tests from safeConvTest (0 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 8 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_small_vector_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_small_vector_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 221 tests from 15 test suites.
[----------] Global test environment set-up.
[----------] 37 tests from SmallVectorTest/0, where TypeParam = c10::SmallVector<(anonymous namespace)::Constructable,0u>
[ RUN      ] SmallVectorTest/0.ConstructorNonIterTest
[       OK ] SmallVectorTest/0.ConstructorNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/0.ConstructorIterTest
[       OK ] SmallVectorTest/0.ConstructorIterTest (0 ms)
[ RUN      ] SmallVectorTest/0.EmptyVectorTest
[       OK ] SmallVectorTest/0.EmptyVectorTest (0 ms)
[ RUN      ] SmallVectorTest/0.PushPopTest
[       OK ] SmallVectorTest/0.PushPopTest (0 ms)
[ RUN      ] SmallVectorTest/0.ClearTest
[       OK ] SmallVectorTest/0.ClearTest (0 ms)
[ RUN      ] SmallVectorTest/0.ResizeShrinkTest
[       OK ] SmallVectorTest/0.ResizeShrinkTest (0 ms)
[ RUN      ] SmallVectorTest/0.ResizeGrowTest
[       OK ] SmallVectorTest/0.ResizeGrowTest (0 ms)
[ RUN      ] SmallVectorTest/0.ResizeWithElementsTest
[       OK ] SmallVectorTest/0.ResizeWithElementsTest (0 ms)
[ RUN      ] SmallVectorTest/0.ResizeFillTest
[       OK ] SmallVectorTest/0.ResizeFillTest (0 ms)
[ RUN      ] SmallVectorTest/0.OverflowTest
[       OK ] SmallVectorTest/0.OverflowTest (0 ms)
… 421 output lines omitted here; the complete original log is linked below …
[ RUN      ] SmallVectorReferenceInvalidationTest/0.InsertN
[       OK ] SmallVectorReferenceInvalidationTest/0.InsertN (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/0.InsertRange
[       OK ] SmallVectorReferenceInvalidationTest/0.InsertRange (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/0.EmplaceBack
[       OK ] SmallVectorReferenceInvalidationTest/0.EmplaceBack (0 ms)
[----------] 12 tests from SmallVectorReferenceInvalidationTest/0 (0 ms total)

[----------] 12 tests from SmallVectorReferenceInvalidationTest/1, where TypeParam = c10::SmallVector<(anonymous namespace)::Constructable,3u>
[ RUN      ] SmallVectorReferenceInvalidationTest/1.PushBack
[       OK ] SmallVectorReferenceInvalidationTest/1.PushBack (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.PushBackMoved
[       OK ] SmallVectorReferenceInvalidationTest/1.PushBackMoved (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.Resize
[       OK ] SmallVectorReferenceInvalidationTest/1.Resize (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.Append
[       OK ] SmallVectorReferenceInvalidationTest/1.Append (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.AppendRange
[       OK ] SmallVectorReferenceInvalidationTest/1.AppendRange (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.Assign
[       OK ] SmallVectorReferenceInvalidationTest/1.Assign (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.AssignRange
[       OK ] SmallVectorReferenceInvalidationTest/1.AssignRange (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.Insert
[       OK ] SmallVectorReferenceInvalidationTest/1.Insert (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.InsertMoved
[       OK ] SmallVectorReferenceInvalidationTest/1.InsertMoved (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.InsertN
[       OK ] SmallVectorReferenceInvalidationTest/1.InsertN (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.InsertRange
[       OK ] SmallVectorReferenceInvalidationTest/1.InsertRange (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.EmplaceBack
[       OK ] SmallVectorReferenceInvalidationTest/1.EmplaceBack (0 ms)
[----------] 12 tests from SmallVectorReferenceInvalidationTest/1 (0 ms total)

[----------] 1 test from SmallVectorInternalReferenceInvalidationTest/0, where TypeParam = c10::SmallVector<std::pair<int,int>,3u>
[ RUN      ] SmallVectorInternalReferenceInvalidationTest/0.EmplaceBack
[       OK ] SmallVectorInternalReferenceInvalidationTest/0.EmplaceBack (0 ms)
[----------] 1 test from SmallVectorInternalReferenceInvalidationTest/0 (0 ms total)

[----------] 1 test from SmallVectorInternalReferenceInvalidationTest/1, where TypeParam = c10::SmallVector<std::pair<(anonymous namespace)::Constructable,(anonymous namespace)::Constructable>,3u>
[ RUN      ] SmallVectorInternalReferenceInvalidationTest/1.EmplaceBack
[       OK ] SmallVectorInternalReferenceInvalidationTest/1.EmplaceBack (0 ms)
[----------] 1 test from SmallVectorInternalReferenceInvalidationTest/1 (0 ms total)

[----------] Global test environment tear-down
[==========] 221 tests from 15 test suites ran. (2 ms total)
[  PASSED  ] 221 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_string_util_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_string_util_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 12 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 6 tests from StringUtilTest
[ RUN      ] StringUtilTest.testStrNarrowSingle
[       OK ] StringUtilTest.testStrNarrowSingle (0 ms)
[ RUN      ] StringUtilTest.testStrWideSingle
[       OK ] StringUtilTest.testStrWideSingle (0 ms)
[ RUN      ] StringUtilTest.testStrWideSingleMultibyte
[       OK ] StringUtilTest.testStrWideSingleMultibyte (0 ms)
[ RUN      ] StringUtilTest.testStrWideEmpty
[       OK ] StringUtilTest.testStrWideEmpty (0 ms)
[ RUN      ] StringUtilTest.testStrMulti
[       OK ] StringUtilTest.testStrMulti (0 ms)
[ RUN      ] StringUtilTest.testStrEnum
[       OK ] StringUtilTest.testStrEnum (0 ms)
[----------] 6 tests from StringUtilTest (0 ms total)

[----------] 2 tests from tryToTest
[ RUN      ] tryToTest.Int64T
[       OK ] tryToTest.Int64T (0 ms)
[ RUN      ] tryToTest.Double
[       OK ] tryToTest.Double (0 ms)
[----------] 2 tests from tryToTest (0 ms total)

[----------] 4 tests from SplitTest
[ RUN      ] SplitTest.NormalCase
[       OK ] SplitTest.NormalCase (0 ms)
[ RUN      ] SplitTest.EmptyString
[       OK ] SplitTest.EmptyString (0 ms)
[ RUN      ] SplitTest.NoDelimiter
[       OK ] SplitTest.NoDelimiter (0 ms)
[ RUN      ] SplitTest.ConsecutiveDelimiters
[       OK ] SplitTest.ConsecutiveDelimiters (0 ms)
[----------] 4 tests from SplitTest (0 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 3 test suites ran. (1 ms total)
[  PASSED  ] 12 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_string_view_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_string_view_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from StringViewTest
[ RUN      ] StringViewTest.TransparentStringHash
[       OK ] StringViewTest.TransparentStringHash (0 ms)
[----------] 1 test from StringViewTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_tempfile_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_tempfile_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from TempFileTest
[ RUN      ] TempFileTest.MatchesExpectedPattern
[       OK ] TempFileTest.MatchesExpectedPattern (0 ms)
[----------] 1 test from TempFileTest (0 ms total)

[----------] 1 test from TempDirTest
[ RUN      ] TempDirTest.tryMakeTempdir
[       OK ] TempDirTest.tryMakeTempdir (0 ms)
[----------] 1 test from TempDirTest (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 2 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/c10_typeid_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_typeid_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 5 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 5 tests from TypeMetaTest
[ RUN      ] TypeMetaTest.TypeMetaStatic
[       OK ] TypeMetaTest.TypeMetaStatic (0 ms)
[ RUN      ] TypeMetaTest.Names
[       OK ] TypeMetaTest.Names (0 ms)
[ RUN      ] TypeMetaTest.TypeMeta
[       OK ] TypeMetaTest.TypeMeta (0 ms)
[ RUN      ] TypeMetaTest.CtorDtorAndCopy
[       OK ] TypeMetaTest.CtorDtorAndCopy (0 ms)
[ RUN      ] TypeMetaTest.Float16IsNotUint16
[       OK ] TypeMetaTest.Float16IsNotUint16 (0 ms)
[----------] 5 tests from TypeMetaTest (0 ms total)

[----------] Global test environment tear-down
[==========] 5 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 5 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/cpu_allocator_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_allocator_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from AllocatorTestCPU
[ RUN      ] AllocatorTestCPU.test_clone
[       OK ] AllocatorTestCPU.test_clone (3 ms)
[----------] 1 test from AllocatorTestCPU (3 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/cpu_generator_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_generator_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 16 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 16 tests from CPUGeneratorImpl
[ RUN      ] CPUGeneratorImpl.TestGeneratorDynamicCast
[       OK ] CPUGeneratorImpl.TestGeneratorDynamicCast (0 ms)
[ RUN      ] CPUGeneratorImpl.TestDefaultGenerator
[       OK ] CPUGeneratorImpl.TestDefaultGenerator (0 ms)
[ RUN      ] CPUGeneratorImpl.TestCloning
[       OK ] CPUGeneratorImpl.TestCloning (0 ms)
[ RUN      ] CPUGeneratorImpl.TestMultithreadingGetEngineOperator
[       OK ] CPUGeneratorImpl.TestMultithreadingGetEngineOperator (1 ms)
[ RUN      ] CPUGeneratorImpl.TestGetSetCurrentSeed
[       OK ] CPUGeneratorImpl.TestGetSetCurrentSeed (0 ms)
[ RUN      ] CPUGeneratorImpl.TestMultithreadingGetSetCurrentSeed
[       OK ] CPUGeneratorImpl.TestMultithreadingGetSetCurrentSeed (0 ms)
[ RUN      ] CPUGeneratorImpl.TestRNGForking
[       OK ] CPUGeneratorImpl.TestRNGForking (3 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineReproducibility
[       OK ] CPUGeneratorImpl.TestPhiloxEngineReproducibility (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineOffset1
[       OK ] CPUGeneratorImpl.TestPhiloxEngineOffset1 (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineOffset2
[       OK ] CPUGeneratorImpl.TestPhiloxEngineOffset2 (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineOffset3
[       OK ] CPUGeneratorImpl.TestPhiloxEngineOffset3 (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineIndex
[       OK ] CPUGeneratorImpl.TestPhiloxEngineIndex (0 ms)
[ RUN      ] CPUGeneratorImpl.TestMT19937EngineReproducibility
[       OK ] CPUGeneratorImpl.TestMT19937EngineReproducibility (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineReproducibilityRandN
[       OK ] CPUGeneratorImpl.TestPhiloxEngineReproducibilityRandN (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineSeedRandN
[       OK ] CPUGeneratorImpl.TestPhiloxEngineSeedRandN (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxDeterministic
[       OK ] CPUGeneratorImpl.TestPhiloxDeterministic (0 ms)
[----------] 16 tests from CPUGeneratorImpl (5 ms total)

[----------] Global test environment tear-down
[==========] 16 tests from 1 test suite ran. (5 ms total)
[  PASSED  ] 16 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/cpu_profiling_allocator_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_profiling_allocator_test
```

Exit: 0.

**Output:**

```text
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from CPUAllocationPlanTest
[ RUN      ] CPUAllocationPlanTest.with_control_flow
[       OK ] CPUAllocationPlanTest.with_control_flow (32 ms)
[ RUN      ] CPUAllocationPlanTest.with_profiling_alloc
[       OK ] CPUAllocationPlanTest.with_profiling_alloc (29 ms)
[----------] 2 tests from CPUAllocationPlanTest (62 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (62 ms total)
[  PASSED  ] 2 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/cpu_rng_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_rng_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 22 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 22 tests from RNGTest
[ RUN      ] RNGTest.RandomFromTo
[       OK ] RNGTest.RandomFromTo (12 ms)
[ RUN      ] RNGTest.Random
[       OK ] RNGTest.Random (0 ms)
[ RUN      ] RNGTest.Random64bits
[       OK ] RNGTest.Random64bits (0 ms)
[ RUN      ] RNGTest.Normal
[       OK ] RNGTest.Normal (0 ms)
[ RUN      ] RNGTest.Normal_float_Tensor_out
[       OK ] RNGTest.Normal_float_Tensor_out (3 ms)
[ RUN      ] RNGTest.Normal_Tensor_float_out
[       OK ] RNGTest.Normal_Tensor_float_out (0 ms)
[ RUN      ] RNGTest.Normal_Tensor_Tensor_out
[       OK ] RNGTest.Normal_Tensor_Tensor_out (0 ms)
[ RUN      ] RNGTest.Normal_float_Tensor
[       OK ] RNGTest.Normal_float_Tensor (0 ms)
[ RUN      ] RNGTest.Normal_Tensor_float
[       OK ] RNGTest.Normal_Tensor_float (0 ms)
[ RUN      ] RNGTest.Normal_Tensor_Tensor
[       OK ] RNGTest.Normal_Tensor_Tensor (0 ms)
[ RUN      ] RNGTest.Uniform
[       OK ] RNGTest.Uniform (0 ms)
[ RUN      ] RNGTest.Cauchy
[       OK ] RNGTest.Cauchy (0 ms)
[ RUN      ] RNGTest.LogNormal
[       OK ] RNGTest.LogNormal (0 ms)
[ RUN      ] RNGTest.Geometric
[       OK ] RNGTest.Geometric (0 ms)
[ RUN      ] RNGTest.Exponential
[       OK ] RNGTest.Exponential (0 ms)
[ RUN      ] RNGTest.Bernoulli_Tensor
[       OK ] RNGTest.Bernoulli_Tensor (0 ms)
[ RUN      ] RNGTest.Bernoulli_scalar
[       OK ] RNGTest.Bernoulli_scalar (0 ms)
[ RUN      ] RNGTest.Bernoulli
[       OK ] RNGTest.Bernoulli (0 ms)
[ RUN      ] RNGTest.Bernoulli_2
[       OK ] RNGTest.Bernoulli_2 (0 ms)
[ RUN      ] RNGTest.Bernoulli_p
[       OK ] RNGTest.Bernoulli_p (0 ms)
[ RUN      ] RNGTest.Bernoulli_p_2
[       OK ] RNGTest.Bernoulli_p_2 (0 ms)
[ RUN      ] RNGTest.Bernoulli_out
[       OK ] RNGTest.Bernoulli_out (0 ms)
[----------] 22 tests from RNGTest (18 ms total)

[----------] Global test environment tear-down
[==========] 22 tests from 1 test suite ran. (18 ms total)
[  PASSED  ] 22 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/dlconvertor_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/dlconvertor_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 2 tests from TestDlconvertor
[ RUN      ] TestDlconvertor.TestDlconvertor
[       OK ] TestDlconvertor.TestDlconvertor (0 ms)
[ RUN      ] TestDlconvertor.TestDlconvertorNoStrides
[       OK ] TestDlconvertor.TestDlconvertorNoStrides (0 ms)
[----------] 2 tests from TestDlconvertor (0 ms total)

[----------] 2 tests from TestDlconvertorUnversioned
[ RUN      ] TestDlconvertorUnversioned.TestDlconvertor
[       OK ] TestDlconvertorUnversioned.TestDlconvertor (0 ms)
[ RUN      ] TestDlconvertorUnversioned.TestDlconvertorNoStrides
[       OK ] TestDlconvertorUnversioned.TestDlconvertorNoStrides (0 ms)
[----------] 2 tests from TestDlconvertorUnversioned (0 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 4 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/extension_backend_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/extension_backend_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from BackendExtensionTest
[ RUN      ] BackendExtensionTest.TestRegisterOp
[       OK ] BackendExtensionTest.TestRegisterOp (0 ms)
[----------] 1 test from BackendExtensionTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/functional_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/functional_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 9 tests from FMapTest
[ RUN      ] FMapTest.RvalueVectorReusesStorageForSameType
[       OK ] FMapTest.RvalueVectorReusesStorageForSameType (0 ms)
[ RUN      ] FMapTest.RvalueBoolVectorSupportsProxyReferences
[       OK ] FMapTest.RvalueBoolVectorSupportsProxyReferences (0 ms)
[ RUN      ] FMapTest.RvalueVectorConsumesElementsWhenCallableAcceptsValue
[       OK ] FMapTest.RvalueVectorConsumesElementsWhenCallableAcceptsValue (0 ms)
[ RUN      ] FMapTest.RvalueVectorSupportsConstReferenceCallable
[       OK ] FMapTest.RvalueVectorSupportsConstReferenceCallable (0 ms)
[ RUN      ] FMapTest.RvalueVectorFallsBackToLvalueCallable
[       OK ] FMapTest.RvalueVectorFallsBackToLvalueCallable (0 ms)
[ RUN      ] FMapTest.RvalueVectorPrefersRvalueOverload
[       OK ] FMapTest.RvalueVectorPrefersRvalueOverload (0 ms)
[ RUN      ] FMapTest.RvalueVectorFallsBackForCopyOnlyByValueCallable
[       OK ] FMapTest.RvalueVectorFallsBackForCopyOnlyByValueCallable (0 ms)
[ RUN      ] FMapTest.RvalueVectorConstructorConsumesElements
[       OK ] FMapTest.RvalueVectorConstructorConsumesElements (0 ms)
[ RUN      ] FMapTest.RvalueVectorConstructorReusesStorageForSameType
[       OK ] FMapTest.RvalueVectorConstructorReusesStorageForSameType (0 ms)
[----------] 9 tests from FMapTest (0 ms total)

[----------] 4 tests from FilterTest
[ RUN      ] FilterTest.RvalueVectorReusesStorage
[       OK ] FilterTest.RvalueVectorReusesStorage (0 ms)
[ RUN      ] FilterTest.RvalueVectorSupportsMoveOnlyElements
[       OK ] FilterTest.RvalueVectorSupportsMoveOnlyElements (0 ms)
[ RUN      ] FilterTest.RvalueVectorFallsBackForCopyOnlyElements
[       OK ] FilterTest.RvalueVectorFallsBackForCopyOnlyElements (0 ms)
[ RUN      ] FilterTest.RvalueBoolVectorSupportsProxyReferences
[       OK ] FilterTest.RvalueBoolVectorSupportsProxyReferences (0 ms)
[----------] 4 tests from FilterTest (0 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 13 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/half_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/half_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 9 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 8 tests from TestHalf
[ RUN      ] TestHalf.Arithmetic
[       OK ] TestHalf.Arithmetic (0 ms)
[ RUN      ] TestHalf.Comparisons
[       OK ] TestHalf.Comparisons (0 ms)
[ RUN      ] TestHalf.Cast
[       OK ] TestHalf.Cast (0 ms)
[ RUN      ] TestHalf.Construction
[       OK ] TestHalf.Construction (0 ms)
[ RUN      ] TestHalf.Half2String
[       OK ] TestHalf.Half2String (0 ms)
[ RUN      ] TestHalf.HalfNumericLimits
[       OK ] TestHalf.HalfNumericLimits (0 ms)
[ RUN      ] TestHalf.CommonMath
[       OK ] TestHalf.CommonMath (0 ms)
[ RUN      ] TestHalf.ComplexHalf
[       OK ] TestHalf.ComplexHalf (0 ms)
[----------] 8 tests from TestHalf (0 ms total)

[----------] 1 test from TestBFloat16
[ RUN      ] TestBFloat16.BFloat16NumericLimits
[       OK ] TestBFloat16.BFloat16NumericLimits (0 ms)
[----------] 1 test from TestBFloat16 (0 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 9 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/index_kernel_utils_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/index_kernel_utils_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from IndexerTest
[ RUN      ] IndexerTest.GathersExpectedElements
[       OK ] IndexerTest.GathersExpectedElements (0 ms)
[----------] 1 test from IndexerTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/ivalue_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/ivalue_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 41 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 37 tests from IValueTest
[ RUN      ] IValueTest.Basic
[       OK ] IValueTest.Basic (3 ms)
[ RUN      ] IValueTest.BasicStorage
[       OK ] IValueTest.BasicStorage (0 ms)
[ RUN      ] IValueTest.ComplexDict
[       OK ] IValueTest.ComplexDict (0 ms)
[ RUN      ] IValueTest.Swap
[       OK ] IValueTest.Swap (0 ms)
[ RUN      ] IValueTest.CopyConstruct
[       OK ] IValueTest.CopyConstruct (0 ms)
[ RUN      ] IValueTest.MoveConstruct
[       OK ] IValueTest.MoveConstruct (0 ms)
[ RUN      ] IValueTest.CopyAssign
[       OK ] IValueTest.CopyAssign (0 ms)
[ RUN      ] IValueTest.MoveAssign
[       OK ] IValueTest.MoveAssign (0 ms)
[ RUN      ] IValueTest.Tuple
[       OK ] IValueTest.Tuple (0 ms)
[ RUN      ] IValueTest.unsafeRemoveAttr
[       OK ] IValueTest.unsafeRemoveAttr (0 ms)
… 22 output lines omitted here; the complete original log is linked below …
[ RUN      ] IValueTest.DictEqualityDifferentOrder
[       OK ] IValueTest.DictEqualityDifferentOrder (0 ms)
[ RUN      ] IValueTest.ListNestedEquality
[       OK ] IValueTest.ListNestedEquality (0 ms)
[ RUN      ] IValueTest.StreamEquality
[       OK ] IValueTest.StreamEquality (0 ms)
[ RUN      ] IValueTest.EnumEquality
[       OK ] IValueTest.EnumEquality (0 ms)
[ RUN      ] IValueTest.isPtrType
[       OK ] IValueTest.isPtrType (0 ms)
[ RUN      ] IValueTest.isAliasOf
[       OK ] IValueTest.isAliasOf (0 ms)
[ RUN      ] IValueTest.toSymIntList
[       OK ] IValueTest.toSymIntList (0 ms)
[ RUN      ] IValueTest.toSymIntListTemplate
[       OK ] IValueTest.toSymIntListTemplate (0 ms)
[ RUN      ] IValueTest.toSymIntVector
[       OK ] IValueTest.toSymIntVector (0 ms)
[ RUN      ] IValueTest.internalToPointer
[       OK ] IValueTest.internalToPointer (0 ms)
[ RUN      ] IValueTest.IdentityComparisonAndHashing
[       OK ] IValueTest.IdentityComparisonAndHashing (0 ms)
[ RUN      ] IValueTest.IdentityAndHashing_SparseCOO
[       OK ] IValueTest.IdentityAndHashing_SparseCOO (3 ms)
[ RUN      ] IValueTest.getSubValues
[       OK ] IValueTest.getSubValues (0 ms)
[ RUN      ] IValueTest.ScalarBool
[       OK ] IValueTest.ScalarBool (0 ms)
[ RUN      ] IValueTest.ToWeakAndBack
[       OK ] IValueTest.ToWeakAndBack (0 ms)
[ RUN      ] IValueTest.UseCountCornerCases
[       OK ] IValueTest.UseCountCornerCases (0 ms)
[----------] 37 tests from IValueTest (9 ms total)

[----------] 4 tests from TupleElementsTest
[ RUN      ] TupleElementsTest.Basic
[       OK ] TupleElementsTest.Basic (0 ms)
[ RUN      ] TupleElementsTest.Resize
[       OK ] TupleElementsTest.Resize (0 ms)
[ RUN      ] TupleElementsTest.CopyAndMoveConstruct
[       OK ] TupleElementsTest.CopyAndMoveConstruct (0 ms)
[ RUN      ] TupleElementsTest.CopyAndMoveAssign
[       OK ] TupleElementsTest.CopyAndMoveAssign (0 ms)
[----------] 4 tests from TupleElementsTest (0 ms total)

[----------] Global test environment tear-down
[==========] 41 tests from 2 test suites ran. (9 ms total)
[  PASSED  ] 41 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/kernel_function_legacy_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_function_legacy_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 48 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 48 tests from OperatorRegistrationTestLegacyFunctionBasedKernel
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled (0 ms)
… 33 output lines omitted here; the complete original log is linked below …
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithStringListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (6 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (3 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (16 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (8 ms)
[----------] 48 tests from OperatorRegistrationTestLegacyFunctionBasedKernel (46 ms total)

[----------] Global test environment tear-down
[==========] 48 tests from 1 test suite ran. (46 ms total)
[  PASSED  ] 48 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/kernel_function_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_function_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 37 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 36 tests from OperatorRegistrationTestFunctionBasedKernel
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenCatchAllKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenCatchAllKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled (0 ms)
… 14 output lines omitted here; the complete original log is linked below …
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (6 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (4 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (10 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (8 ms)
[----------] 36 tests from OperatorRegistrationTestFunctionBasedKernel (37 ms total)

[----------] 1 test from NewOperatorRegistrationTestFunctionBasedKernel
[ RUN      ] NewOperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] NewOperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (0 ms)
[----------] 1 test from NewOperatorRegistrationTestFunctionBasedKernel (0 ms total)

[----------] Global test environment tear-down
[==========] 37 tests from 2 test suites ran. (38 ms total)
[  PASSED  ] 37 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_legacy_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_legacy_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 48 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 48 tests from OperatorRegistrationTestLegacyLambdaBasedKernel
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled (0 ms)
… 33 output lines omitted here; the complete original log is linked below …
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithStringListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (3 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (10 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (8 ms)
[----------] 48 tests from OperatorRegistrationTestLegacyLambdaBasedKernel (39 ms total)

[----------] Global test environment tear-down
[==========] 48 tests from 1 test suite ran. (39 ms total)
[  PASSED  ] 48 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 36 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 36 tests from OperatorRegistrationTestLambdaBasedKernel
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenOutOfLineKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenOutOfLineKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled (0 ms)
… 9 output lines omitted here; the complete original log is linked below …
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (4 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (2 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (10 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (7 ms)
[----------] 36 tests from OperatorRegistrationTestLambdaBasedKernel (34 ms total)

[----------] Global test environment tear-down
[==========] 36 tests from 1 test suite ran. (34 ms total)
[  PASSED  ] 36 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/kernel_stackbased_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_stackbased_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 9 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 9 tests from OperatorRegistrationTestStackBasedKernel
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenFailsBecauseItCannotInferFromStackBasedKernel
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenFailsBecauseItCannotInferFromStackBasedKernel (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanAlsoBeCalledUnboxed
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanAlsoBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.callKernelsWithDispatchKeySetConvention_redispatchesToLowerPriorityKernels
[       OK ] OperatorRegistrationTestStackBasedKernel.callKernelsWithDispatchKeySetConvention_redispatchesToLowerPriorityKernels (9 ms)
[----------] 9 tests from OperatorRegistrationTestStackBasedKernel (12 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 1 test suite ran. (12 ms total)
[  PASSED  ] 9 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/lazy_tensor_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/lazy_tensor_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from XlaTensorTest
[ RUN      ] XlaTensorTest.TestNoStorage
[       OK ] XlaTensorTest.TestNoStorage (0 ms)
[----------] 1 test from XlaTensorTest (0 ms total)

[----------] 1 test from LazyTensorTest
[ RUN      ] LazyTensorTest.TestNoStorage
[       OK ] LazyTensorTest.TestNoStorage (0 ms)
[----------] 1 test from LazyTensorTest (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 2 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/legacy_vmap_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/legacy_vmap_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 23 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 23 tests from VmapTest
[ RUN      ] VmapTest.TestBatchedTensor
[       OK ] VmapTest.TestBatchedTensor (2 ms)
[ RUN      ] VmapTest.TestBatchedTensorMaxLevel
[       OK ] VmapTest.TestBatchedTensorMaxLevel (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorActualDim
[       OK ] VmapTest.TestBatchedTensorActualDim (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransform
[       OK ] VmapTest.TestMultiBatchVmapTransform (0 ms)
[ RUN      ] VmapTest.TestVmapPhysicalViewGetPhysicalDim
[       OK ] VmapTest.TestVmapPhysicalViewGetPhysicalDim (0 ms)
[ RUN      ] VmapTest.TestVmapPhysicalViewGetPhysicalDims
[       OK ] VmapTest.TestVmapPhysicalViewGetPhysicalDims (0 ms)
[ RUN      ] VmapTest.TestVmapPhysicalViewNewLogicalFromPhysical
[       OK ] VmapTest.TestVmapPhysicalViewNewLogicalFromPhysical (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorSum
[       OK ] VmapTest.TestBatchedTensorSum (0 ms)
[ RUN      ] VmapTest.TestBroadcastingVmapTransformBatchedBatched
[       OK ] VmapTest.TestBroadcastingVmapTransformBatchedBatched (0 ms)
[ RUN      ] VmapTest.TestBroadcastingVmapTransformBatchedUnbatched
[       OK ] VmapTest.TestBroadcastingVmapTransformBatchedUnbatched (0 ms)
[ RUN      ] VmapTest.TestBroadcastingVmapTransformMaxLevels
[       OK ] VmapTest.TestBroadcastingVmapTransformMaxLevels (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorMul
[       OK ] VmapTest.TestBatchedTensorMul (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorSize
[       OK ] VmapTest.TestBatchedTensorSize (0 ms)
[ RUN      ] VmapTest.TestVmapPhysicalViewGetPhysicalShape
[       OK ] VmapTest.TestVmapPhysicalViewGetPhysicalShape (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorExpand
[       OK ] VmapTest.TestBatchedTensorExpand (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorUnsqueeze
[       OK ] VmapTest.TestBatchedTensorUnsqueeze (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorSqueeze
[       OK ] VmapTest.TestBatchedTensorSqueeze (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorTranspose
[       OK ] VmapTest.TestBatchedTensorTranspose (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorPermute
[       OK ] VmapTest.TestBatchedTensorPermute (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformBatchedBatched
[       OK ] VmapTest.TestMultiBatchVmapTransformBatchedBatched (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformBatchedUnbatched
[       OK ] VmapTest.TestMultiBatchVmapTransformBatchedUnbatched (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformMaxLevels
[       OK ] VmapTest.TestMultiBatchVmapTransformMaxLevels (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformMultipleTensors
[       OK ] VmapTest.TestMultiBatchVmapTransformMultipleTensors (0 ms)
[----------] 23 tests from VmapTest (9 ms total)

[----------] Global test environment tear-down
[==========] 23 tests from 1 test suite ran. (9 ms total)
[  PASSED  ] 23 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/make_boxed_from_unboxed_functor_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/make_boxed_from_unboxed_functor_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 39 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 39 tests from OperatorRegistrationTestFunctorBasedKernel
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
… 15 output lines omitted here; the complete original log is linked below …
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTupleInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTupleInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithCache_thenCacheIsKeptCorrectly
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithCache_thenCacheIsKeptCorrectly (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithConstructorArg_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithConstructorArg_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleConstructorArgs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleConstructorArgs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredCatchAllWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredCatchAllWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (2 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (9 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (8 ms)
[----------] 39 tests from OperatorRegistrationTestFunctorBasedKernel (33 ms total)

[----------] Global test environment tear-down
[==========] 39 tests from 1 test suite ran. (33 ms total)
[  PASSED  ] 39 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/math_kernel_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/math_kernel_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 6 tests from MathKernelTest
[ RUN      ] MathKernelTest.NativeGroupNorm
[       OK ] MathKernelTest.NativeGroupNorm (10 ms)
[ RUN      ] MathKernelTest.NativeLayerNorm
[       OK ] MathKernelTest.NativeLayerNorm (3 ms)
[ RUN      ] MathKernelTest.Addr
[       OK ] MathKernelTest.Addr (1 ms)
[ RUN      ] MathKernelTest.SiluBackward
[       OK ] MathKernelTest.SiluBackward (0 ms)
[ RUN      ] MathKernelTest.MishBackward
[       OK ] MathKernelTest.MishBackward (0 ms)
[ RUN      ] MathKernelTest.Bmm
[       OK ] MathKernelTest.Bmm (0 ms)
[----------] 6 tests from MathKernelTest (17 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (18 ms total)
[  PASSED  ] 6 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/memory_format_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/memory_format_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from MemoryFormatTest
[ RUN      ] MemoryFormatTest.SetMemoryFormat
[       OK ] MemoryFormatTest.SetMemoryFormat (2 ms)
[ RUN      ] MemoryFormatTest.TransposeMemoryFormat
[       OK ] MemoryFormatTest.TransposeMemoryFormat (0 ms)
[ RUN      ] MemoryFormatTest.SliceStepTwoMemoryFormat
[       OK ] MemoryFormatTest.SliceStepTwoMemoryFormat (0 ms)
[ RUN      ] MemoryFormatTest.SliceFirstMemoryFormat
[       OK ] MemoryFormatTest.SliceFirstMemoryFormat (0 ms)
[----------] 4 tests from MemoryFormatTest (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (2 ms total)
[  PASSED  ] 4 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/memory_overlapping_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/memory_overlapping_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 6 tests from MemoryOverlapTest
[ RUN      ] MemoryOverlapTest.TensorExpanded
[       OK ] MemoryOverlapTest.TensorExpanded (0 ms)
[ RUN      ] MemoryOverlapTest.ScalarExpanded
[       OK ] MemoryOverlapTest.ScalarExpanded (0 ms)
[ RUN      ] MemoryOverlapTest.NonContiguousTensor
[       OK ] MemoryOverlapTest.NonContiguousTensor (2 ms)
[ RUN      ] MemoryOverlapTest.NonContiguousExpandedTensor
[       OK ] MemoryOverlapTest.NonContiguousExpandedTensor (0 ms)
[ RUN      ] MemoryOverlapTest.ContiguousTensor
[       OK ] MemoryOverlapTest.ContiguousTensor (0 ms)
[ RUN      ] MemoryOverlapTest.ContiguousExpandedTensor
[       OK ] MemoryOverlapTest.ContiguousExpandedTensor (0 ms)
[----------] 6 tests from MemoryOverlapTest (3 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (3 ms total)
[  PASSED  ] 6 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/mobile_memory_cleanup — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/mobile_memory_cleanup
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
This test program does NOT link in any test case. Please make sure this is intended.
[==========] Running 0 tests from 0 test suites.
[==========] 0 tests from 0 test suites ran. (0 ms total)
[  PASSED  ] 0 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/native_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/native_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from TestNative
[ RUN      ] TestNative.NativeTestCPU
[W1216 17:50:39.049106608 TensorCompare.cpp:691] Warning: where received a uint8 condition tensor. This behavior is deprecated and will be removed in a future version of PyTorch. Use a boolean condition instead. (function operator())
[       OK ] TestNative.NativeTestCPU (6 ms)
[ RUN      ] TestNative.NativeTestGPU
[       OK ] TestNative.NativeTestGPU (0 ms)
[----------] 2 tests from TestNative (6 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (7 ms total)
[  PASSED  ] 2 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/op_allowlist_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/op_allowlist_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
This test program does NOT link in any test case. Please make sure this is intended.
[==========] Running 0 tests from 0 test suites.
[==========] 0 tests from 0 test suites ran. (0 ms total)
[  PASSED  ] 0 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/op_registration_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/op_registration_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 79 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 51 tests from OperatorRegistrationTest
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithSchemaBeforeKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithSchemaBeforeKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithSchemaAfterKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithSchemaAfterKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithNameBeforeKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithNameBeforeKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithNameAfterKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithNameAfterKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithoutSchema_thenFails
[       OK ] OperatorRegistrationTest.whenRegisteringWithoutSchema_thenFails (0 ms)
[ RUN      ] OperatorRegistrationTest.whenCallingOpWithWrongDispatchKey_thenFails
[       OK ] OperatorRegistrationTest.whenCallingOpWithWrongDispatchKey_thenFails (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithCatchallKernel_whenCallingOp_thenCallsCatchallKernel
[       OK ] OperatorRegistrationTest.givenOpWithCatchallKernel_whenCallingOp_thenCallsCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithDispatchedKernelOutOfScope_whenRegisteringCatchallKernelAndCallingOp_thenCallsCatchallKernel
[       OK ] OperatorRegistrationTest.givenOpWithDispatchedKernelOutOfScope_whenRegisteringCatchallKernelAndCallingOp_thenCallsCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithCatchallKernelOutOfScope_whenRegisteringDispatchedKernelAndCallingOp_thenCallsCatchallKernel
[       OK ] OperatorRegistrationTest.givenOpWithCatchallKernelOutOfScope_whenRegisteringDispatchedKernelAndCallingOp_thenCallsCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithSchema_thenOnlyRegistersSchema
[       OK ] OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithSchema_thenOnlyRegistersSchema (0 ms)
… 105 output lines omitted here; the complete original log is linked below …
[ RUN      ] NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradAndCatchAllKernel
[W1216 17:50:40.971209576 OperatorEntry.cpp:215] Warning: Warning only once for all operators,  other operators may also be overridden.
  Overriding a previously registered kernel for the same operator and the same dispatch key
  operator: test::fn(Tensor _0) -> Tensor _0
    registered at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/aten/src/ATen/core/op_registration/op_registration_test.cpp:1456
  dispatch key: (catch all)
  previous kernel: registered at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/aten/src/ATen/core/op_registration/op_registration_test.cpp:1456
       new kernel: registered at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/aten/src/ATen/core/op_registration/op_registration_test.cpp:1456 (function operator())
[       OK ] NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradAndCatchAllKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.AutogradBackendOverridesCompositeImplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.AutogradBackendOverridesCompositeImplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.BackendOverridesCompositeImplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.BackendOverridesCompositeImplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradAndCompositeImplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradAndCompositeImplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.BackendOverridesCompositeExplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.BackendOverridesCompositeExplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatch
[       OK ] NewOperatorRegistrationTest.dispatch (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchAutogradPrecedence
[       OK ] NewOperatorRegistrationTest.dispatchAutogradPrecedence (0 ms)
[ RUN      ] NewOperatorRegistrationTest.throwsWhenRegisterToBackendMapsToAutogradOther
[       OK ] NewOperatorRegistrationTest.throwsWhenRegisterToBackendMapsToAutogradOther (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchMultipleTensors
[       OK ] NewOperatorRegistrationTest.dispatchMultipleTensors (4 ms)
[ RUN      ] NewOperatorRegistrationTest.registerCompositeImplicitAutogradWithCPUKernel_andCallAutogradOtherKernel_callsComposite
[       OK ] NewOperatorRegistrationTest.registerCompositeImplicitAutogradWithCPUKernel_andCallAutogradOtherKernel_callsComposite (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchMultiple
[       OK ] NewOperatorRegistrationTest.dispatchMultiple (0 ms)
[ RUN      ] NewOperatorRegistrationTest.fallback
[       OK ] NewOperatorRegistrationTest.fallback (6 ms)
[ RUN      ] NewOperatorRegistrationTest.BackendSelectRedispatchesToCPU
[       OK ] NewOperatorRegistrationTest.BackendSelectRedispatchesToCPU (0 ms)
[ RUN      ] NewOperatorRegistrationTest.TorchLibraryTwiceIsError
[       OK ] NewOperatorRegistrationTest.TorchLibraryTwiceIsError (1 ms)
[ RUN      ] NewOperatorRegistrationTest.CppFunction
[       OK ] NewOperatorRegistrationTest.CppFunction (1 ms)
[ RUN      ] NewOperatorRegistrationTest.testDelayedListener
[       OK ] NewOperatorRegistrationTest.testDelayedListener (0 ms)
[ RUN      ] NewOperatorRegistrationTest.testImplNoDefGetsCaught
[       OK ] NewOperatorRegistrationTest.testImplNoDefGetsCaught (0 ms)
[----------] 28 tests from NewOperatorRegistrationTest (31 ms total)

[----------] Global test environment tear-down
[==========] 79 tests from 2 test suites ran. (208 ms total)
[  PASSED  ] 79 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/operator_name_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/operator_name_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from OperatorNameTest
[ RUN      ] OperatorNameTest.SetNamespaceIfNotSetWithoutExistingNamespace
[       OK ] OperatorNameTest.SetNamespaceIfNotSetWithoutExistingNamespace (0 ms)
[ RUN      ] OperatorNameTest.SetNamespaceIfNotSetWithExistingNamespace
[       OK ] OperatorNameTest.SetNamespaceIfNotSetWithExistingNamespace (0 ms)
[----------] 2 tests from OperatorNameTest (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 2 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/operators_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/operators_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from OperatorsTest
[ RUN      ] OperatorsTest.TestFunctionDecltype
[       OK ] OperatorsTest.TestFunctionDecltype (1 ms)
[ RUN      ] OperatorsTest.TestMethodOnlyDecltype
[       OK ] OperatorsTest.TestMethodOnlyDecltype (0 ms)
[ RUN      ] OperatorsTest.Test_ATEN_FN
[       OK ] OperatorsTest.Test_ATEN_FN (0 ms)
[ RUN      ] OperatorsTest.TestOutVariantIsFaithful
[       OK ] OperatorsTest.TestOutVariantIsFaithful (0 ms)
[----------] 4 tests from OperatorsTest (1 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (1 ms total)
[  PASSED  ] 4 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/packedtensoraccessor_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/packedtensoraccessor_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from PackedtensoraccessorTest
[ RUN      ] PackedtensoraccessorTest.TransposeTest
[       OK ] PackedtensoraccessorTest.TransposeTest (2 ms)
[----------] 1 test from PackedtensoraccessorTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/pow_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/pow_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 13 tests from PowTest
[ RUN      ] PowTest.IntTensorPowAllScalars
[       OK ] PowTest.IntTensorPowAllScalars (9 ms)
[ RUN      ] PowTest.LongTensorPowAllScalars
[       OK ] PowTest.LongTensorPowAllScalars (8 ms)
[ RUN      ] PowTest.FloatTensorPowAllScalars
[       OK ] PowTest.FloatTensorPowAllScalars (13 ms)
[ RUN      ] PowTest.DoubleTensorPowAllScalars
[       OK ] PowTest.DoubleTensorPowAllScalars (5 ms)
[ RUN      ] PowTest.IntScalarPowAllTensors
[       OK ] PowTest.IntScalarPowAllTensors (2 ms)
[ RUN      ] PowTest.LongScalarPowAllTensors
[       OK ] PowTest.LongScalarPowAllTensors (2 ms)
[ RUN      ] PowTest.FloatScalarPowAllTensors
[       OK ] PowTest.FloatScalarPowAllTensors (1 ms)
[ RUN      ] PowTest.DoubleScalarPowAllTensors
[       OK ] PowTest.DoubleScalarPowAllTensors (0 ms)
[ RUN      ] PowTest.IntTensorPowIntTensor
[       OK ] PowTest.IntTensorPowIntTensor (1 ms)
[ RUN      ] PowTest.LongTensorPowLongTensor
[       OK ] PowTest.LongTensorPowLongTensor (0 ms)
[ RUN      ] PowTest.FloatTensorPowFloatTensor
[       OK ] PowTest.FloatTensorPowFloatTensor (0 ms)
[ RUN      ] PowTest.DoubleTensorPowDoubleTensor
[       OK ] PowTest.DoubleTensorPowDoubleTensor (0 ms)
[ RUN      ] PowTest.TestIntegralPow
[       OK ] PowTest.TestIntegralPow (0 ms)
[----------] 13 tests from PowTest (48 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 1 test suite ran. (48 ms total)
[  PASSED  ] 13 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/quantized_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/quantized_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 9 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 9 tests from TestQTensor
[ RUN      ] TestQTensor.QuantDequantAPIs
[W1216 17:50:42.861583479 Quantizer.cpp:116] Warning: torch.quantize_per_tensor, torch.quantize_per_channel and other quantized tensor creation functions that produce tensors with dtype torch.quint8, torch.qint8, and torch.qint32 are deprecated and will be removed in a future PyTorch release. Please see https://github.com/pytorch/pytorch/issues/184982 for more information. (function operator())
[       OK ] TestQTensor.QuantDequantAPIs (2 ms)
[ RUN      ] TestQTensor.RoundingMode
[       OK ] TestQTensor.RoundingMode (0 ms)
[ RUN      ] TestQTensor.Item
[       OK ] TestQTensor.Item (0 ms)
[ RUN      ] TestQTensor.EmptyQuantized
[       OK ] TestQTensor.EmptyQuantized (0 ms)
[ RUN      ] TestQTensor.EmptyPerchannelQuantized
[       OK ] TestQTensor.EmptyPerchannelQuantized (0 ms)
[ RUN      ] TestQTensor.QuantizePerChannel4d
[       OK ] TestQTensor.QuantizePerChannel4d (0 ms)
[ RUN      ] TestQTensor.QuantizePerChannel4dChannelsLast
[       OK ] TestQTensor.QuantizePerChannel4dChannelsLast (8 ms)
[ RUN      ] TestQTensor.FromBlobQuantizedPerTensor
[       OK ] TestQTensor.FromBlobQuantizedPerTensor (0 ms)
[ RUN      ] TestQTensor.FromBlobQuantizedPerChannel
[       OK ] TestQTensor.FromBlobQuantizedPerChannel (0 ms)
[----------] 9 tests from TestQTensor (11 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 1 test suite ran. (11 ms total)
[  PASSED  ] 9 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/reduce_ops_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/reduce_ops_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from ReduceOpsTest
[ RUN      ] ReduceOpsTest.MaxValuesAndMinValues
[       OK ] ReduceOpsTest.MaxValuesAndMinValues (0 ms)
[----------] 1 test from ReduceOpsTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/reportMemoryUsage_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/reportMemoryUsage_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from DefaultCPUAllocator
[ RUN      ] DefaultCPUAllocator.check_reporter
[       OK ] DefaultCPUAllocator.check_reporter (0 ms)
[----------] 1 test from DefaultCPUAllocator (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/scalar_tensor_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/scalar_tensor_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from TestScalarTensor
[ RUN      ] TestScalarTensor.TestScalarTensorCPU
[       OK ] TestScalarTensor.TestScalarTensorCPU (10 ms)
[ RUN      ] TestScalarTensor.TestScalarTensorCUDA
[       OK ] TestScalarTensor.TestScalarTensorCUDA (0 ms)
[ RUN      ] TestScalarTensor.TestScalarTensorMPS
[       OK ] TestScalarTensor.TestScalarTensorMPS (0 ms)
[----------] 3 tests from TestScalarTensor (10 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (11 ms total)
[  PASSED  ] 3 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/scalar_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/scalar_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from TestScalar
[ RUN      ] TestScalar.TestScalar
H2: 3 257 3 1
[       OK ] TestScalar.TestScalar (3 ms)
[ RUN      ] TestScalar.TestConj
[       OK ] TestScalar.TestConj (0 ms)
[ RUN      ] TestScalar.TestEqual
[       OK ] TestScalar.TestEqual (0 ms)
[ RUN      ] TestScalar.TestFormatting
[       OK ] TestScalar.TestFormatting (0 ms)
[----------] 4 tests from TestScalar (4 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (4 ms total)
[  PASSED  ] 4 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/stride_properties_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/stride_properties_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from StridePropertiesTest
[ RUN      ] StridePropertiesTest.StrideIndicesTest
[       OK ] StridePropertiesTest.StrideIndicesTest (2 ms)
[ RUN      ] StridePropertiesTest.ZeroStrideIndicesEagerConsistencyTest
[       OK ] StridePropertiesTest.ZeroStrideIndicesEagerConsistencyTest (0 ms)
[ RUN      ] StridePropertiesTest.ExpandedStrideIndicesTest
[       OK ] StridePropertiesTest.ExpandedStrideIndicesTest (0 ms)
[ RUN      ] StridePropertiesTest.SlicedStrideIndicesTest
[       OK ] StridePropertiesTest.SlicedStrideIndicesTest (0 ms)
[----------] 4 tests from StridePropertiesTest (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (3 ms total)
[  PASSED  ] 4 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/tensor_iterator_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/tensor_iterator_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 67 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 67 tests from TensorIteratorTest
[ RUN      ] TensorIteratorTest.CPUScalar
[       OK ] TensorIteratorTest.CPUScalar (0 ms)
[ RUN      ] TensorIteratorTest.CPUScalarInputs
[       OK ] TensorIteratorTest.CPUScalarInputs (0 ms)
[ RUN      ] TensorIteratorTest.MixedDevices
[       OK ] TensorIteratorTest.MixedDevices (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Byte
[       OK ] TensorIteratorTest.SerialLoopUnary_Byte (2 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Char
[       OK ] TensorIteratorTest.SerialLoopUnary_Char (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Short
[       OK ] TensorIteratorTest.SerialLoopUnary_Short (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Int
[       OK ] TensorIteratorTest.SerialLoopUnary_Int (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Long
[       OK ] TensorIteratorTest.SerialLoopUnary_Long (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Float
[       OK ] TensorIteratorTest.SerialLoopUnary_Float (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Double
[       OK ] TensorIteratorTest.SerialLoopUnary_Double (0 ms)
… 71 output lines omitted here; the complete original log is linked below …
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Byte (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Char
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Char (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Short
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Short (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Int
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Int (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Long
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Long (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Float
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Float (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Double
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Double (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Bool
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Bool (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopSingleThread
[       OK ] TensorIteratorTest.SerialLoopSingleThread (3 ms)
[ RUN      ] TensorIteratorTest.InputDType
[       OK ] TensorIteratorTest.InputDType (0 ms)
[ RUN      ] TensorIteratorTest.ComputeCommonDTypeInputOnly
[       OK ] TensorIteratorTest.ComputeCommonDTypeInputOnly (0 ms)
[ RUN      ] TensorIteratorTest.DoNotComputeCommonDTypeInputOnly
[       OK ] TensorIteratorTest.DoNotComputeCommonDTypeInputOnly (0 ms)
[ RUN      ] TensorIteratorTest.FailNonPromotingBinaryOp
[       OK ] TensorIteratorTest.FailNonPromotingBinaryOp (0 ms)
[ RUN      ] TensorIteratorTest.ForEachConstInput
[       OK ] TensorIteratorTest.ForEachConstInput (0 ms)
[ RUN      ] TensorIteratorTest.FastSetupChannelsLast
[       OK ] TensorIteratorTest.FastSetupChannelsLast (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Byte
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Byte (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Char
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Char (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Short
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Short (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Int
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Int (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Long
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Long (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Float
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Float (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Double
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Double (0 ms)
[----------] 67 tests from TensorIteratorTest (10 ms total)

[----------] Global test environment tear-down
[==========] 67 tests from 1 test suite ran. (11 ms total)
[  PASSED  ] 67 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/test_parallel — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/test_parallel
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 6 tests from TestParallel
[ RUN      ] TestParallel.TestParallel
[       OK ] TestParallel.TestParallel (3 ms)
[ RUN      ] TestParallel.NestedParallel
[       OK ] TestParallel.NestedParallel (2 ms)
[ RUN      ] TestParallel.NestedParallelThreadId
[       OK ] TestParallel.NestedParallelThreadId (0 ms)
[ RUN      ] TestParallel.Exceptions
[       OK ] TestParallel.Exceptions (0 ms)
[ RUN      ] TestParallel.InvokeParallelNoUseAfterFree
[       OK ] TestParallel.InvokeParallelNoUseAfterFree (33 ms)
[ RUN      ] TestParallel.IntraOpLaunchFuture
[       OK ] TestParallel.IntraOpLaunchFuture (0 ms)
[----------] 6 tests from TestParallel (39 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (40 ms total)
[  PASSED  ] 6 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/thread_init_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/thread_init_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from ThreadInitTest
[ RUN      ] ThreadInitTest.ThreadInit
[       OK ] ThreadInitTest.ThreadInit (238 ms)
[----------] 1 test from ThreadInitTest (239 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (239 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/type_ptr_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/type_ptr_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from SingletonOrSharedTypePtr
[ RUN      ] SingletonOrSharedTypePtr.Empty
[       OK ] SingletonOrSharedTypePtr.Empty (0 ms)
[ RUN      ] SingletonOrSharedTypePtr.NonEmpty
[       OK ] SingletonOrSharedTypePtr.NonEmpty (0 ms)
[ RUN      ] SingletonOrSharedTypePtr.Comparison
[       OK ] SingletonOrSharedTypePtr.Comparison (0 ms)
[ RUN      ] SingletonOrSharedTypePtr.SingletonComparison
[       OK ] SingletonOrSharedTypePtr.SingletonComparison (0 ms)
[----------] 4 tests from SingletonOrSharedTypePtr (0 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 4 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/type_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/type_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 9 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 3 tests from TypeCustomPrinter
[ RUN      ] TypeCustomPrinter.Basic
[       OK ] TypeCustomPrinter.Basic (0 ms)
[ RUN      ] TypeCustomPrinter.ContainedTypes
[       OK ] TypeCustomPrinter.ContainedTypes (0 ms)
[ RUN      ] TypeCustomPrinter.NamedTuples
[       OK ] TypeCustomPrinter.NamedTuples (0 ms)
[----------] 3 tests from TypeCustomPrinter (0 ms total)

[----------] 6 tests from TypeEquality
[ RUN      ] TypeEquality.ClassBasic
[       OK ] TypeEquality.ClassBasic (6 ms)
[ RUN      ] TypeEquality.ClassInequality
[       OK ] TypeEquality.ClassInequality (0 ms)
[ RUN      ] TypeEquality.InterfaceEquality
[       OK ] TypeEquality.InterfaceEquality (0 ms)
[ RUN      ] TypeEquality.InterfaceInequality
[       OK ] TypeEquality.InterfaceInequality (0 ms)
[ RUN      ] TypeEquality.TupleEquality
[       OK ] TypeEquality.TupleEquality (0 ms)
[ RUN      ] TypeEquality.NamedTupleEquality
[       OK ] TypeEquality.NamedTupleEquality (0 ms)
[----------] 6 tests from TypeEquality (7 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 2 test suites ran. (8 ms total)
[  PASSED  ] 9 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/undefined_tensor_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/undefined_tensor_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from TestUndefined
[ RUN      ] TestUndefined.UndefinedTest
[       OK ] TestUndefined.UndefinedTest (0 ms)
[----------] 1 test from TestUndefined (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/verify_api_visibility — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/verify_api_visibility
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from VerifyApiVisibility
[ RUN      ] VerifyApiVisibility.Test
[       OK ] VerifyApiVisibility.Test (0 ms)
[----------] 1 test from VerifyApiVisibility (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/weakref_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/weakref_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from TestWeakPointer
[ RUN      ] TestWeakPointer.WeakPointerGetsInvalidated
[       OK ] TestWeakPointer.WeakPointerGetsInvalidated (0 ms)
[ RUN      ] TestWeakPointer.WeakPointerLock
[       OK ] TestWeakPointer.WeakPointerLock (0 ms)
[ RUN      ] TestWeakPointer.WeakUpdatesRefcountsTest
[       OK ] TestWeakPointer.WeakUpdatesRefcountsTest (0 ms)
[----------] 3 tests from TestWeakPointer (0 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 3 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/wrapdim_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/wrapdim_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from TestWrapdim
[ RUN      ] TestWrapdim.TestWrapdim
[       OK ] TestWrapdim.TestWrapdim (1 ms)
[----------] 1 test from TestWrapdim (1 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (1 ms total)
[  PASSED  ] 1 test.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/python3.15/site-packages/torch/test/xla_tensor_test — Passed (exit 0)</summary>

Environment:

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

**Command and arguments:**

```sh
/usr/lib64/python3.15/site-packages/torch/test/xla_tensor_test
```

Exit: 0.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from XlaTensorTest
[ RUN      ] XlaTensorTest.TestNoStorage
[       OK ] XlaTensorTest.TestNoStorage (0 ms)
[ RUN      ] XlaTensorTest.test_allocator_clone
[       OK ] XlaTensorTest.test_allocator_clone (0 ms)
[----------] 2 tests from XlaTensorTest (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 2 tests.
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

