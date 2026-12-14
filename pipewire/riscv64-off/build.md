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
[    0s] obsworker-pico-itx-box09-1 started "build pipewire.spec" at Fri Dec 11 15:02:10 UTC 2026.
[    0s] Building pipewire for project 'home:berial:installed-tests-20261126' repository 'riscv64' arch 'riscv64' srcmd5 '624570ca81bdbb321078a4dbd4e33bfe'
[  185s] Dependency glib-2.0 for host machine skipped: feature snap disabled
[  185s] Dependency gio-2.0 for host machine skipped: feature snap disabled
[  185s] Dependency libapparmor for host machine skipped: feature snap disabled
[  185s] Dependency snapd-glib for host machine skipped: feature snap disabled
[  185s] Dependency bluez for host machine skipped: feature bluez5 disabled
[  185s] Dependency gio-2.0 for host machine skipped: feature bluez5 disabled
[  185s] Dependency gio-unix-2.0 for host machine skipped: feature bluez5 disabled
[  185s] Dependency glib-2.0 for host machine skipped: feature bluez5 disabled
[  185s] Dependency sbc for host machine skipped: feature bluez5 disabled
[  185s] Dependency libcamera for host machine skipped: feature libcamera disabled
[  185s] Dependency libmysofa for host machine skipped: feature libmysofa disabled
[  185s] Dependency lilv-0 for host machine skipped: feature lv2 disabled
[  185s] Dependency libebur128 for host machine skipped: feature ebur128 disabled
[  185s] Dependency libonnxruntime for host machine skipped: feature onnxruntime disabled
[  185s] Dependency systemd for host machine skipped: feature systemd-system-service disabled
[  185s] Dependency roc for host machine skipped: feature roc disabled
[ 1146s] Ok:                51  
[ 1146s] Fail:              0   
[ 1151s] +++ new-rpmtags
[ 1151s] @@ -1,7 +1,7 @@
[ 1151s]  pipewire 1.5.84 (none)
[ 1151s]  Media Sharing Server
[ 1151s]  PipeWire is a multimedia server for Linux.
[ 1151s] -obs://private/home home:berial:installed-tests-20261126 / riscv64 obs://private/home:berial:installed-tests-20261126/riscv64/734129a8e056f65f99a829a4a2ff9ce5-pipewire
[ 1151s] +obs://private/home home:berial:installed-tests-20261126 / riscv64 obs://private/home:berial:installed-tests-20261126/riscv64/624570ca81bdbb321078a4dbd4e33bfe-pipewire
[ 1151s]  MIT
[ 1151s]  Unspecified https://gitlab.freedesktop.org/pipewire/pipewire (none) (none) (none)
[ 1151s]  (none) 6.0.1 (none)
[ 1151s] RPM meta information is different
[ 1151s] 
[ 1151s] obsworker-pico-itx-box09-1 finished "build pipewire.spec" at Fri Dec 11 15:21:21 UTC 2026.
```
