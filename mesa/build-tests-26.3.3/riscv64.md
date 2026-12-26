# Mesa 26.3.3 · riscv64

[Overview](README.md) · [Commands](#commands) · [Build evidence](appendix.md)

With build tests enabled, **106 passed, 1 skipped and 0 failed**. All 20 baseline checks passed in both modes. The extra 87 entries include [llvmpipe](#suite-llvmpipe). Its arithmetic test passed.

## Coverage by suite

Each row groups Meson entries by suite. The ON and OFF columns show passes out of registered entries. A dash means that the build did not register the test.

| Suite | ON | OFF | Added |
|---|---:|---:|---:|
| [llvmpipe](#suite-llvmpipe) | 7/7 | — | 7 |
| [nouveau](#suite-nouveau) | 4/5 | — | 5 |
| [compiler+rs](#suite-compiler-rs) | 1/1 | — | 1 |
| [amd](#suite-amd) | 3/3 | — | 3 |
| [compiler+etnaviv](#suite-compiler-etnaviv) | 1/1 | — | 1 |
| [compiler+glcpp](#suite-compiler-glcpp) | 4/4 | — | 4 |
| [compiler+glsl](#suite-compiler-glsl) | 4/4 | — | 4 |
| [compiler+nir](#suite-compiler-nir) | 2/2 | — | 2 |
| [compiler+spirv](#suite-compiler-spirv) | 1/1 | — | 1 |
| [egl](#suite-egl) | 2/2 | — | 2 |
| [etnaviv](#suite-etnaviv) | 1/1 | — | 1 |
| [format](#suite-format) | 3/3 | — | 3 |
| [gallium](#suite-gallium) | 1/1 | — | 1 |
| [gbm](#suite-gbm) | 2/2 | — | 2 |
| [glx](#suite-glx) | 1/1 | — | 1 |
| [imagination](#suite-imagination) | 1/1 | — | 1 |
| [intel](#suite-intel) | 34/34 | 19/19 | 15 |
| [mda](#suite-mda) | 1/1 | — | 1 |
| [mesa](#suite-mesa) | 1/1 | — | 1 |
| [r600](#suite-r600) | 9/9 | — | 9 |
| [st_mesa](#suite-st-mesa) | 1/1 | — | 1 |
| [No suite tag](#suite-ungrouped) | 1/1 | 1/1 | 0 |
| [util](#suite-util) | 19/19 | — | 19 |
| [virgl](#suite-virgl) | 1/1 | — | 1 |
| [zink](#suite-zink) | 1/1 | — | 1 |
| **Total** | **106/107** | **20/20** | **87** |

## Commands

OBS ran one Meson command per build. Each result below links to the exact output line. Each number is the Meson output position in that build. Exit status belongs to the whole RPM `%check` stage.

<a id="on-command"></a>

**ON** · [Configuration](evidence/riscv64-tests-on/configure.log) · [Complete %check output](evidence/riscv64-tests-on/check.log) · Exit 0

```sh
export LLVM_CONFIG=/usr/bin/llvm-config-23
umask 022
cd /home/abuild/rpmbuild/BUILD/mesa-26.3.3-build
cd mesa-26.3.3
/usr/bin/meson test -C riscv64-openruyi-linux -j32 --print-errorlogs
```

<a id="off-command"></a>

**OFF** · [Configuration](evidence/riscv64/configure.log) · [Complete %check output](evidence/riscv64/check.log) · Exit 0

```sh
export LLVM_CONFIG=/usr/bin/llvm-config-23
umask 022
cd /home/abuild/rpmbuild/BUILD/mesa-26.3.3-build
cd mesa-26.3.3
/usr/bin/meson test -C riscv64-openruyi-linux -j32 --print-errorlogs
```

## Individual results

Meson exposed passing subtest counts for `compiler_test` (47), `nil` (1), `nak` (5). The totals above count each parent once. OBS did not print separate child commands, names or exit codes.

<a id="suite-llvmpipe"></a>

### llvmpipe

The arithmetic check passed with the corrected rounding expectations. The log reports one result for lp_test_arit and gives no separate result for each vector width.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `lp_test_arit` | Compare JIT arithmetic with reference values, including fallback rounding. | [OK #100](evidence/riscv64-tests-on/check.log#L116) · 0.61s | — |
| `lp_test_blend` | Compare generated blending operations with reference results. | [OK #107](evidence/riscv64-tests-on/check.log#L123) · 13.48s | — |
| `lp_test_conv` | Check conversions between JIT value types. | [OK #105](evidence/riscv64-tests-on/check.log#L121) · 5.22s | — |
| `lp_test_format` | Check llvmpipe pixel format operations. | [OK #106](evidence/riscv64-tests-on/check.log#L122) · 5.29s | — |
| `lp_test_lerp` | Check linear interpolation produced by the JIT. | [OK #82](evidence/riscv64-tests-on/check.log#L98) · 0.41s | — |
| `lp_test_lookup_multiple` | Look up and call multiple functions from a single JIT module. | [OK #84](evidence/riscv64-tests-on/check.log#L100) · 0.36s | — |
| `lp_test_printf` | Check formatted output from JIT functions. | [OK #83](evidence/riscv64-tests-on/check.log#L99) · 0.38s | — |

<a id="suite-nouveau"></a>

### nouveau

Meson skipped nvk_rs without stating a reason. The other Nouveau entries passed.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `nvk_rs` | Run the NVK Vulkan Rust test target. | [SKIP #79](evidence/riscv64-tests-on/check.log#L95) · 0.02s | — |
| `mme_builder` | Check construction of Nouveau macro engine programs. | [OK #78](evidence/riscv64-tests-on/check.log#L94) · 0.05s | — |
| `nak` | Run the Nouveau shader compiler tests. | [OK #77](evidence/riscv64-tests-on/check.log#L93) · 0.02s · 5 subtests passed | — |
| `nil` | Run the Nouveau image layout tests. | [OK #76](evidence/riscv64-tests-on/check.log#L92) · 0.02s · 1 subtests passed | — |
| `nvk_mme` | Test NVK macro engine programs. | [OK #80](evidence/riscv64-tests-on/check.log#L96) · 0.48s | — |

<a id="suite-compiler-rs"></a>

### compiler+rs

All Rust subtests reported by this invocation passed.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `compiler_test` | Run the Rust compiler library tests. | [OK #34](evidence/riscv64-tests-on/check.log#L50) · 0.13s · 47 subtests passed | — |

<a id="suite-amd"></a>

### amd

The AMD surface, compiler and export checks reported no failures.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `ac_nir_tests` | Check AMD-specific NIR transformations. | [OK #35](evidence/riscv64-tests-on/check.log#L51) · 0.51s | — |
| `ac_surface_modifier_test` | Check AMD surface modifiers. | [OK #72](evidence/riscv64-tests-on/check.log#L88) · 2.22s | — |
| `radv symbols check` | Check the exported symbols of the AMD Vulkan driver. | [OK #50](evidence/riscv64-tests-on/check.log#L66) · 1.39s | — |

<a id="suite-compiler-etnaviv"></a>

### compiler+etnaviv

The uniform buffer lowering check passed.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `lower_ubo` | Check lowering of uniform buffer accesses for Etnaviv. | [OK #93](evidence/riscv64-tests-on/check.log#L109) · 0.22s | — |

<a id="suite-compiler-glcpp"></a>

### compiler+glcpp

The preprocessor passed all four line-ending modes.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `glcpp test (bizarro)` | Check GLSL preprocessing with the specified line endings. | [OK #28](evidence/riscv64-tests-on/check.log#L44) · 1.98s | — |
| `glcpp test (oldmac)` | Check GLSL preprocessing with the specified line endings. | [OK #27](evidence/riscv64-tests-on/check.log#L43) · 1.99s | — |
| `glcpp test (unix)` | Check GLSL preprocessing with the specified line endings. | [OK #29](evidence/riscv64-tests-on/check.log#L45) · 2.04s | — |
| `glcpp test (windows)` | Check GLSL preprocessing with the specified line endings. | [OK #30](evidence/riscv64-tests-on/check.log#L46) · 2.05s | — |

<a id="suite-compiler-glsl"></a>

### compiler+glsl

The GLSL checks reported no unexpected compiler results.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `general_ir_test` | Exercise GLSL intermediate representation operations. | [OK #26](evidence/riscv64-tests-on/check.log#L42) · 0.32s | — |
| `glsl compiler warnings` | Compare compiler diagnostics with expected GLSL warnings. | [OK #31](evidence/riscv64-tests-on/check.log#L47) · 2.61s | — |
| `list_iterators` | Check iteration over compiler lists. | [OK #24](evidence/riscv64-tests-on/check.log#L40) · 0.12s | — |
| `sampler_types_test` | Check GLSL sampler type handling. | [OK #23](evidence/riscv64-tests-on/check.log#L39) · 0.13s | — |

<a id="suite-compiler-nir"></a>

### compiler+nir

The NIR parser and transformation checks completed successfully.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `nir_algebraic_parser` | Check parsing of NIR algebraic optimization rules. | [OK #32](evidence/riscv64-tests-on/check.log#L48) · 3.08s | — |
| `nir_tests` | Exercise NIR transformations and validation. | [OK #33](evidence/riscv64-tests-on/check.log#L49) · 9.68s | — |

<a id="suite-compiler-spirv"></a>

### compiler+spirv

The SPIR-V front end passed its registered checks.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `spirv_tests` | Test the SPIR-V compiler front end. | [OK #22](evidence/riscv64-tests-on/check.log#L38) · 0.21s | — |

<a id="suite-egl"></a>

### egl

The EGL entry points and symbols passed their checks.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `egl-entrypoint-check` | Check EGL entry point declarations. | [OK #101](evidence/riscv64-tests-on/check.log#L117) · 0.87s | — |
| `egl-symbols-check` | Verify the symbols exported by EGL. | [OK #104](evidence/riscv64-tests-on/check.log#L120) · 1.27s | — |

<a id="suite-etnaviv"></a>

### etnaviv

The tested resource layouts matched expectations.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `etnaviv_layout_tests` | Check Etnaviv resource layout calculations. | [OK #36](evidence/riscv64-tests-on/check.log#L52) · 0.48s | — |

<a id="suite-format"></a>

### format

The tested color conversions and format operations matched their references.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `srgb` | Check conversions between linear color and sRGB. | [OK #20](evidence/riscv64-tests-on/check.log#L36) · 0.27s | — |
| `u_format_compatible_test` | Test compatibility between pixel formats. | [OK #21](evidence/riscv64-tests-on/check.log#L37) · 0.24s | — |
| `u_format_test` | Check pixel packing and unpacking. | [OK #25](evidence/riscv64-tests-on/check.log#L41) · 0.27s | — |

<a id="suite-gallium"></a>

### gallium

The shared driver helper checks completed successfully.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `gallium-aux` | Check helpers shared by Gallium drivers. | [OK #81](evidence/riscv64-tests-on/check.log#L97) · 0.47s | — |

<a id="suite-gbm"></a>

### gbm

Both the GBM ABI and exported symbols passed their checks.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `gbm-abi-check` | Check the GBM backend ABI. | [OK #98](evidence/riscv64-tests-on/check.log#L114) · 0.14s | — |
| `gbm-symbols-check` | Verify the symbols exported by GBM. | [OK #103](evidence/riscv64-tests-on/check.log#L119) · 1.27s | — |

<a id="suite-glx"></a>

### glx

The libGL symbol check passed.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `libGL-ABI-check` | Check libGL exports against the expected symbol list. | [OK #102](evidence/riscv64-tests-on/check.log#L118) · 1.21s | — |

<a id="suite-imagination"></a>

### imagination

The PowerVR export check found no mismatch.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `pvr symbols check` | Check the exported symbols of the PowerVR Vulkan driver. | [OK #49](evidence/riscv64-tests-on/check.log#L65) · 1.32s | — |

<a id="suite-intel"></a>

### intel

The two “anv symbols check” entries cover ANV and HasVK. Meson prints the same name for both, so the output numbers distinguish them.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `anv symbols check` | Verify the Vulkan exports of an Intel driver library. | [OK #68](evidence/riscv64-tests-on/check.log#L84) · 1.39s | — |
| `anv symbols check` | Verify the Vulkan exports of an Intel driver library. | [OK #75](evidence/riscv64-tests-on/check.log#L91) · 1.22s | — |
| `anv_slab_bo_test` | Check buffer object slab allocation. | [OK #74](evidence/riscv64-tests-on/check.log#L90) · 0.03s | — |
| `anv_tests` | Exercise Intel ANV Vulkan driver helpers. | [OK #73](evidence/riscv64-tests-on/check.log#L89) · 0.52s | — |
| `genxml sort ../decoder/tests/gentest.xml` | Check the canonical sort order of this hardware XML file. | [OK #60](evidence/riscv64-tests-on/check.log#L76) · 1.56s | [OK #5](evidence/riscv64/check.log#L15) · 1.36s |
| `genxml sort gen110.xml` | Check the canonical sort order of this hardware XML file. | [OK #70](evidence/riscv64-tests-on/check.log#L86) · 1.88s | [OK #18](evidence/riscv64/check.log#L28) · 1.85s |
| `genxml sort gen120.xml` | Check the canonical sort order of this hardware XML file. | [OK #66](evidence/riscv64-tests-on/check.log#L82) · 1.78s | [OK #16](evidence/riscv64/check.log#L26) · 1.76s |
| `genxml sort gen125.xml` | Check the canonical sort order of this hardware XML file. | [OK #67](evidence/riscv64-tests-on/check.log#L83) · 1.76s | [OK #19](evidence/riscv64/check.log#L29) · 1.82s |
| `genxml sort gen125_rt.xml` | Check the canonical sort order of this hardware XML file. | [OK #57](evidence/riscv64-tests-on/check.log#L73) · 1.59s | [OK #7](evidence/riscv64/check.log#L17) · 1.56s |
| `genxml sort gen40.xml` | Check the canonical sort order of this hardware XML file. | [OK #52](evidence/riscv64-tests-on/check.log#L68) · 1.58s | [OK #2](evidence/riscv64/check.log#L12) · 1.53s |
| `genxml sort gen45.xml` | Check the canonical sort order of this hardware XML file. | [OK #53](evidence/riscv64-tests-on/check.log#L69) · 1.62s | [OK #3](evidence/riscv64/check.log#L13) · 1.59s |
| `genxml sort gen50.xml` | Check the canonical sort order of this hardware XML file. | [OK #51](evidence/riscv64-tests-on/check.log#L67) · 1.53s | [OK #4](evidence/riscv64/check.log#L14) · 1.60s |
| `genxml sort gen60.xml` | Check the canonical sort order of this hardware XML file. | [OK #56](evidence/riscv64-tests-on/check.log#L72) · 1.76s | [OK #6](evidence/riscv64/check.log#L16) · 1.63s |
| `genxml sort gen70.xml` | Check the canonical sort order of this hardware XML file. | [OK #65](evidence/riscv64-tests-on/check.log#L81) · 1.85s | [OK #14](evidence/riscv64/check.log#L24) · 1.81s |
| `genxml sort gen75.xml` | Check the canonical sort order of this hardware XML file. | [OK #62](evidence/riscv64-tests-on/check.log#L78) · 1.77s | [OK #9](evidence/riscv64/check.log#L19) · 1.74s |
| `genxml sort gen80.xml` | Check the canonical sort order of this hardware XML file. | [OK #69](evidence/riscv64-tests-on/check.log#L85) · 1.84s | [OK #17](evidence/riscv64/check.log#L27) · 1.82s |
| `genxml sort gen90.xml` | Check the canonical sort order of this hardware XML file. | [OK #71](evidence/riscv64-tests-on/check.log#L87) · 1.96s | [OK #20](evidence/riscv64/check.log#L30) · 1.93s |
| `genxml sort xe2.xml` | Check the canonical sort order of this hardware XML file. | [OK #59](evidence/riscv64-tests-on/check.log#L75) · 1.66s | [OK #15](evidence/riscv64/check.log#L25) · 1.71s |
| `genxml sort xe2_rt.xml` | Check the canonical sort order of this hardware XML file. | [OK #61](evidence/riscv64-tests-on/check.log#L77) · 1.61s | [OK #8](evidence/riscv64/check.log#L18) · 1.56s |
| `genxml sort xe3.xml` | Check the canonical sort order of this hardware XML file. | [OK #63](evidence/riscv64-tests-on/check.log#L79) · 1.66s | [OK #11](evidence/riscv64/check.log#L21) · 1.63s |
| `genxml sort xe3_rt.xml` | Check the canonical sort order of this hardware XML file. | [OK #55](evidence/riscv64-tests-on/check.log#L71) · 1.55s | [OK #10](evidence/riscv64/check.log#L20) · 1.57s |
| `genxml sort xe3p.xml` | Check the canonical sort order of this hardware XML file. | [OK #64](evidence/riscv64-tests-on/check.log#L80) · 1.67s | [OK #13](evidence/riscv64/check.log#L23) · 1.63s |
| `genxml sort xe3p_rt.xml` | Check the canonical sort order of this hardware XML file. | [OK #58](evidence/riscv64-tests-on/check.log#L74) · 1.56s | [OK #12](evidence/riscv64/check.log#L22) · 1.56s |
| `genxml_test` | Check Intel hardware description handling. | [OK #47](evidence/riscv64-tests-on/check.log#L63) · 0.08s | — |
| `intel_compiler_brw_tests` | Exercise the Intel BRW shader compiler. | [OK #45](evidence/riscv64-tests-on/check.log#L61) · 0.12s | — |
| `intel_compiler_elk_tests` | Exercise the Intel ELK shader compiler. | [OK #54](evidence/riscv64-tests-on/check.log#L70) · 1.20s | — |
| `intel_compiler_gen_tests` | Exercise Intel generation-specific compiler routines. | [OK #48](evidence/riscv64-tests-on/check.log#L64) · 0.23s | — |
| `intel_device_info_test` | Verify Intel device information. | [OK #43](evidence/riscv64-tests-on/check.log#L59) · 0.25s | — |
| `isl_aux_info` | Check Intel auxiliary surface state handling. | [OK #40](evidence/riscv64-tests-on/check.log#L56) · 0.11s | — |
| `isl_surf_get_image_offset` | Calculate the offset of an image inside an Intel surface. | [OK #39](evidence/riscv64-tests-on/check.log#L55) · 0.13s | — |
| `isl_surf_get_image_range_B_tile` | Check byte ranges for images in tiled surfaces. | [OK #42](evidence/riscv64-tests-on/check.log#L58) · 0.07s | — |
| `isl_tile_std_y` | Check Intel standard Y tiling. | [OK #41](evidence/riscv64-tests-on/check.log#L57) · 0.10s | — |
| `isl_tilememcpy` | Check copies between tiled and linear memory. | [OK #44](evidence/riscv64-tests-on/check.log#L60) · 0.19s | — |
| `jay_tests` | Exercise the Intel Jay compiler. | [OK #46](evidence/riscv64-tests-on/check.log#L62) · 0.11s | — |

<a id="suite-mda"></a>

### mda

The archive checks completed without error.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `mda_tests` | Test Mesa debug archive, slice and tar handling. | [OK #38](evidence/riscv64-tests-on/check.log#L54) · 0.45s | — |

<a id="suite-mesa"></a>

### mesa

The tested core Mesa state and format operations passed.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `main-test` | Check Mesa enums, formats, extensions and state strings. | [OK #96](evidence/riscv64-tests-on/check.log#L112) · 0.18s | — |

<a id="suite-r600"></a>

### r600

The shader tests found no regression in the cases exercised.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `instr` | Check R600 instruction objects. | [OK #87](evidence/riscv64-tests-on/check.log#L103) · 0.32s | — |
| `instrfromstring` | Parse R600 instructions from text. | [OK #99](evidence/riscv64-tests-on/check.log#L115) · 0.33s | — |
| `liverange` | Check live ranges for R600 register allocation. | [OK #88](evidence/riscv64-tests-on/check.log#L104) · 0.29s | — |
| `optimizer` | Exercise R600 shader optimization passes. | [OK #89](evidence/riscv64-tests-on/check.log#L105) · 0.28s | — |
| `regression` | Run the R600 shader regression cases. | [OK #90](evidence/riscv64-tests-on/check.log#L106) · 0.26s | — |
| `shaderfromstring` | Parse R600 shader text. | [OK #91](evidence/riscv64-tests-on/check.log#L107) · 0.25s | — |
| `split_address_loads` | Check splitting of R600 address loads. | [OK #92](evidence/riscv64-tests-on/check.log#L108) · 0.23s | — |
| `value` | Test R600 shader value handling. | [OK #86](evidence/riscv64-tests-on/check.log#L102) · 0.33s | — |
| `valuefactory` | Check construction of R600 shader values. | [OK #85](evidence/riscv64-tests-on/check.log#L101) · 0.35s | — |

<a id="suite-st-mesa"></a>

### st_mesa

The state tracker format checks found no mismatch.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `st_format_test` | Test state tracker format mapping. | [OK #97](evidence/riscv64-tests-on/check.log#L113) · 0.17s | — |

<a id="suite-ungrouped"></a>

### No suite tag

Meson lists the disassembler without a suite name. Its check passed.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `etnaviv_isa_disasm` | Check Etnaviv instruction disassembly. | [OK #37](evidence/riscv64-tests-on/check.log#L53) · 0.47s | [OK #1](evidence/riscv64/check.log#L11) · 0.33s |

<a id="suite-util"></a>

### util

The configuration, process and data-structure checks reported no failures.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `clear` | Empty a populated hash table. | [OK #6](evidence/riscv64-tests-on/check.log#L22) · 0.43s | — |
| `clone_into` | Copy hash-table entries into another table. | [OK #7](evidence/riscv64-tests-on/check.log#L23) · 0.42s | — |
| `collision` | Look up distinct keys that share a hash. | [OK #8](evidence/riscv64-tests-on/check.log#L24) · 0.40s | — |
| `delete_and_lookup` | Look up keys after deletion. | [OK #9](evidence/riscv64-tests-on/check.log#L25) · 0.39s | — |
| `delete_management` | Check the remaining entries after repeated insertions and removals. | [OK #10](evidence/riscv64-tests-on/check.log#L26) · 0.38s | — |
| `destroy_callback` | Check the callback used when a hash table is destroyed. | [OK #11](evidence/riscv64-tests-on/check.log#L27) · 0.37s | — |
| `drirc xml validation` | Validate the driver configuration XML. | [OK #1](evidence/riscv64-tests-on/check.log#L17) · 0.03s | — |
| `insert_and_lookup` | Retrieve a newly inserted key. | [OK #12](evidence/riscv64-tests-on/check.log#L28) · 0.36s | — |
| `insert_many` | Check hash-table behavior across many insertions. | [OK #13](evidence/riscv64-tests-on/check.log#L29) · 0.35s | — |
| `null_destroy` | Exercise hash-table destruction with a null argument. | [OK #14](evidence/riscv64-tests-on/check.log#L30) · 0.33s | — |
| `process` | Check executable and process identification. | [OK #4](evidence/riscv64-tests-on/check.log#L20) · 0.45s | — |
| `process_with_overrides` | Check process identification when overrides are set. | [OK #5](evidence/riscv64-tests-on/check.log#L21) · 0.44s | — |
| `random_entry` | Check random selection from a hash table. | [OK #15](evidence/riscv64-tests-on/check.log#L31) · 0.32s | — |
| `remove_key` | Remove a hash-table entry by key. | [OK #16](evidence/riscv64-tests-on/check.log#L32) · 0.31s | — |
| `remove_null` | Exercise removal with a null entry. | [OK #17](evidence/riscv64-tests-on/check.log#L33) · 0.30s | — |
| `replacement` | Replace an existing hash-table entry. | [OK #18](evidence/riscv64-tests-on/check.log#L34) · 0.29s | — |
| `util_tests` | Exercise shared Mesa utility functions. | [OK #3](evidence/riscv64-tests-on/check.log#L19) · 4.30s | — |
| `vma_random` | Exercise virtual address allocation and release in random sequences. | [OK #19](evidence/riscv64-tests-on/check.log#L35) · 0.28s | — |
| `xmlconfig` | Check parsing and lookup of driver configuration options. | [OK #2](evidence/riscv64-tests-on/check.log#L18) · 0.02s | — |

<a id="suite-virgl"></a>

### virgl

The staging manager completed its checks without error.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `virgl_staging_mgr` | Test VirGL staging resource management. | [OK #94](evidence/riscv64-tests-on/check.log#L110) · 0.21s | — |

<a id="suite-zink"></a>

### zink

The tested Zink formats passed.

| Meson entry | Purpose | [ON](#on-command) | [OFF](#off-command) |
|---|---|---|---|
| `zink_format_test` | Check Zink graphics format handling. | [OK #95](evidence/riscv64-tests-on/check.log#L111) · 0.20s | — |
