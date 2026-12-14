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
[    1s] 
[    1s] obsworker-pico-itx-box03-0 started "build pipewire.spec" at Fri Dec 11 15:02:12 UTC 2026.
[    1s] Building pipewire for project 'home:berial:installed-tests-20261126' repository 'riscv64-tests-on' arch 'riscv64' srcmd5 '624570ca81bdbb321078a4dbd4e33bfe'
[  174s] Dependency glib-2.0 for host machine skipped: feature snap disabled
[  174s] Dependency gio-2.0 for host machine skipped: feature snap disabled
[  174s] Dependency libapparmor for host machine skipped: feature snap disabled
[  174s] Dependency snapd-glib for host machine skipped: feature snap disabled
[  174s] Dependency bluez for host machine skipped: feature bluez5 disabled
[  174s] Dependency gio-2.0 for host machine skipped: feature bluez5 disabled
[  174s] Dependency gio-unix-2.0 for host machine skipped: feature bluez5 disabled
[  174s] Dependency glib-2.0 for host machine skipped: feature bluez5 disabled
[  174s] Dependency sbc for host machine skipped: feature bluez5 disabled
[  174s] Dependency libcamera for host machine skipped: feature libcamera disabled
[  174s] Dependency libmysofa for host machine skipped: feature libmysofa disabled
[  174s] Dependency lilv-0 for host machine skipped: feature lv2 disabled
[  174s] Dependency libebur128 for host machine skipped: feature ebur128 disabled
[  174s] Dependency libonnxruntime for host machine skipped: feature onnxruntime disabled
[  174s] Dependency systemd for host machine skipped: feature systemd-system-service disabled
[  174s] Dependency roc for host machine skipped: feature roc disabled
[ 1136s] Ok:                51  
[ 1136s] Fail:              0   
[ 1141s] +++ new-rpmtags
[ 1141s] @@ -1,7 +1,7 @@
[ 1141s]  pipewire 1.5.84 (none)
[ 1141s]  Media Sharing Server
[ 1141s]  PipeWire is a multimedia server for Linux.
[ 1141s] -obs://private/home home:berial:installed-tests-20261126 / riscv64-tests-on obs://private/home:berial:installed-tests-20261126/riscv64-tests-on/734129a8e056f65f99a829a4a2ff9ce5-pipewire
[ 1141s] +obs://private/home home:berial:installed-tests-20261126 / riscv64-tests-on obs://private/home:berial:installed-tests-20261126/riscv64-tests-on/624570ca81bdbb321078a4dbd4e33bfe-pipewire
[ 1141s]  MIT
[ 1141s]  Unspecified https://gitlab.freedesktop.org/pipewire/pipewire (none) (none) (none)
[ 1141s]  (none) 6.0.1 (none)
[ 1141s] RPM meta information is different
[ 1141s] 
[ 1141s] obsworker-pico-itx-box03-0 finished "build pipewire.spec" at Fri Dec 11 15:21:12 UTC 2026.
```
