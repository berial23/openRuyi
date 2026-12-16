# mesa — x86_64 commands, skipped/failed entries and output

[Return to the reviewer report](README.md#test-results).

## Final result coverage

Every one of the **9 installed entries** is included below. Recorded commands retain their arguments, exits and captured output. Entries not executed retain candidate commands and prerequisites, with an explicit absence of process output.

| Final result | Entries | Recorded process runs / output | Not executed / no process output |
|---|---:|---:|---:|
| Hardware prerequisites missing | 9 | 0 | 9 |

<details>
<summary>Recorded test environment</summary>

| Environment | Recorded value |
|---|---|
| Architecture | x86_64 |
| Test container | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) |
| Platform | VMware20,1 |
| Kernel | 7.3.6-200.fc44.x86_64 |
| Podman | 5.8.9 |
| Firmware | VMW201.00V.21805430.B64.2305221830 |

</details>

The optional installed test payload was checked. Entries whose prerequisites were unavailable are retained below with candidate commands and an explicit absence of process output.

## Skipped, prerequisite-limited and failed entries

9 hardware prerequisites missing.

<details>
<summary>All prerequisite-limited and manual entries — commands, reasons and output status</summary>

### Not executed: missing prerequisites or manual scenarios

Every entry below was **not executed**. Its recorded candidate command (or suite-definition file) and missing prerequisites are retained. **Exit code: not applicable; output: no process output was produced.**

**1 entries — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx11_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx11_mi_builder_test</code> |

**1 entries — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx125_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx125_mi_builder_test</code> |

**1 entries — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx12_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx12_mi_builder_test</code> |

**1 entries — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx20_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx20_mi_builder_test</code> |

**1 entries — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx30_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx30_mi_builder_test</code> |

**1 entries — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx7_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx7_mi_builder_test</code> |

**1 entries — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx8_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx8_mi_builder_test</code> |

**1 entries — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx9_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_gfx9_mi_builder_test</code> |

**1 entries — Hardware prerequisites missing:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_hsw_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/intel_hsw_mi_builder_test</code> |

</details>

## Build-time skipped and failed checks

<details>
<summary>tests ON — build-time skipped/failed checks</summary>

**Recorded build-check invocation:**

```sh
/usr/bin/meson test -C x86_64-openruyi-linux -j2 --print-errorlogs
```

**Recorded skipped/failed case output:**

```text
 81/109 nouveau - mesa:nvk_rs                                 SKIP             0.02s
```

These are the preserved build-runner records. A separate per-case command/stdout was not retained for these build-time skips; no per-case invocation or output is reconstructed.

</details>

[Saved scripts and complete original logs](appendix.md).
