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
[    0s] obsworker-pico-itx-box03-1 started "build libdrm.spec" at Fri Dec 11 06:56:55 UTC 2026.
[    0s] Building libdrm for project 'home:berial:installed-tests-20261126' repository 'riscv64-tests-on' arch 'riscv64' srcmd5 '949e7da33b664a4026c7b74d7a7329e2'
[   89s] Dependency cairo for host machine skipped: feature cairo-tests disabled
[   89s] Dependency valgrind for host machine skipped: feature valgrind disabled
[   89s] Program rst2man rst2man.py skipped: feature man-pages disabled
[  143s] Ok:                18  
[  143s] Fail:              0   
[  143s] Skipped:           2   
[  144s] +++ new-rpmtags
[  144s] @@ -3,7 +3,7 @@
[  144s]  libdrm provides a user space library for accessing the DRM (Direct Rendering
[  144s]  Manager). It is a low-level library, typically used by graphics drivers such as
[  144s]  Mesa, X drivers, and libva.
[  144s] -obs://private/home home:berial:installed-tests-20261126 / riscv64-tests-on obs://private/home:berial:installed-tests-20261126/riscv64-tests-on/71dc3a75c445689e4e6af6bdbaa1f75a-libdrm
[  144s] +obs://private/home home:berial:installed-tests-20261126 / riscv64-tests-on obs://private/home:berial:installed-tests-20261126/riscv64-tests-on/949e7da33b664a4026c7b74d7a7329e2-libdrm
[  144s]  MIT
[  144s]  Unspecified https://dri.freedesktop.org (none) (none) (none)
[  144s]  (none) 6.0.1 (none)
[  144s] RPM meta information is different
[  144s] 
[  144s] obsworker-pico-itx-box03-1 finished "build libdrm.spec" at Fri Dec 11 06:59:19 UTC 2026.
```
