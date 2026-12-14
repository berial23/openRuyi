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
  'dist .nor.it20261212off' \
  --define \
  'bcond_override_default_tests 0' \
  --define \
  '_topdir /tmp/rpmbuild' \
  --define \
  '_sourcedir /bundle/rtkit' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/rtkit/rtkit.spec
```

Exit: **0**.

## build/rpmbuild.log

Key recorded output:

```text
Reading /var/tmp/rpm-tmp.bieajA
Executing(%mkbuilddir): /usr/bin/bash -e /var/tmp/rpm-tmp.stZQ48
Executing(%prep): /usr/bin/bash -e /var/tmp/rpm-tmp.AkYaFW
Executing(%generate_buildrequires): /usr/bin/bash -e /var/tmp/rpm-tmp.qKfUzO
Executing(%conf): /usr/bin/bash -e /var/tmp/rpm-tmp.stO783
The Meson build system
Version: 1.12.1
Source dir: /tmp/rpmbuild/BUILD/rtkit-0.14-build/rtkit-0.14
Requires(rpmlib): rpmlib(CompressedFileNames) <= 3.0.4-1 rpmlib(FileDigests) <= 4.6.0-1 rpmlib(PayloadFilesHavePrefix) <= 4.0-1
Requires(pre): /bin/sh
Requires(post): /bin/sh
Requires(preun): /bin/sh
Requires(postun): /bin/sh
Requires: libc.so.6()(64bit) libc.so.6(GLIBC_2.17)(64bit) libc.so.6(GLIBC_2.2.5)(64bit) libc.so.6(GLIBC_2.3.4)(64bit) libc.so.6(GLIBC_2.32)(64bit) libc.so.6(GLIBC_2.33)(64bit) libc.so.6(GLIBC_2.34)(64bit) libc.so.6(GLIBC_2.38)(64bit) libc.so.6(GLIBC_2.4)(64bit) libc.so.6(GLIBC_2.7)(64bit) libcap.so.2()(64bit) libdbus-1.so.3()(64bit) libdbus-1.so.3(LIBDBUS_1_3)(64bit) libsystemd.so.0()(64bit) libsystemd.so.0(LIBSYSTEMD_209)(64bit)
Processing files: rtkit-debuginfo-0.14-1.nor.it20261212off.x86_64
Provides: debuginfo(build-id) = 9cc253d76ad0cc8411dbd982c06c6a945c3d35f7 debuginfo(build-id) = ad3ba91c389d1fe7ddea178ea5a0f83ee9bc25e0 rtkit-debuginfo = 0.14-1.nor.it20261212off rtkit-debuginfo(x86-64) = 0.14-1.nor.it20261212off
Checking for unpackaged file(s): /usr/lib/rpm/check-files /tmp/rpmbuild/BUILD/rtkit-0.14-build/BUILDROOT
Wrote: /tmp/rpmbuild/SRPMS/rtkit-0.14-1.nor.it20261212off.src.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/rtkit-0.14-1.nor.it20261212off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/rtkit-debuginfo-0.14-1.nor.it20261212off.x86_64.rpm
Executing(rmbuild): /usr/bin/bash -e /var/tmp/rpm-tmp.mNBe9r
```
## build/rpmbuild.stderr.log

Key recorded output:

```text
+ umask 022
+ cd /tmp/rpmbuild/BUILD/rtkit-0.14-build
+ rm -rf rtkit-0.14
+ /usr/lib/rpm/rpmuncompress -x -C rtkit-0.14 /bundle/rtkit/rtkit-v0.14.tar.gz
+ STATUS=0
+ '[' 0 -ne 0 ']'
+ cd rtkit-0.14
+ cp -pr /tmp/rpmbuild/BUILD/rtkit-0.14-build/rtkit-0.14/LICENSE /tmp/rpmbuild/BUILD/rtkit-0.14-build/BUILDROOT/usr/share/doc/rtkit
+ cp -pr /tmp/rpmbuild/BUILD/rtkit-0.14-build/rtkit-0.14/rtkit.c /tmp/rpmbuild/BUILD/rtkit-0.14-build/BUILDROOT/usr/share/doc/rtkit
+ cp -pr /tmp/rpmbuild/BUILD/rtkit-0.14-build/rtkit-0.14/rtkit.h /tmp/rpmbuild/BUILD/rtkit-0.14-build/BUILDROOT/usr/share/doc/rtkit
+ RPM_EC=0
++ jobs -p
+ exit 0
+ test -d /tmp/rpmbuild/BUILD/rtkit-0.14-build
+ /usr/bin/chmod -Rf a+rX,u+w,g-w,o-w /tmp/rpmbuild/BUILD/rtkit-0.14-build
+ rm -rf /tmp/rpmbuild/BUILD/rtkit-0.14-build
```
