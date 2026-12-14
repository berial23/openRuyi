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
  'dist .nor.it20261211off' \
  --define \
  'bcond_override_default_tests 0' \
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
Reading /var/tmp/rpm-tmp.3nMdd7
Executing(%mkbuilddir): /usr/bin/bash -e /var/tmp/rpm-tmp.XklIqq
Executing(%prep): /usr/bin/bash -e /var/tmp/rpm-tmp.vuTFwO
Executing(%generate_buildrequires): /usr/bin/bash -e /var/tmp/rpm-tmp.A0eOSo
Executing(%conf): /usr/bin/bash -e /var/tmp/rpm-tmp.Ukf9wS
The Meson build system
Version: 1.12.1
Source dir: /tmp/rpmbuild/BUILD/libdrm-2.4.134-build/libdrm-2.4.134
Dependency cairo for host machine skipped: feature cairo-tests disabled
Dependency valgrind for host machine skipped: feature valgrind disabled
Program rst2man rst2man.py skipped: feature man-pages disabled
Ok:                18  
Fail:              0   
Skipped:           2   
Requires: libc.so.6()(64bit) libc.so.6(GLIBC_2.14)(64bit) libc.so.6(GLIBC_2.17)(64bit) libc.so.6(GLIBC_2.2.5)(64bit) libc.so.6(GLIBC_2.28)(64bit) libc.so.6(GLIBC_2.3)(64bit) libc.so.6(GLIBC_2.3.4)(64bit) libc.so.6(GLIBC_2.33)(64bit) libc.so.6(GLIBC_2.38)(64bit) libc.so.6(GLIBC_2.4)(64bit) libc.so.6(GLIBC_2.8)(64bit) libdrm.so.2()(64bit) libpciaccess.so.0()(64bit)
Processing files: libdrm-devel-2.4.134-1.nor.it20261211off.x86_64
Provides: libdrm-devel = 2.4.134-1.nor.it20261211off libdrm-devel(x86-64) = 2.4.134-1.nor.it20261211off pkgconfig(libdrm) = 2.4.134 pkgconfig(libdrm_amdgpu) = 2.4.134 pkgconfig(libdrm_etnaviv) = 2.4.134 pkgconfig(libdrm_exynos) = 0.7 pkgconfig(libdrm_freedreno) = 2.4.134 pkgconfig(libdrm_intel) = 2.4.134 pkgconfig(libdrm_nouveau) = 2.4.134 pkgconfig(libdrm_omap) = 0.6 pkgconfig(libdrm_radeon) = 2.4.134 pkgconfig(libdrm_tegra) = 2.4.134 pkgconfig(libdrm_vc4) = 2.4.134
Requires(rpmlib): rpmlib(CompressedFileNames) <= 3.0.4-1 rpmlib(FileDigests) <= 4.6.0-1 rpmlib(PayloadFilesHavePrefix) <= 4.0-1
Requires: /usr/bin/pkg-config pkgconfig(libdrm) pkgconfig(pciaccess) >= 0.10
Processing files: libdrm-debuginfo-2.4.134-1.nor.it20261211off.x86_64
Provides: debuginfo(build-id) = 1e0f0805bc9c5a2399f29eff55bd000947e446a5 debuginfo(build-id) = 1ef47689029893a471d8a751c146c841896316cc debuginfo(build-id) = 24aa60df200a31f0e8ddc1ebb97311da98cb4fad debuginfo(build-id) = 36892c8ad80f7485f16d34f659d39572eb1e268d debuginfo(build-id) = 3b17a0b9cba6fff418330bcfb78088b3713f0f9b debuginfo(build-id) = 532d5980046bb930301bd961bbd971bd36f61570 debuginfo(build-id) = 9e92d789fc91663032c6a56dc33d2838957f643d debuginfo(build-id) = b43ab06c5ee10559999d8fa641d07c70f92b01eb debuginfo(build-id) = b708a76df667daa54d919a3c6492c981b29d1543 debuginfo(build-id) = c653352e3b1977a97afad44beba8d312b94ad6fc libdrm-debuginfo = 2.4.134-1.nor.it20261211off libdrm-debuginfo(x86-64) = 2.4.134-1.nor.it20261211off
Checking for unpackaged file(s): /usr/lib/rpm/check-files /tmp/rpmbuild/BUILD/libdrm-2.4.134-build/BUILDROOT
Wrote: /tmp/rpmbuild/SRPMS/libdrm-2.4.134-1.nor.it20261211off.src.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/libdrm-2.4.134-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/libdrm-devel-2.4.134-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/libdrm-debuginfo-2.4.134-1.nor.it20261211off.x86_64.rpm
Executing(rmbuild): /usr/bin/bash -e /var/tmp/rpm-tmp.wBztFt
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
