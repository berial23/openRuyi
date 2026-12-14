# Build command and outcome

[Profile overview](README.md)

- Final build result: **PASS**
- Actual build method: native openRuyi container rpmbuild
- OBS result: unresolvable: Meson requires Python ABI 3.14; available OBS Python is 3.15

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
  '_sourcedir /bundle/dbus' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/dbus/dbus.spec
```

Exit: **0**.

## build/rpmbuild.log

Key recorded output:

```text
Reading /var/tmp/rpm-tmp.Ap0w7k
Executing(%mkbuilddir): /usr/bin/bash -e /var/tmp/rpm-tmp.I1iijn
Executing(%prep): /usr/bin/bash -e /var/tmp/rpm-tmp.V6drh9
Executing(%generate_buildrequires): /usr/bin/bash -e /var/tmp/rpm-tmp.b8g1EC
Executing(%conf): /usr/bin/bash -e /var/tmp/rpm-tmp.M6V9j0
The Meson build system
Version: 1.12.1
Source dir: /tmp/rpmbuild/BUILD/dbus-1.16.6-build/dbus-1.16.6
Program xsltproc skipped: feature xml_docs disabled
Program doxygen skipped: feature doxygen_docs disabled
Program ducktype skipped: feature ducktype_docs disabled
Program yelp-build skipped: feature ducktype_docs disabled
Program qhelpgenerator qhelpgenerator-qt5 skipped: feature qt_help disabled
Dependency libapparmor for host machine skipped: feature apparmor disabled
Dependency valgrind for host machine skipped: feature valgrind disabled
1/6 dbus - dbus:atomic         OK              0.01s   2 subtests passed
2/6 dbus - dbus:misc-internals OK              0.12s   7 subtests passed
3/6 dbus - dbus:shell          OK              0.01s   11 subtests passed
4/6 dbus - dbus:strings        OK              0.01s   1 subtests passed
5/6 dbus - dbus:printf         OK              0.01s   8 subtests passed
6/6 dbus - dbus:hash           OK              0.50s   1 subtests passed
Ok:                6   
Fail:              0   
Requires: /usr/bin/pkg-config pkgconfig(libsystemd) >= 209
Processing files: dbus-debuginfo-1.16.6-1.nor.it20261211off.x86_64
Provides: dbus-debuginfo = 1.16.6-1.nor.it20261211off dbus-debuginfo(x86-64) = 1.16.6-1.nor.it20261211off debuginfo(build-id) = 08c79dbbf12f58236ed8bf1d7d4425eb168c4011 debuginfo(build-id) = 0a8ae9d7007d7e3a69e232f6ebf8e73fd3dd6efd debuginfo(build-id) = 24068353700c582fc47724ff50804abb86aadc05 debuginfo(build-id) = 2ab1e181c33467cb494ae2473b33d1e6c8c0d102 debuginfo(build-id) = 2c676a5d05846962cf8e398f575b858d4e51f452 debuginfo(build-id) = 569f4d9a1eac1a0036ccbaf890d8761a3ee76bfc debuginfo(build-id) = aa3718b6f1bd8461cde57cda959ce6924d6e3248 debuginfo(build-id) = aaf1e18798362480f1aca3dfd57dfecdd37db59a debuginfo(build-id) = dbf3daabd3b5814d483348d8e7b77b96bed12aaf debuginfo(build-id) = f6f5642aba486c73f9b55b0e0ce8d4cc1cd1bebc debuginfo(build-id) = fc68817ecb266aee14de8628ebea81661a3ddcd3
Requires(rpmlib): rpmlib(CompressedFileNames) <= 3.0.4-1 rpmlib(FileDigests) <= 4.6.0-1 rpmlib(PayloadFilesHavePrefix) <= 4.0-1
Checking for unpackaged file(s): /usr/lib/rpm/check-files /tmp/rpmbuild/BUILD/dbus-1.16.6-build/BUILDROOT
Wrote: /tmp/rpmbuild/SRPMS/dbus-1.16.6-1.nor.it20261211off.src.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/dbus-devel-1.16.6-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/dbus-tools-1.16.6-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/dbus-common-1.16.6-1.nor.it20261211off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/dbus-1.16.6-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/dbus-debuginfo-1.16.6-1.nor.it20261211off.x86_64.rpm
Executing(rmbuild): /usr/bin/bash -e /var/tmp/rpm-tmp.zp2K81

RPM build warnings:
```
## build/rpmbuild.stderr.log

Key recorded output:

```text
+ umask 022
+ cd /tmp/rpmbuild/BUILD/dbus-1.16.6-build
+ rm -rf dbus-1.16.6
+ /usr/lib/rpm/rpmuncompress -x -C dbus-1.16.6 /bundle/dbus/dbus-1.16.6.tar.xz
+ STATUS=0
+ '[' 0 -ne 0 ']'
+ cd dbus-1.16.6
+ cp -pr /tmp/rpmbuild/BUILD/dbus-1.16.6-build/dbus-1.16.6/COPYING /tmp/rpmbuild/BUILD/dbus-1.16.6-build/BUILDROOT/usr/share/licenses/dbus
+ RPM_EC=0
++ jobs -p
+ exit 0
warning: File listed twice: /usr/share/doc/dbus
+ test -d /tmp/rpmbuild/BUILD/dbus-1.16.6-build
+ /usr/bin/chmod -Rf a+rX,u+w,g-w,o-w /tmp/rpmbuild/BUILD/dbus-1.16.6-build
+ rm -rf /tmp/rpmbuild/BUILD/dbus-1.16.6-build
    File listed twice: /usr/share/doc/dbus
```
