# Build command and outcome

[Profile overview](README.md)

- Final build result: **PASS**
- Actual build method: OBS
- OBS result: succeeded

OBS controlled this worker invocation. The captured worker output and source/build identity are catalogued below; no synthetic manual command is substituted for the worker.

## build/build.log

Key recorded output:

```text
[    0s] Memory limit set to 87623952KB
[    0s] Using BUILD_ROOT=/srv/obsworker/root_real
[    0s] Using BUILD_ARCH=riscv64
[    0s] 
[    1s] 
[    1s] obsworker-v100-01-1 started "build libdrm.spec" at Fri Dec 11 06:56:46 UTC 2026.
[    1s] Building libdrm for project 'home:berial:installed-tests-20261126' repository 'riscv64' arch 'riscv64' srcmd5 '949e7da33b664a4026c7b74d7a7329e2'
[  104s] Dependency cairo for host machine skipped: feature cairo-tests disabled
[  104s] Dependency valgrind for host machine skipped: feature valgrind disabled
[  104s] Program rst2man rst2man.py skipped: feature man-pages disabled
[  168s] Ok:                18  
[  168s] Fail:              0   
[  168s] Skipped:           2   
[  170s] +++ new-rpmtags
[  170s] @@ -3,7 +3,7 @@
[  170s]  libdrm provides a user space library for accessing the DRM (Direct Rendering
[  170s]  Manager). It is a low-level library, typically used by graphics drivers such as
[  170s]  Mesa, X drivers, and libva.
[  170s] -obs://private/home home:berial:installed-tests-20261126 / riscv64 obs://private/home:berial:installed-tests-20261126/riscv64/71dc3a75c445689e4e6af6bdbaa1f75a-libdrm
[  170s] +obs://private/home home:berial:installed-tests-20261126 / riscv64 obs://private/home:berial:installed-tests-20261126/riscv64/949e7da33b664a4026c7b74d7a7329e2-libdrm
[  170s]  MIT
[  170s]  Unspecified https://dri.freedesktop.org (none) (none) (none)
[  170s]  (none) 6.0.1 (none)
[  170s] RPM meta information is different
[  170s] 
[  170s] obsworker-v100-01-1 finished "build libdrm.spec" at Fri Dec 11 06:59:35 UTC 2026.
```
