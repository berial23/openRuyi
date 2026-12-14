# Build command and outcome

[Profile overview](README.md)

- Final build result: **PASS**
- Actual build method: OBS
- OBS result: succeeded

OBS controlled this worker invocation. The captured worker output and source/build identity are catalogued below; no synthetic manual command is substituted for the worker.

## build/build.log

Key recorded output:

```text
[    0s] Memory limit set to 21873732KB
[    0s] Using BUILD_ROOT=/srv/obsworker/root_real
[    0s] Using BUILD_ARCH=riscv64
[    0s] 
[    0s] obsworker-pico-itx-box02-1 started "build dbus.spec" at Fri Dec 11 03:11:53 UTC 2026.
[    0s] Building dbus for project 'home:berial:installed-tests-20261126' repository 'riscv64' arch 'riscv64' srcmd5 'f76160c5d959e9823daa5fec62ba654b'
[  326s] Program xsltproc skipped: feature xml_docs disabled
[  326s] Program doxygen skipped: feature doxygen_docs disabled
[  326s] Program ducktype skipped: feature ducktype_docs disabled
[  326s] Program yelp-build skipped: feature ducktype_docs disabled
[  326s] Program qhelpgenerator qhelpgenerator-qt5 skipped: feature qt_help disabled
[  326s] Dependency libapparmor for host machine skipped: feature apparmor disabled
[  326s] Dependency valgrind for host machine skipped: feature valgrind disabled
[  380s] 1/6 dbus - dbus:atomic         OK              0.04s   2 subtests passed
[  380s] 2/6 dbus - dbus:shell          OK              0.03s   11 subtests passed
[  380s] 3/6 dbus - dbus:strings        OK              0.02s   1 subtests passed
[  380s] 4/6 dbus - dbus:printf         OK              0.02s   8 subtests passed
[  380s] 5/6 dbus - dbus:misc-internals OK              0.39s   7 subtests passed
[  382s] 6/6 dbus - dbus:hash           OK              1.63s   1 subtests passed
[  382s] Ok:                6   
[  382s] Fail:              0   
[  383s] -dbus 1.16.2 (none)
[  383s] +dbus 1.16.6 (none)
[  383s]  D-Bus Message Bus System
[  383s]  D-Bus is a message bus system, a simple way for applications to talk to one another.
[  383s]  This package contains the core D-Bus components and runtime libraries.
[  383s] -obs://private/home home:berial:installed-tests-20261126 / riscv64 obs://private/home:berial:installed-tests-20261126/riscv64/cc41fa836f8382f2ce47c8ec97b7a706-dbus
[  383s] +obs://private/home home:berial:installed-tests-20261126 / riscv64 obs://private/home:berial:installed-tests-20261126/riscv64/f76160c5d959e9823daa5fec62ba654b-dbus
[  383s]  AFL-2.1 OR GPL-2.0-or-later
[  383s]  Unspecified https://dbus.freedesktop.org/ (none) (none) (none)
[  383s]  (none) 6.0.1 (none)
[  383s] RPM meta information is different
[  383s] 
[  383s] obsworker-pico-itx-box02-1 finished "build dbus.spec" at Fri Dec 11 03:18:16 UTC 2026.
```
