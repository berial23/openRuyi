# libdrm 2.4.134 • OBS revision 4

Each profile contains the executed scripts, RPM configuration, install log, command results and OBS build records. The main RPM owns the 19 programs when tests are enabled.

The harness used a fixed driver name in the explanatory text for a failed vblank probe. On riscv64, the DRM driver was `spacemit`, as recorded by `drm_environment` and `entry-00018.log`. On x86_64 the driver was `vmwgfx`. Both probes exited with status 255. The original scripts and output are preserved.
