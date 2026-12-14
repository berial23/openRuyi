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
  '_sourcedir /bundle/pipewire' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/pipewire/pipewire.spec
```

Exit: **0**.

## build/rpmbuild.log

Key recorded output:

```text
Reading /var/tmp/rpm-tmp.fyjlOp
Executing(%mkbuilddir): /usr/bin/bash -e /var/tmp/rpm-tmp.08SHbH
Executing(%prep): /usr/bin/bash -e /var/tmp/rpm-tmp.TjyeVb
Executing(%generate_buildrequires): /usr/bin/bash -e /var/tmp/rpm-tmp.KBvYU8
Executing(%conf): /usr/bin/bash -e /var/tmp/rpm-tmp.vk3Gp2
The Meson build system
Version: 1.12.1
Source dir: /tmp/rpmbuild/BUILD/pipewire-1.5.84-build/pipewire-1.5.84
Dependency glib-2.0 for host machine skipped: feature snap disabled
Dependency gio-2.0 for host machine skipped: feature snap disabled
Dependency libapparmor for host machine skipped: feature snap disabled
Dependency snapd-glib for host machine skipped: feature snap disabled
Dependency bluez for host machine skipped: feature bluez5 disabled
Dependency gio-2.0 for host machine skipped: feature bluez5 disabled
Dependency gio-unix-2.0 for host machine skipped: feature bluez5 disabled
Dependency glib-2.0 for host machine skipped: feature bluez5 disabled
Dependency sbc for host machine skipped: feature bluez5 disabled
Dependency libcamera for host machine skipped: feature libcamera disabled
Dependency libmysofa for host machine skipped: feature libmysofa disabled
Dependency lilv-0 for host machine skipped: feature lv2 disabled
Dependency libebur128 for host machine skipped: feature ebur128 disabled
Dependency libonnxruntime for host machine skipped: feature onnxruntime disabled
Dependency systemd for host machine skipped: feature systemd-system-service disabled
Dependency roc for host machine skipped: feature roc disabled
Ok:                51  
Fail:              0   
Wrote: /tmp/rpmbuild/RPMS/noarch/pipewire-langpack-bn-1.5.84-1.nor.it20261212off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/pipewire-langpack-or-1.5.84-1.nor.it20261212off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/pipewire-langpack-te-1.5.84-1.nor.it20261212off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/pipewire-langpack-kn-1.5.84-1.nor.it20261212off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/pipewire-langpack-as-1.5.84-1.nor.it20261212off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/pipewire-langpack-hi-1.5.84-1.nor.it20261212off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/pipewire-langpack-mr-1.5.84-1.nor.it20261212off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/pipewire-langpack-pa-1.5.84-1.nor.it20261212off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/pipewire-langpack-gu-1.5.84-1.nor.it20261212off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/pipewire-langpack-si-1.5.84-1.nor.it20261212off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/pipewire-langpack-ta-1.5.84-1.nor.it20261212off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/pipewire-debuginfo-1.5.84-1.nor.it20261212off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/pipewire-1.5.84-1.nor.it20261212off.x86_64.rpm
Executing(rmbuild): /usr/bin/bash -e /var/tmp/rpm-tmp.2Pyx4q
```
## build/rpmbuild.stderr.log

Key recorded output:

```text
+ umask 022
+ cd /tmp/rpmbuild/BUILD/pipewire-1.5.84-build
+ rm -rf pipewire-1.5.84
+ /usr/lib/rpm/rpmuncompress -x -C pipewire-1.5.84 /bundle/pipewire/pipewire-1.5.84.tar.gz
+ STATUS=0
+ '[' 0 -ne 0 ']'
+ cd pipewire-1.5.84
+ cp -pr /tmp/rpmbuild/BUILD/pipewire-1.5.84-build/pipewire-1.5.84/LICENSE /tmp/rpmbuild/BUILD/pipewire-1.5.84-build/BUILDROOT/usr/share/licenses/pipewire
+ cp -pr /tmp/rpmbuild/BUILD/pipewire-1.5.84-build/pipewire-1.5.84/COPYING /tmp/rpmbuild/BUILD/pipewire-1.5.84-build/BUILDROOT/usr/share/licenses/pipewire
+ RPM_EC=0
++ jobs -p
+ exit 0
error: Couldn't exec /usr/lib/rpm/gstreamer1.prov: No such file or directory
+ test -d /tmp/rpmbuild/BUILD/pipewire-1.5.84-build
+ /usr/bin/chmod -Rf a+rX,u+w,g-w,o-w /tmp/rpmbuild/BUILD/pipewire-1.5.84-build
+ rm -rf /tmp/rpmbuild/BUILD/pipewire-1.5.84-build
```
