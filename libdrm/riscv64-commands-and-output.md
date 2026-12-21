# libdrm — riscv64 commands and output

[Reviewer report](README.md#test-results) · [Full logs](appendix.md)

## Final result coverage

| Outcome | Entries | Executed | Unexecuted |
|---|---:|---:|---:|
| Passed | 3 | 3 | 0 |
| Hardware requirements unmet | 15 | 1 | 14 |
| Manual interaction required | 1 | 0 | 1 |

The installed programs used the `spacemit` DRM driver. The executed commands used the following environment settings.

~~~text
HOME=/tmp/tester USER=tester LOGNAME=tester XDG_RUNTIME_DIR=/tmp/tester/run LANG=C.UTF-8
OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 CTEST_PARALLEL_LEVEL=2
~~~


## Installed test results

<a id="command-1"></a>
### drmdevice — passed

~~~text
/usr/bin/drmdevice
~~~

Exit code 0. [Full output](https://github.com/berial23/openRuyi/blob/51765a40c7b58a0f4fd516161bacf358dd10aac3/artifacts/libdrm/obs-r4/riscv64/ON/entry-00001.log).

~~~text
--- Checking the number of DRM device available ---
--- Devices reported 1 ---
--- Retrieving devices information (PCI device revision is ignored) ---
device[0]
+-> available_nodes 0x01
+-> nodes
|   +-> nodes[0] /dev/dri/card0
+-> bustype 0002
|   +-> platform
|       +-> fullname	/soc/dpu@c0440000
+-> deviceinfo
    +-> platform
        +-> compatible
                    spacemit,k3-saturn-dpu

--- Opening device node /dev/dri/card0 ---
--- Retrieving device info, for node /dev/dri/card0 ---
device[0]
~~~


<a id="command-2"></a>
### modeprint — passed

~~~text
/usr/bin/modeprint spacemit
~~~

Exit code 0. [Full output](https://github.com/berial23/openRuyi/blob/51765a40c7b58a0f4fd516161bacf358dd10aac3/artifacts/libdrm/obs-r4/riscv64/ON/entry-00008.log).

~~~text
Starting test
Resources

count_connectors : 1
count_encoders   : 1
count_crtcs      : 1
count_fbs        : 0

Connector: DP-1
	id             : 41
	encoder id     : 0
	conn           : disconnected
	size           : 0x0 (mm)
	count_modes    : 0
	count_props    : 5
	props          : 1 2 5 7 4
	count_encoders : 1
	encoders       : 40
~~~


<a id="command-3"></a>
### modetest — passed

~~~text
/usr/bin/modetest -M spacemit -c
~~~

Exit code 0. [Full output](https://github.com/berial23/openRuyi/blob/51765a40c7b58a0f4fd516161bacf358dd10aac3/artifacts/libdrm/obs-r4/riscv64/ON/entry-00009.log).

~~~text
opened device `SpacemiT SoC DRM driver` on driver `spacemit` (version 1.0.0 at 0)
Connectors:
id	encoder	status		name		size (mm)	modes	encoders
41	0	disconnected	DP-1           	0x0		0	40
  props:
	1 EDID:
		flags: immutable blob
		blobs:

		value:
	2 DPMS:
		flags: enum
		enums: On=0 Standby=1 Suspend=2 Off=3
		value: 0
	5 link-status:
		flags: enum
		enums: Good=0 Bad=1
		value: 0
~~~


<a id="probe-vbltest"></a>
### vbltest — hardware limitation

~~~text
/usr/bin/vbltest
~~~

Exit code 255. [Full output](https://github.com/berial23/openRuyi/blob/51765a40c7b58a0f4fd516161bacf358dd10aac3/artifacts/libdrm/obs-r4/riscv64/ON/entry-00018.log).

~~~text
trying to open device '/dev/dri/card0'... done
opened device `SpacemiT SoC DRM driver` on driver `spacemit` (version 1.0.0 at 0)
drmWaitVBlank (relative) failed ret: -1
~~~


The device opened successfully. The relative vblank request failed. This probe needs an active CRTC with working vblank interrupts. The harness explanation names vmwgfx unconditionally. The device output and DRM query both identify spacemit on this host.

### Unexecuted programs

These candidate commands had no process output or exit code.

| Candidate | Requirement |
|---|---|
| `/usr/bin/amdgpu_stress` | No accessible AMD AMDGPU device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| `/usr/bin/etnaviv_2d_test` | No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| `/usr/bin/etnaviv_bo_cache_test` | No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| `/usr/bin/etnaviv_cmd_stream_test` | No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| `/usr/bin/exynos_fimg2d_event` | No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| `/usr/bin/exynos_fimg2d_perf` | No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| `/usr/bin/exynos_fimg2d_test` | No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| `/usr/bin/proptest` | Property mutation test needs an operator-selected DRM object/property/value and an exclusive disposable display configuration. |
| `/usr/bin/tegra-gr2d-fill` | No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| `/usr/bin/tegra-openclose` | No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| `/usr/bin/tegra-syncpt-timeout` | No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| `/usr/bin/tegra-syncpt-wait` | No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| `/usr/bin/tegra-vic-blit` | No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| `/usr/bin/tegra-vic-clear` | No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| `/usr/bin/tegra-vic-flip` | No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. |

### Meson checks with tests OFF

~~~text
[  346s] + /usr/bin/meson test -C riscv64-openruyi-linux -j4 --print-errorlogs
[  347s] 17/20 libdrm:drmdevice               SKIP            0.01s   exit status 77
[  348s] 19/20 libdrm:threaded                SKIP            0.29s   exit status 77
[  348s] Ok:                18
[  348s] Fail:              0
[  348s] Skipped:           2
~~~


### Meson checks with tests ON

~~~text
[  196s] + /usr/bin/meson test -C riscv64-openruyi-linux -j4 --print-errorlogs
[  198s] 17/20 libdrm:drmdevice               SKIP            0.01s   exit status 77
[  198s] 19/20 libdrm:threaded                SKIP            0.28s   exit status 77
[  199s] Ok:                18
[  199s] Fail:              0
[  199s] Skipped:           2
~~~
