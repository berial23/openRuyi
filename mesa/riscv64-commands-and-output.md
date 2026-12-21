# mesa — riscv64 commands, skipped/failed entries and output

[Return to the reviewer report](README.md#test-results).

## Final result coverage

Every one of the **9 installed entries** is included below. Recorded commands retain their arguments, exits and captured output. Entries not executed retain candidate commands and prerequisites, with an explicit absence of process output.

| Final result | Entries | Recorded process runs / output | Not executed / no process output |
|---|---:|---:|---:|
| Hardware prerequisites missing | 9 | 0 | 9 |

## Skipped, prerequisite-limited and failed entries

9 hardware prerequisites missing.

<details>
<summary>All prerequisite-limited and manual entries — commands, reasons and output status</summary>

### Not executed: missing prerequisites or manual scenarios

Every entry below was **not executed**. Its recorded candidate command (or suite-definition file) and missing prerequisites are retained. **Exit code: not applicable; output: no process output was produced.**

**1 entry — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU. The recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx11_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx11_mi_builder_test</code> |

**1 entry — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU. The recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx125_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx125_mi_builder_test</code> |

**1 entry — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU. The recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx12_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx12_mi_builder_test</code> |

**1 entry — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU. The recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx20_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx20_mi_builder_test</code> |

**1 entry — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU. The recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx30_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx30_mi_builder_test</code> |

**1 entry — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU. The recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx7_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx7_mi_builder_test</code> |

**1 entry — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU. The recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx8_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx8_mi_builder_test</code> |

**1 entry — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU. The recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx9_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx9_mi_builder_test</code> |

**1 entry — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU. The recorded DRM environment has none. Required setup: Intel GPU generation matching intel_hsw_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_hsw_mi_builder_test</code> |

</details>

## Build-time rounding check and skip

<details>
<summary>tests ON — rounding check and skip</summary>

**Recorded build-check invocation:**

```sh
/usr/bin/meson test -C riscv64-openruyi-linux -j6 --print-errorlogs
```

**Recorded Meson output:**

```text
 79/107 nouveau - mesa:nvk_rs                                 SKIP             0.01s
 98/107 llvmpipe - mesa:lp_test_arit                          OK               0.49s
Ok:                106
Fail:              0
Skipped:           1
```

Meson reported the skip without separate case output.

</details>

[Saved scripts and complete original logs](appendix.md).
