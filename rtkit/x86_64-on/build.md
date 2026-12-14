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
  'dist .nor.it20261212on' \
  --define \
  'bcond_override_default_tests 1' \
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
Reading /var/tmp/rpm-tmp.tucVb1
Executing(%mkbuilddir): /usr/bin/bash -e /var/tmp/rpm-tmp.TyGplD
Executing(%prep): /usr/bin/bash -e /var/tmp/rpm-tmp.wLmbNY
Executing(%generate_buildrequires): /usr/bin/bash -e /var/tmp/rpm-tmp.z4Xbeb
Executing(%conf): /usr/bin/bash -e /var/tmp/rpm-tmp.zUrFI6
The Meson build system
Version: 1.12.1
Source dir: /tmp/rpmbuild/BUILD/rtkit-0.14-build/rtkit-0.14
Requires(rpmlib): rpmlib(CompressedFileNames) <= 3.0.4-1 rpmlib(FileDigests) <= 4.6.0-1 rpmlib(PayloadFilesHavePrefix) <= 4.0-1
Requires(pre): /bin/sh
Requires(post): /bin/sh
Requires(preun): /bin/sh
Requires(postun): /bin/sh
Requires: libc.so.6()(64bit) libc.so.6(GLIBC_2.17)(64bit) libc.so.6(GLIBC_2.2.5)(64bit) libc.so.6(GLIBC_2.3.4)(64bit) libc.so.6(GLIBC_2.32)(64bit) libc.so.6(GLIBC_2.33)(64bit) libc.so.6(GLIBC_2.34)(64bit) libc.so.6(GLIBC_2.38)(64bit) libc.so.6(GLIBC_2.4)(64bit) libc.so.6(GLIBC_2.7)(64bit) libcap.so.2()(64bit) libdbus-1.so.3()(64bit) libdbus-1.so.3(LIBDBUS_1_3)(64bit) libsystemd.so.0()(64bit) libsystemd.so.0(LIBSYSTEMD_209)(64bit)
Processing files: rtkit-debuginfo-0.14-1.nor.it20261212on.x86_64
Provides: debuginfo(build-id) = 0eec4c1448a28431f6291a31448d6192e9bc25e0 debuginfo(build-id) = 5b358b692b07603f67d635fe7507c46f5c3d35f7 debuginfo(build-id) = cdcb9817e76bbf13c479e82c55b4a297c1264a17 rtkit-debuginfo = 0.14-1.nor.it20261212on rtkit-debuginfo(x86-64) = 0.14-1.nor.it20261212on
Checking for unpackaged file(s): /usr/lib/rpm/check-files /tmp/rpmbuild/BUILD/rtkit-0.14-build/BUILDROOT
Wrote: /tmp/rpmbuild/SRPMS/rtkit-0.14-1.nor.it20261212on.src.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/rtkit-0.14-1.nor.it20261212on.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/rtkit-debuginfo-0.14-1.nor.it20261212on.x86_64.rpm
Executing(rmbuild): /usr/bin/bash -e /var/tmp/rpm-tmp.qlxqeX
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
