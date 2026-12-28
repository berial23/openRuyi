# Mesa 26.3.3 · Enabling `build-tests` adds more tests to `%check`

`%bcond tests 1` enables `-Dbuild-tests=true` by default. Mesa builds additional unit tests and `%check` runs them. The table compares both settings on x86_64 and riscv64. Each row counts Meson test targets, including skips.

## Results

| Arch | `%bcond tests` | `%check` targets | Added | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 20 | – | 20 | 0 | 0 |
| x86_64 | 1 (on) | 109 | 89 | 108 | 1 | 0 |
| riscv64 | 0 (off) | 20 | – | 20 | 0 | 0 |
| riscv64 | 1 (on) | 107 | 87 | 106 | 1 | 0 |

- Enabling `build-tests` added **89 targets on x86_64** (88 passed, 1 skipped) and **87 targets on riscv64** (86 passed, 1 skipped). **No tests failed** on either architecture.
- `lp_test_arit` **passed** on both architectures with Patch7 ([Mesa !46048](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/46048)), which corrects the expected result for fallback rounding.
- `nvk_rs` was the only skip on both architectures. The logs give no explicit reason. Its Rust crate defines no `#[test]` cases in Mesa 26.3.3, consistent with [how Meson 1.12.1 handles an empty Rust test run](https://github.com/mesonbuild/meson/blob/1.12.1/mesonbuild/mtest.py#L1110-L1151).
- The two extra targets on x86_64, `ac_surface_meta_address_test` and `hasvk_tests`, both passed. Mesa does not register them on riscv64.

## How this was measured

- **Revision** · [openRuyi-Project/openRuyi#2100](https://github.com/openRuyi-Project/openRuyi/pull/2100), commit `1acd719f`
- **Build** · All four runs used `rpmbuild -ba` with `bcond_override_default_tests` set to `0` (off) or `1` (on).
- **`%check`** · `meson test -C <builddir> -jN --print-errorlogs` ran with `-j4` on x86_64 with tests enabled and `-j32` in the other three runs.
- **`%check` logs** · [x86_64](logs/x86_64.txt) · [riscv64](logs/riscv64.txt) · Each log contains both settings.

## Targets added by `build-tests`

<details>
<summary>Per-suite breakdown (86 targets passed on both architectures)</summary>

Meson lists `anv symbols check` twice, once for ANV and once for HasVK.

| Suite | Targets | Test targets |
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

</details>
