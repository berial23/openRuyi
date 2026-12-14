# Build command and outcome

[Profile overview](README.md)

- Final build result: **PASS**
- Actual build method: native openRuyi container rpmbuild
- OBS result: unresolvable: Meson requires Python ABI 3.14; available OBS Python is 3.15

## Recorded RPM build invocation

```sh
rpmbuild \
  -ba \
  --noprep \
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
  '_sourcedir /bundle/systemd' \
  --define \
  '_smp_build_ncpus 4' \
  --define \
  'buildsystem_meson_check() %{__meson} test -C %{_vpath_builddir} -j2 --print-errorlogs --timeout-multiplier=4 %*' \
  /bundle/systemd/systemd.spec
```

Exit: **0**.

The recorded invocation reused the verified prepared source tree. Its actual flags above show which normal RPM stages were retained.

## build/rpmbuild.log

Key recorded output:

```text
Reading /var/tmp/rpm-tmp.t8bfG5
Executing(%generate_buildrequires): /usr/bin/bash -e /var/tmp/rpm-tmp.PkkBae
Executing(%conf): /usr/bin/bash -e /var/tmp/rpm-tmp.WuGrBk
Directory already configured.

Just run your build command (e.g. ninja) and Meson will regenerate as necessary.
Run "meson setup --reconfigure" to force Meson to regenerate.
Ok:                1922
Fail:              0   
Skipped:           30  
Wrote: /tmp/rpmbuild/RPMS/x86_64/systemd-homed-262.2-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/systemd-cryptsetup-262.2-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/systemd-journal-remote-262.2-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/systemd-dissect-262.2-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/systemd-timesyncd-262.2-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/systemd-ukify-262.2-1.nor.it20261211off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/systemd-sysusers-262.2-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/kernel-install-262.2-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/systemd-rpm-macros-262.2-1.nor.it20261211off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/systemd-networkd-defaults-262.2-1.nor.it20261211off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/systemd-oomd-defaults-262.2-1.nor.it20261211off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/systemd-debuginfo-262.2-1.nor.it20261211off.x86_64.rpm
RPM build warnings:
```
## build/rpmbuild.stderr.log

Key recorded output:

```text
+ umask 022
+ cd /tmp/rpmbuild/BUILD/systemd-262.2-build
+ cd systemd-262.2
+ RPM_EC=0
++ jobs -p
+ exit 0
+ LC_ALL=C.UTF-8
+ export LICENSEDIR
+ /usr/bin/mkdir -p /tmp/rpmbuild/BUILD/systemd-262.2-build/BUILDROOT/usr/share/licenses/systemd-shared
+ cp -pr /tmp/rpmbuild/BUILD/systemd-262.2-build/systemd-262.2/LICENSE.LGPL2.1 /tmp/rpmbuild/BUILD/systemd-262.2-build/BUILDROOT/usr/share/licenses/systemd-shared
+ cp -pr /tmp/rpmbuild/BUILD/systemd-262.2-build/systemd-262.2/LICENSES/MIT.txt /tmp/rpmbuild/BUILD/systemd-262.2-build/BUILDROOT/usr/share/licenses/systemd-shared
warning: File listed twice: /etc/udev/hwdb.bin
warning: File listed twice: /etc/udev/iocost.conf
warning: File listed twice: /etc/udev/udev.conf
    File listed twice: /etc/udev/hwdb.bin
    File listed twice: /etc/udev/iocost.conf
    File listed twice: /etc/udev/udev.conf
```
