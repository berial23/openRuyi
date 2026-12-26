# Mesa 26.3.3 · Build evidence

[Results](README.md) · [x86_64](x86_64.md) · [riscv64](riscv64.md)

[OBS project](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/mesa) · [Source revision 4](https://build.openruyi.cn/public/source/home:berial:installed-tests-20261126/mesa?rev=4) · [Upstream baseline](https://github.com/openRuyi-Project/openRuyi/commit/fe71f90919d2f5abb303aa144369cf3727c3f9ed) · [Source manifest](evidence/source.json)

OBS used one source revision for all four builds. The repository settings explicitly set the tests macro to 1 or 0. The [RPM macro check](evidence/macro.sh) also confirms the default on [x86_64](evidence/macro-x86_64.log) and [riscv64](evidence/macro-riscv64.log).

The archived logs below are fixed to this run. Live OBS pages may later show a different build. RPM headers were read without installing the packages. The 11 regular packages for each architecture have matching ON and OFF file lists after excluding build ID links. Their license tags remain MIT.

Only `mesa-overlay-control.py` and `mesa-screenshot-control.py` appear in `/usr/bin` across all four sets of regular binary RPMs. Both belong to `mesa-vulkan-layers`.

During code generation, `process_shader_stats.py` reported that optional XML schema validation could not run because `lxml` or `rnc2rng` was unavailable. This diagnostic is separate from the Meson skip count.

<a id="x86-64-tests-on"></a>

## x86_64 · ON

OBS worker `obsworker-epyc-massive-02-n0l-8` used Meson 1.12.1, LLVM 23.1.7 and RPM 6.1.0. OBS did not record the firmware version.

- [Configuration and build commands](evidence/x86_64-tests-on/configure.log) · [Meson output](evidence/x86_64-tests-on/check.log) · [Individual records](evidence/x86_64-tests-on/tests.json)
- [Full build log, gzip](evidence/x86_64-tests-on/build.log.gz) · [Build history](evidence/x86_64-tests-on/history.xml) · [Build environment](evidence/x86_64-tests-on/buildenv.txt)
- [OBS artifacts](evidence/x86_64-tests-on/binaries.xml) · [File lists for 11 binary RPMs](evidence/x86_64-tests-on/rpm-audit.json) · [Live OBS log](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64-tests-on/x86_64/mesa/_log?nostream=1)

<a id="x86-64"></a>

## x86_64 · OFF

OBS worker `obsworker-epyc-massive-02-n1l-1` used Meson 1.12.1, LLVM 23.1.7 and RPM 6.1.0. OBS did not record the firmware version.

- [Configuration and build commands](evidence/x86_64/configure.log) · [Meson output](evidence/x86_64/check.log) · [Individual records](evidence/x86_64/tests.json)
- [Full build log, gzip](evidence/x86_64/build.log.gz) · [Build history](evidence/x86_64/history.xml) · [Build environment](evidence/x86_64/buildenv.txt)
- [OBS artifacts](evidence/x86_64/binaries.xml) · [File lists for 11 binary RPMs](evidence/x86_64/rpm-audit.json) · [Live OBS log](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64/x86_64/mesa/_log?nostream=1)

<a id="riscv64-tests-on"></a>

## riscv64 · ON

OBS worker `obsworker-sg2044-0319-9` used Meson 1.12.1, LLVM 23.1.7 and RPM 6.1.0. OBS did not record the firmware version.

- [Configuration and build commands](evidence/riscv64-tests-on/configure.log) · [Meson output](evidence/riscv64-tests-on/check.log) · [Individual records](evidence/riscv64-tests-on/tests.json)
- [Full build log, gzip](evidence/riscv64-tests-on/build.log.gz) · [Build history](evidence/riscv64-tests-on/history.xml) · [Build environment](evidence/riscv64-tests-on/buildenv.txt)
- [OBS artifacts](evidence/riscv64-tests-on/binaries.xml) · [File lists for 11 binary RPMs](evidence/riscv64-tests-on/rpm-audit.json) · [Live OBS log](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/mesa/_log?nostream=1)

<a id="riscv64"></a>

## riscv64 · OFF

OBS worker `obsworker-sg2044-0317-8` used Meson 1.12.1, LLVM 23.1.7 and RPM 6.1.0. OBS did not record the firmware version.

- [Configuration and build commands](evidence/riscv64/configure.log) · [Meson output](evidence/riscv64/check.log) · [Individual records](evidence/riscv64/tests.json)
- [Full build log, gzip](evidence/riscv64/build.log.gz) · [Build history](evidence/riscv64/history.xml) · [Build environment](evidence/riscv64/buildenv.txt)
- [OBS artifacts](evidence/riscv64/binaries.xml) · [File lists for 11 binary RPMs](evidence/riscv64/rpm-audit.json) · [Live OBS log](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/mesa/_log?nostream=1)

[Recorded build settings](evidence/project-config.txt) · [Source service output](evidence/expanded.xml) · [SHA-256 checksums](evidence/SHA256SUMS)
