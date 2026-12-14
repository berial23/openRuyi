# Build command and outcome

[Profile overview](README.md)

- Final build result: **PASS**
- Actual build method: native openRuyi container rpmbuild
- OBS result: unresolvable: nothing provides python(abi) = 3.14 needed by meson, (got version 3.15 provided by python3), (got version 3.15 provided by python3), (got version 3.15 provided by python3-bootstrap)

## Recorded RPM build invocation

```sh
rpmbuild \
  -ba \
  --define \
  'autorelease 1%{?dist}' \
  --define \
  'autochangelog %{nil}' \
  --define \
  'dist .nor.it20261211on' \
  --define \
  'bcond_override_default_tests 1' \
  --define \
  '_topdir /tmp/rpmbuild' \
  --define \
  '_sourcedir /bundle/libdrm' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/libdrm/libdrm.spec
```

Exit: **0**.

## build/rpmbuild.log

Key recorded output:

```text
Reading /var/tmp/rpm-tmp.hmQ3kT
Executing(%mkbuilddir): /usr/bin/bash -e /var/tmp/rpm-tmp.jWDEOA
Executing(%prep): /usr/bin/bash -e /var/tmp/rpm-tmp.sBGCJU
Executing(%generate_buildrequires): /usr/bin/bash -e /var/tmp/rpm-tmp.dOTdgf
Executing(%conf): /usr/bin/bash -e /var/tmp/rpm-tmp.Fdh1Om
The Meson build system
Version: 1.12.1
Source dir: /tmp/rpmbuild/BUILD/libdrm-2.4.134-build/libdrm-2.4.134
Dependency cairo for host machine skipped: feature cairo-tests disabled
Dependency valgrind for host machine skipped: feature valgrind disabled
Program rst2man rst2man.py skipped: feature man-pages disabled
Ok:                18  
Fail:              0   
Skipped:           2   
Requires: libc.so.6()(64bit) libc.so.6(GLIBC_2.14)(64bit) libc.so.6(GLIBC_2.15)(64bit) libc.so.6(GLIBC_2.17)(64bit) libc.so.6(GLIBC_2.2.5)(64bit) libc.so.6(GLIBC_2.28)(64bit) libc.so.6(GLIBC_2.3)(64bit) libc.so.6(GLIBC_2.3.4)(64bit) libc.so.6(GLIBC_2.33)(64bit) libc.so.6(GLIBC_2.34)(64bit) libc.so.6(GLIBC_2.38)(64bit) libc.so.6(GLIBC_2.4)(64bit) libc.so.6(GLIBC_2.8)(64bit) libdrm.so.2()(64bit) libdrm_amdgpu.so.1()(64bit) libdrm_etnaviv.so.1()(64bit) libdrm_exynos.so.1()(64bit) libdrm_tegra.so.0()(64bit) libm.so.6()(64bit) libm.so.6(GLIBC_2.2.5)(64bit) libpciaccess.so.0()(64bit)
Processing files: libdrm-devel-2.4.134-1.nor.it20261211on.x86_64
Provides: libdrm-devel = 2.4.134-1.nor.it20261211on libdrm-devel(x86-64) = 2.4.134-1.nor.it20261211on pkgconfig(libdrm) = 2.4.134 pkgconfig(libdrm_amdgpu) = 2.4.134 pkgconfig(libdrm_etnaviv) = 2.4.134 pkgconfig(libdrm_exynos) = 0.7 pkgconfig(libdrm_freedreno) = 2.4.134 pkgconfig(libdrm_intel) = 2.4.134 pkgconfig(libdrm_nouveau) = 2.4.134 pkgconfig(libdrm_omap) = 0.6 pkgconfig(libdrm_radeon) = 2.4.134 pkgconfig(libdrm_tegra) = 2.4.134 pkgconfig(libdrm_vc4) = 2.4.134
Requires(rpmlib): rpmlib(CompressedFileNames) <= 3.0.4-1 rpmlib(FileDigests) <= 4.6.0-1 rpmlib(PayloadFilesHavePrefix) <= 4.0-1
Requires: /usr/bin/pkg-config pkgconfig(libdrm) pkgconfig(pciaccess) >= 0.10
Processing files: libdrm-debuginfo-2.4.134-1.nor.it20261211on.x86_64
Provides: debuginfo(build-id) = 08d51db97cb72a67cb23862060fcad2e23a75c63 debuginfo(build-id) = 0daac9d7bd1474d6e0933012aa78de47f8bf2054 debuginfo(build-id) = 0e3a11d3696656632e7f3352ea22e010b29d1543 debuginfo(build-id) = 19f3da3267558355a0d9cb897cc80450896316cc debuginfo(build-id) = 27bb9218c697bfc341359cd98f7499b9713f0f9b debuginfo(build-id) = 34fc739555d85dd9d33c923171c39b6d36f61570 debuginfo(build-id) = 4e34e836fba3ed0fcda69caad3b4fcdbeb1e268d debuginfo(build-id) = 509b32c60aa62bb08670d3ea498ea6e0e84e9880 debuginfo(build-id) = 5827fde7131939f3f30a864c09464c52d5d65b8a debuginfo(build-id) = 6186f3a0b3ea9de4867de8f5e06ae7950db30458 debuginfo(build-id) = 68d19e6a3b9871124adb60614e5c0ade98cb4fad debuginfo(build-id) = 6d5e9caceabadab38c0413d9234a3033957f643d debuginfo(build-id) = 6f39975f7ce1bece53f59be05075e9c6510fa2f9 debuginfo(build-id) = 89088ad313fe56639e320a569bf3b6bcf92b01eb debuginfo(build-id) = 8cce01b6747de7b3328dd19bb59a877847e446a5 debuginfo(build-id) = 8eb25b48d89a23ae8a35a325c637b7be51f811f8 debuginfo(build-id) = 94c4cf6cbcbc86b538d93c87d0cc41d53227955e debuginfo(build-id) = 98a74b6bf11d09b3991bfc13becad011c197c819 debuginfo(build-id) = 9aa7b679fc1d2a12ac025e0e07b384a407
Checking for unpackaged file(s): /usr/lib/rpm/check-files /tmp/rpmbuild/BUILD/libdrm-2.4.134-build/BUILDROOT
Wrote: /tmp/rpmbuild/SRPMS/libdrm-2.4.134-1.nor.it20261211on.src.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/libdrm-devel-2.4.134-1.nor.it20261211on.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/libdrm-2.4.134-1.nor.it20261211on.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/libdrm-debuginfo-2.4.134-1.nor.it20261211on.x86_64.rpm
Executing(rmbuild): /usr/bin/bash -e /var/tmp/rpm-tmp.jWuNgu
```
## build/rpmbuild.stderr.log

Key recorded output:

```text
+ umask 022
+ cd /tmp/rpmbuild/BUILD/libdrm-2.4.134-build
+ rm -rf libdrm-2.4.134
+ /usr/lib/rpm/rpmuncompress -x -C libdrm-2.4.134 /bundle/libdrm/libdrm-2.4.134.tar.xz
+ STATUS=0
+ '[' 0 -ne 0 ']'
+ cd libdrm-2.4.134
+ /usr/bin/meson test -C x86_64-openruyi-linux -j2 --print-errorlogs
+ RPM_EC=0
++ jobs -p
+ exit 0
+ test -d /tmp/rpmbuild/BUILD/libdrm-2.4.134-build
+ /usr/bin/chmod -Rf a+rX,u+w,g-w,o-w /tmp/rpmbuild/BUILD/libdrm-2.4.134-build
+ rm -rf /tmp/rpmbuild/BUILD/libdrm-2.4.134-build
```
