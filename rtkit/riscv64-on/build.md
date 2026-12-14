# Build command and outcome

[Profile overview](README.md)

- Final build result: **PASS**
- Actual build method: OBS
- OBS result: succeeded

OBS controlled this worker invocation. The captured worker output and source/build identity are catalogued below; no synthetic manual command is substituted for the worker.

## build/build.log

Key recorded output:

```text
[    0s] Memory limit set to 87916082KB
[    0s] Using BUILD_ROOT=/srv/obsworker/root_real
[    0s] Using BUILD_ARCH=riscv64
[    0s] 
[    1s] 
[    1s] obsworker-sg2044-0316-9 started "build rtkit.spec" at Fri Dec 11 14:59:33 UTC 2026.
[    1s] Building rtkit for project 'home:berial:installed-tests-20261126' repository 'riscv64-tests-on' arch 'riscv64' srcmd5 '9dbb63e4179953301679f332e7924562'
[  134s] +++ new-rpmtags
[  134s] @@ -3,7 +3,7 @@
[  134s]  RealtimeKit is a D-Bus system service that changes the
[  134s]  scheduling policy of user processes/threads to SCHED_RR (i.e. realtime
[  134s]  scheduling mode) on request.
[  134s] -obs://private/home home:berial:installed-tests-20261126 / riscv64-tests-on obs://private/home:berial:installed-tests-20261126/riscv64-tests-on/1ed40ffc90de99fbe587b60ee91c7f8b-rtkit
[  134s] +obs://private/home home:berial:installed-tests-20261126 / riscv64-tests-on obs://private/home:berial:installed-tests-20261126/riscv64-tests-on/9dbb63e4179953301679f332e7924562-rtkit
[  134s]  GPL-3.0-or-later AND MIT
[  134s]  Unspecified https://gitlab.freedesktop.org/pipewire/rtkit (none) (none) (none)
[  134s]  (none) 6.0.1 (none)
[  134s] RPM meta information is different
[  134s] 
[  134s] obsworker-sg2044-0316-9 finished "build rtkit.spec" at Fri Dec 11 15:01:46 UTC 2026.
```
