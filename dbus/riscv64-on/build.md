# Build command and outcome

[Profile overview](README.md)

- Final build result: **PASS**
- Actual build method: OBS
- OBS result: succeeded

OBS controlled this worker invocation. The captured worker output and source/build identity are catalogued below; no synthetic manual command is substituted for the worker.

## build/build.log

Key recorded output:

```text
[    0s] Memory limit set to 10891200KB
[    0s] Using BUILD_ROOT=/srv/obsworker/root_real
[    0s] Using BUILD_ARCH=riscv64
[    0s] 
[    1s] 
[    1s] obsworker-pico-itx-hc039-0 started "build dbus.spec" at Fri Dec 11 03:11:51 UTC 2026.
[    1s] Building dbus for project 'home:berial:installed-tests-20261126' repository 'riscv64-tests-on' arch 'riscv64' srcmd5 'f76160c5d959e9823daa5fec62ba654b'
[  492s] 13/28 runs-dbus-daemon - dbus:monitor               OK               0.36s   19 subtests passed
[  492s] 14/28 dbus - dbus:marshal                           OK               0.01s   4 subtests passed
[  493s] 15/28 dbus - dbus:loopback                          OK               1.26s   15 subtests passed
[  497s] 16/28 slow - dbus:refs                              OK               5.15s   4 subtests passed
[  497s] 17/28 dbus - dbus:server-oom                        OK               0.03s   5 subtests passed
[  497s] 18/28 dbus - dbus:syntax                            OK               0.02s   8 subtests passed
[  497s] 19/28 dbus - dbus:sysdeps                           OK               0.02s   6 subtests passed
[  497s] 20/28 dbus - dbus:syslog                            OK               0.02s   1 subtests passed
[  497s] 21/28 runs-dbus-daemon - dbus:uid-permissions       SKIP             0.02s   0 subtests passed
[  497s] 22/28 dbus - dbus:userdb                            OK               0.02s   1 subtests passed
[  497s] 23/28 dbus - dbus:variant                           OK               0.02s   2 subtests passed
[  497s] 24/28 dbus - dbus:hash                              OK               6.16s   1 subtests passed
[  497s] 26/28 dbus - dbus:relay                             OK               4.51s   8 subtests passed
[  497s] 27/28 runs-dbus-daemon - dbus:sd-activation         OK               0.14s   8 subtests passed
[  504s] 28/28 runs-dbus-daemon+slow - dbus:dbus-daemon      OK              13.27s   35 subtests passed
[  505s] Ok:                26  
[  505s] Fail:              0   
[  505s] Skipped:           2   
[  506s] -dbus 1.16.2 (none)
[  506s] +dbus 1.16.6 (none)
[  506s]  D-Bus Message Bus System
[  506s]  D-Bus is a message bus system, a simple way for applications to talk to one another.
[  506s]  This package contains the core D-Bus components and runtime libraries.
[  506s] -obs://private/home home:berial:installed-tests-20261126 / riscv64-tests-on obs://private/home:berial:installed-tests-20261126/riscv64-tests-on/cc41fa836f8382f2ce47c8ec97b7a706-dbus
[  506s] +obs://private/home home:berial:installed-tests-20261126 / riscv64-tests-on obs://private/home:berial:installed-tests-20261126/riscv64-tests-on/f76160c5d959e9823daa5fec62ba654b-dbus
[  506s]  AFL-2.1 OR GPL-2.0-or-later
[  506s]  Unspecified https://dbus.freedesktop.org/ (none) (none) (none)
[  506s]  (none) 6.0.1 (none)
[  506s] RPM meta information is different
[  506s] 
[  506s] obsworker-pico-itx-hc039-0 finished "build dbus.spec" at Fri Dec 11 03:20:16 UTC 2026.
```
