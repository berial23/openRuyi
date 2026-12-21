# libdrm — x86_64 commands and output

[Reviewer report](README.md#test-results) · [Full logs](appendix.md)

## Final result coverage

| Outcome | Entries | Executed | Unexecuted |
|---|---:|---:|---:|
| Passed | 3 | 3 | 0 |
| Hardware requirements unmet | 15 | 1 | 14 |
| Manual interaction required | 1 | 0 | 1 |

The installed programs used the `vmwgfx` DRM driver. The executed commands used the following environment settings.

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

Exit code 0. [Full output](https://github.com/berial23/openRuyi/blob/51765a40c7b58a0f4fd516161bacf358dd10aac3/artifacts/libdrm/obs-r4/x86_64/ON/entry-00001.log).

~~~text
--- Checking the number of DRM device available ---
--- Devices reported 1 ---
--- Retrieving devices information (PCI device revision is ignored) ---
device[0]
+-> available_nodes 0x05
+-> nodes
|   +-> nodes[0] /dev/dri/card0
|   +-> nodes[2] /dev/dri/renderD128
+-> bustype 0000
|   +-> pci
|       +-> domain 0000
|       +-> bus    00
|       +-> dev    0f
|       +-> func   0
+-> deviceinfo
    +-> pci
        +-> vendor_id     15ad
        +-> device_id     0405
~~~


<a id="command-2"></a>
### modeprint — passed

~~~text
/usr/bin/modeprint vmwgfx
~~~

Exit code 0. [Full output](https://github.com/berial23/openRuyi/blob/51765a40c7b58a0f4fd516161bacf358dd10aac3/artifacts/libdrm/obs-r4/x86_64/ON/entry-00008.log).

~~~text
Starting test
Resources

count_connectors : 8
count_encoders   : 8
count_crtcs      : 8
count_fbs        : 0

Connector: Virtual-1
	id             : 44
	encoder id     : 0
	conn           : connected
	size           : 0x0 (mm)
	count_modes    : 35
	count_props    : 7
	props          : 2 5 7 4 37 35 36
	count_encoders : 1
	encoders       : 45
~~~


<a id="command-3"></a>
### modetest — passed

~~~text
/usr/bin/modetest -M vmwgfx -c
~~~

Exit code 0. [Full output](https://github.com/berial23/openRuyi/blob/51765a40c7b58a0f4fd516161bacf358dd10aac3/artifacts/libdrm/obs-r4/x86_64/ON/entry-00009.log).

~~~text
opened device `Linux drm driver for VMware graphics devices` on driver `vmwgfx` (version 2.21.0 at 0)
Connectors:
id	encoder	status		name		size (mm)	modes	encoders
44	0	connected	Virtual-1      	0x0		35	45
  modes:
	index name refresh (Hz) hdisp hss hse htot vdisp vss vse vtot
  #0 1280x773 60.00 1280 1330 1380 1430 773 823 873 923 79188 flags: nhsync, pvsync; type: preferred, driver
  #1 4096x2160 60.00 4096 4104 4136 4176 2160 2208 2216 2222 556744 flags: phsync, nvsync; type: driver
  #2 4096x2160 59.94 4096 4104 4136 4176 2160 2208 2216 2222 556188 flags: phsync, nvsync; type: driver
  #3 2560x1600 59.99 2560 2752 3032 3504 1600 1603 1609 1658 348500 flags: nhsync, pvsync; type: driver
  #4 2560x1600 59.97 2560 2608 2640 2720 1600 1603 1609 1646 268500 flags: phsync, nvsync; type: driver
  #5 1920x1440 60.00 1920 2048 2256 2600 1440 1441 1444 1500 234000 flags: nhsync, pvsync; type: driver
  #6 1856x1392 60.00 1856 1952 2176 2528 1392 1393 1396 1439 218250 flags: nhsync, pvsync; type: driver
  #7 1792x1344 60.00 1792 1920 2120 2448 1344 1345 1348 1394 204750 flags: nhsync, pvsync; type: driver
  #8 2048x1152 60.00 2048 2074 2154 2250 1152 1153 1156 1200 162000 flags: phsync, pvsync; type: driver
  #9 1920x1200 59.88 1920 2056 2256 2592 1200 1203 1209 1245 193250 flags: nhsync, pvsync; type: driver
  #10 1920x1200 59.95 1920 1968 2000 2080 1200 1203 1209 1235 154000 flags: phsync, nvsync; type: driver
  #11 1920x1080 60.00 1920 2008 2052 2200 1080 1084 1089 1125 148500 flags: nhsync, nvsync; type: driver
~~~


<a id="probe-vbltest"></a>
### vbltest — hardware limitation

~~~text
/usr/bin/vbltest
~~~

Exit code 255. [Full output](https://github.com/berial23/openRuyi/blob/51765a40c7b58a0f4fd516161bacf358dd10aac3/artifacts/libdrm/obs-r4/x86_64/ON/entry-00018.log).

~~~text
trying to open device '/dev/dri/card0'... done
opened device `Linux drm driver for VMware graphics devices` on driver `vmwgfx` (version 2.21.0 at 0)
drmWaitVBlank (relative) failed ret: -1
~~~


The device opened successfully. The relative vblank request failed. This probe needs an active CRTC with working vblank interrupts.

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
[   35s] + /usr/bin/meson test -C x86_64-openruyi-linux -j4 --print-errorlogs
[   35s] 17/20 libdrm:drmdevice               SKIP            0.01s   exit status 77
[   36s] 19/20 libdrm:threaded                SKIP            0.26s   exit status 77
[   36s] Ok:                18
[   36s] Fail:              0
[   36s] Skipped:           2
~~~


### Meson checks with tests ON

~~~text
[   22s] + /usr/bin/meson test -C x86_64-openruyi-linux -j16 --print-errorlogs
[   23s] 15/20 libdrm:drmdevice               SKIP            0.00s   exit status 77
[   23s] 20/20 libdrm:threaded                SKIP            0.24s   exit status 77
[   23s] Ok:                18
[   23s] Fail:              0
[   23s] Skipped:           2
~~~
