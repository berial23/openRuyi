# libdrm 2.4.134 — installation validation

The `%bcond tests 0` switch keeps test installation off by default. Enabling it sets `-Dinstall-test-programs=true` and lists 19 test programs individually in the main RPM. Both modes retain `-Dtests=true` for build-time checks.

<a id="results"></a>
## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed tests |
|---|---|---|---|---|
| x86_64 | OFF | [PASS (OBS)](https://github.com/berial23/openRuyi/blob/51765a40c7b58a0f4fd516161bacf358dd10aac3/artifacts/libdrm/obs-r4/x86_64/OFF/build/build.log) | PASS / PASS_ABSENT / PASS | All 19 paths absent |
| x86_64 | ON | [PASS (OBS)](https://github.com/berial23/openRuyi/blob/51765a40c7b58a0f4fd516161bacf358dd10aac3/artifacts/libdrm/obs-r4/x86_64/ON/build/build.log) | PASS / PASS / PASS | 3 passed, 15 hardware-limited, 1 manual |
| riscv64 | OFF | [PASS (OBS)](https://github.com/berial23/openRuyi/blob/51765a40c7b58a0f4fd516161bacf358dd10aac3/artifacts/libdrm/obs-r4/riscv64/OFF/build/build.log) | PASS / PASS_ABSENT / PASS | All 19 paths absent |
| riscv64 | ON | [PASS (OBS)](https://github.com/berial23/openRuyi/blob/51765a40c7b58a0f4fd516161bacf358dd10aac3/artifacts/libdrm/obs-r4/riscv64/ON/build/build.log) | PASS / PASS / PASS | 3 passed, 15 hardware-limited, 1 manual |

<a id="findings"></a>
## Findings and limits

Each OBS build passed 18 Meson tests with zero failures. `drmdevice` and `threaded` returned 77 and Meson marked both as skipped.

On each host, `drmdevice`, `modeprint` and `modetest` passed. Fourteen tools lacked matching GPU hardware. `vbltest` opened the device but exited with status 255 when `drmWaitVBlank` failed. `proptest` requires an operator to choose a DRM object, property and value on a dedicated display.

<a id="environment"></a>
## Environment

Both architectures used fresh native openRuyi Creek containers for each configuration. Host RPM inventories were unchanged.

- x86_64 used a VMware20,1 VM running Fedora 44 with the vmwgfx DRM driver.
- riscv64 used a SpacemiT K3 Pico-ITX running openRuyi Creek with the spacemit DRM driver.

<a id="installed-files"></a>
## Installed test files

The main RPM owned all 19 executables with tests enabled. The disabled build and both development RPMs contained no files under `/usr/bin`. The enabled RPM file lists matched the explicit SPEC entries on both architectures.

<details>
<summary>19 installed paths</summary>

~~~text
/usr/bin/amdgpu_stress
/usr/bin/drmdevice
/usr/bin/etnaviv_2d_test
/usr/bin/etnaviv_bo_cache_test
/usr/bin/etnaviv_cmd_stream_test
/usr/bin/exynos_fimg2d_event
/usr/bin/exynos_fimg2d_perf
/usr/bin/exynos_fimg2d_test
/usr/bin/modeprint
/usr/bin/modetest
/usr/bin/proptest
/usr/bin/tegra-gr2d-fill
/usr/bin/tegra-openclose
/usr/bin/tegra-syncpt-timeout
/usr/bin/tegra-syncpt-wait
/usr/bin/tegra-vic-blit
/usr/bin/tegra-vic-clear
/usr/bin/tegra-vic-flip
/usr/bin/vbltest
~~~

</details>

<a id="build"></a>
<a id="installation"></a>
## Build, installation and smoke commands

<a id="x86_64-off"></a>
### x86_64 / OFF

<details>
<summary>Build, installation and smoke commands</summary>

~~~text
rpmbuild -ba --define '_srcdefattr (-,root,root)' --nosignature --define 'disturl obs://private/home:berial:installed-tests-20261126/x86_64/0f44f00c9145c267ff432c3a6459a5a9-libdrm' /home/abuild/rpmbuild/SOURCES/libdrm.spec
/usr/bin/meson test -C x86_64-openruyi-linux -j4 --print-errorlogs
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libdrm-2.4.134-4.1.nor.it20261201off.x86_64.rpm
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libdrm
dnf check
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
~~~

</details>

<a id="x86_64-on"></a>
### x86_64 / ON

<details>
<summary>Build, installation and smoke commands</summary>

~~~text
rpmbuild -ba --define '_srcdefattr (-,root,root)' --nosignature --define 'disturl obs://private/home:berial:installed-tests-20261126/x86_64-tests-on/0f44f00c9145c267ff432c3a6459a5a9-libdrm' /home/abuild/rpmbuild/SOURCES/libdrm.spec
/usr/bin/meson test -C x86_64-openruyi-linux -j16 --print-errorlogs
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libdrm-2.4.134-4.1.nor.it20261201on.x86_64.rpm
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libdrm
dnf check
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
~~~

</details>

<a id="riscv64-off"></a>
### riscv64 / OFF

<details>
<summary>Build, installation and smoke commands</summary>

~~~text
rpmbuild -ba --define '_srcdefattr (-,root,root)' --nosignature --define 'disturl obs://private/home:berial:installed-tests-20261126/riscv64/0f44f00c9145c267ff432c3a6459a5a9-libdrm' /home/abuild/rpmbuild/SOURCES/libdrm.spec
/usr/bin/meson test -C riscv64-openruyi-linux -j4 --print-errorlogs
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libdrm-2.4.134-4.1.nor.it20261201off.riscv64.rpm
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libdrm
dnf check
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
~~~

</details>

<a id="riscv64-on"></a>
### riscv64 / ON

<details>
<summary>Build, installation and smoke commands</summary>

~~~text
rpmbuild -ba --define '_srcdefattr (-,root,root)' --nosignature --define 'disturl obs://private/home:berial:installed-tests-20261126/riscv64-tests-on/0f44f00c9145c267ff432c3a6459a5a9-libdrm' /home/abuild/rpmbuild/SOURCES/libdrm.spec
/usr/bin/meson test -C riscv64-openruyi-linux -j4 --print-errorlogs
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libdrm-2.4.134-4.1.nor.it20261201on.riscv64.rpm
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libdrm
dnf check
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
~~~

</details>

<a id="test-results"></a>
## Installed-test commands and results

- [x86_64 — every command, argument and output](x86_64-commands-and-output.md)
- [riscv64 — every command, argument and output](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a>
## Saved scripts and logs

[Executed scripts, RPM identities and full logs](appendix.md)

<a id="source-and-artifacts"></a>
## Source binding

[PR #2099](https://github.com/openRuyi-Project/openRuyi/pull/2099) · [Tested SPEC at c8ec9fcb84](https://github.com/berial23/openRuyi/blob/c8ec9fcb84b4bd7afae8d1cfb4526912790a8dab/SPECS/libdrm/libdrm.spec) · [OBS revision 4](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/libdrm?rev=4)
