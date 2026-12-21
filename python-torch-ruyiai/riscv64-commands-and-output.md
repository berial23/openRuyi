# python-torch-ruyiai — riscv64 commands and output

[Return to the reviewer report](README.md#test-results).

## Single-process entry results

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 120 | 120 | 0 |
| Passed with upstream skips | 2 | 2 | 0 |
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install '/bundle/rpms/python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201off.riscv64.rpm'
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.2 MiB/s |  23.1 MiB |  00m01s
Repositories loaded.
Package                                 Arch    Version                                               Repository        Size
Upgrading:
 python-unversioned-command             noarch  0:3.15.2-18.14.or                                     Base          23.0   B
   replacing python-unversioned-command noarch  0:3.14.9-16.5.or                                      Base          23.0   B
 python3                                riscv64 0:3.15.2-18.14.or                                     Base          23.2 KiB
   replacing python3                    riscv64 0:3.14.9-16.5.or                                      Base          23.3 KiB
 python3-libs                           riscv64 0:3.15.2-18.14.or                                     Base          46.6 MiB
   replacing python3-libs               riscv64 0:3.14.9-16.5.or                                      Base          43.1 MiB
Installing:
 python-torch-ruyiai                    riscv64 0:2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201off @commandline 260.9 MiB
Installing dependencies:
 abseil-cpp                             riscv64 0:20260817.0-15.3.or                                  Base           2.0 MiB
 cpuinfo-devel                          riscv64 0:0+git20260202.877328f-4.23.or                       Base          83.3 KiB
 libedit                                riscv64 0:20250104.3.1-4.28.or                                Base         221.2 KiB
 libomp                                 riscv64 0:23-26.2.or                                          Base         133.0   B
 libomp23                               riscv64 0:23.1.7-12.1.or                                      Base           1.2 MiB
 libpkgconf8                            riscv64 0:3.0.11-9.3.or                                       Base         102.3 KiB
 libyaml                                riscv64 0:0.2.5-6.3.or                                        Base         105.7 KiB
 llvm23-libs                            riscv64 0:23.1.7-12.1.or                                      Base         123.5 MiB
 numactl                                riscv64 0:2.0.19-4.20.or                                      Base         173.3 KiB
 onnx                                   riscv64 0:1.20.1-5.4.or                                       Base           3.1 MiB
… 48 output lines omitted here; the complete original log is linked below …
[24/30] libpkgconf8-0:3.0.11-9.3.or.ris 100% |   1.5 MiB/s |  58.1 KiB |  00m00s
[25/30] libedit-0:20250104.3.1-4.28.or. 100% |   1.8 MiB/s | 115.5 KiB |  00m00s
[26/30] python3-0:3.15.2-18.14.or.riscv 100% | 451.3 KiB/s |  24.8 KiB |  00m00s
[27/30] python-sympy-0:1.14.0-4.19.or.n 100% |   6.7 MiB/s |  17.9 MiB |  00m03s
[28/30] python-unversioned-command-0:3. 100% | 188.2 KiB/s |   7.2 KiB |  00m00s
[29/30] python3-libs-0:3.15.2-18.14.or. 100% |   6.1 MiB/s |  12.6 MiB |  00m02s
[30/30] llvm23-libs-0:23.1.7-12.1.or.ri 100% |  10.6 MiB/s |  44.3 MiB |  00m04s
--------------------------------------------------------------------------------
[30/30] Total                           100% |  16.5 MiB/s |  98.5 MiB |  00m06s
Running transaction
[ 1/36] Verify package files            100% |  37.0   B/s |  31.0   B |  00m01s
[ 2/36] Prepare transaction             100% | 213.0   B/s |  34.0   B |  00m00s
[ 3/36] Installing abseil-cpp-0:2026081 100% |  19.2 MiB/s |   2.0 MiB |  00m00s
[ 4/36] Installing protobuf-0:36.2-12.4 100% | 130.9 MiB/s |   6.3 MiB |  00m00s
[ 5/36] Installing onnx-0:1.20.1-5.4.or 100% |  88.8 MiB/s |   3.1 MiB |  00m00s
[ 6/36] Upgrading python3-libs-0:3.15.2 100% |  67.5 MiB/s |  47.0 MiB |  00m01s
[ 7/36] Upgrading python3-0:3.15.2-18.1 100% |   1.4 MiB/s |  25.0 KiB |  00m00s
[ 8/36] Installing python-dill-0:0.4.1- 100% |  16.1 MiB/s | 856.1 KiB |  00m00s
[ 9/36] Installing python-filelock-0:3. 100% |  13.9 MiB/s | 312.5 KiB |  00m00s
[10/36] Installing python-fsspec-0:2026 100% |  33.6 MiB/s |   1.7 MiB |  00m00s
[11/36] Installing python-networkx-0:3. 100% |  44.1 MiB/s |  15.2 MiB |  00m00s
[12/36] Installing python-setuptools-0: 100% |  34.8 MiB/s |   6.4 MiB |  00m00s
[13/36] Installing python-typing-extens 100% |  25.4 MiB/s | 390.6 KiB |  00m00s
[14/36] Installing python-markupsafe-0: 100% |   3.9 MiB/s |  68.4 KiB |  00m00s
[15/36] Installing python-jinja2-0:3.1. 100% |  41.9 MiB/s |   1.3 MiB |  00m00s
[16/36] Installing python-mpmath-0:1.3. 100% |  55.4 MiB/s |   4.5 MiB |  00m00s
[17/36] Installing python-sympy-0:1.14. 100% |  63.8 MiB/s |  70.1 MiB |  00m01s
[18/36] Installing libedit-0:20250104.3 100% |  15.5 MiB/s | 222.8 KiB |  00m00s
[19/36] Installing llvm23-libs-0:23.1.7 100% | 216.7 MiB/s | 123.5 MiB |  00m01s
[20/36] Installing libomp23-0:23.1.7-12 100% |  53.7 MiB/s |   1.2 MiB |  00m00s
[21/36] Installing libomp-0:23-26.2.or. 100% |  81.1 KiB/s | 664.0   B |  00m00s
[22/36] Installing libpkgconf8-0:3.0.11 100% |   9.2 MiB/s | 103.5 KiB |  00m00s
[23/36] Installing pkgconf-0:3.0.11-9.3 100% |   9.6 MiB/s | 207.2 KiB |  00m00s
[24/36] Installing pkgconf-m4-0:3.0.11- 100% |   1.3 MiB/s |  15.1 KiB |  00m00s
[25/36] Installing pkgconf-pkg-config-0 100% | 199.9 KiB/s |   2.2 KiB |  00m00s
[26/36] Installing cpuinfo-devel-0:0+gi 100% |   6.4 MiB/s |  84.9 KiB |  00m00s
[27/36] Installing libyaml-0:0.2.5-6.3. 100% |   8.7 MiB/s | 106.6 KiB |  00m00s
[28/36] Installing python-pyyaml-0:6.0. 100% |  23.8 MiB/s | 730.1 KiB |  00m00s
[29/36] Installing sleef-0:3.9.0-2.31.o 100% |  76.2 MiB/s |   1.5 MiB |  00m00s
[30/36] Installing openblas-0:0.3.31-12 100% | 167.7 MiB/s |  19.1 MiB |  00m00s
[31/36] Installing numactl-0:2.0.19-4.2 100% |   4.1 MiB/s | 177.7 KiB |  00m00s
[32/36] Installing python-torch-ruyiai- 100% | 103.9 MiB/s | 262.0 MiB |  00m03s
[33/36] Upgrading python-unversioned-co 100% |  51.8 KiB/s | 424.0   B |  00m00s
[34/36] Removing python-unversioned-com 100% | 333.0   B/s |   2.0   B |  00m00s
[35/36] Removing python3-0:3.14.9-16.5. 100% | 705.0   B/s |  12.0   B |  00m00s
[36/36] Removing python3-libs-0:3.14.9- 100% | 493.0   B/s |   2.3 KiB |  00m05s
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
python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201off.riscv64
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
libomp 0:23-26.2.or.riscv64
gpgme 0:2.3.1-8.1.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
llvm23-libs 0:23.1.7-12.1.or.riscv64
libomp23 0:23.1.7-12.1.or.riscv64
libpkgconf8 0:3.0.11-9.3.or.riscv64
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
abseil-cpp 0:20260817.0-15.3.or.riscv64
libstdc++ 0:16.2.0-16.6.or.riscv64
bzip2 0:1.0.8-3.33.or.riscv64
zstd 0:1.5.7-5.7.or.riscv64
… 40 output lines omitted here; the complete original log is linked below …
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
numactl 0:2.0.19-4.20.or.riscv64
python-unversioned-command 0:3.15.2-18.14.or.noarch
libidn2 0:2.3.8-6.7.or.riscv64
python3 0:3.15.2-18.14.or.riscv64
python-filelock 0:3.29.0-5.18.or.noarch
nettle 0:3.10.2-3.27.or.riscv64
libgcrypt 0:1.12.4-5.2.or.riscv64
attr 0:2.6.0-9.2.or.riscv64
acl 0:2.3.2-10.9.or.riscv64
libyaml 0:0.2.5-6.3.or.riscv64
python-pyyaml 0:6.0.3-3.14.or.riscv64
sleef 0:3.9.0-2.31.or.riscv64
openblas 0:0.3.31-12.8.or.riscv64
libffi 0:3.8.0-8.3.or.riscv64
libtasn1 0:4.21.0-6.12.or.riscv64
protobuf 0:36.2-12.4.or.riscv64
gnutls-libs 0:3.8.13-11.18.or.riscv64
sed 0:4.9-3.27.or.riscv64
sdbus-cpp 0:2.1.0-4.28.or.riscv64
libpsl 0:0.21.5-4.57.or.riscv64
findutils 0:4.10.0-3.29.or.riscv64
lz4 0:1.10.0-8.8.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
python-setuptools 0:83.0.0-13.2.or.noarch
libblkid 0:2.42.4-17.5.or.riscv64
libarchive 0:3.8.9-9.5.or.riscv64
grep 0:3.12-3.22.or.riscv64
sqlite 0:3.54.1-11.3.or.riscv64
p11-kit 0:0.26.5-10.8.or.riscv64
ca-certificates 0:20251015-3.35.or.riscv64
python-pip-wheel 0:26.2.2-11.5.or.noarch
libcap 0:2.78-9.1.or.riscv64
python-jinja2 0:3.1.6-4.31.or.noarch
libedit 0:20250104.3.1-4.28.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
python3-libs 0:3.15.2-18.14.or.riscv64
python-sympy 0:1.14.0-4.19.or.noarch
python-torch-ruyiai 0:2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201off.riscv64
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

**Recorded OBS unresolvable:** Current RISC-V jobs are unresolvable: python-networkx requires python(abi)=3.14 while configured python3 provides 3.15, and libomp23-devel also requires unavailable libpython3.14.so.1.0()(64bit).

```text
nothing provides python(abi) = 3.14 needed by python-networkx, (got version 3.15 provided by python3), (got version 3.15 provided by python3), (got version 3.15 provided by python3-bootstrap), nothing provides libpython3.14.so.1.0()(64bit) needed by libomp23-devel
```

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/build-failures/python-torch-ruyiai/riscv64/OFF/diagnosis.json).

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/e4eaa5d1644640cf203af10edeba882fefa0d95a/artifacts/torch-riscv-revision5/resumes/torch-revision5-24/archive/builds/python-torch-ruyiai/riscv64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install '/bundle/rpms/python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201on.riscv64.rpm'
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.7 MiB/s |  23.1 MiB |  00m01s
Repositories loaded.
Package                                 Arch    Version                                              Repository        Size
Upgrading:
 python-unversioned-command             noarch  0:3.15.2-18.14.or                                    Base          23.0   B
   replacing python-unversioned-command noarch  0:3.14.9-16.5.or                                     Base          23.0   B
 python3                                riscv64 0:3.15.2-18.14.or                                    Base          23.2 KiB
   replacing python3                    riscv64 0:3.14.9-16.5.or                                     Base          23.3 KiB
 python3-libs                           riscv64 0:3.15.2-18.14.or                                    Base          46.6 MiB
   replacing python3-libs               riscv64 0:3.14.9-16.5.or                                     Base          43.1 MiB
Installing:
 python-torch-ruyiai                    riscv64 0:2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201on @commandline 352.9 MiB
Installing dependencies:
 abseil-cpp                             riscv64 0:20260817.0-15.3.or                                 Base           2.0 MiB
 benchmark                              riscv64 0:1.9.5-2.7.or                                       Base         588.6 KiB
 cpuinfo-devel                          riscv64 0:0+git20260202.877328f-4.23.or                      Base          83.3 KiB
 libedit                                riscv64 0:20250104.3.1-4.28.or                               Base         221.2 KiB
 libomp                                 riscv64 0:23-26.2.or                                         Base         133.0   B
 libomp23                               riscv64 0:23.1.7-12.1.or                                     Base           1.2 MiB
 libpkgconf8                            riscv64 0:3.0.11-9.3.or                                      Base         102.3 KiB
 libyaml                                riscv64 0:0.2.5-6.3.or                                       Base         105.7 KiB
 llvm23-libs                            riscv64 0:23.1.7-12.1.or                                     Base         123.5 MiB
 numactl                                riscv64 0:2.0.19-4.20.or                                     Base         173.3 KiB
