# python-pyside6 · Scripts and logs

[Package](README.md) · [Download the four runs](evidence/python-pyside6-68aa4991ed07.zip) · [Previous records](https://github.com/berial23/openRuyi/blob/043a43770743be3db3e3ce348c196b1b6dcba81b/python-pyside6/appendix.md)

All four OBS builds used the same SPEC. It leaves parallelism to the build environment. The independent riscv64 project set `%_smp_build_ncpus 2`. The x86_64 project used the worker defaults.

| Configuration | OBS project | Revision | CMake | Archive directory |
|---|---|---:|---|---|
| [x86_64 OFF](x86_64-commands-and-output.md#x86_64-off) | [home:berial:installed-tests-20261126](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/python-pyside6) | 13 | `-j4` | `x86_64/OFF/` |
| [x86_64 ON](x86_64-commands-and-output.md#x86_64-on) | [home:berial:installed-tests-20261126](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/python-pyside6) | 13 | `-j16` | `x86_64/ON/` |
| [riscv64 OFF](riscv64-commands-and-output.md#riscv64-off) | [home:berial:pyside6-pr2184-j2](https://build.openruyi.cn/package/show/home:berial:pyside6-pr2184-j2/python-pyside6) | 1 | `-j2` | `riscv64/OFF/` |
| [riscv64 ON](riscv64-commands-and-output.md#riscv64-on) | [home:berial:pyside6-pr2184-j2](https://build.openruyi.cn/package/show/home:berial:pyside6-pr2184-j2/python-pyside6) | 1 | `-j2` | `riscv64/ON/` |

Each build passed 192 CTest cases and nine import checks. Installation, dependency checks, RPM file verification and smoke tests passed in fresh openRuyi Creek containers. With tests enabled, `python-shiboken6` provided `python3dist(shiboken6)`. Only the 36 API Extractor programs and one Shiboken program were added. All 37 passed.

The existing `qtpy2cpp` test failed in all four runs because Python lacks `ast.NameConstant`. An earlier run on the unmodified package reproduced this failure. Qt reported 318 passes per architecture, including `testTable(testBrokenTable)` after an expected assertion failure.

| Host | Hardware | Kernel | Firmware |
|---|---|---|---|
| x86_64 · Fedora | VMware20,1 | `7.3.6-200.fc44.x86_64` | `VMW201.00V.21805430.B64.2305221830` |
| riscv64 · openRuyi | SpacemiT K3 Pico-ITX | `7.3.4-2.0_561.1.or` | Unavailable |

Each directory contains OBS logs and build metadata in `obs/`, scripts and configuration in `bundle/`, and installation records, commands, exit codes and raw outputs in `results/`. The working directory was `/tmp/tester`. Private worker URLs are redacted in the configuration and manifest. The archive includes the SPEC, project configurations and `SHA256SUMS`.

- SPEC SHA-256 · `68aa4991ed07120680a398ed6217d048088b610e88736727926fed14e2e3a243`
- ZIP SHA-256 · `f9a5c6f1ef95ad091c521993e7fbe42fd3a15e1e1f938627d7029b8578241d73`
