# Mesa 26.3.3 · Additional tests in `%check`

| Architecture | Targets (off → on) | Added | Passed | Failed | Skipped |
|---|---:|---:|---:|---:|---:|
| x86_64 | 20 → 109 | 89 | 88 | 0 | 1 |
| riscv64 | 20 → 107 | 87 | 86 | 0 | 1 |

On both architectures, **`lp_test_arit` passed** and `nvk_rs` was the only skipped target.

`ac_surface_meta_address_test` and `hasvk_tests` passed on x86_64. Mesa does not register them on riscv64.

## Passed on both architectures (86 targets)

| Suite | Passed | Test targets |
|---|---:|---|
| `llvmpipe` | 7 | `lp_test_arit`, `lp_test_blend`, `lp_test_conv`, `lp_test_format`, `lp_test_lerp`, `lp_test_lookup_multiple`, `lp_test_printf` |
| `amd` | 3 | `ac_nir_tests`, `ac_surface_modifier_test`, `radv symbols check` |
| `compiler+etnaviv` | 1 | `lower_ubo` |
| `compiler+glcpp` | 4 | `glcpp test (bizarro)`, `glcpp test (oldmac)`, `glcpp test (unix)`, `glcpp test (windows)` |
| `compiler+glsl` | 4 | `general_ir_test`, `glsl compiler warnings`, `list_iterators`, `sampler_types_test` |
| `compiler+nir` | 2 | `nir_algebraic_parser`, `nir_tests` |
| `compiler+rs` | 1 | `compiler_test` |
| `compiler+spirv` | 1 | `spirv_tests` |
| `egl` | 2 | `egl-entrypoint-check`, `egl-symbols-check` |
| `etnaviv` | 1 | `etnaviv_layout_tests` |
| `format` | 3 | `srgb`, `u_format_compatible_test`, `u_format_test` |
| `gallium` | 1 | `gallium-aux` |
| `gbm` | 2 | `gbm-abi-check`, `gbm-symbols-check` |
| `glx` | 1 | `libGL-ABI-check` |
| `imagination` | 1 | `pvr symbols check` |
| `intel` | 15 | `anv symbols check` ×2, `anv_slab_bo_test`, `anv_tests`, `genxml_test`, `intel_compiler_brw_tests`, `intel_compiler_elk_tests`, `intel_compiler_gen_tests`, `intel_device_info_test`, `isl_aux_info`, `isl_surf_get_image_offset`, `isl_surf_get_image_range_B_tile`, `isl_tile_std_y`, `isl_tilememcpy`, `jay_tests` |
| `mda` | 1 | `mda_tests` |
| `mesa` | 1 | `main-test` |
| `nouveau` | 4 | `mme_builder`, `nak`, `nil`, `nvk_mme` |
| `r600` | 9 | `instr`, `instrfromstring`, `liverange`, `optimizer`, `regression`, `shaderfromstring`, `split_address_loads`, `value`, `valuefactory` |
| `st_mesa` | 1 | `st_format_test` |
| `util` | 19 | `clear`, `clone_into`, `collision`, `delete_and_lookup`, `delete_management`, `destroy_callback`, `drirc xml validation`, `insert_and_lookup`, `insert_many`, `null_destroy`, `process`, `process_with_overrides`, `random_entry`, `remove_key`, `remove_null`, `replacement`, `util_tests`, `vma_random`, `xmlconfig` |
| `virgl` | 1 | `virgl_staging_mgr` |
| `zink` | 1 | `zink_format_test` |