… 51 output lines omitted here; the complete original log is linked below …
[26/31] libedit-0:20250104.3.1-4.28.or. 100% |   2.6 MiB/s | 115.5 KiB |  00m00s
[27/31] python3-0:3.15.2-18.14.or.riscv 100% | 653.2 KiB/s |  24.8 KiB |  00m00s
[28/31] python-sympy-0:1.14.0-4.19.or.n 100% |   6.6 MiB/s |  17.9 MiB |  00m03s
[29/31] python-unversioned-command-0:3. 100% | 198.7 KiB/s |   7.2 KiB |  00m00s
[30/31] python3-libs-0:3.15.2-18.14.or. 100% |   5.9 MiB/s |  12.6 MiB |  00m02s
[31/31] llvm23-libs-0:23.1.7-12.1.or.ri 100% |  10.6 MiB/s |  44.3 MiB |  00m04s
--------------------------------------------------------------------------------
[31/31] Total                           100% |  16.8 MiB/s |  98.8 MiB |  00m06s
Running transaction
[ 1/37] Verify package files            100% |  34.0   B/s |  32.0   B |  00m01s
[ 2/37] Prepare transaction             100% | 218.0   B/s |  35.0   B |  00m00s
[ 3/37] Installing abseil-cpp-0:2026081 100% |  19.0 MiB/s |   2.0 MiB |  00m00s
[ 4/37] Installing protobuf-0:36.2-12.4 100% | 128.3 MiB/s |   6.3 MiB |  00m00s
[ 5/37] Installing onnx-0:1.20.1-5.4.or 100% |  86.3 MiB/s |   3.1 MiB |  00m00s
[ 6/37] Upgrading python3-libs-0:3.15.2 100% |  67.4 MiB/s |  47.0 MiB |  00m01s
[ 7/37] Upgrading python3-0:3.15.2-18.1 100% |   1.6 MiB/s |  25.0 KiB |  00m00s
[ 8/37] Installing python-dill-0:0.4.1- 100% |  16.1 MiB/s | 856.1 KiB |  00m00s
[ 9/37] Installing python-filelock-0:3. 100% |  12.7 MiB/s | 312.5 KiB |  00m00s
[10/37] Installing python-fsspec-0:2026 100% |  26.3 MiB/s |   1.7 MiB |  00m00s
[11/37] Installing python-networkx-0:3. 100% |  44.1 MiB/s |  15.2 MiB |  00m00s
[12/37] Installing python-setuptools-0: 100% |  34.8 MiB/s |   6.4 MiB |  00m00s
[13/37] Installing python-typing-extens 100% |  23.8 MiB/s | 390.6 KiB |  00m00s
[14/37] Installing python-markupsafe-0: 100% |   3.9 MiB/s |  68.4 KiB |  00m00s
[15/37] Installing python-jinja2-0:3.1. 100% |  41.9 MiB/s |   1.3 MiB |  00m00s
[16/37] Installing python-mpmath-0:1.3. 100% |  54.8 MiB/s |   4.5 MiB |  00m00s
[17/37] Installing python-sympy-0:1.14. 100% |  63.5 MiB/s |  70.1 MiB |  00m01s
[18/37] Installing libedit-0:20250104.3 100% |  14.5 MiB/s | 222.8 KiB |  00m00s
[19/37] Installing llvm23-libs-0:23.1.7 100% | 217.4 MiB/s | 123.5 MiB |  00m01s
[20/37] Installing libomp23-0:23.1.7-12 100% |  62.2 MiB/s |   1.2 MiB |  00m00s
[21/37] Installing libomp-0:23-26.2.or. 100% |  81.1 KiB/s | 664.0   B |  00m00s
[22/37] Installing libpkgconf8-0:3.0.11 100% |   8.4 MiB/s | 103.5 KiB |  00m00s
[23/37] Installing pkgconf-0:3.0.11-9.3 100% |   9.2 MiB/s | 207.2 KiB |  00m00s
[24/37] Installing pkgconf-m4-0:3.0.11- 100% | 369.3 KiB/s |  15.1 KiB |  00m00s
[25/37] Installing pkgconf-pkg-config-0 100% |  78.5 KiB/s |   2.2 KiB |  00m00s
[26/37] Installing cpuinfo-devel-0:0+gi 100% |   5.5 MiB/s |  84.9 KiB |  00m00s
[27/37] Installing libyaml-0:0.2.5-6.3. 100% |   8.7 MiB/s | 106.6 KiB |  00m00s
[28/37] Installing python-pyyaml-0:6.0. 100% |  23.8 MiB/s | 730.1 KiB |  00m00s
[29/37] Installing sleef-0:3.9.0-2.31.o 100% |  76.2 MiB/s |   1.5 MiB |  00m00s
[30/37] Installing openblas-0:0.3.31-12 100% | 167.7 MiB/s |  19.1 MiB |  00m00s
[31/37] Installing numactl-0:2.0.19-4.2 100% |   7.5 MiB/s | 177.7 KiB |  00m00s
[32/37] Installing benchmark-0:1.9.5-2. 100% |  12.4 MiB/s | 596.8 KiB |  00m00s
[33/37] Installing python-torch-ruyiai- 100% | 118.9 MiB/s | 354.1 MiB |  00m03s
[34/37] Upgrading python-unversioned-co 100% |  51.8 KiB/s | 424.0   B |  00m00s
[35/37] Removing python-unversioned-com 100% | 333.0   B/s |   2.0   B |  00m00s
[36/37] Removing python3-0:3.14.9-16.5. 100% | 800.0   B/s |  12.0   B |  00m00s
[37/37] Removing python3-libs-0:3.14.9- 100% | 209.0   B/s |   2.3 KiB |  00m11s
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
python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201on.riscv64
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
libomp 0:23-26.2.or.riscv64
gpgme 0:2.3.1-8.1.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
llvm23-libs 0:23.1.7-12.1.or.riscv64
libomp23 0:23.1.7-12.1.or.riscv64
libpkgconf8 0:3.0.11-9.3.or.riscv64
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
abseil-cpp 0:20260817.0-15.3.or.riscv64
libstdc++ 0:16.2.0-16.6.or.riscv64
bzip2 0:1.0.8-3.33.or.riscv64
zstd 0:1.5.7-5.7.or.riscv64
… 41 output lines omitted here; the complete original log is linked below …
fmt 0:12.1.0-7.10.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
mpdecimal 0:4.0.1-5.2.or.riscv64
libsolv 0:0.7.37-10.19.or.riscv64
rpm-config-openruyi 0:20251216-41.1.or.noarch
bash 0:5.3.3-9.4.or.riscv64
xz 0:5.8.4-7.4.or.riscv64
pcre2 0:10.49-15.7.or.riscv64
libselinux 0:3.10-8.22.or.riscv64
numactl 0:2.0.19-4.20.or.riscv64
benchmark 0:1.9.5-2.7.or.riscv64
python-unversioned-command 0:3.15.2-18.14.or.noarch
libidn2 0:2.3.8-6.7.or.riscv64
python3 0:3.15.2-18.14.or.riscv64
python-filelock 0:3.29.0-5.18.or.noarch
nettle 0:3.10.2-3.27.or.riscv64
libgcrypt 0:1.12.4-5.2.or.riscv64
attr 0:2.6.0-9.2.or.riscv64
acl 0:2.3.2-10.9.or.riscv64
libyaml 0:0.2.5-6.3.or.riscv64
python-pyyaml 0:6.0.3-3.14.or.riscv64
sleef 0:3.9.0-2.31.or.riscv64
openblas 0:0.3.31-12.8.or.riscv64
libffi 0:3.8.0-8.3.or.riscv64
libtasn1 0:4.21.0-6.12.or.riscv64
protobuf 0:36.2-12.4.or.riscv64
gnutls-libs 0:3.8.13-11.18.or.riscv64
sed 0:4.9-3.27.or.riscv64
sdbus-cpp 0:2.1.0-4.28.or.riscv64
libpsl 0:0.21.5-4.57.or.riscv64
findutils 0:4.10.0-3.29.or.riscv64
lz4 0:1.10.0-8.8.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
python-setuptools 0:83.0.0-13.2.or.noarch
libblkid 0:2.42.4-17.5.or.riscv64
libarchive 0:3.8.9-9.5.or.riscv64
grep 0:3.12-3.22.or.riscv64
sqlite 0:3.54.1-11.3.or.riscv64
p11-kit 0:0.26.5-10.8.or.riscv64
ca-certificates 0:20251015-3.35.or.riscv64
python-pip-wheel 0:26.2.2-11.5.or.noarch
libcap 0:2.78-9.1.or.riscv64
python-jinja2 0:3.1.6-4.31.or.noarch
libedit 0:20250104.3.1-4.28.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
python3-libs 0:3.15.2-18.14.or.riscv64
python-sympy 0:1.14.0-4.19.or.noarch
python-torch-ruyiai 0:2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201on.riscv64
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
[       OK ] FileStoreTest.testGetAndSet (1 ms)
[ RUN      ] FileStoreTest.testGetAndSetWithPrefix
[       OK ] FileStoreTest.testGetAndSetWithPrefix (1 ms)
[ RUN      ] FileStoreTest.testStressStore
[       OK ] FileStoreTest.testStressStore (27 ms)
[ RUN      ] FileStoreTest.testStressStoreWithPrefix
[       OK ] FileStoreTest.testStressStoreWithPrefix (26 ms)
[----------] 4 tests from FileStoreTest (56 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (56 ms total)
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
[       OK ] HashStoreTest.testGetAndSet (101 ms)
[ RUN      ] HashStoreTest.testGetAndSetWithPrefix
[       OK ] HashStoreTest.testGetAndSetWithPrefix (100 ms)
[ RUN      ] HashStoreTest.testStressStore
[       OK ] HashStoreTest.testStressStore (1 ms)
[ RUN      ] HashStoreTest.testStressStoreWithPrefix
[       OK ] HashStoreTest.testStressStoreWithPrefix (0 ms)
[----------] 4 tests from HashStoreTest (203 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (203 ms total)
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
[W1220 13:54:18.757415726 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=6, addr=[localhost]:40378, remote=[localhost]:45047) returned 0, likely a timeout
[W1220 13:54:18.757611135 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=6, addr=[localhost]:40378, remote=[localhost]:45047) timed out after 100ms
[       OK ] TCPStoreTest.testHelper (1394 ms)
[ RUN      ] TCPStoreTest.testHelperUV
[W1220 13:54:19.151427529 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=12, addr=[localhost]:45110, remote=[localhost]:42923) returned 0, likely a timeout
[W1220 13:54:19.151578523 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=12, addr=[localhost]:45110, remote=[localhost]:42923) timed out after 100ms
[       OK ] TCPStoreTest.testHelperUV (1380 ms)
[ RUN      ] TCPStoreTest.testHelperPrefix
[W1220 13:54:21.532834658 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=8, addr=[localhost]:53682, remote=[localhost]:36023) returned 0, likely a timeout
[W1220 13:54:21.532984152 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=8, addr=[localhost]:53682, remote=[localhost]:36023) timed out after 100ms
[       OK ] TCPStoreTest.testHelperPrefix (1375 ms)
[ RUN      ] TCPStoreTest.testHelperPrefixUV
[W1220 13:54:22.907029192 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=12, addr=[localhost]:52542, remote=[localhost]:33137) returned 0, likely a timeout
[W1220 13:54:22.907171312 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=12, addr=[localhost]:52542, remote=[localhost]:33137) timed out after 100ms
[       OK ] TCPStoreTest.testHelperPrefixUV (1394 ms)
[ RUN      ] TCPStoreTest.testCleanShutdown
[W1220 13:54:23.183382438 TCPStore.cpp:139] [c10d] recvValueWithTimeout failed on SocketImpl(fd=14, addr=[localhost]:56142, remote=[localhost]:43473): Failed to recv, got 0 bytes. Connection was likely closed. Did the remote server shutdown or crash?
Exception raised from recvBytes at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/torch/csrc/distributed/c10d/Utils.hpp:794 (most recent call first):
frame #0: c10::Error::Error(c10::SourceLocation, std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> >) + 0xfc (0x3f89233e78 in /usr/lib64/python3.15/site-packages/torch/lib/libc10.so)
frame #1: c10::DistNetworkError::DistNetworkError(c10::SourceLocation, std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> >) + 0xd6 (0x3f89234f90 in /usr/lib64/python3.15/site-packages/torch/lib/libc10.so)
frame #2: <unknown function> + 0x6eccda4 (0x3f905f0da4 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #3: <unknown function> + 0x6ecc804 (0x3f905f0804 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #4: c10d::TCPStore::doWait(c10::ArrayRef<std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > >, std::chrono::duration<long, std::ratio<1l, 1000l> >) + 0x114 (0x3f905ed082 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #5: c10d::TCPStore::doGet(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&) + 0x36 (0x3f905ecc38 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #6: c10d::TCPStore::get(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&) + 0x88 (0x3f905e7404 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #7: <unknown function> + 0x234aa (0x2ad33bb4aa in /usr/lib64/python3.15/site-packages/torch/bin/TCPStoreTest)
frame #8: <unknown function> + 0xe13ec (0x3f88ffc3ec in /usr/lib64/libstdc++.so.6)
frame #9: <unknown function> + 0x7b1e2 (0x3f88d3c1e2 in /usr/lib64/libc.so.6)
frame #10: <unknown function> + 0xd37cc (0x3f88d947cc in /usr/lib64/libc.so.6)

[       OK ] TCPStoreTest.testCleanShutdown (3 ms)
[ RUN      ] TCPStoreTest.testLibUVPartialRead
[       OK ] TCPStoreTest.testLibUVPartialRead (10004 ms)
[ RUN      ] TCPStoreTest.testLibUVSetAndWait
[       OK ] TCPStoreTest.testLibUVSetAndWait (106 ms)
[ RUN      ] TCPStoreTest.testMultiTenantStores
[       OK ] TCPStoreTest.testMultiTenantStores (1 ms)
[ RUN      ] TCPStoreTest.testMultiTenantStoresUV
[       OK ] TCPStoreTest.testMultiTenantStoresUV (1 ms)
[ RUN      ] TCPStoreTest.testBarrier
[       OK ] TCPStoreTest.testBarrier (1 ms)
[ RUN      ] TCPStoreTest.testBarrierUV
[       OK ] TCPStoreTest.testBarrierUV (2 ms)
[ RUN      ] TCPStoreTest.testBarrierTimeout
[W1220 13:54:33.404579383 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=8, addr=[localhost]:60040, remote=[localhost]:38029) returned 0, likely a timeout
[W1220 13:54:33.404708461 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=8, addr=[localhost]:60040, remote=[localhost]:38029) timed out after 100ms
[       OK ] TCPStoreTest.testBarrierTimeout (101 ms)
[ RUN      ] TCPStoreTest.testBarrierTimeoutUV
[W1220 13:54:34.505921899 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=12, addr=[localhost]:47514, remote=[localhost]:37069) returned 0, likely a timeout
[W1220 13:54:34.505996771 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=12, addr=[localhost]:47514, remote=[localhost]:37069) timed out after 100ms
[       OK ] TCPStoreTest.testBarrierTimeoutUV (101 ms)
[----------] 13 tests from TCPStoreTest (15869 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 1 test suite ran. (15870 ms total)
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
[==========] 104 tests from 21 test suites ran. (4 ms total)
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
[       OK ] AutogradAPITests.RegisterHookVoidReturnAcceptsUndefinedTensor (1 ms)
[ RUN      ] AutogradAPITests.RegisterHookTensorReturnAcceptsUndefinedTensor
[       OK ] AutogradAPITests.RegisterHookTensorReturnAcceptsUndefinedTensor (0 ms)
[ RUN      ] AutogradAPITests.BackwardSimpleTest
[       OK ] AutogradAPITests.BackwardSimpleTest (1 ms)
[ RUN      ] AutogradAPITests.BackwardTest
[W1220 13:54:35.702821205 engine.cpp:1450] Warning: Using backward() with create_graph=True will create a reference cycle between the parameter and its gradient which can cause a memory leak. We recommend using autograd.grad when creating the graph to avoid this. If you have to use this function, make sure to reset the .grad fields of your parameters to None after use to break the cycle and avoid the leak. (function operator())
[       OK ] AutogradAPITests.BackwardTest (0 ms)
[ RUN      ] AutogradAPITests.GradSimpleTest
[       OK ] AutogradAPITests.GradSimpleTest (0 ms)
[ RUN      ] AutogradAPITests.GradTest
[       OK ] AutogradAPITests.GradTest (0 ms)
[ RUN      ] AutogradAPITests.GradNonLeafTest
[W1220 13:54:35.705731008 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[W1220 13:54:35.706047162 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[W1220 13:54:35.706367650 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[W1220 13:54:35.706677096 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[       OK ] AutogradAPITests.GradNonLeafTest (2 ms)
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
[----------] 28 tests from InferenceModeTest (3 ms total)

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
[       OK ] OperationTest.Lerp (2 ms)
[ RUN      ] OperationTest.Cross
[W1220 13:57:08.803578701 Cross.cpp:65] Warning: Using torch.cross without specifying the dim arg is deprecated.
Please either pass the dim explicitly or simply use torch.linalg.cross.
The default value of dim will change to agree with that of linalg.cross in a future release. (function operator())
[       OK ] OperationTest.Cross (11 ms)
[ RUN      ] OperationTest.Linear_out
[       OK ] OperationTest.Linear_out (0 ms)
[----------] 3 tests from OperationTest (14 ms total)

[----------] 2 tests from NestedIntTest
[ RUN      ] NestedIntTest.Comparisons
[       OK ] NestedIntTest.Comparisons (1 ms)
[ RUN      ] NestedIntTest.WithFactor
[       OK ] NestedIntTest.WithFactor (0 ms)
[----------] 2 tests from NestedIntTest (1 ms total)

[----------] Global test environment tear-down
[==========] 1024 tests from 51 test suites ran. (153116 ms total)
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
[       OK ] WireSerialize.RecopySparseTensors (106 ms)
[ RUN      ] WireSerialize.CloneSparseTensors
[       OK ] WireSerialize.CloneSparseTensors (105 ms)
[ RUN      ] WireSerialize.Errors
[       OK ] WireSerialize.Errors (2 ms)
[ DISABLED ] WireSerialize.DISABLED_Sparse
[----------] 4 tests from WireSerialize (216 ms total)

[----------] 1 test from TestE2ETensorPipe
[ RUN      ] TestE2ETensorPipe.TestTrainingLoop
[W1220 13:57:10.118256011 tensorpipe_agent.cpp:723] RPC agent for worker encountered error when reading incoming request from worker: pipe closed (this error originated at tensorpipe/core/pipe_impl.cc:356)
[       OK ] TestE2ETensorPipe.TestTrainingLoop (968 ms)
[----------] 1 test from TestE2ETensorPipe (968 ms total)

[----------] 3 tests from TensorpipeSerialize
[ RUN      ] TensorpipeSerialize.Base
[       OK ] TensorpipeSerialize.Base (0 ms)
[ RUN      ] TensorpipeSerialize.RecopySparseTensors
[       OK ] TensorpipeSerialize.RecopySparseTensors (107 ms)
[ RUN      ] TensorpipeSerialize.NoDeleterTensors
[       OK ] TensorpipeSerialize.NoDeleterTensors (0 ms)
[----------] 3 tests from TensorpipeSerialize (108 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 3 test suites ran. (1293 ms total)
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
[       OK ] DistAutogradTest.TestSendFunctionInvalidInputs (3 ms)
[ RUN      ] DistAutogradTest.TestInitializedContextCleanup
[       OK ] DistAutogradTest.TestInitializedContextCleanup (5 ms)
[ RUN      ] DistAutogradTest.TestInitializedContextCleanupSendFunction
[       OK ] DistAutogradTest.TestInitializedContextCleanupSendFunction (1 ms)
[----------] 3 tests from DistAutogradTest (10 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (10 ms total)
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
[       OK ] SourceRangeTest.test_substr (1 ms)
[ RUN      ] SourceRangeTest.test_iter_simple
[       OK ] SourceRangeTest.test_iter_simple (0 ms)
[ RUN      ] SourceRangeTest.test_iter
[       OK ] SourceRangeTest.test_iter (0 ms)
[ RUN      ] SourceRangeTest.SimpleString
[       OK ] SourceRangeTest.SimpleString (0 ms)
[----------] 5 tests from SourceRangeTest (1 ms total)

[----------] 2 tests from AddIfThenElseOpTest
[ RUN      ] AddIfThenElseOpTest.AddIfThenElseOpSimple
[       OK ] AddIfThenElseOpTest.AddIfThenElseOpSimple (17 ms)
[ RUN      ] AddIfThenElseOpTest.NoIfThenElseOpMultipleOutputs
[       OK ] AddIfThenElseOpTest.NoIfThenElseOpMultipleOutputs (0 ms)
[----------] 2 tests from AddIfThenElseOpTest (17 ms total)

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
[----------] 12 tests from AliasAnalysisTest/BatchAndInstanceNormFixture (2 ms total)

[----------] 10 tests from PyTorch/LiteInterpreterDynamicTypeTestFixture
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/0
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/0 (3901 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/1
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/1 (5439 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/2
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/2 (6834 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/3
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/3 (6344 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/4
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/4 (6515 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/5
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/5 (6371 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/6
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/6 (6302 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/7
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/7 (6251 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/8
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/8 (5812 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/9
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/9 (5859 ms)
[----------] 10 tests from PyTorch/LiteInterpreterDynamicTypeTestFixture (59668 ms total)

[----------] Global test environment tear-down
[==========] 588 tests from 124 test suites ran. (62329 ms total)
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

[  FAILED  ] LazyGraphExecutorTest.TestClearComputationCache (2 ms)
[ RUN      ] LazyGraphExecutorTest.TestRemoveSpecificCacheEntry
… 2 output lines omitted here; the complete original log is linked below …

[  FAILED  ] LazyGraphExecutorTest.TestRemoveSpecificCacheEntry (0 ms)
[----------] 2 tests from LazyGraphExecutorTest (2 ms total)
… 5 output lines omitted here; the complete original log is linked below …

[  FAILED  ] LazyOpsTest.TestScalarTensor (0 ms)
[ RUN      ] LazyOpsTest.TestClone
… 2 output lines omitted here; the complete original log is linked below …

[  FAILED  ] LazyOpsTest.TestClone (0 ms)
[ RUN      ] LazyOpsTest.TestTo
[       OK ] LazyOpsTest.TestTo (0 ms)
[ RUN      ] LazyOpsTest.TestIsFloatingPoint
[       OK ] LazyOpsTest.TestIsFloatingPoint (0 ms)
[ RUN      ] LazyOpsTest.TestIsSigned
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
[       OK ] LazyOpsTest.TestLogicalTypeWithInterop (1 ms)
[ RUN      ] LazyOpsTest.TestAdd
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestAdd (0 ms)
[ RUN      ] LazyOpsTest.TestAddHalf
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestAddHalf (0 ms)
[ RUN      ] LazyOpsTest.TestAddMixedPrecision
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
[       OK ] TorchStableIValue.TestStableIValueLargeAmount (127 ms)
[ RUN      ] TorchStableIValue.TestStringRoundtrip
[       OK ] TorchStableIValue.TestStringRoundtrip (0 ms)
[----------] 3 tests from TorchStableIValue (127 ms total)

[----------] 1 test from TorchPyObjectConversion
[ RUN      ] TorchPyObjectConversion.NoopErrorsWithoutLibtorchPython
[       OK ] TorchPyObjectConversion.NoopErrorsWithoutLibtorchPython (2 ms)
[----------] 1 test from TorchPyObjectConversion (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 2 test suites ran. (130 ms total)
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
[----------] 46 tests from DictTest (1 ms total)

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
[==========] 21 tests from 3 test suites ran. (1 ms total)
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
[==========] 28 tests from 1 test suite ran. (2 ms total)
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
[==========] 142 tests from 3 test suites ran. (2 ms total)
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
[----------] 10 tests from MaybeOwnedTest/1 (1 ms total)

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
[       OK ] ApplyUtilsTest.Contiguous2D (1 ms)
[ RUN      ] ApplyUtilsTest.Small2D
[       OK ] ApplyUtilsTest.Small2D (0 ms)
[ RUN      ] ApplyUtilsTest._2D
[       OK ] ApplyUtilsTest._2D (4 ms)
[ RUN      ] ApplyUtilsTest._3D
[       OK ] ApplyUtilsTest._3D (0 ms)
[ RUN      ] ApplyUtilsTest.Medium3D
[       OK ] ApplyUtilsTest.Medium3D (4 ms)
[ RUN      ] ApplyUtilsTest._10D
[       OK ] ApplyUtilsTest._10D (345 ms)
[----------] 6 tests from ApplyUtilsTest (357 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (357 ms total)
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
[       OK ] atest.operators (1 ms)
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
[       OK ] atest.atest (1 ms)
[----------] 16 tests from atest (4 ms total)

[----------] Global test environment tear-down
[==========] 16 tests from 1 test suite ran. (4 ms total)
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
[       OK ] BackendFallbackTest.TestBackendFallbackWithMode (15 ms)
[ RUN      ] BackendFallbackTest.TestBackendFallbackWithWrapper
[       OK ] BackendFallbackTest.TestBackendFallbackWithWrapper (10 ms)
[ RUN      ] BackendFallbackTest.TestFallthroughBackendFallback
[       OK ] BackendFallbackTest.TestFallthroughBackendFallback (10 ms)
[----------] 3 tests from BackendFallbackTest (36 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (37 ms total)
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
   11 ms
   2 ms
   3 ms
[       OK ] BasicTest.BasicTestCPU (26 ms)
[ RUN      ] BasicTest.BasicTestHalfCPU
   5 ms
   3 ms
   4 ms
[       OK ] BasicTest.BasicTestHalfCPU (16 ms)
[ RUN      ] BasicTest.BasicTestCUDA
[       OK ] BasicTest.BasicTestCUDA (0 ms)
[ RUN      ] BasicTest.FactoryMethodsTest
[       OK ] BasicTest.FactoryMethodsTest (0 ms)
[ RUN      ] BasicTest.BasicStdTestCPU
Simple example: called once
throw: call_once will retry
throw: call_once will retry
Didn't throw, call_once will not attempt again
[       OK ] BasicTest.BasicStdTestCPU (0 ms)
[ RUN      ] BasicTest.TestForBlobResizeCPU
[       OK ] BasicTest.TestForBlobResizeCPU (0 ms)
[ RUN      ] BasicTest.TestForBlobStridesResizeCPU
[       OK ] BasicTest.TestForBlobStridesResizeCPU (0 ms)
[ RUN      ] BasicTest.TestForBlobStridesOverflow
[       OK ] BasicTest.TestForBlobStridesOverflow (2 ms)
[----------] 8 tests from BasicTest (47 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 1 test suite ran. (47 ms total)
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
[       OK ] BroadcastTest.Broadcast (4 ms)
[----------] 1 test from BroadcastTest (4 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (4 ms total)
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
[==========] 3 tests from 3 test suites ran. (0 ms total)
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
[       OK ] DispatchKeySet.DoubletonPerBackend (5 ms)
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
[----------] 17 tests from DispatchKeySet (6 ms total)

[----------] Global test environment tear-down
[==========] 17 tests from 1 test suite ran. (6 ms total)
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
[       OK ] HalfConversion.TestNativeConversionToHalf (1 ms)
[----------] 2 tests from HalfConversion (1 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 2 test suites ran. (2 ms total)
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
[       OK ] LeftRightTest.writesCannotBeConcurrentWithWrites (100 ms)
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
[----------] 12 tests from LeftRightTest (101 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 1 test suite ran. (101 ms total)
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
[       OK ] SemaphoreTest.TestConcurrency (19 ms)
[----------] 1 test from SemaphoreTest (19 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (19 ms total)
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
[       OK ] Synchronized.TestMultiThreadedExecution (30 ms)
[----------] 2 tests from Synchronized (30 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (30 ms total)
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
[----------] 11 tests from ThreadLocalTest (0 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 2 test suites ran. (0 ms total)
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
[       OK ] TypeSafeSignMathTest.ExhaustiveEightAndSixteenBitSources (3 ms)
[ RUN      ] TypeSafeSignMathTest.BoundarySeedsWideSources
[       OK ] TypeSafeSignMathTest.BoundarySeedsWideSources (0 ms)
[ RUN      ] TypeSafeSignMathTest.CriticalRows
[       OK ] TypeSafeSignMathTest.CriticalRows (0 ms)
[----------] 3 tests from TypeSafeSignMathTest (4 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (4 ms total)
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
[       OK ] WaitCounter.ConcurrentUsage (0 ms)
[ RUN      ] WaitCounter.StaticHandlePerCallSite
[       OK ] WaitCounter.StaticHandlePerCallSite (0 ms)
[ RUN      ] WaitCounter.FactoryReturnsNullptr
[       OK ] WaitCounter.FactoryReturnsNullptr (0 ms)
[ RUN      ] WaitCounter.TimeMeasurement
[       OK ] WaitCounter.TimeMeasurement (10 ms)
[----------] 13 tests from WaitCounter (11 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 1 test suite ran. (11 ms total)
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
[       OK ] TestLog.Definition (0 ms)
[----------] 1 test from TestLog (0 ms total)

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
[       OK ] TestPowSqrt.Equal (0 ms)
[----------] 1 test from TestPowSqrt (0 ms total)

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
[==========] 17 tests from 13 test suites ran. (0 ms total)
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
[       OK ] ExceptionTest.CUDA_KERNEL_ASSERT (160 ms)
[ RUN      ] ExceptionTest.ErrorFormatting
[       OK ] ExceptionTest.ErrorFormatting (0 ms)
[ RUN      ] ExceptionTest.DontCallArgumentFunctionsTwiceOnFailure
[       OK ] ExceptionTest.DontCallArgumentFunctionsTwiceOnFailure (0 ms)
[----------] 4 tests from ExceptionTest (161 ms total)

[----------] 1 test from WarningTest
[ RUN      ] WarningTest.JustPrintWarning
[W1220 13:58:36.761866147 exception_test.cpp:46] Warning: I'm a warning (function TestBody)
[       OK ] WarningTest.JustPrintWarning (0 ms)
[----------] 1 test from WarningTest (0 ms total)

[----------] Global test environment tear-down
[==========] 5 tests from 2 test suites ran. (161 ms total)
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
2026-12-20T13:58:37+00:00
Running /usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_benchmark
Run on (8 X 24.001 MHz CPU s)
CPU Caches:
  L1 Instruction 64 KiB (x8)
  L1 Data 64 KiB (x8)
  L2 Unified 4096 KiB (x2)
Load Average: 1.17, 0.88, 0.42
----------------------------------------------------------------------------
Benchmark                                  Time             CPU   Iterations
----------------------------------------------------------------------------
BM_IntrusivePtrCtorDtor                 36.4 ns         36.4 ns     19245728
BM_SharedPtrCtorDtor                    6.37 ns         6.37 ns    109978523
BM_IntrusivePtrArray/16                  560 ns          559 ns      1252949
BM_IntrusivePtrArray/32                 1155 ns         1154 ns       606659
BM_IntrusivePtrArray/64                 2255 ns         2253 ns       309098
BM_IntrusivePtrArray/128                4497 ns         4493 ns       155772
BM_IntrusivePtrArray/256                8984 ns         8974 ns        77996
BM_IntrusivePtrArray/512               17956 ns        17935 ns        39027
BM_IntrusivePtrArray/1024              35897 ns        35860 ns        19520
BM_IntrusivePtrArray/2048              71819 ns        71713 ns         9762
BM_IntrusivePtrArray/4096             143594 ns       143410 ns         4881
BM_SharedPtrArray/16                    93.0 ns         92.9 ns      7621706
BM_SharedPtrArray/32                     189 ns          189 ns      3692302
BM_SharedPtrArray/64                     364 ns          364 ns      1923219
BM_SharedPtrArray/128                    732 ns          731 ns       959257
BM_SharedPtrArray/256                   1445 ns         1444 ns       484519
BM_SharedPtrArray/512                   2865 ns         2862 ns       244548
BM_SharedPtrArray/1024                  5717 ns         5711 ns       122578
BM_SharedPtrArray/2048                 11425 ns        11411 ns        61347
BM_SharedPtrArray/4096                 23789 ns        23748 ns        29480
BM_IntrusivePtrExclusiveOwnership       65.6 ns         65.5 ns     10674555
BM_SharedPtrExclusiveOwnership          75.7 ns         75.6 ns      9266987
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
[==========] 324 tests from 4 test suites ran. (2 ms total)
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
[       OK ] LazyTest.OptimisticLazy (1 ms)
[ RUN      ] LazyTest.PrecomputedLazyValue
[       OK ] LazyTest.PrecomputedLazyValue (0 ms)
[ RUN      ] LazyTest.OptimisticLazyValue
[       OK ] LazyTest.OptimisticLazyValue (0 ms)
[----------] 3 tests from LazyTest (1 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (1 ms total)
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
[       OK ] LoggingDeathTest.TestEnforceUsingFatal (164 ms)
[----------] 1 test from LoggingDeathTest (164 ms total)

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
[----------] 10 tests from LoggingTest (1 ms total)

[----------] Global test environment tear-down
[==========] 11 tests from 2 test suites ran. (165 ms total)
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
[F1220 13:58:58.612853575 nofatal_test.cpp:26] Check failed: 1 == 2 (1 vs. 2). i am a silly message 1
[F1220 13:58:58.613042692 nofatal_test.cpp:29] Check failed: 2 != 2 (2 vs. 2). 
[F1220 13:58:58.613097107 nofatal_test.cpp:31] Check failed: 2 < 2 (2 vs. 2). 
[F1220 13:58:58.613146146 nofatal_test.cpp:33] Check failed: 3 <= 2 (3 vs. 2). 
[F1220 13:58:58.613193894 nofatal_test.cpp:35] Check failed: 2 > 2 (2 vs. 2). 
[F1220 13:58:58.613241351 nofatal_test.cpp:37] Check failed: 2 >= 3 (2 vs. 3). 
[F1220 13:58:58.613288640 nofatal_test.cpp:41] Check failed: 'p' must be non NULL. 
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
[       OK ] OrderedPreservingDictTest.DictCollisions (200 ms)
[ RUN      ] OrderedPreservingDictTest.test_range_insert
[       OK ] OrderedPreservingDictTest.test_range_insert (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_range_erase_all
[       OK ] OrderedPreservingDictTest.test_range_erase_all (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_range_erase
[       OK ] OrderedPreservingDictTest.test_range_erase (2 ms)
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
[----------] 19 tests from OrderedPreservingDictTest (204 ms total)

[----------] Global test environment tear-down
[==========] 19 tests from 1 test suite ran. (204 ms total)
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
[       OK ] overflowsTest.NoSilentWrapSweep (3 ms)
[----------] 6 tests from overflowsTest (3 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (3 ms total)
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
[==========] 12 tests from 3 test suites ran. (0 ms total)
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
[       OK ] AllocatorTestCPU.test_clone (1 ms)
[----------] 1 test from AllocatorTestCPU (1 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (1 ms total)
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
[       OK ] CPUGeneratorImpl.TestMultithreadingGetEngineOperator (0 ms)
[ RUN      ] CPUGeneratorImpl.TestGetSetCurrentSeed
[       OK ] CPUGeneratorImpl.TestGetSetCurrentSeed (0 ms)
[ RUN      ] CPUGeneratorImpl.TestMultithreadingGetSetCurrentSeed
[       OK ] CPUGeneratorImpl.TestMultithreadingGetSetCurrentSeed (0 ms)
[ RUN      ] CPUGeneratorImpl.TestRNGForking
[       OK ] CPUGeneratorImpl.TestRNGForking (11 ms)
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
[----------] 16 tests from CPUGeneratorImpl (13 ms total)

[----------] Global test environment tear-down
[==========] 16 tests from 1 test suite ran. (13 ms total)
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
[       OK ] CPUAllocationPlanTest.with_control_flow (114 ms)
[ RUN      ] CPUAllocationPlanTest.with_profiling_alloc
[       OK ] CPUAllocationPlanTest.with_profiling_alloc (116 ms)
[----------] 2 tests from CPUAllocationPlanTest (230 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (230 ms total)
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
[       OK ] RNGTest.RandomFromTo (49 ms)
[ RUN      ] RNGTest.Random
[       OK ] RNGTest.Random (4 ms)
[ RUN      ] RNGTest.Random64bits
[       OK ] RNGTest.Random64bits (0 ms)
[ RUN      ] RNGTest.Normal
[       OK ] RNGTest.Normal (0 ms)
[ RUN      ] RNGTest.Normal_float_Tensor_out
[       OK ] RNGTest.Normal_float_Tensor_out (2 ms)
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
[----------] 22 tests from RNGTest (60 ms total)

[----------] Global test environment tear-down
[==========] 22 tests from 1 test suite ran. (60 ms total)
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
[       OK ] TestDlconvertor.TestDlconvertor (1 ms)
[ RUN      ] TestDlconvertor.TestDlconvertorNoStrides
[       OK ] TestDlconvertor.TestDlconvertorNoStrides (0 ms)
[----------] 2 tests from TestDlconvertor (1 ms total)

[----------] 2 tests from TestDlconvertorUnversioned
[ RUN      ] TestDlconvertorUnversioned.TestDlconvertor
[       OK ] TestDlconvertorUnversioned.TestDlconvertor (0 ms)
[ RUN      ] TestDlconvertorUnversioned.TestDlconvertorNoStrides
[       OK ] TestDlconvertorUnversioned.TestDlconvertorNoStrides (0 ms)
[----------] 2 tests from TestDlconvertorUnversioned (0 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 2 test suites ran. (1 ms total)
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

Exit: -11.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 4 test suites.
[----------] Global test environment set-up.
[----------] 4 tests from PyTorchStreamWriterAndReader
[ RUN      ] PyTorchStreamWriterAndReader.SaveAndLoad
[       OK ] PyTorchStreamWriterAndReader.SaveAndLoad (0 ms)
[ RUN      ] PyTorchStreamWriterAndReader.LoadWithMultiThreads
[       OK ] PyTorchStreamWriterAndReader.LoadWithMultiThreads (14 ms)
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
[       OK ] IValueTest.Basic (1 ms)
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
[----------] 37 tests from IValueTest (7 ms total)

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
[==========] 41 tests from 2 test suites ran. (8 ms total)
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
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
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
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (11 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (18 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (13 ms)
[----------] 48 tests from OperatorRegistrationTestLegacyFunctionBasedKernel (77 ms total)

[----------] Global test environment tear-down
[==========] 48 tests from 1 test suite ran. (77 ms total)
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
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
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
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (10 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (17 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (12 ms)
[----------] 36 tests from OperatorRegistrationTestFunctionBasedKernel (62 ms total)

[----------] 1 test from NewOperatorRegistrationTestFunctionBasedKernel
[ RUN      ] NewOperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] NewOperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (1 ms)
[----------] 1 test from NewOperatorRegistrationTestFunctionBasedKernel (1 ms total)

[----------] Global test environment tear-down
[==========] 37 tests from 2 test suites ran. (64 ms total)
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
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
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
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (11 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (18 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (13 ms)
[----------] 48 tests from OperatorRegistrationTestLegacyLambdaBasedKernel (77 ms total)

[----------] Global test environment tear-down
[==========] 48 tests from 1 test suite ran. (77 ms total)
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
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenOutOfLineKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenOutOfLineKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (1 ms)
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
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (9 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (17 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (12 ms)
[----------] 36 tests from OperatorRegistrationTestLambdaBasedKernel (63 ms total)

[----------] Global test environment tear-down
[==========] 36 tests from 1 test suite ran. (63 ms total)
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
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (1 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenFailsBecauseItCannotInferFromStackBasedKernel
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenFailsBecauseItCannotInferFromStackBasedKernel (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanAlsoBeCalledUnboxed
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanAlsoBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.callKernelsWithDispatchKeySetConvention_redispatchesToLowerPriorityKernels
[       OK ] OperatorRegistrationTestStackBasedKernel.callKernelsWithDispatchKeySetConvention_redispatchesToLowerPriorityKernels (27 ms)
[----------] 9 tests from OperatorRegistrationTestStackBasedKernel (34 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 1 test suite ran. (34 ms total)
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
[       OK ] VmapTest.TestBatchedTensor (1 ms)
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
[       OK ] VmapTest.TestBroadcastingVmapTransformBatchedBatched (2 ms)
[ RUN      ] VmapTest.TestBroadcastingVmapTransformBatchedUnbatched
[       OK ] VmapTest.TestBroadcastingVmapTransformBatchedUnbatched (1 ms)
[ RUN      ] VmapTest.TestBroadcastingVmapTransformMaxLevels
[       OK ] VmapTest.TestBroadcastingVmapTransformMaxLevels (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorMul
[       OK ] VmapTest.TestBatchedTensorMul (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorSize
[       OK ] VmapTest.TestBatchedTensorSize (0 ms)
[ RUN      ] VmapTest.TestVmapPhysicalViewGetPhysicalShape
[       OK ] VmapTest.TestVmapPhysicalViewGetPhysicalShape (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorExpand
[       OK ] VmapTest.TestBatchedTensorExpand (1 ms)
[ RUN      ] VmapTest.TestBatchedTensorUnsqueeze
[       OK ] VmapTest.TestBatchedTensorUnsqueeze (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorSqueeze
[       OK ] VmapTest.TestBatchedTensorSqueeze (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorTranspose
[       OK ] VmapTest.TestBatchedTensorTranspose (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorPermute
[       OK ] VmapTest.TestBatchedTensorPermute (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformBatchedBatched
[       OK ] VmapTest.TestMultiBatchVmapTransformBatchedBatched (3 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformBatchedUnbatched
[       OK ] VmapTest.TestMultiBatchVmapTransformBatchedUnbatched (1 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformMaxLevels
[       OK ] VmapTest.TestMultiBatchVmapTransformMaxLevels (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformMultipleTensors
[       OK ] VmapTest.TestMultiBatchVmapTransformMultipleTensors (1 ms)
[----------] 23 tests from VmapTest (22 ms total)

[----------] Global test environment tear-down
[==========] 23 tests from 1 test suite ran. (22 ms total)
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
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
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
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (10 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (4 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (17 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (12 ms)
[----------] 39 tests from OperatorRegistrationTestFunctorBasedKernel (62 ms total)

[----------] Global test environment tear-down
[==========] 39 tests from 1 test suite ran. (62 ms total)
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
[       OK ] MathKernelTest.NativeGroupNorm (7 ms)
[ RUN      ] MathKernelTest.NativeLayerNorm
[       OK ] MathKernelTest.NativeLayerNorm (4 ms)
[ RUN      ] MathKernelTest.Addr
[       OK ] MathKernelTest.Addr (1 ms)
[ RUN      ] MathKernelTest.SiluBackward
[       OK ] MathKernelTest.SiluBackward (0 ms)
[ RUN      ] MathKernelTest.MishBackward
[       OK ] MathKernelTest.MishBackward (0 ms)
[ RUN      ] MathKernelTest.Bmm
[       OK ] MathKernelTest.Bmm (1 ms)
[----------] 6 tests from MathKernelTest (15 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (15 ms total)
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
[       OK ] MemoryFormatTest.SetMemoryFormat (1 ms)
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
[       OK ] MemoryOverlapTest.NonContiguousTensor (1 ms)
[ RUN      ] MemoryOverlapTest.NonContiguousExpandedTensor
[       OK ] MemoryOverlapTest.NonContiguousExpandedTensor (0 ms)
[ RUN      ] MemoryOverlapTest.ContiguousTensor
[       OK ] MemoryOverlapTest.ContiguousTensor (0 ms)
[ RUN      ] MemoryOverlapTest.ContiguousExpandedTensor
[       OK ] MemoryOverlapTest.ContiguousExpandedTensor (0 ms)
[----------] 6 tests from MemoryOverlapTest (1 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (2 ms total)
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
[W1220 13:59:25.246940297 TensorCompare.cpp:691] Warning: where received a uint8 condition tensor. This behavior is deprecated and will be removed in a future version of PyTorch. Use a boolean condition instead. (function operator())
[       OK ] TestNative.NativeTestCPU (9 ms)
[ RUN      ] TestNative.NativeTestGPU
[       OK ] TestNative.NativeTestGPU (0 ms)
[----------] 2 tests from TestNative (9 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (9 ms total)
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
[       OK ] OperatorRegistrationTest.whenRegisteringWithSchemaBeforeKernelInOptionsObject_thenCanBeCalled (1 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithSchemaAfterKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithSchemaAfterKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithNameBeforeKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithNameBeforeKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithNameAfterKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithNameAfterKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithoutSchema_thenFails
[       OK ] OperatorRegistrationTest.whenRegisteringWithoutSchema_thenFails (1 ms)
[ RUN      ] OperatorRegistrationTest.whenCallingOpWithWrongDispatchKey_thenFails
[       OK ] OperatorRegistrationTest.whenCallingOpWithWrongDispatchKey_thenFails (2 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithCatchallKernel_whenCallingOp_thenCallsCatchallKernel
[       OK ] OperatorRegistrationTest.givenOpWithCatchallKernel_whenCallingOp_thenCallsCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithDispatchedKernelOutOfScope_whenRegisteringCatchallKernelAndCallingOp_thenCallsCatchallKernel
[       OK ] OperatorRegistrationTest.givenOpWithDispatchedKernelOutOfScope_whenRegisteringCatchallKernelAndCallingOp_thenCallsCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithCatchallKernelOutOfScope_whenRegisteringDispatchedKernelAndCallingOp_thenCallsCatchallKernel
[       OK ] OperatorRegistrationTest.givenOpWithCatchallKernelOutOfScope_whenRegisteringDispatchedKernelAndCallingOp_thenCallsCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithSchema_thenOnlyRegistersSchema
[       OK ] OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithSchema_thenOnlyRegistersSchema (1 ms)
… 105 output lines omitted here; the complete original log is linked below …
[ RUN      ] NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradAndCatchAllKernel
[W1220 13:59:28.924815340 OperatorEntry.cpp:215] Warning: Warning only once for all operators,  other operators may also be overridden.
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
[       OK ] NewOperatorRegistrationTest.dispatch (1 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchAutogradPrecedence
[       OK ] NewOperatorRegistrationTest.dispatchAutogradPrecedence (0 ms)
[ RUN      ] NewOperatorRegistrationTest.throwsWhenRegisterToBackendMapsToAutogradOther
[       OK ] NewOperatorRegistrationTest.throwsWhenRegisterToBackendMapsToAutogradOther (1 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchMultipleTensors
[       OK ] NewOperatorRegistrationTest.dispatchMultipleTensors (13 ms)
[ RUN      ] NewOperatorRegistrationTest.registerCompositeImplicitAutogradWithCPUKernel_andCallAutogradOtherKernel_callsComposite
[       OK ] NewOperatorRegistrationTest.registerCompositeImplicitAutogradWithCPUKernel_andCallAutogradOtherKernel_callsComposite (1 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchMultiple
[       OK ] NewOperatorRegistrationTest.dispatchMultiple (0 ms)
[ RUN      ] NewOperatorRegistrationTest.fallback
[       OK ] NewOperatorRegistrationTest.fallback (16 ms)
[ RUN      ] NewOperatorRegistrationTest.BackendSelectRedispatchesToCPU
[       OK ] NewOperatorRegistrationTest.BackendSelectRedispatchesToCPU (1 ms)
[ RUN      ] NewOperatorRegistrationTest.TorchLibraryTwiceIsError
[       OK ] NewOperatorRegistrationTest.TorchLibraryTwiceIsError (1 ms)
[ RUN      ] NewOperatorRegistrationTest.CppFunction
[       OK ] NewOperatorRegistrationTest.CppFunction (3 ms)
[ RUN      ] NewOperatorRegistrationTest.testDelayedListener
[       OK ] NewOperatorRegistrationTest.testDelayedListener (1 ms)
[ RUN      ] NewOperatorRegistrationTest.testImplNoDefGetsCaught
[       OK ] NewOperatorRegistrationTest.testImplNoDefGetsCaught (0 ms)
[----------] 28 tests from NewOperatorRegistrationTest (79 ms total)

[----------] Global test environment tear-down
[==========] 79 tests from 2 test suites ran. (562 ms total)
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
[----------] 4 tests from OperatorsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (2 ms total)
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
[       OK ] PackedtensoraccessorTest.TransposeTest (1 ms)
[----------] 1 test from PackedtensoraccessorTest (1 ms total)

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
[       OK ] PowTest.IntTensorPowAllScalars (39 ms)
[ RUN      ] PowTest.LongTensorPowAllScalars
[       OK ] PowTest.LongTensorPowAllScalars (39 ms)
[ RUN      ] PowTest.FloatTensorPowAllScalars
[       OK ] PowTest.FloatTensorPowAllScalars (51 ms)
[ RUN      ] PowTest.DoubleTensorPowAllScalars
[       OK ] PowTest.DoubleTensorPowAllScalars (28 ms)
[ RUN      ] PowTest.IntScalarPowAllTensors
[       OK ] PowTest.IntScalarPowAllTensors (10 ms)
[ RUN      ] PowTest.LongScalarPowAllTensors
[       OK ] PowTest.LongScalarPowAllTensors (7 ms)
[ RUN      ] PowTest.FloatScalarPowAllTensors
[       OK ] PowTest.FloatScalarPowAllTensors (5 ms)
[ RUN      ] PowTest.DoubleScalarPowAllTensors
[       OK ] PowTest.DoubleScalarPowAllTensors (2 ms)
[ RUN      ] PowTest.IntTensorPowIntTensor
[       OK ] PowTest.IntTensorPowIntTensor (3 ms)
[ RUN      ] PowTest.LongTensorPowLongTensor
[       OK ] PowTest.LongTensorPowLongTensor (3 ms)
[ RUN      ] PowTest.FloatTensorPowFloatTensor
[       OK ] PowTest.FloatTensorPowFloatTensor (3 ms)
[ RUN      ] PowTest.DoubleTensorPowDoubleTensor
[       OK ] PowTest.DoubleTensorPowDoubleTensor (3 ms)
[ RUN      ] PowTest.TestIntegralPow
[       OK ] PowTest.TestIntegralPow (0 ms)
[----------] 13 tests from PowTest (198 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 1 test suite ran. (199 ms total)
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
[W1220 13:59:34.518972786 Quantizer.cpp:116] Warning: torch.quantize_per_tensor, torch.quantize_per_channel and other quantized tensor creation functions that produce tensors with dtype torch.quint8, torch.qint8, and torch.qint32 are deprecated and will be removed in a future PyTorch release. Please see https://github.com/pytorch/pytorch/issues/184982 for more information. (function operator())
[       OK ] TestQTensor.QuantDequantAPIs (1 ms)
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
[       OK ] TestQTensor.QuantizePerChannel4dChannelsLast (42 ms)
[ RUN      ] TestQTensor.FromBlobQuantizedPerTensor
[       OK ] TestQTensor.FromBlobQuantizedPerTensor (0 ms)
[ RUN      ] TestQTensor.FromBlobQuantizedPerChannel
[       OK ] TestQTensor.FromBlobQuantizedPerChannel (0 ms)
[----------] 9 tests from TestQTensor (46 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 1 test suite ran. (46 ms total)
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
[       OK ] TestScalarTensor.TestScalarTensorCPU (16 ms)
[ RUN      ] TestScalarTensor.TestScalarTensorCUDA
[       OK ] TestScalarTensor.TestScalarTensorCUDA (0 ms)
[ RUN      ] TestScalarTensor.TestScalarTensorMPS
[       OK ] TestScalarTensor.TestScalarTensorMPS (0 ms)
[----------] 3 tests from TestScalarTensor (17 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (17 ms total)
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
[       OK ] TestScalar.TestScalar (2 ms)
[ RUN      ] TestScalar.TestConj
[       OK ] TestScalar.TestConj (0 ms)
[ RUN      ] TestScalar.TestEqual
[       OK ] TestScalar.TestEqual (0 ms)
[ RUN      ] TestScalar.TestFormatting
[       OK ] TestScalar.TestFormatting (0 ms)
[----------] 4 tests from TestScalar (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (3 ms total)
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
[       OK ] StridePropertiesTest.StrideIndicesTest (1 ms)
[ RUN      ] StridePropertiesTest.ZeroStrideIndicesEagerConsistencyTest
[       OK ] StridePropertiesTest.ZeroStrideIndicesEagerConsistencyTest (0 ms)
[ RUN      ] StridePropertiesTest.ExpandedStrideIndicesTest
[       OK ] StridePropertiesTest.ExpandedStrideIndicesTest (0 ms)
[ RUN      ] StridePropertiesTest.SlicedStrideIndicesTest
[       OK ] StridePropertiesTest.SlicedStrideIndicesTest (0 ms)
[----------] 4 tests from StridePropertiesTest (1 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (1 ms total)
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
[       OK ] TensorIteratorTest.SerialLoopUnary_Byte (1 ms)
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
[==========] 67 tests from 1 test suite ran. (10 ms total)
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
[       OK ] TestParallel.TestParallel (4 ms)
[ RUN      ] TestParallel.NestedParallel
[       OK ] TestParallel.NestedParallel (3 ms)
[ RUN      ] TestParallel.NestedParallelThreadId
[       OK ] TestParallel.NestedParallelThreadId (0 ms)
[ RUN      ] TestParallel.Exceptions
[       OK ] TestParallel.Exceptions (0 ms)
[ RUN      ] TestParallel.InvokeParallelNoUseAfterFree
[       OK ] TestParallel.InvokeParallelNoUseAfterFree (51 ms)
[ RUN      ] TestParallel.IntraOpLaunchFuture
[       OK ] TestParallel.IntraOpLaunchFuture (0 ms)
[----------] 6 tests from TestParallel (59 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (59 ms total)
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
[       OK ] ThreadInitTest.ThreadInit (523 ms)
[----------] 1 test from ThreadInitTest (523 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (523 ms total)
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
[       OK ] TypeCustomPrinter.Basic (1 ms)
[ RUN      ] TypeCustomPrinter.ContainedTypes
[       OK ] TypeCustomPrinter.ContainedTypes (0 ms)
[ RUN      ] TypeCustomPrinter.NamedTuples
[       OK ] TypeCustomPrinter.NamedTuples (0 ms)
[----------] 3 tests from TypeCustomPrinter (1 ms total)

[----------] 6 tests from TypeEquality
[ RUN      ] TypeEquality.ClassBasic
[       OK ] TypeEquality.ClassBasic (18 ms)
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
[----------] 6 tests from TypeEquality (19 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 2 test suites ran. (21 ms total)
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
[       OK ] TestUndefined.UndefinedTest (2 ms)
[----------] 1 test from TestUndefined (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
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
[       OK ] TestWeakPointer.WeakPointerGetsInvalidated (1 ms)
[ RUN      ] TestWeakPointer.WeakPointerLock
[       OK ] TestWeakPointer.WeakPointerLock (0 ms)
[ RUN      ] TestWeakPointer.WeakUpdatesRefcountsTest
[       OK ] TestWeakPointer.WeakUpdatesRefcountsTest (0 ms)
[----------] 3 tests from TestWeakPointer (1 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (1 ms total)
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
[==========] 1 test from 1 test suite ran. (2 ms total)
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

**Recorded OBS unresolvable:** Current RISC-V jobs are unresolvable: python-networkx requires python(abi)=3.14 while configured python3 provides 3.15, and libomp23-devel also requires unavailable libpython3.14.so.1.0()(64bit).

```text
nothing provides python(abi) = 3.14 needed by python-networkx, (got version 3.15 provided by python3), (got version 3.15 provided by python3), (got version 3.15 provided by python3-bootstrap), nothing provides libpython3.14.so.1.0()(64bit) needed by libomp23-devel
```

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/build-failures/python-torch-ruyiai/riscv64/ON/diagnosis.json).

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/e4eaa5d1644640cf203af10edeba882fefa0d95a/artifacts/torch-riscv-revision5/resumes/torch-revision5-24/archive/builds/python-torch-ruyiai/riscv64-tests-on/manifest.json).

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
[       OK ] SourceRangeTest.test_substr (1 ms)
[ RUN      ] SourceRangeTest.test_iter_simple
[       OK ] SourceRangeTest.test_iter_simple (0 ms)
[ RUN      ] SourceRangeTest.test_iter
[       OK ] SourceRangeTest.test_iter (0 ms)
[ RUN      ] SourceRangeTest.SimpleString
[       OK ] SourceRangeTest.SimpleString (0 ms)
[----------] 5 tests from SourceRangeTest (1 ms total)

[----------] 2 tests from AddIfThenElseOpTest
[ RUN      ] AddIfThenElseOpTest.AddIfThenElseOpSimple
[       OK ] AddIfThenElseOpTest.AddIfThenElseOpSimple (17 ms)
[ RUN      ] AddIfThenElseOpTest.NoIfThenElseOpMultipleOutputs
[       OK ] AddIfThenElseOpTest.NoIfThenElseOpMultipleOutputs (0 ms)
[----------] 2 tests from AddIfThenElseOpTest (17 ms total)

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
[----------] 12 tests from AliasAnalysisTest/BatchAndInstanceNormFixture (2 ms total)

[----------] 10 tests from PyTorch/LiteInterpreterDynamicTypeTestFixture
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/0
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/0 (3901 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/1
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/1 (5439 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/2
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/2 (6834 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/3
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/3 (6344 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/4
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/4 (6515 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/5
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/5 (6371 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/6
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/6 (6302 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/7
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/7 (6251 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/8
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/8 (5812 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/9
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/9 (5859 ms)
[----------] 10 tests from PyTorch/LiteInterpreterDynamicTypeTestFixture (59668 ms total)

[----------] Global test environment tear-down
[==========] 588 tests from 124 test suites ran. (62329 ms total)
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

[  FAILED  ] LazyGraphExecutorTest.TestClearComputationCache (2 ms)
[ RUN      ] LazyGraphExecutorTest.TestRemoveSpecificCacheEntry
… 2 output lines omitted here; the complete original log is linked below …

[  FAILED  ] LazyGraphExecutorTest.TestRemoveSpecificCacheEntry (0 ms)
[----------] 2 tests from LazyGraphExecutorTest (2 ms total)
… 5 output lines omitted here; the complete original log is linked below …

[  FAILED  ] LazyOpsTest.TestScalarTensor (0 ms)
[ RUN      ] LazyOpsTest.TestClone
… 2 output lines omitted here; the complete original log is linked below …

[  FAILED  ] LazyOpsTest.TestClone (0 ms)
[ RUN      ] LazyOpsTest.TestTo
[       OK ] LazyOpsTest.TestTo (0 ms)
[ RUN      ] LazyOpsTest.TestIsFloatingPoint
[       OK ] LazyOpsTest.TestIsFloatingPoint (0 ms)
[ RUN      ] LazyOpsTest.TestIsSigned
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
[       OK ] LazyOpsTest.TestLogicalTypeWithInterop (1 ms)
[ RUN      ] LazyOpsTest.TestAdd
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestAdd (0 ms)
[ RUN      ] LazyOpsTest.TestAddHalf
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestAddHalf (0 ms)
[ RUN      ] LazyOpsTest.TestAddMixedPrecision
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
<summary>/usr/lib64/python3.15/site-packages/torch/test/inline_container_test — Failed (exit -11)</summary>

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

Exit: -11.

**Output:**

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 4 test suites.
[----------] Global test environment set-up.
[----------] 4 tests from PyTorchStreamWriterAndReader
[ RUN      ] PyTorchStreamWriterAndReader.SaveAndLoad
[       OK ] PyTorchStreamWriterAndReader.SaveAndLoad (0 ms)
[ RUN      ] PyTorchStreamWriterAndReader.LoadWithMultiThreads
[       OK ] PyTorchStreamWriterAndReader.LoadWithMultiThreads (14 ms)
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
[       OK ] FileStoreTest.testGetAndSet (1 ms)
[ RUN      ] FileStoreTest.testGetAndSetWithPrefix
[       OK ] FileStoreTest.testGetAndSetWithPrefix (1 ms)
[ RUN      ] FileStoreTest.testStressStore
[       OK ] FileStoreTest.testStressStore (27 ms)
[ RUN      ] FileStoreTest.testStressStoreWithPrefix
[       OK ] FileStoreTest.testStressStoreWithPrefix (26 ms)
[----------] 4 tests from FileStoreTest (56 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (56 ms total)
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
[       OK ] HashStoreTest.testGetAndSet (101 ms)
[ RUN      ] HashStoreTest.testGetAndSetWithPrefix
[       OK ] HashStoreTest.testGetAndSetWithPrefix (100 ms)
[ RUN      ] HashStoreTest.testStressStore
[       OK ] HashStoreTest.testStressStore (1 ms)
[ RUN      ] HashStoreTest.testStressStoreWithPrefix
[       OK ] HashStoreTest.testStressStoreWithPrefix (0 ms)
[----------] 4 tests from HashStoreTest (203 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (203 ms total)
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
[W1220 13:54:18.757415726 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=6, addr=[localhost]:40378, remote=[localhost]:45047) returned 0, likely a timeout
[W1220 13:54:18.757611135 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=6, addr=[localhost]:40378, remote=[localhost]:45047) timed out after 100ms
[       OK ] TCPStoreTest.testHelper (1394 ms)
[ RUN      ] TCPStoreTest.testHelperUV
[W1220 13:54:19.151427529 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=12, addr=[localhost]:45110, remote=[localhost]:42923) returned 0, likely a timeout
[W1220 13:54:19.151578523 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=12, addr=[localhost]:45110, remote=[localhost]:42923) timed out after 100ms
[       OK ] TCPStoreTest.testHelperUV (1380 ms)
[ RUN      ] TCPStoreTest.testHelperPrefix
[W1220 13:54:21.532834658 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=8, addr=[localhost]:53682, remote=[localhost]:36023) returned 0, likely a timeout
[W1220 13:54:21.532984152 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=8, addr=[localhost]:53682, remote=[localhost]:36023) timed out after 100ms
[       OK ] TCPStoreTest.testHelperPrefix (1375 ms)
[ RUN      ] TCPStoreTest.testHelperPrefixUV
[W1220 13:54:22.907029192 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=12, addr=[localhost]:52542, remote=[localhost]:33137) returned 0, likely a timeout
[W1220 13:54:22.907171312 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=12, addr=[localhost]:52542, remote=[localhost]:33137) timed out after 100ms
[       OK ] TCPStoreTest.testHelperPrefixUV (1394 ms)
[ RUN      ] TCPStoreTest.testCleanShutdown
[W1220 13:54:23.183382438 TCPStore.cpp:139] [c10d] recvValueWithTimeout failed on SocketImpl(fd=14, addr=[localhost]:56142, remote=[localhost]:43473): Failed to recv, got 0 bytes. Connection was likely closed. Did the remote server shutdown or crash?
Exception raised from recvBytes at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/torch/csrc/distributed/c10d/Utils.hpp:794 (most recent call first):
frame #0: c10::Error::Error(c10::SourceLocation, std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> >) + 0xfc (0x3f89233e78 in /usr/lib64/python3.15/site-packages/torch/lib/libc10.so)
frame #1: c10::DistNetworkError::DistNetworkError(c10::SourceLocation, std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> >) + 0xd6 (0x3f89234f90 in /usr/lib64/python3.15/site-packages/torch/lib/libc10.so)
frame #2: <unknown function> + 0x6eccda4 (0x3f905f0da4 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #3: <unknown function> + 0x6ecc804 (0x3f905f0804 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #4: c10d::TCPStore::doWait(c10::ArrayRef<std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > >, std::chrono::duration<long, std::ratio<1l, 1000l> >) + 0x114 (0x3f905ed082 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #5: c10d::TCPStore::doGet(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&) + 0x36 (0x3f905ecc38 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #6: c10d::TCPStore::get(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&) + 0x88 (0x3f905e7404 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #7: <unknown function> + 0x234aa (0x2ad33bb4aa in /usr/lib64/python3.15/site-packages/torch/bin/TCPStoreTest)
frame #8: <unknown function> + 0xe13ec (0x3f88ffc3ec in /usr/lib64/libstdc++.so.6)
frame #9: <unknown function> + 0x7b1e2 (0x3f88d3c1e2 in /usr/lib64/libc.so.6)
frame #10: <unknown function> + 0xd37cc (0x3f88d947cc in /usr/lib64/libc.so.6)

[       OK ] TCPStoreTest.testCleanShutdown (3 ms)
[ RUN      ] TCPStoreTest.testLibUVPartialRead
[       OK ] TCPStoreTest.testLibUVPartialRead (10004 ms)
[ RUN      ] TCPStoreTest.testLibUVSetAndWait
[       OK ] TCPStoreTest.testLibUVSetAndWait (106 ms)
[ RUN      ] TCPStoreTest.testMultiTenantStores
[       OK ] TCPStoreTest.testMultiTenantStores (1 ms)
[ RUN      ] TCPStoreTest.testMultiTenantStoresUV
[       OK ] TCPStoreTest.testMultiTenantStoresUV (1 ms)
[ RUN      ] TCPStoreTest.testBarrier
[       OK ] TCPStoreTest.testBarrier (1 ms)
[ RUN      ] TCPStoreTest.testBarrierUV
[       OK ] TCPStoreTest.testBarrierUV (2 ms)
[ RUN      ] TCPStoreTest.testBarrierTimeout
[W1220 13:54:33.404579383 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=8, addr=[localhost]:60040, remote=[localhost]:38029) returned 0, likely a timeout
[W1220 13:54:33.404708461 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=8, addr=[localhost]:60040, remote=[localhost]:38029) timed out after 100ms
[       OK ] TCPStoreTest.testBarrierTimeout (101 ms)
[ RUN      ] TCPStoreTest.testBarrierTimeoutUV
[W1220 13:54:34.505921899 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=12, addr=[localhost]:47514, remote=[localhost]:37069) returned 0, likely a timeout
[W1220 13:54:34.505996771 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=12, addr=[localhost]:47514, remote=[localhost]:37069) timed out after 100ms
[       OK ] TCPStoreTest.testBarrierTimeoutUV (101 ms)
[----------] 13 tests from TCPStoreTest (15869 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 1 test suite ran. (15870 ms total)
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
[==========] 104 tests from 21 test suites ran. (4 ms total)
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
[       OK ] AutogradAPITests.RegisterHookVoidReturnAcceptsUndefinedTensor (1 ms)
[ RUN      ] AutogradAPITests.RegisterHookTensorReturnAcceptsUndefinedTensor
[       OK ] AutogradAPITests.RegisterHookTensorReturnAcceptsUndefinedTensor (0 ms)
[ RUN      ] AutogradAPITests.BackwardSimpleTest
[       OK ] AutogradAPITests.BackwardSimpleTest (1 ms)
[ RUN      ] AutogradAPITests.BackwardTest
[W1220 13:54:35.702821205 engine.cpp:1450] Warning: Using backward() with create_graph=True will create a reference cycle between the parameter and its gradient which can cause a memory leak. We recommend using autograd.grad when creating the graph to avoid this. If you have to use this function, make sure to reset the .grad fields of your parameters to None after use to break the cycle and avoid the leak. (function operator())
[       OK ] AutogradAPITests.BackwardTest (0 ms)
[ RUN      ] AutogradAPITests.GradSimpleTest
[       OK ] AutogradAPITests.GradSimpleTest (0 ms)
[ RUN      ] AutogradAPITests.GradTest
[       OK ] AutogradAPITests.GradTest (0 ms)
[ RUN      ] AutogradAPITests.GradNonLeafTest
[W1220 13:54:35.705731008 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[W1220 13:54:35.706047162 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[W1220 13:54:35.706367650 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[W1220 13:54:35.706677096 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[       OK ] AutogradAPITests.GradNonLeafTest (2 ms)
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
[----------] 28 tests from InferenceModeTest (3 ms total)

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
[       OK ] OperationTest.Lerp (2 ms)
[ RUN      ] OperationTest.Cross
[W1220 13:57:08.803578701 Cross.cpp:65] Warning: Using torch.cross without specifying the dim arg is deprecated.
Please either pass the dim explicitly or simply use torch.linalg.cross.
The default value of dim will change to agree with that of linalg.cross in a future release. (function operator())
[       OK ] OperationTest.Cross (11 ms)
[ RUN      ] OperationTest.Linear_out
[       OK ] OperationTest.Linear_out (0 ms)
[----------] 3 tests from OperationTest (14 ms total)

[----------] 2 tests from NestedIntTest
[ RUN      ] NestedIntTest.Comparisons
[       OK ] NestedIntTest.Comparisons (1 ms)
[ RUN      ] NestedIntTest.WithFactor
[       OK ] NestedIntTest.WithFactor (0 ms)
[----------] 2 tests from NestedIntTest (1 ms total)

[----------] Global test environment tear-down
[==========] 1024 tests from 51 test suites ran. (153116 ms total)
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
[       OK ] WireSerialize.RecopySparseTensors (106 ms)
[ RUN      ] WireSerialize.CloneSparseTensors
[       OK ] WireSerialize.CloneSparseTensors (105 ms)
[ RUN      ] WireSerialize.Errors
[       OK ] WireSerialize.Errors (2 ms)
[ DISABLED ] WireSerialize.DISABLED_Sparse
[----------] 4 tests from WireSerialize (216 ms total)

[----------] 1 test from TestE2ETensorPipe
[ RUN      ] TestE2ETensorPipe.TestTrainingLoop
[W1220 13:57:10.118256011 tensorpipe_agent.cpp:723] RPC agent for worker encountered error when reading incoming request from worker: pipe closed (this error originated at tensorpipe/core/pipe_impl.cc:356)
[       OK ] TestE2ETensorPipe.TestTrainingLoop (968 ms)
[----------] 1 test from TestE2ETensorPipe (968 ms total)

[----------] 3 tests from TensorpipeSerialize
[ RUN      ] TensorpipeSerialize.Base
[       OK ] TensorpipeSerialize.Base (0 ms)
[ RUN      ] TensorpipeSerialize.RecopySparseTensors
[       OK ] TensorpipeSerialize.RecopySparseTensors (107 ms)
[ RUN      ] TensorpipeSerialize.NoDeleterTensors
[       OK ] TensorpipeSerialize.NoDeleterTensors (0 ms)
[----------] 3 tests from TensorpipeSerialize (108 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 3 test suites ran. (1293 ms total)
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
[       OK ] DistAutogradTest.TestSendFunctionInvalidInputs (3 ms)
[ RUN      ] DistAutogradTest.TestInitializedContextCleanup
[       OK ] DistAutogradTest.TestInitializedContextCleanup (5 ms)
[ RUN      ] DistAutogradTest.TestInitializedContextCleanupSendFunction
[       OK ] DistAutogradTest.TestInitializedContextCleanupSendFunction (1 ms)
[----------] 3 tests from DistAutogradTest (10 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (10 ms total)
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
[       OK ] TorchStableIValue.TestStableIValueLargeAmount (127 ms)
[ RUN      ] TorchStableIValue.TestStringRoundtrip
[       OK ] TorchStableIValue.TestStringRoundtrip (0 ms)
[----------] 3 tests from TorchStableIValue (127 ms total)

[----------] 1 test from TorchPyObjectConversion
[ RUN      ] TorchPyObjectConversion.NoopErrorsWithoutLibtorchPython
[       OK ] TorchPyObjectConversion.NoopErrorsWithoutLibtorchPython (2 ms)
[----------] 1 test from TorchPyObjectConversion (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 2 test suites ran. (130 ms total)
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
[----------] 46 tests from DictTest (1 ms total)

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
[==========] 21 tests from 3 test suites ran. (1 ms total)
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
[==========] 28 tests from 1 test suite ran. (2 ms total)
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
[==========] 142 tests from 3 test suites ran. (2 ms total)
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
[----------] 10 tests from MaybeOwnedTest/1 (1 ms total)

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
[       OK ] ApplyUtilsTest.Contiguous2D (1 ms)
[ RUN      ] ApplyUtilsTest.Small2D
[       OK ] ApplyUtilsTest.Small2D (0 ms)
[ RUN      ] ApplyUtilsTest._2D
[       OK ] ApplyUtilsTest._2D (4 ms)
[ RUN      ] ApplyUtilsTest._3D
[       OK ] ApplyUtilsTest._3D (0 ms)
[ RUN      ] ApplyUtilsTest.Medium3D
[       OK ] ApplyUtilsTest.Medium3D (4 ms)
[ RUN      ] ApplyUtilsTest._10D
[       OK ] ApplyUtilsTest._10D (345 ms)
[----------] 6 tests from ApplyUtilsTest (357 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (357 ms total)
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
[       OK ] atest.operators (1 ms)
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
[       OK ] atest.atest (1 ms)
[----------] 16 tests from atest (4 ms total)

[----------] Global test environment tear-down
[==========] 16 tests from 1 test suite ran. (4 ms total)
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
[       OK ] BackendFallbackTest.TestBackendFallbackWithMode (15 ms)
[ RUN      ] BackendFallbackTest.TestBackendFallbackWithWrapper
[       OK ] BackendFallbackTest.TestBackendFallbackWithWrapper (10 ms)
[ RUN      ] BackendFallbackTest.TestFallthroughBackendFallback
[       OK ] BackendFallbackTest.TestFallthroughBackendFallback (10 ms)
[----------] 3 tests from BackendFallbackTest (36 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (37 ms total)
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
   11 ms
   2 ms
   3 ms
[       OK ] BasicTest.BasicTestCPU (26 ms)
[ RUN      ] BasicTest.BasicTestHalfCPU
   5 ms
   3 ms
   4 ms
[       OK ] BasicTest.BasicTestHalfCPU (16 ms)
[ RUN      ] BasicTest.BasicTestCUDA
[       OK ] BasicTest.BasicTestCUDA (0 ms)
[ RUN      ] BasicTest.FactoryMethodsTest
[       OK ] BasicTest.FactoryMethodsTest (0 ms)
[ RUN      ] BasicTest.BasicStdTestCPU
Simple example: called once
throw: call_once will retry
throw: call_once will retry
Didn't throw, call_once will not attempt again
[       OK ] BasicTest.BasicStdTestCPU (0 ms)
[ RUN      ] BasicTest.TestForBlobResizeCPU
[       OK ] BasicTest.TestForBlobResizeCPU (0 ms)
[ RUN      ] BasicTest.TestForBlobStridesResizeCPU
[       OK ] BasicTest.TestForBlobStridesResizeCPU (0 ms)
[ RUN      ] BasicTest.TestForBlobStridesOverflow
[       OK ] BasicTest.TestForBlobStridesOverflow (2 ms)
[----------] 8 tests from BasicTest (47 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 1 test suite ran. (47 ms total)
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
[       OK ] BroadcastTest.Broadcast (4 ms)
[----------] 1 test from BroadcastTest (4 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (4 ms total)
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
[==========] 3 tests from 3 test suites ran. (0 ms total)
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
[       OK ] DispatchKeySet.DoubletonPerBackend (5 ms)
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
[----------] 17 tests from DispatchKeySet (6 ms total)

[----------] Global test environment tear-down
[==========] 17 tests from 1 test suite ran. (6 ms total)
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
[       OK ] HalfConversion.TestNativeConversionToHalf (1 ms)
[----------] 2 tests from HalfConversion (1 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 2 test suites ran. (2 ms total)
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
[       OK ] LeftRightTest.writesCannotBeConcurrentWithWrites (100 ms)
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
[----------] 12 tests from LeftRightTest (101 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 1 test suite ran. (101 ms total)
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
[       OK ] SemaphoreTest.TestConcurrency (19 ms)
[----------] 1 test from SemaphoreTest (19 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (19 ms total)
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
[       OK ] Synchronized.TestMultiThreadedExecution (30 ms)
[----------] 2 tests from Synchronized (30 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (30 ms total)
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
[----------] 11 tests from ThreadLocalTest (0 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 2 test suites ran. (0 ms total)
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
[       OK ] TypeSafeSignMathTest.ExhaustiveEightAndSixteenBitSources (3 ms)
[ RUN      ] TypeSafeSignMathTest.BoundarySeedsWideSources
[       OK ] TypeSafeSignMathTest.BoundarySeedsWideSources (0 ms)
[ RUN      ] TypeSafeSignMathTest.CriticalRows
[       OK ] TypeSafeSignMathTest.CriticalRows (0 ms)
[----------] 3 tests from TypeSafeSignMathTest (4 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (4 ms total)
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
[       OK ] WaitCounter.ConcurrentUsage (0 ms)
[ RUN      ] WaitCounter.StaticHandlePerCallSite
[       OK ] WaitCounter.StaticHandlePerCallSite (0 ms)
[ RUN      ] WaitCounter.FactoryReturnsNullptr
[       OK ] WaitCounter.FactoryReturnsNullptr (0 ms)
[ RUN      ] WaitCounter.TimeMeasurement
[       OK ] WaitCounter.TimeMeasurement (10 ms)
[----------] 13 tests from WaitCounter (11 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 1 test suite ran. (11 ms total)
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
[       OK ] TestLog.Definition (0 ms)
[----------] 1 test from TestLog (0 ms total)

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
[       OK ] TestPowSqrt.Equal (0 ms)
[----------] 1 test from TestPowSqrt (0 ms total)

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
[==========] 17 tests from 13 test suites ran. (0 ms total)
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
[       OK ] ExceptionTest.CUDA_KERNEL_ASSERT (160 ms)
[ RUN      ] ExceptionTest.ErrorFormatting
[       OK ] ExceptionTest.ErrorFormatting (0 ms)
[ RUN      ] ExceptionTest.DontCallArgumentFunctionsTwiceOnFailure
[       OK ] ExceptionTest.DontCallArgumentFunctionsTwiceOnFailure (0 ms)
[----------] 4 tests from ExceptionTest (161 ms total)

[----------] 1 test from WarningTest
[ RUN      ] WarningTest.JustPrintWarning
[W1220 13:58:36.761866147 exception_test.cpp:46] Warning: I'm a warning (function TestBody)
[       OK ] WarningTest.JustPrintWarning (0 ms)
[----------] 1 test from WarningTest (0 ms total)

[----------] Global test environment tear-down
[==========] 5 tests from 2 test suites ran. (161 ms total)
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
2026-12-20T13:58:37+00:00
Running /usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_benchmark
Run on (8 X 24.001 MHz CPU s)
CPU Caches:
  L1 Instruction 64 KiB (x8)
  L1 Data 64 KiB (x8)
  L2 Unified 4096 KiB (x2)
Load Average: 1.17, 0.88, 0.42
----------------------------------------------------------------------------
Benchmark                                  Time             CPU   Iterations
----------------------------------------------------------------------------
BM_IntrusivePtrCtorDtor                 36.4 ns         36.4 ns     19245728
BM_SharedPtrCtorDtor                    6.37 ns         6.37 ns    109978523
BM_IntrusivePtrArray/16                  560 ns          559 ns      1252949
BM_IntrusivePtrArray/32                 1155 ns         1154 ns       606659
BM_IntrusivePtrArray/64                 2255 ns         2253 ns       309098
BM_IntrusivePtrArray/128                4497 ns         4493 ns       155772
BM_IntrusivePtrArray/256                8984 ns         8974 ns        77996
BM_IntrusivePtrArray/512               17956 ns        17935 ns        39027
BM_IntrusivePtrArray/1024              35897 ns        35860 ns        19520
BM_IntrusivePtrArray/2048              71819 ns        71713 ns         9762
BM_IntrusivePtrArray/4096             143594 ns       143410 ns         4881
BM_SharedPtrArray/16                    93.0 ns         92.9 ns      7621706
BM_SharedPtrArray/32                     189 ns          189 ns      3692302
BM_SharedPtrArray/64                     364 ns          364 ns      1923219
BM_SharedPtrArray/128                    732 ns          731 ns       959257
BM_SharedPtrArray/256                   1445 ns         1444 ns       484519
BM_SharedPtrArray/512                   2865 ns         2862 ns       244548
BM_SharedPtrArray/1024                  5717 ns         5711 ns       122578
BM_SharedPtrArray/2048                 11425 ns        11411 ns        61347
BM_SharedPtrArray/4096                 23789 ns        23748 ns        29480
BM_IntrusivePtrExclusiveOwnership       65.6 ns         65.5 ns     10674555
BM_SharedPtrExclusiveOwnership          75.7 ns         75.6 ns      9266987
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
[==========] 324 tests from 4 test suites ran. (2 ms total)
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
[       OK ] LazyTest.OptimisticLazy (1 ms)
[ RUN      ] LazyTest.PrecomputedLazyValue
[       OK ] LazyTest.PrecomputedLazyValue (0 ms)
[ RUN      ] LazyTest.OptimisticLazyValue
[       OK ] LazyTest.OptimisticLazyValue (0 ms)
[----------] 3 tests from LazyTest (1 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (1 ms total)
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
[       OK ] LoggingDeathTest.TestEnforceUsingFatal (164 ms)
[----------] 1 test from LoggingDeathTest (164 ms total)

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
[----------] 10 tests from LoggingTest (1 ms total)

[----------] Global test environment tear-down
[==========] 11 tests from 2 test suites ran. (165 ms total)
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
[F1220 13:58:58.612853575 nofatal_test.cpp:26] Check failed: 1 == 2 (1 vs. 2). i am a silly message 1
[F1220 13:58:58.613042692 nofatal_test.cpp:29] Check failed: 2 != 2 (2 vs. 2). 
[F1220 13:58:58.613097107 nofatal_test.cpp:31] Check failed: 2 < 2 (2 vs. 2). 
[F1220 13:58:58.613146146 nofatal_test.cpp:33] Check failed: 3 <= 2 (3 vs. 2). 
[F1220 13:58:58.613193894 nofatal_test.cpp:35] Check failed: 2 > 2 (2 vs. 2). 
[F1220 13:58:58.613241351 nofatal_test.cpp:37] Check failed: 2 >= 3 (2 vs. 3). 
[F1220 13:58:58.613288640 nofatal_test.cpp:41] Check failed: 'p' must be non NULL. 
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
[       OK ] OrderedPreservingDictTest.DictCollisions (200 ms)
[ RUN      ] OrderedPreservingDictTest.test_range_insert
[       OK ] OrderedPreservingDictTest.test_range_insert (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_range_erase_all
[       OK ] OrderedPreservingDictTest.test_range_erase_all (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_range_erase
[       OK ] OrderedPreservingDictTest.test_range_erase (2 ms)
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
[----------] 19 tests from OrderedPreservingDictTest (204 ms total)

[----------] Global test environment tear-down
[==========] 19 tests from 1 test suite ran. (204 ms total)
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
[       OK ] overflowsTest.NoSilentWrapSweep (3 ms)
[----------] 6 tests from overflowsTest (3 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (3 ms total)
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
[==========] 12 tests from 3 test suites ran. (0 ms total)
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
[       OK ] AllocatorTestCPU.test_clone (1 ms)
[----------] 1 test from AllocatorTestCPU (1 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (1 ms total)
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
[       OK ] CPUGeneratorImpl.TestMultithreadingGetEngineOperator (0 ms)
[ RUN      ] CPUGeneratorImpl.TestGetSetCurrentSeed
[       OK ] CPUGeneratorImpl.TestGetSetCurrentSeed (0 ms)
[ RUN      ] CPUGeneratorImpl.TestMultithreadingGetSetCurrentSeed
[       OK ] CPUGeneratorImpl.TestMultithreadingGetSetCurrentSeed (0 ms)
[ RUN      ] CPUGeneratorImpl.TestRNGForking
[       OK ] CPUGeneratorImpl.TestRNGForking (11 ms)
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
[----------] 16 tests from CPUGeneratorImpl (13 ms total)

[----------] Global test environment tear-down
[==========] 16 tests from 1 test suite ran. (13 ms total)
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
[       OK ] CPUAllocationPlanTest.with_control_flow (114 ms)
[ RUN      ] CPUAllocationPlanTest.with_profiling_alloc
[       OK ] CPUAllocationPlanTest.with_profiling_alloc (116 ms)
[----------] 2 tests from CPUAllocationPlanTest (230 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (230 ms total)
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
[       OK ] RNGTest.RandomFromTo (49 ms)
[ RUN      ] RNGTest.Random
[       OK ] RNGTest.Random (4 ms)
[ RUN      ] RNGTest.Random64bits
[       OK ] RNGTest.Random64bits (0 ms)
[ RUN      ] RNGTest.Normal
[       OK ] RNGTest.Normal (0 ms)
[ RUN      ] RNGTest.Normal_float_Tensor_out
[       OK ] RNGTest.Normal_float_Tensor_out (2 ms)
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
[----------] 22 tests from RNGTest (60 ms total)

[----------] Global test environment tear-down
[==========] 22 tests from 1 test suite ran. (60 ms total)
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
[       OK ] TestDlconvertor.TestDlconvertor (1 ms)
[ RUN      ] TestDlconvertor.TestDlconvertorNoStrides
[       OK ] TestDlconvertor.TestDlconvertorNoStrides (0 ms)
[----------] 2 tests from TestDlconvertor (1 ms total)

[----------] 2 tests from TestDlconvertorUnversioned
[ RUN      ] TestDlconvertorUnversioned.TestDlconvertor
[       OK ] TestDlconvertorUnversioned.TestDlconvertor (0 ms)
[ RUN      ] TestDlconvertorUnversioned.TestDlconvertorNoStrides
[       OK ] TestDlconvertorUnversioned.TestDlconvertorNoStrides (0 ms)
[----------] 2 tests from TestDlconvertorUnversioned (0 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 2 test suites ran. (1 ms total)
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
[       OK ] IValueTest.Basic (1 ms)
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
[----------] 37 tests from IValueTest (7 ms total)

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
[==========] 41 tests from 2 test suites ran. (8 ms total)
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
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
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
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (11 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (18 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (13 ms)
[----------] 48 tests from OperatorRegistrationTestLegacyFunctionBasedKernel (77 ms total)

[----------] Global test environment tear-down
[==========] 48 tests from 1 test suite ran. (77 ms total)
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
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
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
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (10 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (17 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (12 ms)
[----------] 36 tests from OperatorRegistrationTestFunctionBasedKernel (62 ms total)

[----------] 1 test from NewOperatorRegistrationTestFunctionBasedKernel
[ RUN      ] NewOperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] NewOperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (1 ms)
[----------] 1 test from NewOperatorRegistrationTestFunctionBasedKernel (1 ms total)

[----------] Global test environment tear-down
[==========] 37 tests from 2 test suites ran. (64 ms total)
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
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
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
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (11 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (18 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (13 ms)
[----------] 48 tests from OperatorRegistrationTestLegacyLambdaBasedKernel (77 ms total)

[----------] Global test environment tear-down
[==========] 48 tests from 1 test suite ran. (77 ms total)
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
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenOutOfLineKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenOutOfLineKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (1 ms)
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
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (9 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (17 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (12 ms)
[----------] 36 tests from OperatorRegistrationTestLambdaBasedKernel (63 ms total)

[----------] Global test environment tear-down
[==========] 36 tests from 1 test suite ran. (63 ms total)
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
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (1 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenFailsBecauseItCannotInferFromStackBasedKernel
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenFailsBecauseItCannotInferFromStackBasedKernel (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanAlsoBeCalledUnboxed
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanAlsoBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.callKernelsWithDispatchKeySetConvention_redispatchesToLowerPriorityKernels
[       OK ] OperatorRegistrationTestStackBasedKernel.callKernelsWithDispatchKeySetConvention_redispatchesToLowerPriorityKernels (27 ms)
[----------] 9 tests from OperatorRegistrationTestStackBasedKernel (34 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 1 test suite ran. (34 ms total)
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
[       OK ] VmapTest.TestBatchedTensor (1 ms)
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
[       OK ] VmapTest.TestBroadcastingVmapTransformBatchedBatched (2 ms)
[ RUN      ] VmapTest.TestBroadcastingVmapTransformBatchedUnbatched
[       OK ] VmapTest.TestBroadcastingVmapTransformBatchedUnbatched (1 ms)
[ RUN      ] VmapTest.TestBroadcastingVmapTransformMaxLevels
[       OK ] VmapTest.TestBroadcastingVmapTransformMaxLevels (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorMul
[       OK ] VmapTest.TestBatchedTensorMul (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorSize
[       OK ] VmapTest.TestBatchedTensorSize (0 ms)
[ RUN      ] VmapTest.TestVmapPhysicalViewGetPhysicalShape
[       OK ] VmapTest.TestVmapPhysicalViewGetPhysicalShape (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorExpand
[       OK ] VmapTest.TestBatchedTensorExpand (1 ms)
[ RUN      ] VmapTest.TestBatchedTensorUnsqueeze
[       OK ] VmapTest.TestBatchedTensorUnsqueeze (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorSqueeze
[       OK ] VmapTest.TestBatchedTensorSqueeze (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorTranspose
[       OK ] VmapTest.TestBatchedTensorTranspose (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorPermute
[       OK ] VmapTest.TestBatchedTensorPermute (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformBatchedBatched
[       OK ] VmapTest.TestMultiBatchVmapTransformBatchedBatched (3 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformBatchedUnbatched
[       OK ] VmapTest.TestMultiBatchVmapTransformBatchedUnbatched (1 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformMaxLevels
[       OK ] VmapTest.TestMultiBatchVmapTransformMaxLevels (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformMultipleTensors
[       OK ] VmapTest.TestMultiBatchVmapTransformMultipleTensors (1 ms)
[----------] 23 tests from VmapTest (22 ms total)

[----------] Global test environment tear-down
[==========] 23 tests from 1 test suite ran. (22 ms total)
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
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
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
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (10 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (4 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (17 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (12 ms)
[----------] 39 tests from OperatorRegistrationTestFunctorBasedKernel (62 ms total)

[----------] Global test environment tear-down
[==========] 39 tests from 1 test suite ran. (62 ms total)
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
[       OK ] MathKernelTest.NativeGroupNorm (7 ms)
[ RUN      ] MathKernelTest.NativeLayerNorm
[       OK ] MathKernelTest.NativeLayerNorm (4 ms)
[ RUN      ] MathKernelTest.Addr
[       OK ] MathKernelTest.Addr (1 ms)
[ RUN      ] MathKernelTest.SiluBackward
[       OK ] MathKernelTest.SiluBackward (0 ms)
[ RUN      ] MathKernelTest.MishBackward
[       OK ] MathKernelTest.MishBackward (0 ms)
[ RUN      ] MathKernelTest.Bmm
[       OK ] MathKernelTest.Bmm (1 ms)
[----------] 6 tests from MathKernelTest (15 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (15 ms total)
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
[       OK ] MemoryFormatTest.SetMemoryFormat (1 ms)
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
[       OK ] MemoryOverlapTest.NonContiguousTensor (1 ms)
[ RUN      ] MemoryOverlapTest.NonContiguousExpandedTensor
[       OK ] MemoryOverlapTest.NonContiguousExpandedTensor (0 ms)
[ RUN      ] MemoryOverlapTest.ContiguousTensor
[       OK ] MemoryOverlapTest.ContiguousTensor (0 ms)
[ RUN      ] MemoryOverlapTest.ContiguousExpandedTensor
[       OK ] MemoryOverlapTest.ContiguousExpandedTensor (0 ms)
[----------] 6 tests from MemoryOverlapTest (1 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (2 ms total)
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
[W1220 13:59:25.246940297 TensorCompare.cpp:691] Warning: where received a uint8 condition tensor. This behavior is deprecated and will be removed in a future version of PyTorch. Use a boolean condition instead. (function operator())
[       OK ] TestNative.NativeTestCPU (9 ms)
[ RUN      ] TestNative.NativeTestGPU
[       OK ] TestNative.NativeTestGPU (0 ms)
[----------] 2 tests from TestNative (9 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (9 ms total)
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
[       OK ] OperatorRegistrationTest.whenRegisteringWithSchemaBeforeKernelInOptionsObject_thenCanBeCalled (1 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithSchemaAfterKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithSchemaAfterKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithNameBeforeKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithNameBeforeKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithNameAfterKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithNameAfterKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithoutSchema_thenFails
[       OK ] OperatorRegistrationTest.whenRegisteringWithoutSchema_thenFails (1 ms)
[ RUN      ] OperatorRegistrationTest.whenCallingOpWithWrongDispatchKey_thenFails
[       OK ] OperatorRegistrationTest.whenCallingOpWithWrongDispatchKey_thenFails (2 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithCatchallKernel_whenCallingOp_thenCallsCatchallKernel
[       OK ] OperatorRegistrationTest.givenOpWithCatchallKernel_whenCallingOp_thenCallsCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithDispatchedKernelOutOfScope_whenRegisteringCatchallKernelAndCallingOp_thenCallsCatchallKernel
[       OK ] OperatorRegistrationTest.givenOpWithDispatchedKernelOutOfScope_whenRegisteringCatchallKernelAndCallingOp_thenCallsCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithCatchallKernelOutOfScope_whenRegisteringDispatchedKernelAndCallingOp_thenCallsCatchallKernel
[       OK ] OperatorRegistrationTest.givenOpWithCatchallKernelOutOfScope_whenRegisteringDispatchedKernelAndCallingOp_thenCallsCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithSchema_thenOnlyRegistersSchema
[       OK ] OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithSchema_thenOnlyRegistersSchema (1 ms)
… 105 output lines omitted here; the complete original log is linked below …
[ RUN      ] NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradAndCatchAllKernel
[W1220 13:59:28.924815340 OperatorEntry.cpp:215] Warning: Warning only once for all operators,  other operators may also be overridden.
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
[       OK ] NewOperatorRegistrationTest.dispatch (1 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchAutogradPrecedence
[       OK ] NewOperatorRegistrationTest.dispatchAutogradPrecedence (0 ms)
[ RUN      ] NewOperatorRegistrationTest.throwsWhenRegisterToBackendMapsToAutogradOther
[       OK ] NewOperatorRegistrationTest.throwsWhenRegisterToBackendMapsToAutogradOther (1 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchMultipleTensors
[       OK ] NewOperatorRegistrationTest.dispatchMultipleTensors (13 ms)
[ RUN      ] NewOperatorRegistrationTest.registerCompositeImplicitAutogradWithCPUKernel_andCallAutogradOtherKernel_callsComposite
[       OK ] NewOperatorRegistrationTest.registerCompositeImplicitAutogradWithCPUKernel_andCallAutogradOtherKernel_callsComposite (1 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchMultiple
[       OK ] NewOperatorRegistrationTest.dispatchMultiple (0 ms)
[ RUN      ] NewOperatorRegistrationTest.fallback
[       OK ] NewOperatorRegistrationTest.fallback (16 ms)
[ RUN      ] NewOperatorRegistrationTest.BackendSelectRedispatchesToCPU
[       OK ] NewOperatorRegistrationTest.BackendSelectRedispatchesToCPU (1 ms)
[ RUN      ] NewOperatorRegistrationTest.TorchLibraryTwiceIsError
[       OK ] NewOperatorRegistrationTest.TorchLibraryTwiceIsError (1 ms)
[ RUN      ] NewOperatorRegistrationTest.CppFunction
[       OK ] NewOperatorRegistrationTest.CppFunction (3 ms)
[ RUN      ] NewOperatorRegistrationTest.testDelayedListener
[       OK ] NewOperatorRegistrationTest.testDelayedListener (1 ms)
[ RUN      ] NewOperatorRegistrationTest.testImplNoDefGetsCaught
[       OK ] NewOperatorRegistrationTest.testImplNoDefGetsCaught (0 ms)
[----------] 28 tests from NewOperatorRegistrationTest (79 ms total)

[----------] Global test environment tear-down
[==========] 79 tests from 2 test suites ran. (562 ms total)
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
[----------] 4 tests from OperatorsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (2 ms total)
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
[       OK ] PackedtensoraccessorTest.TransposeTest (1 ms)
[----------] 1 test from PackedtensoraccessorTest (1 ms total)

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
[       OK ] PowTest.IntTensorPowAllScalars (39 ms)
[ RUN      ] PowTest.LongTensorPowAllScalars
[       OK ] PowTest.LongTensorPowAllScalars (39 ms)
[ RUN      ] PowTest.FloatTensorPowAllScalars
[       OK ] PowTest.FloatTensorPowAllScalars (51 ms)
[ RUN      ] PowTest.DoubleTensorPowAllScalars
[       OK ] PowTest.DoubleTensorPowAllScalars (28 ms)
[ RUN      ] PowTest.IntScalarPowAllTensors
[       OK ] PowTest.IntScalarPowAllTensors (10 ms)
[ RUN      ] PowTest.LongScalarPowAllTensors
[       OK ] PowTest.LongScalarPowAllTensors (7 ms)
[ RUN      ] PowTest.FloatScalarPowAllTensors
[       OK ] PowTest.FloatScalarPowAllTensors (5 ms)
[ RUN      ] PowTest.DoubleScalarPowAllTensors
[       OK ] PowTest.DoubleScalarPowAllTensors (2 ms)
[ RUN      ] PowTest.IntTensorPowIntTensor
[       OK ] PowTest.IntTensorPowIntTensor (3 ms)
[ RUN      ] PowTest.LongTensorPowLongTensor
[       OK ] PowTest.LongTensorPowLongTensor (3 ms)
[ RUN      ] PowTest.FloatTensorPowFloatTensor
[       OK ] PowTest.FloatTensorPowFloatTensor (3 ms)
[ RUN      ] PowTest.DoubleTensorPowDoubleTensor
[       OK ] PowTest.DoubleTensorPowDoubleTensor (3 ms)
[ RUN      ] PowTest.TestIntegralPow
[       OK ] PowTest.TestIntegralPow (0 ms)
[----------] 13 tests from PowTest (198 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 1 test suite ran. (199 ms total)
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
[W1220 13:59:34.518972786 Quantizer.cpp:116] Warning: torch.quantize_per_tensor, torch.quantize_per_channel and other quantized tensor creation functions that produce tensors with dtype torch.quint8, torch.qint8, and torch.qint32 are deprecated and will be removed in a future PyTorch release. Please see https://github.com/pytorch/pytorch/issues/184982 for more information. (function operator())
[       OK ] TestQTensor.QuantDequantAPIs (1 ms)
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
[       OK ] TestQTensor.QuantizePerChannel4dChannelsLast (42 ms)
[ RUN      ] TestQTensor.FromBlobQuantizedPerTensor
[       OK ] TestQTensor.FromBlobQuantizedPerTensor (0 ms)
[ RUN      ] TestQTensor.FromBlobQuantizedPerChannel
[       OK ] TestQTensor.FromBlobQuantizedPerChannel (0 ms)
[----------] 9 tests from TestQTensor (46 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 1 test suite ran. (46 ms total)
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
[       OK ] TestScalarTensor.TestScalarTensorCPU (16 ms)
[ RUN      ] TestScalarTensor.TestScalarTensorCUDA
[       OK ] TestScalarTensor.TestScalarTensorCUDA (0 ms)
[ RUN      ] TestScalarTensor.TestScalarTensorMPS
[       OK ] TestScalarTensor.TestScalarTensorMPS (0 ms)
[----------] 3 tests from TestScalarTensor (17 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (17 ms total)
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
[       OK ] TestScalar.TestScalar (2 ms)
[ RUN      ] TestScalar.TestConj
[       OK ] TestScalar.TestConj (0 ms)
[ RUN      ] TestScalar.TestEqual
[       OK ] TestScalar.TestEqual (0 ms)
[ RUN      ] TestScalar.TestFormatting
[       OK ] TestScalar.TestFormatting (0 ms)
[----------] 4 tests from TestScalar (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (3 ms total)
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
[       OK ] StridePropertiesTest.StrideIndicesTest (1 ms)
[ RUN      ] StridePropertiesTest.ZeroStrideIndicesEagerConsistencyTest
[       OK ] StridePropertiesTest.ZeroStrideIndicesEagerConsistencyTest (0 ms)
[ RUN      ] StridePropertiesTest.ExpandedStrideIndicesTest
[       OK ] StridePropertiesTest.ExpandedStrideIndicesTest (0 ms)
[ RUN      ] StridePropertiesTest.SlicedStrideIndicesTest
[       OK ] StridePropertiesTest.SlicedStrideIndicesTest (0 ms)
[----------] 4 tests from StridePropertiesTest (1 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (1 ms total)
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
[       OK ] TensorIteratorTest.SerialLoopUnary_Byte (1 ms)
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
[==========] 67 tests from 1 test suite ran. (10 ms total)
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
[       OK ] TestParallel.TestParallel (4 ms)
[ RUN      ] TestParallel.NestedParallel
[       OK ] TestParallel.NestedParallel (3 ms)
[ RUN      ] TestParallel.NestedParallelThreadId
[       OK ] TestParallel.NestedParallelThreadId (0 ms)
[ RUN      ] TestParallel.Exceptions
[       OK ] TestParallel.Exceptions (0 ms)
[ RUN      ] TestParallel.InvokeParallelNoUseAfterFree
[       OK ] TestParallel.InvokeParallelNoUseAfterFree (51 ms)
[ RUN      ] TestParallel.IntraOpLaunchFuture
[       OK ] TestParallel.IntraOpLaunchFuture (0 ms)
[----------] 6 tests from TestParallel (59 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (59 ms total)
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
[       OK ] ThreadInitTest.ThreadInit (523 ms)
[----------] 1 test from ThreadInitTest (523 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (523 ms total)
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
[       OK ] TypeCustomPrinter.Basic (1 ms)
[ RUN      ] TypeCustomPrinter.ContainedTypes
[       OK ] TypeCustomPrinter.ContainedTypes (0 ms)
[ RUN      ] TypeCustomPrinter.NamedTuples
[       OK ] TypeCustomPrinter.NamedTuples (0 ms)
[----------] 3 tests from TypeCustomPrinter (1 ms total)

[----------] 6 tests from TypeEquality
[ RUN      ] TypeEquality.ClassBasic
[       OK ] TypeEquality.ClassBasic (18 ms)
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
[----------] 6 tests from TypeEquality (19 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 2 test suites ran. (21 ms total)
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
[       OK ] TestUndefined.UndefinedTest (2 ms)
[----------] 1 test from TestUndefined (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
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
[       OK ] TestWeakPointer.WeakPointerGetsInvalidated (1 ms)
[ RUN      ] TestWeakPointer.WeakPointerLock
[       OK ] TestWeakPointer.WeakPointerLock (0 ms)
[ RUN      ] TestWeakPointer.WeakUpdatesRefcountsTest
[       OK ] TestWeakPointer.WeakUpdatesRefcountsTest (0 ms)
[----------] 3 tests from TestWeakPointer (1 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (1 ms total)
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
[==========] 1 test from 1 test suite ran. (2 ms total)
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

<a id="case-isolated-validation"></a>

## Case-isolated validation of the two entries

The single-process results above retain their original nonzero exits. The same installed binaries are also validated with a separate process for every registered GoogleTest case; no source, binary, assertion or disabled-test guard is changed. These case results do not add new independent installed-test entries.

| Entry | Registered cases | Passed | Upstream skipped | Failed |
|---|---:|---:|---:|---:|
| test_lazy | 610 | 607 | 3 | 0 |
| inline_container_test | 13 | 13 | 0 | 0 |

Shared environment for the commands below:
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
  "CTEST_PARALLEL_LEVEL": "2",
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

<details>
<summary>Installation, verification and enumeration commands and output</summary>

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```text
riscv64
```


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


```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install '/bundle/rpms/python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201on.riscv64.rpm'
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.0 MiB/s |  32.9 MiB |  00m02s
Repositories loaded.
Package                                 Arch    Version                                              Repository        Size
Upgrading:
 python-unversioned-command             noarch  0:3.15.2-18.14.or                                    Base          23.0   B
   replacing python-unversioned-command noarch  0:3.14.9-16.5.or                                     Base          23.0   B
 python3                                riscv64 0:3.15.2-18.14.or                                    Base          23.2 KiB
   replacing python3                    riscv64 0:3.14.9-16.5.or                                     Base          23.3 KiB
 python3-libs                           riscv64 0:3.15.2-18.14.or                                    Base          46.6 MiB
   replacing python3-libs               riscv64 0:3.14.9-16.5.or                                     Base          43.1 MiB
Installing:
 python-torch-ruyiai                    riscv64 0:2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201on @commandline 352.9 MiB
Installing dependencies:
 abseil-cpp                             riscv64 0:20260817.0-15.3.or                                 Base           2.0 MiB
 benchmark                              riscv64 0:1.9.5-2.7.or                                       Base         588.6 KiB
 cpuinfo-devel                          riscv64 0:0+git20260202.877328f-4.23.or                      Base          83.3 KiB
 libedit                                riscv64 0:20250104.3.1-4.28.or                               Base         221.2 KiB
 libomp                                 riscv64 0:23-26.2.or                                         Base         133.0   B
 libomp23                               riscv64 0:23.1.7-12.1.or                                     Base           1.2 MiB
 libpkgconf8                            riscv64 0:3.0.11-9.3.or                                      Base         102.3 KiB
 libyaml                                riscv64 0:0.2.5-6.3.or                                       Base         105.7 KiB
 llvm23-libs                            riscv64 0:23.1.7-12.1.or                                     Base         123.5 MiB
 numactl                                riscv64 0:2.0.19-4.20.or                                     Base         173.3 KiB
… 51 output lines omitted here; the complete original log is linked below …
[26/31] libedit-0:20250104.3.1-4.28.or. 100% |   2.7 MiB/s | 115.5 KiB |  00m00s
[27/31] python3-0:3.15.2-18.14.or.riscv 100% | 670.8 KiB/s |  24.8 KiB |  00m00s
[28/31] python-sympy-0:1.14.0-4.19.or.n 100% |   6.5 MiB/s |  17.9 MiB |  00m03s
[29/31] python-unversioned-command-0:3. 100% | 198.7 KiB/s |   7.2 KiB |  00m00s
[30/31] python3-libs-0:3.15.2-18.14.or. 100% |   6.2 MiB/s |  12.6 MiB |  00m02s
[31/31] llvm23-libs-0:23.1.7-12.1.or.ri 100% |  10.2 MiB/s |  44.3 MiB |  00m04s
--------------------------------------------------------------------------------
[31/31] Total                           100% |  15.6 MiB/s |  98.8 MiB |  00m06s
Running transaction
[ 1/37] Verify package files            100% |  34.0   B/s |  32.0   B |  00m01s
[ 2/37] Prepare transaction             100% | 220.0   B/s |  35.0   B |  00m00s
[ 3/37] Installing abseil-cpp-0:2026081 100% |  19.0 MiB/s |   2.0 MiB |  00m00s
[ 4/37] Installing protobuf-0:36.2-12.4 100% | 125.7 MiB/s |   6.3 MiB |  00m00s
[ 5/37] Installing onnx-0:1.20.1-5.4.or 100% |  88.8 MiB/s |   3.1 MiB |  00m00s
[ 6/37] Upgrading python3-libs-0:3.15.2 100% |  68.0 MiB/s |  47.0 MiB |  00m01s
[ 7/37] Upgrading python3-0:3.15.2-18.1 100% |   1.6 MiB/s |  25.0 KiB |  00m00s
[ 8/37] Installing python-dill-0:0.4.1- 100% |  15.8 MiB/s | 856.1 KiB |  00m00s
[ 9/37] Installing python-filelock-0:3. 100% |  12.7 MiB/s | 312.5 KiB |  00m00s
[10/37] Installing python-fsspec-0:2026 100% |  31.7 MiB/s |   1.7 MiB |  00m00s
[11/37] Installing python-networkx-0:3. 100% |  44.0 MiB/s |  15.2 MiB |  00m00s
[12/37] Installing python-setuptools-0: 100% |  35.0 MiB/s |   6.4 MiB |  00m00s
[13/37] Installing python-typing-extens 100% |  23.8 MiB/s | 390.6 KiB |  00m00s
[14/37] Installing python-markupsafe-0: 100% |   3.9 MiB/s |  68.4 KiB |  00m00s
[15/37] Installing python-jinja2-0:3.1. 100% |  41.9 MiB/s |   1.3 MiB |  00m00s
[16/37] Installing python-mpmath-0:1.3. 100% |  55.4 MiB/s |   4.5 MiB |  00m00s
[17/37] Installing python-sympy-0:1.14. 100% |  64.0 MiB/s |  70.1 MiB |  00m01s
[18/37] Installing libedit-0:20250104.3 100% |  14.5 MiB/s | 222.8 KiB |  00m00s
[19/37] Installing llvm23-libs-0:23.1.7 100% | 216.7 MiB/s | 123.5 MiB |  00m01s
[20/37] Installing libomp23-0:23.1.7-12 100% |  53.7 MiB/s |   1.2 MiB |  00m00s
[21/37] Installing libomp-0:23-26.2.or. 100% |  81.1 KiB/s | 664.0   B |  00m00s
[22/37] Installing libpkgconf8-0:3.0.11 100% |   7.8 MiB/s | 103.5 KiB |  00m00s
[23/37] Installing pkgconf-0:3.0.11-9.3 100% |  10.1 MiB/s | 207.2 KiB |  00m00s
[24/37] Installing pkgconf-m4-0:3.0.11- 100% |   1.5 MiB/s |  15.1 KiB |  00m00s
[25/37] Installing pkgconf-pkg-config-0 100% | 199.9 KiB/s |   2.2 KiB |  00m00s
[26/37] Installing cpuinfo-devel-0:0+gi 100% |   6.4 MiB/s |  84.9 KiB |  00m00s
[27/37] Installing libyaml-0:0.2.5-6.3. 100% |   8.7 MiB/s | 106.6 KiB |  00m00s
[28/37] Installing python-pyyaml-0:6.0. 100% |  24.6 MiB/s | 730.1 KiB |  00m00s
[29/37] Installing sleef-0:3.9.0-2.31.o 100% |  76.2 MiB/s |   1.5 MiB |  00m00s
[30/37] Installing openblas-0:0.3.31-12 100% | 167.7 MiB/s |  19.1 MiB |  00m00s
[31/37] Installing numactl-0:2.0.19-4.2 100% |   7.9 MiB/s | 177.7 KiB |  00m00s
[32/37] Installing benchmark-0:1.9.5-2. 100% |  12.4 MiB/s | 596.8 KiB |  00m00s
[33/37] Installing python-torch-ruyiai- 100% | 119.1 MiB/s | 354.1 MiB |  00m03s
[34/37] Upgrading python-unversioned-co 100% |  51.8 KiB/s | 424.0   B |  00m00s
[35/37] Removing python-unversioned-com 100% | 333.0   B/s |   2.0   B |  00m00s
[36/37] Removing python3-0:3.14.9-16.5. 100% | 800.0   B/s |  12.0   B |  00m00s
[37/37] Removing python3-libs-0:3.14.9- 100% | 337.0   B/s |   2.3 KiB |  00m07s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```


```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-torch-ruyiai
```

Exit: 0.

```text
python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201on.riscv64
```


```sh
dnf check
```

Exit: 0.

```text

```


```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```text
libomp 0:23-26.2.or.riscv64
gpgme 0:2.3.1-8.1.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
llvm23-libs 0:23.1.7-12.1.or.riscv64
libomp23 0:23.1.7-12.1.or.riscv64
libpkgconf8 0:3.0.11-9.3.or.riscv64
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
abseil-cpp 0:20260817.0-15.3.or.riscv64
libstdc++ 0:16.2.0-16.6.or.riscv64
bzip2 0:1.0.8-3.33.or.riscv64
zstd 0:1.5.7-5.7.or.riscv64
… 41 output lines omitted here; the complete original log is linked below …
fmt 0:12.1.0-7.10.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
mpdecimal 0:4.0.1-5.2.or.riscv64
libsolv 0:0.7.37-10.19.or.riscv64
rpm-config-openruyi 0:20251216-41.1.or.noarch
bash 0:5.3.3-9.4.or.riscv64
xz 0:5.8.4-7.4.or.riscv64
pcre2 0:10.49-15.7.or.riscv64
libselinux 0:3.10-8.22.or.riscv64
numactl 0:2.0.19-4.20.or.riscv64
benchmark 0:1.9.5-2.7.or.riscv64
python-unversioned-command 0:3.15.2-18.14.or.noarch
libidn2 0:2.3.8-6.7.or.riscv64
python3 0:3.15.2-18.14.or.riscv64
python-filelock 0:3.29.0-5.18.or.noarch
nettle 0:3.10.2-3.27.or.riscv64
libgcrypt 0:1.12.4-5.2.or.riscv64
attr 0:2.6.0-9.2.or.riscv64
acl 0:2.3.2-10.9.or.riscv64
libyaml 0:0.2.5-6.3.or.riscv64
python-pyyaml 0:6.0.3-3.14.or.riscv64
sleef 0:3.9.0-2.31.or.riscv64
openblas 0:0.3.31-12.8.or.riscv64
libffi 0:3.8.0-8.3.or.riscv64
libtasn1 0:4.21.0-6.12.or.riscv64
protobuf 0:36.2-12.4.or.riscv64
gnutls-libs 0:3.8.13-11.18.or.riscv64
sed 0:4.9-3.27.or.riscv64
sdbus-cpp 0:2.1.0-4.28.or.riscv64
libpsl 0:0.21.5-4.57.or.riscv64
findutils 0:4.10.0-3.29.or.riscv64
lz4 0:1.10.0-8.8.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
python-setuptools 0:83.0.0-13.2.or.noarch
libblkid 0:2.42.4-17.5.or.riscv64
libarchive 0:3.8.9-9.5.or.riscv64
grep 0:3.12-3.22.or.riscv64
sqlite 0:3.54.1-11.3.or.riscv64
p11-kit 0:0.26.5-10.8.or.riscv64
ca-certificates 0:20251015-3.35.or.riscv64
python-pip-wheel 0:26.2.2-11.5.or.noarch
libcap 0:2.78-9.1.or.riscv64
python-jinja2 0:3.1.6-4.31.or.noarch
libedit 0:20250104.3.1-4.28.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
python3-libs 0:3.15.2-18.14.or.riscv64
python-sympy 0:1.14.0-4.19.or.noarch
python-torch-ruyiai 0:2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201on.riscv64
```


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


```sh
rpm -V python-torch-ruyiai
```

Exit: 0.

```text

```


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


```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_list_tests
```

Exit: 0.

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
BackendDeviceTest.
  BackendDeviceType
  Basic1
  Basic2
  Basic3
  Basic4
  Compare
  Ostream
  FromAten
  ToAten
  GetBackendDevice1
  GetBackendDevice2
CacheTest.
  BasicTest
  ShapeCacheTestForDynamicShape
IrTest.
  BasicTest
  MetaDataTest
  TsNodeTest
  DimensionNodeTest
  DimensionIsDynamicTest
IrUtilTest.
  BasicTest
… 550 output lines omitted here; the complete original log is linked below …
  TestAdaptiveAvgPool2DNoBatchBackward
  TestConv2D
  TestConv2DBackward
  TestTransposedConv2DBackward
  TestConv3DBackward
  TestTransposedConv3DBackward
  TestMaxPool2DBackward
  TestMaxPool3DBackward
  TestMaxPool2DNoBatchBackward
  TestMaxPool3DNoBatchBackward
  TestMaxUnpool2DBackward
  TestMaxUnpool3DBackward
  TestTanhBackward
  TestSigmoidBackward
  TestLogSigmoidBackward
  TestLogSoftmaxBackward
  TestSoftmaxBackward
  TestSoftplusBackward
  TestReluBackward
  TestRreluBackward
  TestHardshrinkBackward
  TestSoftshrinkBackward
  TestHardtanhBackward
  TestEluBackward
  TestGeluBackward
  TestLeakyReluBackward
  TestTransposeBackward
  TestAddMatMulBackward
  TestBinaryCrossEntropyBackward
  TestNllLossBackward
  TestNllLoss2dBackward
  TestSmoothL1LossBackward
  TestViewBackward
  TestBatchNorm2DBackward
  TestBatchNorm3DBackward
  TestBCEWithLogitsBackward
  TestKlDivBackward
  TestEmbeddingBackward
  TestAmpForeachNonFiniteCheckAndUnscale
  TestAmpUpdateScale
  TestEarlySyncLiveTensors
  TestLerp
  TestLerpScalar
  TestLerpInplace
  TestLerpScalarInplace
  TestLerpOut
  TestLerpScalarOut
  IsAliasOf
```


```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_list_tests
```

Exit: 0.

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
PyTorchStreamWriterAndReader.
  SaveAndLoad
  LoadWithMultiThreads
  SaveAndLoadWithAllocator
  LoadWithMultiThreadsWithAllocator
PytorchStreamWriterAndReader.
  GetNonexistentRecordThrows
  SkipDebugRecords
  ValidSerializationId
  SkipDuplicateSerializationIdRecords
  LogAPIUsageMetadata
MemoryReadAdapterTest.
  ClampsReadsToBufferSize
ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.
  ChunkRead/0  # GetParam() = 100
  ChunkRead/1  # GetParam() = 150
  ChunkRead/2  # GetParam() = 1010
```


</details>

### test_lazy

```sh
E1=/usr/lib64/python3.15/site-packages/torch/bin/test_lazy
```

Each row records one command: executable `$E1` followed by the exact argument shown. Output cells quote the corresponding process summary; complete stdout/stderr is retained in the raw evidence archive.

| Exact argument | Exit | Outcome | Recorded output |
|---|---:|---|---|
| `--gtest_filter=BackendDeviceTest.BackendDeviceType` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=BackendDeviceTest.Basic1` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=BackendDeviceTest.Basic2` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=BackendDeviceTest.Basic3` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=BackendDeviceTest.Basic4` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=BackendDeviceTest.Compare` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=BackendDeviceTest.Ostream` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=BackendDeviceTest.FromAten` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=BackendDeviceTest.ToAten` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=BackendDeviceTest.GetBackendDevice1` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=BackendDeviceTest.GetBackendDevice2` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=CacheTest.BasicTest` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=CacheTest.ShapeCacheTestForDynamicShape` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=IrTest.BasicTest` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=IrTest.MetaDataTest` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=IrTest.TsNodeTest` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=IrTest.DimensionNodeTest` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=IrTest.DimensionIsDynamicTest` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=IrUtilTest.BasicTest` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=IrUtilTest.TestCircle` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=HashTest.Scalar` | 0 | SKIP_UPSTREAM | [  PASSED  ] 0 tests.; [  SKIPPED ] 1 test, listed below: |
| `--gtest_filter=HashTest.Sanity` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=PermutationUtilTest.TestInversePermutation` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=PermutationUtilTest.TestIsPermutation` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=PermutationUtilTest.TestPermute` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=ShapeTest.Basic1` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=ShapeTest.Basic2` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=ShapeTest.Basic3` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=ShapeTest.SetScalarType` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=ShapeTest.SetSize` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=ShapeTest.Equal` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=ShapeTest.Ostream` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=TrieCacheTest.TestSinglePath` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=TrieCacheTest.TestTwoPaths` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=UtilTest.ExceptionCleanup` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=UtilTest.MaybeRef` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=UtilTest.Iota` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyGraphExecutorTest.TestClearComputationCache` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyGraphExecutorTest.TestRemoveSpecificCacheEntry` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestScalarTensor` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestClone` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTo` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIsFloatingPoint` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIsSigned` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCastByte` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCastChar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCastShort` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCastInt` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCastLong` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCastFloat` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRetainType` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLogicalTypeWithInterop` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAdd` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAddHalf` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAddMixedPrecision` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAddInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAddScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAddScalarInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAddZeroSizeDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSub` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSubInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSubScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSubScalarInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMul` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMulInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMulScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMulScalarInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDiv` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDivWithRoundingMode` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDivInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDivInPlaceWithRoundingMode` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDivScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDivScalarInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDivOut` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRsubScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNe` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNeInplace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEq` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEqInplace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestGe` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestGeInplace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLe` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLeInplace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestGt` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestGtInplace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLt` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLtInplace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNeScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEqScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestGeScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestGeScalarInplace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLeScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLeScalarInplace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestGtScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestGtScalarInplace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLtScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLtScalarInplace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIntegerAdd` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSVD` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLogDet` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTriangularSolve` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestKthValue` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTopK` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSort` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSortDescWithMinValue` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestArgSort` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMin` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMax` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestUnaryMin` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestUnaryMax` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAll` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAllDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAllDimKeep` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAmax` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAmin` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAny` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAnyDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAnyDimKeep` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMean` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMeanCast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMeanInDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMeanInDims` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMeanInDimsKeepCast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMeanInDimOut` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestStd` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestStdInDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestStdWithCorrection` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestStdMeanWithCorrection` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSum` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSumCast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSumU8` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSumInDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSumInDims` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSumInDimsKeep` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSumInDimsKeepCast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestVar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestVarWithDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestVarWithCorrection` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestVarMeanWithCorrection` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxInDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMinInDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNorm` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNormInDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNormInDims` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNormInDimsKeep` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNormalTwoTensor` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNormalDoubleMean` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNormalDoubleStd` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNormalInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestUniformInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRandomInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRandomInPlaceDefaultFrom` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRandomInPlaceDefault` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNormGeneral` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNormNuclear` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestFrobeniusNormInDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestFrobeniusNormInDims` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestGroupNorm` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestGroupNormBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestInstanceNorm` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLayerNorm` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLayerNormBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNuclearNorm` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestPairwiseDistance` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCosineSimilarity` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCosineEmbeddingLoss` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestHingeEmbeddingLoss` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTripletMarginLoss` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBinaryCrossEntropy` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMarginRankingLoss` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBCEWithLogits` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestKlDiv` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestProd` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestProdCast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestProdInDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestProdInDimKeepCast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestProdInDimKeep` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCumSum` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCumSumCast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCumSumLong` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCumSumCastLong` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCumProd` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCumProdCast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCumProdLong` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCumProdCastLong` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestArgMin` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestArgMinDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestArgMinDimKeep` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestArgMinSameValue` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestArgMinWrapper` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestArgMax` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestArgMaxDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestArgMaxDimKeep` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestArgMaxSameValue` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestArgMaxWrapper` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAsin` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAsinh` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAsinhInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSin` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSinh` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAcos` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAcosh` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAcoshInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCos` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCosh` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAtan` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAtanh` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAtanhInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAtan2` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTan` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTanh` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestClampMinMax` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestClampMin` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestClampMax` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestClampMinExplicit` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestClampMaxExplicit` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestClampMinExplicitInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestClampMaxExplicitInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCeil` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestFloor` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRound` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTrunc` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestFrac` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNeg` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBitwiseNot` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBitwiseNotInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSign` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSignByte` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAbs` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAbsByte` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEmptyLike` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEmptyLikeOptions` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEmpty` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestZeroInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestZerosLike` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestZerosLikeOptions` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestZeros` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestOnes` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestOnesLike` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestOnesLikeOptions` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestFull` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestFullLike` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestFullLikeOptions` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestARange` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestARangeOut` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDimARange` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBartlettWindow` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBlackmanWindow` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestHammingWindow` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestHannWindow` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLogSigmoid` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLogSigmoidForward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLogsumexp` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSiLU` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSigmoid` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMatmul_1x1` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMatmul_2x1` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMatmul_1x2` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMatmul_2x2` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMatmulBcast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDot` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTensorDot` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestGer` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMv` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMvOut` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBatchAddBatchMatMul` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBatchAddBatchMatMulInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBatchMatMul` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestChainMatMul` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLinear` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestPinverse` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEinsumOuter` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEinsumOuterBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEinsumBatchMatMul` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEinsumPyTorchLowerBilinear` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEinsumPyTorchLowerDiagonal` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEinsumPyTorchLowerBatchDiagonal` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEinsumPyTorchLowerBatchPermute` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEinsumPyTorchLowerRepeatedAxis` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBilinear` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestUpsampleNearest2D` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestUpsampleNearest2DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestUpsampleNearest2DWithScale` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestUpsampleNearest2DBackwardWithScale` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestUpsampleBilinear2D` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestUpsampleBilinear2DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAddCMul` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAddCDiv` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAddCDivWithBroadcast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSize` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSelect` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBernoulliScalarProb` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBernoulliTensorProb` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBernoulliScalarProbInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBernoulliTensorProbInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDropout` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDropoutInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRandperm` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSlice` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTake` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTakeBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestStack` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCat` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestUnbind` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRepeat` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestGather` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestScatter` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestScatterR1` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestScatterR3` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestScatterBiggerSource` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestScatterScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestScatterReduceAdd` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestScatterAdd` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestScatterAddInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIndexSelect` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIndexSelectRank0` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestInverse` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIsnan` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestExpand` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestExpandBack` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestExpandAs` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEye` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEyeWide` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEyeNarrow` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBroadcastTensors` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestOneIndex` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestOneIndexTransfer` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNonzero` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaskedSelect` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaskedScatter` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMultiIndexHeadNull` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMultiIndexMiddleNull` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMultiIndexTailNull` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMultiIndexMiddleBroadcast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMultiIndexTailBroadcast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaskIndex` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestOneIndexPut` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestOneIndexPutInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestOneIndexPutTransfer` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMultiIndexPut` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMultiIndexPutHeadNull` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMultiIndexPutMiddleNull` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMultiIndexPutTailNull` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMultiIndexPutMiddleBroadcast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMultiIndexPutTailBroadcast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaskIndexPut` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIndexPutImpl` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIndexFillWithScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIndexFillWithScalarInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIndexFillWithTensor` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIndexFillWithTensorInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIndexFillRank0` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIndexAdd` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIndexAddInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIndexAddRank0` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIndexCopy` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIndexCopyInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestIndexCopyRank0` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRelu` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestReluInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestHardshrink` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestHardSigmoid` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestHardSigmoidInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestHardSigmoidBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSoftshrink` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestHardtanh` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestHardtanhInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLeakyRelu` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLeakyReluInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestExp` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestExpm1` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLog` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLog2` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLog10` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLog1p` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestErf` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestErfc` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestErfinv` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSqrt` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRsqrt` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestReciprocal` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestPowTensorScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestPowTensorScalarInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestPowTensorTensor` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestPowTensorTensorInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestPowTensorTensorBroadcast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestPowScalarTensor` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestPowIntExponent` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestFmodScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestFmodScalarInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestFmodTensor` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestFmodTensorInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRemainderScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRemainderScalarInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRemainderTensor` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRemainderTensorInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestWhere` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestWhereBroadcast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestThreshold` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestThresholdBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestThresholdInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestElu` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEluInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSelu` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSeluInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCelu` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCeluInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestGelu` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAddMatMul` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEmbedding` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestOneHot` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTranspose` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTransposeInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestReshape` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestResize` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestViewResize` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestView` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestViewMod` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestViewModComplex` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestViewOfViewMod` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestViewSqueezeAddInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestUnsafeView` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNarrow` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNarrowUpdate` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNarrowUpdateBaseCheck` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNarrowUpdateTwoSlices` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNarrowUpdateView` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNarrowInNarrowUpdate` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNarrowCopy` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestViewAs` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLogSoftmax` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLogSoftmaxCast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLogSoftmaxWrapper` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSoftmax` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSoftmaxCast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSoftmaxWrapper` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSoftplus` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxPool1D` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxPool2D` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxPool2DWithIndices` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxPool2DNonSquare` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxPool3D` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxPool3DWithIndices` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxPool3DIncompleteAttributes` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxPool3DNonSquare` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxPool2DNoBatch` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxPool3DNoBatch` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAvgPool1D` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAvgPool2D` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAvgPool2DNonSquare` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAvgPool3D` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAvgPool3DIncompleteAttributes` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAvgPool3DNonSquare` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAvgPool2DNoBatch` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAvgPool3DNoBatch` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAdaptiveAvgPool2D` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAdaptiveAvgPool3D` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAdaptiveAvgPool3DNoBatch` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAdaptiveAvgPool2DNoBatch` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxUnpool2D` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxUnpool3D` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNllLoss` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNllLoss2d` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSmoothL1Loss` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestL1Loss` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestL1LossBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMseLoss` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMseLossBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBatchNorm1D` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBatchNorm2D` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestContiguous` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSqueezeAll` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSqueezeAllInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSqueezeOne` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSqueezeOneInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestUnsqueeze` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestUnsqueezeInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaskedFill` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaskedFillInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaskedFillBroadcast` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestFill` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestFillWithRank0` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestPermute` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestPermuteMod` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestFlip` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestPixelShuffle` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSumToSize` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTransposeDims` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTransposeDimsMod` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTransposeDimsInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSplit` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSplitEmpty` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSplitWithSizes` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCrossImplicitDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCrossExplicitDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestCrossZeroDim` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTriu` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTriuNonSquare` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTriuBatch` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTril` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTrilNonSquare` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTrilBatch` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTriuInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTrilInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTrace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTraceWide` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTraceNarrow` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDiagRank1` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDiagRank2` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDiagFlat` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDiagonal` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDiagonalUpdate` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDiagonalNonSquare` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestDiagonalBatch` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestFlatten` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLogicalAnd` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBitwiseAnd` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBitwiseAndInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBitwiseAndScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBitwiseAndScalarInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBitwiseAndPromotion` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBitwiseOr` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBitwiseOrInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBitwiseOrScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBitwiseOrScalarInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBitwiseXor` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBitwiseXorInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBitwiseXorScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBitwiseXorScalarInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLshift` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLshiftInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLshiftScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLshiftScalarInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRshift` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRshiftInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRshiftScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRshiftScalarInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMeshgrid` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestConstantPad` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestConstantPadIncomplete` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestReflectionPad2dRank3` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestReflectionPad2dRank4` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestReflectionPad2dBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestReplicationPad1d` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestReplicationPad1dZeroPad` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestReplicationPad1dBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestReplicationPad2d` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestReplicationPad2dZeroPad` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestReplicationPad2dBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAsStrided` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAsStridedInPlace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAsStridedWithOffset` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAsStridedWithInplaceCopy` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEmptyStrided` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAvgPool2DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAvgPool3DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAvgPool2DNoBatchBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAvgPool3DNoBatchBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAdaptiveAvgPool3DNoBatchBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAdaptiveAvgPool3DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAdaptiveAvgPool2DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAdaptiveAvgPool2DNoBatchBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestConv2D` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestConv2DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTransposedConv2DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestConv3DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTransposedConv3DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxPool2DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxPool3DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxPool2DNoBatchBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxPool3DNoBatchBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxUnpool2DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestMaxUnpool3DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTanhBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSigmoidBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLogSigmoidBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLogSoftmaxBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSoftmaxBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSoftplusBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestReluBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestRreluBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestHardshrinkBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSoftshrinkBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestHardtanhBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEluBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestGeluBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLeakyReluBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestTransposeBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAddMatMulBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBinaryCrossEntropyBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNllLossBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestNllLoss2dBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestSmoothL1LossBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestViewBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBatchNorm2DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBatchNorm3DBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestBCEWithLogitsBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestKlDivBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestEmbeddingBackward` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestAmpForeachNonFiniteCheckAndUnscale` | 0 | SKIP_UPSTREAM | [  PASSED  ] 0 tests.; [  SKIPPED ] 1 test, listed below: |
| `--gtest_filter=LazyOpsTest.TestAmpUpdateScale` | 0 | SKIP_UPSTREAM | [  PASSED  ] 0 tests.; [  SKIPPED ] 1 test, listed below: |
| `--gtest_filter=LazyOpsTest.TestEarlySyncLiveTensors` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLerp` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLerpScalar` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLerpInplace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLerpScalarInplace` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLerpOut` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.TestLerpScalarOut` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=LazyOpsTest.IsAliasOf` | 0 | PASS | [  PASSED  ] 1 test. |

<details>
<summary>Upstream skip output: HashTest.Scalar</summary>

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=HashTest.Scalar
```

Exit: 0.

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = HashTest.Scalar-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from HashTest
[ RUN      ] HashTest.Scalar
/home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/test/cpp/lazy/test_misc.cpp:24: Skipped
Broken test. See https://github.com/pytorch/pytorch/issues/99883

[  SKIPPED ] HashTest.Scalar (0 ms)
[----------] 1 test from HashTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 0 tests.
[  SKIPPED ] 1 test, listed below:
[  SKIPPED ] HashTest.Scalar
```

</details>

<details>
<summary>Upstream skip output: LazyOpsTest.TestAmpForeachNonFiniteCheckAndUnscale</summary>

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestAmpForeachNonFiniteCheckAndUnscale
```

Exit: 0.

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestAmpForeachNonFiniteCheckAndUnscale-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestAmpForeachNonFiniteCheckAndUnscale
/home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/test/cpp/lazy/test_lazy_ops.cpp:11265: Skipped


[  SKIPPED ] LazyOpsTest.TestAmpForeachNonFiniteCheckAndUnscale (1 ms)
[----------] 1 test from LazyOpsTest (1 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 0 tests.
[  SKIPPED ] 1 test, listed below:
[  SKIPPED ] LazyOpsTest.TestAmpForeachNonFiniteCheckAndUnscale
```

</details>

<details>
<summary>Upstream skip output: LazyOpsTest.TestAmpUpdateScale</summary>

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestAmpUpdateScale
```

Exit: 0.

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestAmpUpdateScale-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestAmpUpdateScale
/home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/test/cpp/lazy/test_lazy_ops.cpp:11314: Skipped


[  SKIPPED ] LazyOpsTest.TestAmpUpdateScale (0 ms)
[----------] 1 test from LazyOpsTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (1 ms total)
[  PASSED  ] 0 tests.
[  SKIPPED ] 1 test, listed below:
[  SKIPPED ] LazyOpsTest.TestAmpUpdateScale
```

</details>

### inline_container_test

```sh
E2=/usr/lib64/python3.15/site-packages/torch/test/inline_container_test
```

Each row records one command: executable `$E2` followed by the exact argument shown. Output cells quote the corresponding process summary; complete stdout/stderr is retained in the raw evidence archive.

| Exact argument | Exit | Outcome | Recorded output |
|---|---:|---|---|
| `--gtest_filter=PyTorchStreamWriterAndReader.SaveAndLoad` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=PyTorchStreamWriterAndReader.LoadWithMultiThreads` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=PyTorchStreamWriterAndReader.SaveAndLoadWithAllocator` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=PyTorchStreamWriterAndReader.LoadWithMultiThreadsWithAllocator` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=PytorchStreamWriterAndReader.GetNonexistentRecordThrows` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=PytorchStreamWriterAndReader.SkipDebugRecords` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=PytorchStreamWriterAndReader.ValidSerializationId` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=PytorchStreamWriterAndReader.SkipDuplicateSerializationIdRecords` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=PytorchStreamWriterAndReader.LogAPIUsageMetadata` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=MemoryReadAdapterTest.ClampsReadsToBufferSize` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/0` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/1` | 0 | PASS | [  PASSED  ] 1 test. |
| `--gtest_filter=ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/2` | 0 | PASS | [  PASSED  ] 1 test. |

Actual scripts and complete output: [Case-isolation runner](https://github.com/berial23/openRuyi/blob/e4eaa5d1644640cf203af10edeba882fefa0d95a/artifacts/torch-riscv-revision5/resumes/torch-isolation5-27/collected/results/riscv64/python-torch-ruyiai/ON/revision5-case-isolated/case-isolation.py) · [All case commands, exits and counters](https://github.com/berial23/openRuyi/blob/e4eaa5d1644640cf203af10edeba882fefa0d95a/artifacts/torch-riscv-revision5/resumes/torch-isolation5-27/collected/results/riscv64/python-torch-ruyiai/ON/revision5-case-isolated/result.json) · [Complete case-isolation raw scripts and logs](https://github.com/berial23/openRuyi/blob/e4eaa5d1644640cf203af10edeba882fefa0d95a/artifacts/torch-riscv-revision5/resumes/torch-isolation5-27/isolation-evidence.tar.gz).


