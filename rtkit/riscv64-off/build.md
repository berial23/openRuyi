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
[    0s] obsworker-pico-itx-0785-1 started "build rtkit.spec" at Fri Dec 11 14:59:32 UTC 2026.
[    0s] Building rtkit for project 'home:berial:installed-tests-20261126' repository 'riscv64' arch 'riscv64' srcmd5 '9dbb63e4179953301679f332e7924562'
[  207s] +++ new-rpmtags
[  207s] @@ -3,7 +3,7 @@
[  207s]  RealtimeKit is a D-Bus system service that changes the
[  207s]  scheduling policy of user processes/threads to SCHED_RR (i.e. realtime
[  207s]  scheduling mode) on request.
[  207s] -obs://private/home home:berial:installed-tests-20261126 / riscv64 obs://private/home:berial:installed-tests-20261126/riscv64/1ed40ffc90de99fbe587b60ee91c7f8b-rtkit
[  207s] +obs://private/home home:berial:installed-tests-20261126 / riscv64 obs://private/home:berial:installed-tests-20261126/riscv64/9dbb63e4179953301679f332e7924562-rtkit
[  207s]  GPL-3.0-or-later AND MIT
[  207s]  Unspecified https://gitlab.freedesktop.org/pipewire/rtkit (none) (none) (none)
[  207s]  (none) 6.0.1 (none)
[  207s] RPM meta information is different
[  207s] 
[  207s] obsworker-pico-itx-0785-1 finished "build rtkit.spec" at Fri Dec 11 15:02:59 UTC 2026.
```
