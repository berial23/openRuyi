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
[    1s] obsworker-pico-itx-box05-1 started "build systemd.spec" at Fri Dec 11 03:53:14 UTC 2026.
[    1s] Building systemd for project 'home:berial:installed-tests-20261126' repository 'riscv64-tests-on' arch 'riscv64' srcmd5 '665c13bb57b3b60877a59503a7e95812'
[  190s] Dependency libbpf for host machine skipped: feature bpf-framework disabled
[  190s] Dependency libselinux for host machine skipped: feature selinux disabled
[  190s] Dependency libapparmor for host machine skipped: feature apparmor disabled
[  190s] Dependency xencontrol for host machine skipped: feature xenctrl disabled
[  190s] Dependency libqrencode for host machine skipped: feature qrencode disabled
[  190s] Dependency libgcrypt for host machine skipped: feature gcrypt disabled
[  190s] Dependency libfido2 for host machine skipped: feature libfido2 disabled
[  190s] Dependency tss2-esys for host machine skipped: feature tpm2 disabled
[  190s] Dependency tss2-mu for host machine skipped: feature tpm2 disabled
[  190s] Dependency tss2-rc for host machine skipped: feature tpm2 disabled
[  190s] Dependency tss2-tcti-device for host machine skipped: feature tpm2 disabled
[  190s] Dependency xkbcommon for host machine skipped: feature xkbcommon disabled
[  190s] Dependency glib-2.0 for host machine skipped: feature glib disabled
[  190s] Dependency gobject-2.0 for host machine skipped: feature glib disabled
[  190s] Dependency gio-2.0 for host machine skipped: feature glib disabled
[ 1993s] Ok:                1915
[ 1993s] Fail:              0   
[ 1993s] Skipped:           37  
[ 2008s] +++ new-rpmtags
[ 2008s] @@ -10,7 +10,7 @@
[ 2008s]  utilities to control basic system configuration like the hostname, date, locale,
[ 2008s]  maintain a list of logged-in users, system accounts, runtime directories and
[ 2008s]  settings, and a logging daemons.
[ 2008s] -obs://private/home home:berial:installed-tests-20261126 / riscv64-tests-on obs://private/home:berial:installed-tests-20261126/riscv64-tests-on/3e4e3a86ce5895da51a103ce7c380309-systemd
[ 2008s] +obs://private/home home:berial:installed-tests-20261126 / riscv64-tests-on obs://private/home:berial:installed-tests-20261126/riscv64-tests-on/665c13bb57b3b60877a59503a7e95812-systemd
[ 2008s]  LGPL-2.1-or-later AND MIT AND GPL-2.0-or-later
[ 2008s]  Unspecified https://systemd.io (none) (none) (none)
[ 2008s]  (none) 6.0.1 (none)
[ 2008s] RPM meta information is different
[ 2008s] 
[ 2008s] obsworker-pico-itx-box05-1 finished "build systemd.spec" at Fri Dec 11 04:26:41 UTC 2026.
```
