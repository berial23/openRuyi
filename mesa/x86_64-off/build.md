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
  '_sourcedir /bundle/mesa' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/mesa/mesa.spec
```

Exit: **0**.

## build/rpmbuild.log

Key recorded output:

```text
Reading /var/tmp/rpm-tmp.mF06oQ
Executing(%mkbuilddir): /usr/bin/bash -e /var/tmp/rpm-tmp.Y3txwI
Executing(%prep): /usr/bin/bash -e /var/tmp/rpm-tmp.TKf0ow
Executing(%generate_buildrequires): /usr/bin/bash -e /var/tmp/rpm-tmp.zZi4d6
Executing(%conf): /usr/bin/bash -e /var/tmp/rpm-tmp.MMdhDh
The Meson build system
Version: 1.12.1
Source dir: /tmp/rpmbuild/BUILD/mesa-26.3.1-build/mesa-26.3.1
Dependency valgrind for host machine skipped: feature valgrind disabled
Program sphinx-build skipped: feature html-docs disabled
Ok:                20  
Fail:              0   
Wrote: /tmp/rpmbuild/SRPMS/mesa-26.3.1-1.nor.it20261211off.src.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/mesa-vulkan-layers-26.3.1-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/mesa-gl-26.3.1-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/mesa-dril-26.3.1-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/mesa-drirc-26.3.1-1.nor.it20261211off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/mesa-dril-devel-26.3.1-1.nor.it20261211off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/libgbm-devel-26.3.1-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/libgbm-26.3.1-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/noarch/mesa-gl-ext-headers-26.3.1-1.nor.it20261211off.noarch.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/mesa-va-26.3.1-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/mesa-gallium-26.3.1-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/mesa-vulkan-drivers-26.3.1-1.nor.it20261211off.x86_64.rpm
Wrote: /tmp/rpmbuild/RPMS/x86_64/mesa-debuginfo-26.3.1-1.nor.it20261211off.x86_64.rpm
Executing(rmbuild): /usr/bin/bash -e /var/tmp/rpm-tmp.z6wUow
```
## build/rpmbuild.stderr.log

Key recorded output:

```text
+ export LLVM_CONFIG=/usr/bin/llvm-config-22
+ LLVM_CONFIG=/usr/bin/llvm-config-22
+ set +x
+ umask 022
+ cd /tmp/rpmbuild/BUILD/mesa-26.3.1-build
+ rm -rf mesa-26.3.1
+ /usr/lib/rpm/rpmuncompress -x -C mesa-26.3.1 /bundle/mesa/mesa-26.3.1.tar.xz
+ RPM_EC=0
++ jobs -p
+ exit 0
+ test -d /tmp/rpmbuild/BUILD/mesa-26.3.1-build
+ /usr/bin/chmod -Rf a+rX,u+w,g-w,o-w /tmp/rpmbuild/BUILD/mesa-26.3.1-build
+ rm -rf /tmp/rpmbuild/BUILD/mesa-26.3.1-build
```

Structured build-check result:

```json
{
  "Ok": 20,
  "Fail": 0,
  "Skipped": null
}
```
