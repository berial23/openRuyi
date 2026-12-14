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
  'dist .nor.it20261211on' \
  --define \
  'bcond_override_default_tests 1' \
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
Reading /var/tmp/rpm-tmp.SU6myL
Executing(%mkbuilddir): /usr/bin/bash -e /var/tmp/rpm-tmp.7X8U0T
Executing(%prep): /usr/bin/bash -e /var/tmp/rpm-tmp.0iv7mn
Executing(%generate_buildrequires): /usr/bin/bash -e /var/tmp/rpm-tmp.xx0x6Y
Executing(%conf): /usr/bin/bash -e /var/tmp/rpm-tmp.oRXmK9
The Meson build system
Version: 1.12.1
Source dir: /tmp/rpmbuild/BUILD/dbus-1.16.6-build/dbus-1.16.6
13/28 dbus - dbus:message                           OK               0.02s   13 subtests passed
14/28 runs-dbus-daemon - dbus:monitor               OK               0.32s   19 subtests passed
15/28 dbus - dbus:loopback                          OK               1.17s   15 subtests passed
16/28 dbus - dbus:marshal                           OK               0.01s   4 subtests passed
17/28 slow - dbus:refs                              OK               1.54s   4 subtests passed
18/28 dbus - dbus:relay                             OK               0.41s   8 subtests passed
19/28 dbus - dbus:server-oom                        OK               0.02s   5 subtests passed
20/28 dbus - dbus:syntax                            OK               0.01s   8 subtests passed
21/28 dbus - dbus:sysdeps                           OK               0.01s   6 subtests passed
22/28 dbus - dbus:syslog                            OK               0.02s   1 subtests passed
23/28 runs-dbus-daemon - dbus:uid-permissions       SKIP             0.01s   0 subtests passed
24/28 dbus - dbus:userdb                            OK               0.01s   1 subtests passed
25/28 dbus - dbus:variant                           OK               0.01s   2 subtests passed
26/28 runs-dbus-daemon - dbus:sd-activation         OK               0.12s   8 subtests passed
28/28 runs-dbus-daemon+slow - dbus:dbus-daemon      OK               8.11s   35 subtests passed
Ok:                26  
Fail:              0   
Skipped:           2   
Requires: /usr/bin/pkg-config pkgconfig(libsystemd) >= 209
Processing files: dbus-debuginfo-1.16.6-1.nor.it20261211on.x86_64
Provides: dbus-debuginfo = 1.16.6-1.nor.it20261211on dbus-debuginfo(x86-64) = 1.16.6-1.nor.it20261211on debuginfo(build-id) = 032158221b08f83bd7b2fa9083ff2617bed12aaf debuginfo(build-id) = 0b28d9a38df16efc8a0bdc6cd44313f2d3dd6efd debuginfo(build-id) = 0de8846eca7f030931f72d9099f3da96d883eda7 debuginfo(build-id) = 0eb3563205558a3fa70d9e72d30b02ff1b4547df debuginfo(build-id) = 0fee66f5a091aa1279c67057e859c59a0df565b5 debuginfo(build-id) = 1020b759e6fa9418456082d54bab0d4f96026c2f debuginfo(build-id) = 131326e36901eb9452de3fb82ccf6436b2e26f1f debuginfo(build-id) = 14a69c0e226ab20527b8ef83d6bce0bf4197801f debuginfo(build-id) = 1575ef1c7f114fc52f330b8e67870a394d6e3248 debuginfo(build-id) = 253d995ab03da59bcce5b8aaa57acb171dd1b912 debuginfo(build-id) = 2789bb16e858658045b6ae5823220c201a3ddcd3 debuginfo(build-id) = 2f988fe3aa7c535e2f62194c6346202dec6360bb debuginfo(build-id) = 30126369ee1f33321c859061f753aace81e33f75 debuginfo(build-id) = 342bf95a64a5680bbaf7c49f0c8a3e3da2b00cca debuginfo(build-id) = 41fdd79a79f6d175934d090415991a374e51f452 debuginfo(build-id) = 44553d093a85fe2af59dcf942b5cf21405ea320b debuginfo(build-id) = 4814d4aa4ba16434e3f8d0619d6850c30a8cb917 debuginfo(build-id) = 519
Requires(rpmlib): rpmlib(CompressedFileNames) <= 3.0.4-1 rpmlib(FileDigests) <= 4.6.0-1 rpmlib(PayloadFilesHavePrefix) <= 4.0-1
Checking for unpackaged file(s): /usr/lib/rpm/check-files /tmp/rpmbuild/BUILD/dbus-1.16.6-build/BUILDROOT
Wrote: /tmp/rpmbuild/SRPMS/dbus-1.16.6-1.nor.it20261211on.src.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/dbus-devel-1.16.6-1.nor.it20261211on.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/dbus-tools-1.16.6-1.nor.it20261211on.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/dbus-common-1.16.6-1.nor.it20261211on.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/dbus-1.16.6-1.nor.it20261211on.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/dbus-debuginfo-1.16.6-1.nor.it20261211on.x86_64.rpm
Executing(rmbuild): /usr/bin/bash -e /var/tmp/rpm-tmp.vnAsyH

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
warning: absolute symlink: /usr/libexec/installed-tests/dbus/data/valid-config-files-system/system.conf -> /usr/share/dbus-1/system.conf
warning: absolute symlink: /usr/libexec/installed-tests/dbus/data/valid-config-files/session.conf -> /usr/share/dbus-1/session.conf
warning: File listed twice: /usr/share/doc/dbus
+ test -d /tmp/rpmbuild/BUILD/dbus-1.16.6-build
+ /usr/bin/chmod -Rf a+rX,u+w,g-w,o-w /tmp/rpmbuild/BUILD/dbus-1.16.6-build
+ rm -rf /tmp/rpmbuild/BUILD/dbus-1.16.6-build
+ RPM_EC=0
++ jobs -p
+ exit 0
    absolute symlink: /usr/libexec/installed-tests/dbus/data/valid-config-files-system/system.conf -> /usr/share/dbus-1/system.conf
    absolute symlink: /usr/libexec/installed-tests/dbus/data/valid-config-files/session.conf -> /usr/share/dbus-1/session.conf
    File listed twice: /usr/share/doc/dbus
```
