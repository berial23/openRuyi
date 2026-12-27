# llama-cpp · x86_64

**CPU and ROCm, each · 51 entries (46 passed, 4 failed, 1 limited) · 1,232 cases (1,215 passed, 4 failed, 13 skipped)**

*Scope · Proposed changes outside the current PR.*

Four cases used paths under the OBS build directory. Graph export and BPE also failed. Fusion needs a reference result for the device. GPU execution was not verified.

<a id="x86_64-off"></a>

<a id="x86_64-on"></a>

# CPU Tests ON

<a id="on-1"></a>

## 1. test-alloc · PASS

Allocate model buffers.

```sh
/usr/bin/test-alloc
```

<details>
<summary>Command output · exit 0</summary>

```text
test_max_size_too_many_tensors PASSED
test_max_size_tensor_too_large PASSED
test_tensor_larger_than_max_size PASSED
test_not_enough_chunks PASSED
test_fill_leftover_space PASSED
test_view_inplace PASSED
test_reuse_and_free PASSED
test_merge_free_block(32) PASSED
test_merge_free_block(SIZE_MAX) PASSED
test_prefer_already_allocated_memory PASSED
test_multiple_buffer_types PASSED
test_buffer_size_zero PASSED
test_reallocation PASSED
test_graph_optimize_alloc_dep PASSED
test_graph_optimize_scratch PASSED
test_sched_grow_graph_size PASSED
test_sched_share_buffers PASSED
test_sched_share_buffers_reset PASSED
test_sched_share_buffers_grow_fail ggml_gallocr_reserve_n_impl: failed to allocate dummy_buffer_type buffer of size 256
ggml_gallocr_reserve_n_impl: failed to allocate dummy_buffer_type buffer of size 256
ggml_backend_sched_alloc_splits: failed to reserve graph buffers
PASSED
test_buft_alloc_buffer_n_single_buffer PASSED
test_buft_alloc_buffer_n_multi_buffer PASSED
test_buft_alloc_buffer_n_zero_size PASSED
test_buft_alloc_buffer_n_already_allocated PASSED
test_buft_alloc_buffer_n_views PASSED
test_alloc_ctx_tensors_from_buft_size_matches PASSED
test_buft_alloc_buffer_n_custom_override PASSED
test_buft_get_alloc_size_n_single_buffer PASSED
test_buft_get_alloc_size_n_multi_buffer PASSED
test_buft_get_alloc_size_n_single_tensor_exceeds_max PASSED
test_buft_get_alloc_size_n_zero_size PASSED
test_buft_get_alloc_size_n_already_allocated PASSED
test_buft_get_alloc_size_n_views PASSED
test_buft_get_alloc_size_n_n_tensors_zero PASSED
test_buft_get_alloc_size_n_alignment PASSED
test_buft_get_alloc_size_n_custom_override PASSED
test_buft_get_alloc_size_n_custom_override_ctx_size PASSED
test_buft_get_alloc_size_n_does_not_allocate PASSED
test_view_init_after_max_size_split PASSED
```

</details>

<a id="on-2"></a>

## 2. test-arg-parser · PASS

Parse command-line options.

```sh
/usr/bin/test-arg-parser
```

<details>
<summary>Command output · exit 0</summary>

```text
error while handling argument "-m": expected value for argument

usage:
-m,    --model FNAME                    model path to load
                                        (env: LLAMA_ARG_MODEL)


to show complete usage, run with -h
error while handling argument "-ngl": stoi

usage:
-ngl,  --gpu-layers, --n-gpu-layers N   max. number of layers to store in VRAM, either an exact number,
                                        'auto', or 'all' (default: auto)
                                        (env: LLAMA_ARG_N_GPU_LAYERS)


to show complete usage, run with -h
error while handling argument "-sm": invalid value

usage:
-sm,   --split-mode {none,layer,row,tensor}
                                        how to split the model across multiple GPUs, one of:
                                        - none: use one GPU only
                                        - layer (default): split layers and KV across GPUs (pipelined)
                                        - row: split weight across GPUs by rows (parallelized)
                                        - tensor: split weights and KV across GPUs (parallelized,
                                        EXPERIMENTAL)
                                        (env: LLAMA_ARG_SPLIT_MODE)


to show complete usage, run with -h
error while handling argument "--repeat-last-n": error: invalid repeat-last-n = -1


usage:
--repeat-last-n N                       last n tokens to consider for penalize (default: 64, 0 = disabled)


to show complete usage, run with -h
error while handling argument "--dry-penalty-last-n": error: invalid dry-penalty-last-n = -1


usage:
--dry-penalty-last-n N                  set DRY penalty for the last n tokens (default: 64, 0 = disable)


to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0


usage:
--repeat-penalty N                      penalize repeat sequence of tokens (default: 1.00, 1.0 = disabled)
                                        (env: LLAMA_ARG_REPEAT_PENALTY)


to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0


usage:
--repeat-penalty N                      penalize repeat sequence of tokens (default: 1.00, 1.0 = disabled)
                                        (env: LLAMA_ARG_REPEAT_PENALTY)


to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0


usage:
--repeat-penalty N                      penalize repeat sequence of tokens (default: 1.00, 1.0 = disabled)
                                        (env: LLAMA_ARG_REPEAT_PENALTY)


to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0


usage:
--repeat-penalty N                      penalize repeat sequence of tokens (default: 1.00, 1.0 = disabled)
                                        (env: LLAMA_ARG_REPEAT_PENALTY)


to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0


usage:
--repeat-penalty N                      penalize repeat sequence of tokens (default: 1.00, 1.0 = disabled)
                                        (env: LLAMA_ARG_REPEAT_PENALTY)


to show complete usage, run with -h
error while handling argument "--frequency-penalty": error: frequency-penalty must be finite


usage:
--frequency-penalty N                   repeat alpha frequency penalty (default: 0.00, 0.0 = disabled)
                                        (env: LLAMA_ARG_FREQUENCY_PENALTY)


to show complete usage, run with -h
error while handling argument "--frequency-penalty": error: frequency-penalty must be finite


usage:
--frequency-penalty N                   repeat alpha frequency penalty (default: 0.00, 0.0 = disabled)
                                        (env: LLAMA_ARG_FREQUENCY_PENALTY)


to show complete usage, run with -h
error while handling argument "--frequency-penalty": error: frequency-penalty must be finite


usage:
--frequency-penalty N                   repeat alpha frequency penalty (default: 0.00, 0.0 = disabled)
                                        (env: LLAMA_ARG_FREQUENCY_PENALTY)


to show complete usage, run with -h
error while handling argument "--presence-penalty": error: presence-penalty must be finite


usage:
--presence-penalty N                    repeat alpha presence penalty (default: 0.00, 0.0 = disabled)
                                        (env: LLAMA_ARG_PRESENCE_PENALTY)


to show complete usage, run with -h
error while handling argument "--presence-penalty": error: presence-penalty must be finite


usage:
--presence-penalty N                    repeat alpha presence penalty (default: 0.00, 0.0 = disabled)
                                        (env: LLAMA_ARG_PRESENCE_PENALTY)


to show complete usage, run with -h
error while handling argument "--presence-penalty": error: presence-penalty must be finite


usage:
--presence-penalty N                    repeat alpha presence penalty (default: 0.00, 0.0 = disabled)
                                        (env: LLAMA_ARG_PRESENCE_PENALTY)


to show complete usage, run with -h
error: invalid argument: --draft
error while handling argument "-lm": invalid value

usage:
-lm,   --load-mode MODE                 model loading mode (default: auto)
                                        - auto: mmap, unless a device does not support it
                                        - none: no special loading mode
                                        - mmap: memory-map model (if mmap disabled, slower load but may reduce
                                        pageouts if not using mlock)
                                        - mlock: force system to keep model in RAM rather than swapping or
                                        compressing
                                        - mmap+mlock: mmap + force system to keep model in RAM rather than
                                        swapping or compressing
                                        - dio: use DirectIO if available
                                        
                                        (env: LLAMA_ARG_LOAD_MODE)


to show complete usage, run with -h
error: --ignore-eos is not supported with --grammar or --json-schema

DEPRECATED: argument '--shard' specified multiple times, use comma-separated values instead (only last value will be used)
DEPRECATED: argument '--shard' specified multiple times, use comma-separated values instead (only last value will be used)
DEPRECATED: argument '--shard' specified multiple times, use comma-separated values instead (only last value will be used)
DEPRECATED: argument '--shard' specified multiple times, use comma-separated values instead (only last value will be used)
error while handling argument "--spec-synth-len": invalid value

usage:
--spec-synth-len L                      target mean synthetic acceptance length, including the target token
                                        (benchmarking only)
                                        (env: LLAMA_ARG_SPEC_SYNTH_LEN)


to show complete usage, run with -h
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
warning: llama.cpp was compiled without support for GPU offload. Setting a tensor split has no effect.
error while handling argument "-ts": got 17 input configs, but system only has 16 devices

usage:
-ts,   --tensor-split N0,N1,N2,...      fraction of the model to offload to each GPU, comma-separated list of
                                        proportions, e.g. 3,1
                                        (env: LLAMA_ARG_TENSOR_SPLIT)


to show complete usage, run with -h
error while handling argument "-fitt": got 17 input configs, but system only has 16 devices

usage:
-fitt, --fit-target MiB0,MiB1,MiB2,...
                                        target margin per device for --fit, comma-separated list of values,
                                        single value is broadcast across all devices, default: 1
                                        (env: LLAMA_ARG_FIT_TARGET)


to show complete usage, run with -h
error while handling environment variable "LLAMA_ARG_THREADS": stoi


error while handling environment variable "LLAMA_ARG_LOAD_MODE": invalid value


warn: LLAMA_ARG_MODEL environment variable is set, but will be overwritten by command line argument -m
test-arg-parser: make sure there is no duplicated arguments in any examples

test-arg-parser: test invalid usage

test-arg-parser: test valid usage

test-arg-parser: test environment variables (valid + invalid usages)

test-arg-parser: test negated environment variables

test-arg-parser: test environment variables being overwritten

test-arg-parser: test download functions

test-arg-parser: test good URL

test-arg-parser: test bad URL

test-arg-parser: test max size error
  expected error: error: cannot make GET request

test-arg-parser: all tests OK

```

</details>

<a id="on-3"></a>

## 3. test-autorelease · PASS

Check automatic resource release.

```sh
/usr/bin/test-autorelease
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/x86_64-on-3.log.gz)

```text
\x1b[33mWARNING: No model file provided. Skipping this test. Set LLAMACPP_TEST_MODELFILE=<gguf_model_path> to silence this warning and run this test.
\x1b[0m
```

</details>

<a id="on-4"></a>

## 4. test-backend-allreduce · PASS

Reduce data across backends.

```sh
/usr/bin/test-backend-allreduce
```

<details>
<summary>Command output · exit 0</summary>

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
Devices:
Need at least 2 devices for AllReduce, nothing to test
```

</details>

<a id="on-5"></a>

## 5. test-backend-ops · PASS

Execute backend operations.

```sh
/usr/bin/test-backend-ops
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/x86_64-on-5.log.gz)

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
Testing 1 devices

Backend 1/1: CPU
  Skipping CPU backend
1/1 backends passed
\x1b[1;32mOK\x1b[0m
```

</details>

<a id="on-6"></a>

## 6. test-backend-sampler · PASS

Sample through the backend.

```sh
/usr/bin/test-backend-sampler
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/x86_64-on-6.log.gz)

```text
\x1b[33mWARNING: No model file provided. Skipping this test. Set LLAMACPP_TEST_MODELFILE=<gguf_model_path> to silence this warning and run this test.
\x1b[0m
```

</details>

<a id="on-7"></a>

## 7. test-backend-sched · PASS

Schedule backend operations.

```sh
/usr/bin/test-backend-sched
```

<details>
<summary>Command output · exit 0</summary>

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
no non-CPU backend found, skipping
```

</details>

<a id="on-8"></a>

## 8. test-backend-tensor · PASS

Manipulate backend tensors.

```sh
/usr/bin/test-backend-tensor
```

<details>
<summary>Command output · exit 0</summary>

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
CPU PASSED
1/1 backends passed
MOCK PASSED
```

</details>

<a id="on-9"></a>

## 9. test-batch-alloc · 62 passed

Allocate batches.

```sh
/usr/bin/test-batch-alloc
```

<details>
<summary>Command output · exit 0</summary>

```text
init
  rejects_n_seq_max_too_large
  rejects_n_seq_max_too_large (1 assertion(s))                                  [PASS]
  rejects_invalid_token
  rejects_invalid_token (3 assertion(s))                                        [PASS]
  rejects_invalid_seq_id
  rejects_invalid_seq_id (4 assertion(s))                                       [PASS]
  copies_pos_seq_output
  copies_pos_seq_output (26 assertion(s))                                       [PASS]
  output_all
  output_all (2 assertion(s))                                                   [PASS]
  explicit_logits
  explicit_logits (9 assertion(s))                                              [PASS]
  pos_after_memory
  pos_after_memory (3 assertion(s))                                             [PASS]
  pos_continuity_with_memory
  pos_continuity_with_memory (3 assertion(s))                                   [PASS]
  rejects_non_continuous_positions
  rejects_non_continuous_positions (1 assertion(s))                             [PASS]
  rejects_decreasing_positions
  rejects_decreasing_positions (1 assertion(s))                                 [PASS]
  allows_equal_positions_in_seq
  allows_equal_positions_in_seq (1 assertion(s))                                [PASS]
  rejects_coupled_diverged_seqs
  rejects_coupled_diverged_seqs (2 assertion(s))                                [PASS]
init (56 assertion(s))                                                          [PASS]
content_types
  token_and_embd_together
  token_and_embd_together (10 assertion(s))                                     [PASS]
  rejects_mixed_content_types
  rejects_mixed_content_types (1 assertion(s))                                  [PASS]
  rejects_neither_token_nor_embd
  rejects_neither_token_nor_embd (1 assertion(s))                               [PASS]
  rejects_embd_size_mismatch
  rejects_embd_size_mismatch (5 assertion(s))                                   [PASS]
  rejects_double_embd
  rejects_double_embd (1 assertion(s))                                          [PASS]
  encoder_width
  encoder_width (5 assertion(s))                                                [PASS]
  rejects_mixing_widths
  rejects_mixing_widths (1 assertion(s))                                        [PASS]
content_types (24 assertion(s))                                                 [PASS]
mixed
  rejected_unless_allowed
  rejected_unless_allowed (2 assertion(s))                                      [PASS]
  layout_and_split
  layout_and_split (31 assertion(s))                                            [PASS]
  rejects_entry_with_both
  rejects_entry_with_both (2 assertion(s))                                      [PASS]
  mrope_pos_expanded
  mrope_pos_expanded (9 assertion(s))                                           [PASS]
  mrope_rule_follows_first_entry
  mrope_rule_follows_first_entry (2 assertion(s))                               [PASS]
mixed (46 assertion(s))                                                         [PASS]
compat
  token_batch_explicit_fields
  token_batch_explicit_fields (27 assertion(s))                                 [PASS]
  defaults_for_null_fields
  defaults_for_null_fields (14 assertion(s))                                    [PASS]
  auto_pos_starts_at_zero_without_memory
  auto_pos_starts_at_zero_without_memory (2 assertion(s))                       [PASS]
  auto_pos_is_tracked_per_seq
  auto_pos_is_tracked_per_seq (4 assertion(s))                                  [PASS]
  embd_batch_with_mrope_positions
  embd_batch_with_mrope_positions (27 assertion(s))                             [PASS]
  token_and_embd_both_set
  token_and_embd_both_set (9 assertion(s))                                      [PASS]
  embd_row_width_override
  embd_row_width_override (6 assertion(s))                                      [PASS]
compat (89 assertion(s))                                                        [PASS]
split
  split_simple_chunks
  split_simple_chunks (26 assertion(s))                                         [PASS]
  split_reset_allows_resplit
  split_reset_allows_resplit (4 assertion(s))                                   [PASS]
  split_equal_unequal_lengths
  split_equal_unequal_lengths (20 assertion(s))                                 [PASS]
  split_equal_coupled
  split_equal_coupled (8 assertion(s))                                          [PASS]
  split_seq_per_sequence
  split_seq_per_sequence (15 assertion(s))                                      [PASS]
  ubatch_reserve
  ubatch_reserve (9 assertion(s))                                               [PASS]
split (82 assertion(s))                                                         [PASS]
spans
  spans_types_and_ranges
  spans_types_and_ranges (26 assertion(s))                                      [PASS]
  no_span
  no_span (4 assertion(s))                                                      [PASS]
  rejects_span_in_two_runs
  rejects_span_in_two_runs (1 assertion(s))                                     [PASS]
  rejects_span_over_two_sequences
  rejects_span_over_two_sequences (1 assertion(s))                              [PASS]
  rejects_invalid_args
  rejects_invalid_args (5 assertion(s))                                         [PASS]
spans (37 assertion(s))                                                         [PASS]
keep_tail
  noop_when_seqs_complete
  noop_when_seqs_complete (5 assertion(s))                                      [PASS]
  defers_seq_with_short_remainder
  defers_seq_with_short_remainder (13 assertion(s))                             [PASS]
  completes_first_seq_when_all_violate
  completes_first_seq_when_all_violate (12 assertion(s))                        [PASS]
  truncates_to_preserve_tail
  truncates_to_preserve_tail (10 assertion(s))                                  [PASS]
  keeps_full_ubatch_with_sufficient_remainder
  keeps_full_ubatch_with_sufficient_remainder (6 assertion(s))                  [PASS]
  multi_seq_prefix_kept
  multi_seq_prefix_kept (8 assertion(s))                                        [PASS]
keep_tail (54 assertion(s))                                                     [PASS]
mrope
  pos_layout_and_split
  pos_layout_and_split (12 assertion(s))                                        [PASS]
  pos_jump_allowed
  pos_jump_allowed (3 assertion(s))                                             [PASS]
mrope (15 assertion(s))                                                         [PASS]
mtp_embd_width
  mtp_keeps_n_embd_inp_and_takes_state_at_n_embd_out
  mtp_keeps_n_embd_inp_and_takes_state_at_n_embd_out (4 assertion(s))           [PASS]
  mtp_state_falls_back_to_n_embd_when_no_override
  mtp_state_falls_back_to_n_embd_when_no_override (2 assertion(s))              [PASS]
  dflash_uses_n_embd_inp_enc
  dflash_uses_n_embd_inp_enc (3 assertion(s))                                   [PASS]
mtp_embd_width (9 assertion(s))                                                 [PASS]

tests      : 62
assertions : 412
failures   : 0
exceptions : 0
skipped    : 0
```

</details>

| Case | Result |
|---|---|
| `rejects_n_seq_max_too_large (1 assertion(s))` | PASS |
| `rejects_invalid_token (3 assertion(s))` | PASS |
| `rejects_invalid_seq_id (4 assertion(s))` | PASS |
| `copies_pos_seq_output (26 assertion(s))` | PASS |
| `output_all (2 assertion(s))` | PASS |
| `explicit_logits (9 assertion(s))` | PASS |
| `pos_after_memory (3 assertion(s))` | PASS |
| `pos_continuity_with_memory (3 assertion(s))` | PASS |
| `rejects_non_continuous_positions (1 assertion(s))` | PASS |
| `rejects_decreasing_positions (1 assertion(s))` | PASS |
| `allows_equal_positions_in_seq (1 assertion(s))` | PASS |
| `rejects_coupled_diverged_seqs (2 assertion(s))` | PASS |
| `init (56 assertion(s))` | PASS |
| `token_and_embd_together (10 assertion(s))` | PASS |
| `rejects_mixed_content_types (1 assertion(s))` | PASS |
| `rejects_neither_token_nor_embd (1 assertion(s))` | PASS |
| `rejects_embd_size_mismatch (5 assertion(s))` | PASS |
| `rejects_double_embd (1 assertion(s))` | PASS |
| `encoder_width (5 assertion(s))` | PASS |
| `rejects_mixing_widths (1 assertion(s))` | PASS |
| `content_types (24 assertion(s))` | PASS |
| `rejected_unless_allowed (2 assertion(s))` | PASS |
| `layout_and_split (31 assertion(s))` | PASS |
| `rejects_entry_with_both (2 assertion(s))` | PASS |
| `mrope_pos_expanded (9 assertion(s))` | PASS |
| `mrope_rule_follows_first_entry (2 assertion(s))` | PASS |
| `mixed (46 assertion(s))` | PASS |
| `token_batch_explicit_fields (27 assertion(s))` | PASS |
| `defaults_for_null_fields (14 assertion(s))` | PASS |
| `auto_pos_starts_at_zero_without_memory (2 assertion(s))` | PASS |
| `auto_pos_is_tracked_per_seq (4 assertion(s))` | PASS |
| `embd_batch_with_mrope_positions (27 assertion(s))` | PASS |
| `token_and_embd_both_set (9 assertion(s))` | PASS |
| `embd_row_width_override (6 assertion(s))` | PASS |
| `compat (89 assertion(s))` | PASS |
| `split_simple_chunks (26 assertion(s))` | PASS |
| `split_reset_allows_resplit (4 assertion(s))` | PASS |
| `split_equal_unequal_lengths (20 assertion(s))` | PASS |
| `split_equal_coupled (8 assertion(s))` | PASS |
| `split_seq_per_sequence (15 assertion(s))` | PASS |
| `ubatch_reserve (9 assertion(s))` | PASS |
| `split (82 assertion(s))` | PASS |
| `spans_types_and_ranges (26 assertion(s))` | PASS |
| `no_span (4 assertion(s))` | PASS |
| `rejects_span_in_two_runs (1 assertion(s))` | PASS |
| `rejects_span_over_two_sequences (1 assertion(s))` | PASS |
| `rejects_invalid_args (5 assertion(s))` | PASS |
| `spans (37 assertion(s))` | PASS |
| `noop_when_seqs_complete (5 assertion(s))` | PASS |
| `defers_seq_with_short_remainder (13 assertion(s))` | PASS |
| `completes_first_seq_when_all_violate (12 assertion(s))` | PASS |
| `truncates_to_preserve_tail (10 assertion(s))` | PASS |
| `keeps_full_ubatch_with_sufficient_remainder (6 assertion(s))` | PASS |
| `multi_seq_prefix_kept (8 assertion(s))` | PASS |
| `keep_tail (54 assertion(s))` | PASS |
| `pos_layout_and_split (12 assertion(s))` | PASS |
| `pos_jump_allowed (3 assertion(s))` | PASS |
| `mrope (15 assertion(s))` | PASS |
| `mtp_keeps_n_embd_inp_and_takes_state_at_n_embd_out (4 assertion(s))` | PASS |
| `mtp_state_falls_back_to_n_embd_when_no_override (2 assertion(s))` | PASS |
| `dflash_uses_n_embd_inp_enc (3 assertion(s))` | PASS |
| `mtp_embd_width (9 assertion(s))` | PASS |

<a id="on-10"></a>

## 10. test-chat · PASS

[Command, output and results](details/x86_64-on-10.md)

<a id="on-11"></a>

## 11. test-chat-analysis · PASS

Analyze chat templates.

```sh
/usr/bin/test-chat-analysis
```

<details>
<summary>Command output · exit 0 · excerpt · escaped or normalized</summary>

[Full output (.gz)](output/x86_64-on-11.log.gz)

```text

\x1b[1m\x1b[38;5;126m================================================================================
                      TEMPLATE ANALYSIS TOOL
================================================================================
\x1b[0mAnalyzing \x1b[1m\x1b[38;5;81m37\x1b[0m template(s)

\x1b[1m\x1b[38;5;126m================================================================================
                    ANALYZING TEMPLATE: models/templates/Apertus-8B-Instruct.jinja
================================================================================
\x1b[0m\x1b[1m\x1b[38;5;126m=== Starting differential analysis ===
\x1b[0m\x1b[1m\x1b[38;5;214mPhase 1: Reasoning analysis
\x1b[0m\x1b[1m\x1b[38;5;214mPhase 2: Content analysis
\x1b[0m\x1b[1m\x1b[38;5;214mPhase 3: Tool call analysis
\x1b[0m
--- Reasoning & Content Structure ---
user_msg_start: <|user_start|>
assistant_msg_start: <|assistant_start|>
reasoning_mode: NONE
reasoning_start: ''
reasoning_end: ''
content_mode: PLAIN
content_start: ''
content_end: ''

--- Tool Call Structure ---
tool_mode: JSON_NATIVE
supports_tools: true
supports_parallel_calls: true
tool_section_start: '<|tools_prefix|>'
tool_section_end: '<|tools_suffix|>'
per_call_start: ''
per_call_end: ''
func_name_prefix: ''
func_name_suffix: ''
func_args_separator: ''
func_close: ''
call_id_prefix: ''
call_id_suffix: ''
call_id_pos: 'NONE'
args_start: ''
args_end: ''
arg_name_prefix: ''
arg_name_suffix: ''
arg_value_prefix: ''
arg_value_suffix: ''
name_field: ''
args_field: ''
id_field: ''
gen_id_field: ''
parameter_order: ''
\x1b[1m\x1b[38;5;126m=== Differential analysis complete ===
\x1b[0m
\x1b[1m\x1b[38;5;81m=== Template Capabilities (from jinja::caps) ===\x1b[0m
\x1b[1m\x1b[38;5;12msupports_tools:\x1b[0m true
\x1b[1m\x1b[38;5;12msupports_tool_calls:\x1b[0m true
\x1b[1m\x1b[38;5;12msupports_system_role:\x1b[0m true
\x1b[1m\x1b[38;5;12msupports_parallel_tool_calls:\x1b[0m true
\x1b[1m\x1b[38;5;12msupports_typed_content:\x1b[0m false
\x1b[1m\x1b[38;5;12msupports_string_content:\x1b[0m true

\x1b[1m\x1b[38;5;81m=== Diff: With vs Without Tools (single user message) ===\x1b[0m
\x1b[1m\x1b[38;5;176mCommon Prefix:\x1b[0m '<|system_start|>You are Apertus, a helpful assistant created by the SwissAI initiative.
Knowledge cutoff: 2024-04
Current date: 2026-12-26<|system_end|><|developer_start|>Deliberation: enabled
Tool Capabilities:'
\x1b[1m\x1b[38;5;61mCommon Suffix:\x1b[0m '<|developer_end|><|user_start|>Hello, please help me.<|user_end|>'
\x1b[1m\x1b[38;5;83mLeft (difference):\x1b[0m ' disabled'
\x1b[1m\x1b[38;5;209mRight (difference):\x1b[0m '
// A test function for debugging
type test_function_name = (_: {
// First parameter
param1: string,
// Second parameter
param2: string
}) => any;'

\x1b[1m\x1b[38;5;81m=== Diff: With vs Without add_generation_prompt (single user message) ===\x1b[0m
\x1b[1m\x1b[38;5;176mCommon Prefix:\x1b[0m '<|system_start|>You are Apertus, a helpful assistant created by the SwissAI initiative.
Knowledge cutoff: 2024-04
Current date: 2026-12-26<|system_end|><|developer_start|>Deliberation: enabled
Tool Capabilities: disabled<|developer_end|><|user_start|>Hello, please help me.<|user_end|>'
\x1b[1m\x1b[38;5;61mCommon Suffix:\x1b[0m ''
\x1b[1m\x1b[38;5;83mLeft (difference):\x1b[0m ''
\x1b[1m\x1b[38;5;209mRight (difference):\x1b[0m '<|assistant_start|>'

\x1b[1m\x1b[38;5;81m=== Diff: With vs Without reasoning_content (user, assistant) ===\x1b[0m
\x1b[1m\x1b[38;5;176mCommon Prefix:\x1b[0m '<|system_start|>You are Apertus, a helpful assistant created by the SwissAI initiative.
Knowledge cutoff: 2024-04

[... output omitted ...]

</PULL_REQUESTS>

<PROBLEM_SOLVING_WORKFLOW>
1. EXPLORATION: Thoroughly explore relevant files and understand the context before proposing solutions
2. ANALYSIS: Consider multiple approaches and select the most promising one
3. TESTING:
   * For bug fixes: Create tests to verify issues before implementing fixes
   * For new features: Consider test-driven development when appropriate
   * If the repository lacks testing infrastructure and implementing tests would require extensive setup, consult with the user before investing time in building testing infrastructure
   * If the environment is not set up to run tests, consult with the user first before investing time to install all dependencies
4. IMPLEMENTATION: Make focused, minimal changes to address the problem
5. VERIFICATION: If the environment is set up to run tests, test your implementation thoroughly, including edge cases. If the environment is not set up to run tests, consult with the user first before investing time to run tests.
</PROBLEM_SOLVING_WORKFLOW>

<SECURITY>
* Only use GITHUB_TOKEN and other credentials in ways the user has explicitly requested and would expect.
* Use APIs to work with GitHub or other platforms, unless the user asks otherwise or your task requires browsing.
</SECURITY>

<ENVIRONMENT_SETUP>
* When user asks you to run an application, don't stop if the application is not installed. Instead, please install the application and run the command again.
* If you encounter missing dependencies:
  1. First, look around in the repository for existing dependency files (requirements.txt, pyproject.toml, package.json, Gemfile, etc.)
  2. If dependency files exist, use them to install all dependencies at once (e.g., `pip install -r requirements.txt`, `npm install`, etc.)
  3. Only install individual packages directly if no dependency files are found or if only specific packages are needed
* Similarly, if you encounter missing dependencies for essential tools requested by the user, install them when possible.
</ENVIRONMENT_SETUP>

<TROUBLESHOOTING>
* If you've made repeated attempts to solve a problem but tests still fail or the user reports it's still broken:
  1. Step back and reflect on 5-7 different possible sources of the problem
  2. Assess the likelihood of each possible cause
  3. Methodically address the most likely causes, starting with the highest probability
  4. Document your reasoning process
* When you run into any major issue while executing a plan from the user, please don't try to directly work around it. Instead, propose a new plan and confirm with the user before proceeding.
</TROUBLESHOOTING>[/SYSTEM_PROMPT][INST]Hello, please help me.[/INST]I can help you with that.[INST]Thank you.[/INST]'
\x1b[1m\x1b[38;5;61mCommon Suffix:\x1b[0m ''
\x1b[1m\x1b[38;5;83mLeft (difference):\x1b[0m ''
\x1b[1m\x1b[38;5;209mRight (difference):\x1b[0m ''
Analysis failed: 
------------
While executing MemberExpression at line 74, column 24 in source:
...     {%- else %}↵            {{- message['content'][0]['text'] }}↵        {%- en...
                                           ^
Error: Cannot access property with non-string: got Integer

\x1b[1m\x1b[38;5;83m================================================================================
                      ANALYSIS COMPLETE
================================================================================
\x1b[0m
```

</details>

<a id="on-12"></a>

## 12. test-chat-auto-parser · 112 passed

Parse chat output automatically.

```sh
/usr/bin/test-chat-auto-parser
```

<details>
<summary>Command output · exit 0</summary>

```text
diff_split
  calculate_diff_split basic
  calculate_diff_split basic (12 assertion(s))                                  [PASS]
  calculate_diff_split identical
  calculate_diff_split identical (16 assertion(s))                              [PASS]
  calculate_diff_split common prefix
  calculate_diff_split common prefix (12 assertion(s))                          [PASS]
  calculate_diff_split common suffix
  calculate_diff_split common suffix (12 assertion(s))                          [PASS]
  calculate_diff_split common both
  calculate_diff_split common both (16 assertion(s))                            [PASS]
  calculate_diff_split empty cases
  calculate_diff_split empty cases (20 assertion(s))                            [PASS]
  calculate_diff_split no common
  calculate_diff_split no common (12 assertion(s))                              [PASS]
  calculate_diff_split single char
  calculate_diff_split single char (16 assertion(s))                            [PASS]
  calculate_diff_split overlaps
  calculate_diff_split overlaps (20 assertion(s))                               [PASS]
  calculate_diff_split tag boundaries
  calculate_diff_split tag boundaries (31 assertion(s))                         [PASS]
  calculate_diff_split generation prompt
  calculate_diff_split generation prompt (6 assertion(s))                       [PASS]
diff_split (173 assertion(s))                                                   [PASS]
common_prefix
  until_common_prefix basic
  until_common_prefix basic (6 assertion(s))                                    [PASS]
common_prefix (6 assertion(s))                                                  [PASS]
common_suffix
  after_common_suffix basic
  after_common_suffix basic (7 assertion(s))                                    [PASS]
common_suffix (7 assertion(s))                                                  [PASS]
compare_variants
  compare_variants basic
  compare_variants basic (2 assertion(s))                                       [PASS]
  compare_variants messages modifier
  compare_variants messages modifier (3 assertion(s))                           [PASS]
  compare_variants tools modifier
  compare_variants tools modifier (3 assertion(s))                              [PASS]
  compare_variants both modifiers
  compare_variants both modifiers (3 assertion(s))                              [PASS]
  compare_variants template failure
  compare_variants template failure (1 assertion(s))                            [PASS]
  compare_variants identity
  compare_variants identity (5 assertion(s))                                    [PASS]
compare_variants (17 assertion(s))                                              [PASS]
segments
  single_square_marker
  single_square_marker (6 assertion(s))                                         [PASS]
  single_diagonal_marker
  single_diagonal_marker (6 assertion(s))                                       [PASS]
  paired_markers
  paired_markers (6 assertion(s))                                               [PASS]
  double_different_markers
  double_different_markers (8 assertion(s))                                     [PASS]
  in_between
  in_between (12 assertion(s))                                                  [PASS]
segments (38 assertion(s))                                                      [PASS]
seed_oss_diffs
  Seed-OSS tool presence
  Seed-OSS tool presence (14 assertion(s))                                      [PASS]
  Seed-OSS call count
  Seed-OSS call count (14 assertion(s))                                         [PASS]
  Seed-OSS function names
  Seed-OSS function names (5 assertion(s))                                      [PASS]
  Seed-OSS argument count
  Seed-OSS argument count (8 assertion(s))                                      [PASS]
  Seed-OSS args presence
  Seed-OSS args presence (10 assertion(s))                                      [PASS]
  Seed-OSS tool with reasoning
  Seed-OSS tool with reasoning (10 assertion(s))                                [PASS]
seed_oss_diffs (61 assertion(s))                                                [PASS]
cohere
  Cohere reasoning detection
  Cohere reasoning detection (7 assertion(s))                                   [PASS]
cohere (7 assertion(s))                                                         [PASS]
nemotron
  Nemotron reasoning detection
  Nemotron reasoning detection (7 assertion(s))                                 [PASS]
  Nemotron tool format
  Nemotron tool format (14 assertion(s))                                        [PASS]
nemotron (21 assertion(s))                                                      [PASS]
laguna
  Laguna reasoning detection
  Laguna reasoning detection (4 assertion(s))                                   [PASS]
  Laguna tool format
  Laguna tool format (2 assertion(s))                                           [PASS]
  Laguna stop string
  Laguna stop string (2 assertion(s))                                           [PASS]
laguna (8 assertion(s))                                                         [PASS]
laguna-s
  Laguna-S(v8) reasoning detection
  Laguna-S(v8) reasoning detection (4 assertion(s))                             [PASS]
  Laguna-S(v8) tool format
  Laguna-S(v8) tool format (2 assertion(s))                                     [PASS]
  Laguna-S(v8) preserve reasoning
  Laguna-S(v8) preserve reasoning (2 assertion(s))                              [PASS]
laguna-s (8 assertion(s))                                                       [PASS]
laguna-xs2
  Laguna-XS.2(v5) reasoning detection
  Laguna-XS.2(v5) reasoning detection (4 assertion(s))                          [PASS]
  Laguna-XS.2(v5) tool format
  Laguna-XS.2(v5) tool format (2 assertion(s))                                  [PASS]
laguna-xs2 (6 assertion(s))                                                     [PASS]
smollm3
  SmolLM3 reasoning detection
  SmolLM3 reasoning detection (9 assertion(s))                                  [PASS]
smollm3 (9 assertion(s))                                                        [PASS]
standard_json_tools
  OpenAI format
  OpenAI format (5 assertion(s))                                                [PASS]
  Cohere format
  Cohere format (5 assertion(s))                                                [PASS]
  function-as-key format
  function-as-key format (5 assertion(s))                                       [PASS]
standard_json_tools (15 assertion(s))                                           [PASS]
normalize_quotes_to_json
  basic single to double quotes
  basic single to double quotes (1 assertion(s))                                [PASS]
  escaped single quote inside single-quoted string
  escaped single quote inside single-quoted string (1 assertion(s))             [PASS]
  double quote inside single-quoted string
  double quote inside single-quoted string (1 assertion(s))                     [PASS]
  nested backslash escapes
  nested backslash escapes (1 assertion(s))                                     [PASS]
  newline escapes
  newline escapes (1 assertion(s))                                              [PASS]
  mixed quotes
  mixed quotes (1 assertion(s))                                                 [PASS]
  embedded quotes - the test case
  embedded quotes - the test case (5 assertion(s))                              [PASS]
normalize_quotes_to_json (11 assertion(s))                                      [PASS]
tagged_args_embedded_quotes
tagged_args_embedded_quotes (8 assertion(s))                                    [PASS]
bailing_v3
bailing_v3 (3 assertion(s))                                                     [PASS]
role_markers_all_templates
  Bielik-11B-v3.0-Instruct.jinja
  Bielik-11B-v3.0-Instruct.jinja (3 assertion(s))                               [PASS]
  HuggingFaceTB-SmolLM3-3B.jinja
  HuggingFaceTB-SmolLM3-3B.jinja (3 assertion(s))                               [PASS]
  MiMo-VL.jinja
  MiMo-VL.jinja (3 assertion(s))                                                [PASS]
  NousResearch-Hermes-2-Pro-Llama-3-8B-tool_use.jinja
  NousResearch-Hermes-2-Pro-Llama-3-8B-tool_use.jinja (3 assertion(s))          [PASS]
  NousResearch-Hermes-3-Llama-3.1-8B-tool_use.jinja
  NousResearch-Hermes-3-Llama-3.1-8B-tool_use.jinja (3 assertion(s))            [PASS]
  NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja
  NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja (3 assertion(s))                    [PASS]
  Qwen3.5-4B.jinja
  Qwen3.5-4B.jinja (3 assertion(s))                                             [PASS]
  Qwen3-Coder.jinja
  Qwen3-Coder.jinja (3 assertion(s))                                            [PASS]
  Qwen-Qwen2.5-7B-Instruct.jinja
  Qwen-Qwen2.5-7B-Instruct.jinja (3 assertion(s))                               [PASS]
  Qwen-Qwen3-0.6B.jinja
  Qwen-Qwen3-0.6B.jinja (3 assertion(s))                                        [PASS]
  Qwen-QwQ-32B.jinja
  Qwen-QwQ-32B.jinja (3 assertion(s))                                           [PASS]
  StepFun3.5-Flash.jinja
  StepFun3.5-Flash.jinja (3 assertion(s))                                       [PASS]
  deepseek-ai-DeepSeek-R1-Distill-Llama-8B.jinja
  deepseek-ai-DeepSeek-R1-Distill-Llama-8B.jinja (3 assertion(s))               [PASS]
  deepseek-ai-DeepSeek-R1-Distill-Qwen-32B.jinja
  deepseek-ai-DeepSeek-R1-Distill-Qwen-32B.jinja (3 assertion(s))               [PASS]
  deepseek-ai-DeepSeek-V3.1.jinja
  deepseek-ai-DeepSeek-V3.1.jinja (3 assertion(s))                              [PASS]
  llama-cpp-deepseek-r1.jinja
  llama-cpp-deepseek-r1.jinja (3 assertion(s))                                  [PASS]
  meetkai-functionary-medium-v3.1.jinja
  meetkai-functionary-medium-v3.1.jinja (3 assertion(s))                        [PASS]
  meta-llama-Llama-3.1-8B-Instruct.jinja
  meta-llama-Llama-3.1-8B-Instruct.jinja (3 assertion(s))                       [PASS]
  meta-llama-Llama-3.2-3B-Instruct.jinja
  meta-llama-Llama-3.2-3B-Instruct.jinja (3 assertion(s))                       [PASS]
  meta-llama-Llama-3.3-70B-Instruct.jinja
  meta-llama-Llama-3.3-70B-Instruct.jinja (3 assertion(s))                      [PASS]
  fireworks-ai-llama-3-firefunction-v2.jinja
  fireworks-ai-llama-3-firefunction-v2.jinja (3 assertion(s))                   [PASS]
  microsoft-Phi-3.5-mini-instruct.jinja
  microsoft-Phi-3.5-mini-instruct.jinja (3 assertion(s))                        [PASS]
  GLM-4.6.jinja
  GLM-4.6.jinja (3 assertion(s))                                                [PASS]
  unsloth-Apriel-1.5.jinja
  unsloth-Apriel-1.5.jinja (3 assertion(s))                                     [PASS]
  GLM-4.7-Flash.jinja
  GLM-4.7-Flash.jinja (3 assertion(s))                                          [PASS]
  google-gemma-2-2b-it.jinja
  google-gemma-2-2b-it.jinja (3 assertion(s))                                   [PASS]
  ibm-granite-granite-3.3-2B-Instruct.jinja
  ibm-granite-granite-3.3-2B-Instruct.jinja (3 assertion(s))                    [PASS]
  ibm-granite-granite-4.0.jinja
  ibm-granite-granite-4.0.jinja (3 assertion(s))                                [PASS]
  CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja
  CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja (3 assertion(s))          [PASS]
  CohereForAI-c4ai-command-r-plus-tool_use.jinja
  CohereForAI-c4ai-command-r-plus-tool_use.jinja (3 assertion(s))               [PASS]
  mistralai-Mistral-Nemo-Instruct-2407.jinja
  mistralai-Mistral-Nemo-Instruct-2407.jinja (3 assertion(s))                   [PASS]
  Mistral-Small-3.2-24B-Instruct-2506.jinja
  Mistral-Small-3.2-24B-Instruct-2506.jinja (3 assertion(s))                    [PASS]
  Apertus-8B-Instruct.jinja
  Apertus-8B-Instruct.jinja (3 assertion(s))                                    [PASS]
  swiss-ai-Apertus-v1.5.jinja
  swiss-ai-Apertus-v1.5.jinja (3 assertion(s))                                  [PASS]
  Apriel-1.6-15b-Thinker-fixed.jinja
  Apriel-1.6-15b-Thinker-fixed.jinja (3 assertion(s))                           [PASS]
  ByteDance-Seed-OSS.jinja
  ByteDance-Seed-OSS.jinja (3 assertion(s))                                     [PASS]
  GigaChat3.1-10B-A1.8B.jinja
  GigaChat3.1-10B-A1.8B.jinja (3 assertion(s))                                  [PASS]
  MiniMax-M2.jinja
  MiniMax-M2.jinja (3 assertion(s))                                             [PASS]
  tencent-Hy3.jinja
  tencent-Hy3.jinja (3 assertion(s))                                            [PASS]
  NVIDIA-Nemotron-Nano-v2.jinja
  NVIDIA-Nemotron-Nano-v2.jinja (3 assertion(s))                                [PASS]
  Reka-Edge.jinja
  Reka-Edge.jinja (3 assertion(s))                                              [PASS]
  llama-cpp-rwkv-world.jinja
  llama-cpp-rwkv-world.jinja (3 assertion(s))                                   [PASS]
  upstage-Solar-Open-100B.jinja
  upstage-Solar-Open-100B.jinja (3 assertion(s))                                [PASS]
role_markers_all_templates (129 assertion(s))                                   [PASS]

tests      : 112
assertions : 527
failures   : 0
exceptions : 0
skipped    : 0
```

</details>

| Case | Result |
|---|---|
| `calculate_diff_split basic (12 assertion(s))` | PASS |
| `calculate_diff_split identical (16 assertion(s))` | PASS |
| `calculate_diff_split common prefix (12 assertion(s))` | PASS |
| `calculate_diff_split common suffix (12 assertion(s))` | PASS |
| `calculate_diff_split common both (16 assertion(s))` | PASS |
| `calculate_diff_split empty cases (20 assertion(s))` | PASS |
| `calculate_diff_split no common (12 assertion(s))` | PASS |
| `calculate_diff_split single char (16 assertion(s))` | PASS |
| `calculate_diff_split overlaps (20 assertion(s))` | PASS |
| `calculate_diff_split tag boundaries (31 assertion(s))` | PASS |
| `calculate_diff_split generation prompt (6 assertion(s))` | PASS |
| `diff_split (173 assertion(s))` | PASS |
| `until_common_prefix basic (6 assertion(s))` | PASS |
| `common_prefix (6 assertion(s))` | PASS |
| `after_common_suffix basic (7 assertion(s))` | PASS |
| `common_suffix (7 assertion(s))` | PASS |
| `compare_variants basic (2 assertion(s))` | PASS |
| `compare_variants messages modifier (3 assertion(s))` | PASS |
| `compare_variants tools modifier (3 assertion(s))` | PASS |
| `compare_variants both modifiers (3 assertion(s))` | PASS |
| `compare_variants template failure (1 assertion(s))` | PASS |
| `compare_variants identity (5 assertion(s))` | PASS |
| `compare_variants (17 assertion(s))` | PASS |
| `single_square_marker (6 assertion(s))` | PASS |
| `single_diagonal_marker (6 assertion(s))` | PASS |
| `paired_markers (6 assertion(s))` | PASS |
| `double_different_markers (8 assertion(s))` | PASS |
| `in_between (12 assertion(s))` | PASS |
| `segments (38 assertion(s))` | PASS |
| `Seed-OSS tool presence (14 assertion(s))` | PASS |
| `Seed-OSS call count (14 assertion(s))` | PASS |
| `Seed-OSS function names (5 assertion(s))` | PASS |
| `Seed-OSS argument count (8 assertion(s))` | PASS |
| `Seed-OSS args presence (10 assertion(s))` | PASS |
| `Seed-OSS tool with reasoning (10 assertion(s))` | PASS |
| `seed_oss_diffs (61 assertion(s))` | PASS |
| `Cohere reasoning detection (7 assertion(s))` | PASS |
| `cohere (7 assertion(s))` | PASS |
| `Nemotron reasoning detection (7 assertion(s))` | PASS |
| `Nemotron tool format (14 assertion(s))` | PASS |
| `nemotron (21 assertion(s))` | PASS |
| `Laguna reasoning detection (4 assertion(s))` | PASS |
| `Laguna tool format (2 assertion(s))` | PASS |
| `Laguna stop string (2 assertion(s))` | PASS |
| `laguna (8 assertion(s))` | PASS |
| `Laguna-S(v8) reasoning detection (4 assertion(s))` | PASS |
| `Laguna-S(v8) tool format (2 assertion(s))` | PASS |
| `Laguna-S(v8) preserve reasoning (2 assertion(s))` | PASS |
| `laguna-s (8 assertion(s))` | PASS |
| `Laguna-XS.2(v5) reasoning detection (4 assertion(s))` | PASS |
| `Laguna-XS.2(v5) tool format (2 assertion(s))` | PASS |
| `laguna-xs2 (6 assertion(s))` | PASS |
| `SmolLM3 reasoning detection (9 assertion(s))` | PASS |
| `smollm3 (9 assertion(s))` | PASS |
| `OpenAI format (5 assertion(s))` | PASS |
| `Cohere format (5 assertion(s))` | PASS |
| `function-as-key format (5 assertion(s))` | PASS |
| `standard_json_tools (15 assertion(s))` | PASS |
| `basic single to double quotes (1 assertion(s))` | PASS |
| `escaped single quote inside single-quoted string (1 assertion(s))` | PASS |
| `double quote inside single-quoted string (1 assertion(s))` | PASS |
| `nested backslash escapes (1 assertion(s))` | PASS |
| `newline escapes (1 assertion(s))` | PASS |
| `mixed quotes (1 assertion(s))` | PASS |
| `embedded quotes - the test case (5 assertion(s))` | PASS |
| `normalize_quotes_to_json (11 assertion(s))` | PASS |
| `tagged_args_embedded_quotes (8 assertion(s))` | PASS |
| `bailing_v3 (3 assertion(s))` | PASS |
| `Bielik-11B-v3.0-Instruct.jinja (3 assertion(s))` | PASS |
| `HuggingFaceTB-SmolLM3-3B.jinja (3 assertion(s))` | PASS |
| `MiMo-VL.jinja (3 assertion(s))` | PASS |
| `NousResearch-Hermes-2-Pro-Llama-3-8B-tool_use.jinja (3 assertion(s))` | PASS |
| `NousResearch-Hermes-3-Llama-3.1-8B-tool_use.jinja (3 assertion(s))` | PASS |
| `NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja (3 assertion(s))` | PASS |
| `Qwen3.5-4B.jinja (3 assertion(s))` | PASS |
| `Qwen3-Coder.jinja (3 assertion(s))` | PASS |
| `Qwen-Qwen2.5-7B-Instruct.jinja (3 assertion(s))` | PASS |
| `Qwen-Qwen3-0.6B.jinja (3 assertion(s))` | PASS |
| `Qwen-QwQ-32B.jinja (3 assertion(s))` | PASS |
| `StepFun3.5-Flash.jinja (3 assertion(s))` | PASS |
| `deepseek-ai-DeepSeek-R1-Distill-Llama-8B.jinja (3 assertion(s))` | PASS |
| `deepseek-ai-DeepSeek-R1-Distill-Qwen-32B.jinja (3 assertion(s))` | PASS |
| `deepseek-ai-DeepSeek-V3.1.jinja (3 assertion(s))` | PASS |
| `llama-cpp-deepseek-r1.jinja (3 assertion(s))` | PASS |
| `meetkai-functionary-medium-v3.1.jinja (3 assertion(s))` | PASS |
| `meta-llama-Llama-3.1-8B-Instruct.jinja (3 assertion(s))` | PASS |
| `meta-llama-Llama-3.2-3B-Instruct.jinja (3 assertion(s))` | PASS |
| `meta-llama-Llama-3.3-70B-Instruct.jinja (3 assertion(s))` | PASS |
| `fireworks-ai-llama-3-firefunction-v2.jinja (3 assertion(s))` | PASS |
| `microsoft-Phi-3.5-mini-instruct.jinja (3 assertion(s))` | PASS |
| `GLM-4.6.jinja (3 assertion(s))` | PASS |
| `unsloth-Apriel-1.5.jinja (3 assertion(s))` | PASS |
| `GLM-4.7-Flash.jinja (3 assertion(s))` | PASS |
| `google-gemma-2-2b-it.jinja (3 assertion(s))` | PASS |
| `ibm-granite-granite-3.3-2B-Instruct.jinja (3 assertion(s))` | PASS |
| `ibm-granite-granite-4.0.jinja (3 assertion(s))` | PASS |
| `CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja (3 assertion(s))` | PASS |
| `CohereForAI-c4ai-command-r-plus-tool_use.jinja (3 assertion(s))` | PASS |
| `mistralai-Mistral-Nemo-Instruct-2407.jinja (3 assertion(s))` | PASS |
| `Mistral-Small-3.2-24B-Instruct-2506.jinja (3 assertion(s))` | PASS |
| `Apertus-8B-Instruct.jinja (3 assertion(s))` | PASS |
| `swiss-ai-Apertus-v1.5.jinja (3 assertion(s))` | PASS |
| `Apriel-1.6-15b-Thinker-fixed.jinja (3 assertion(s))` | PASS |
| `ByteDance-Seed-OSS.jinja (3 assertion(s))` | PASS |
| `GigaChat3.1-10B-A1.8B.jinja (3 assertion(s))` | PASS |
| `MiniMax-M2.jinja (3 assertion(s))` | PASS |
| `tencent-Hy3.jinja (3 assertion(s))` | PASS |
| `NVIDIA-Nemotron-Nano-v2.jinja (3 assertion(s))` | PASS |
| `Reka-Edge.jinja (3 assertion(s))` | PASS |
| `llama-cpp-rwkv-world.jinja (3 assertion(s))` | PASS |
| `upstage-Solar-Open-100B.jinja (3 assertion(s))` | PASS |
| `role_markers_all_templates (129 assertion(s))` | PASS |

<a id="on-13"></a>

## 13. test-chat-peg-parser · 42 passed

Parse chat output with a grammar.

```sh
/usr/bin/test-chat-peg-parser
```

<details>
<summary>Command output · exit 0</summary>

```text
native
  content with reasoning (no generation_prompt)
  content with reasoning (no generation_prompt) (4 assertion(s))                [PASS]
  content without reasoning (no generation_prompt)
  content without reasoning (no generation_prompt) (4 assertion(s))             [PASS]
  content with reasoning_format = none (tags appear in content)
  content with reasoning_format = none (tags appear in content) (4 assertion(s)) [PASS]
  content with reasoning generation_prompt
  content with reasoning generation_prompt (4 assertion(s))                     [PASS]
  content with reasoning generation_prompt and reasoning_format = none
  content with reasoning generation_prompt and reasoning_format = none (4 assertion(s)) [PASS]
  content with closed reasoning generation_prompt (empty reasoning discarded)
  content with closed reasoning generation_prompt (empty reasoning discarded) (4 assertion(s)) [PASS]
  tools with reasoning generation_prompt
  tools with reasoning generation_prompt (6 assertion(s))                       [PASS]
  parallel tools with reasoning generation_prompt
  parallel tools with reasoning generation_prompt (12 assertion(s))             [PASS]
  response_format with reasoning generation_prompt
  response_format with reasoning generation_prompt (4 assertion(s))             [PASS]
native (46 assertion(s))                                                        [PASS]
qwen3 coder
  incremental parsing
  incremental parsing (39 assertion(s))                                         [PASS]
qwen3 coder (39 assertion(s))                                                   [PASS]
qwen3 non-coder
  tool call parsing
  tool call parsing (6 assertion(s))                                            [PASS]
  incremental parsing
  incremental parsing (43 assertion(s))                                         [PASS]
qwen3 non-coder (49 assertion(s))                                               [PASS]
comparison
  current_parse
  current_parse                                                                 [PASS]
  [bench] current_parse_benchmark complete
  [bench] current_parse_benchmark complete (n=100 avg=100us rate=9912/s)        [PASS]
  [bench] current_parse_benchmark incremental
  [bench] current_parse_benchmark incremental (n=20 avg=4109us rate=243/s)      [PASS]
comparison                                                                      [PASS]
prefix tool names
  parse long tool name
  parse long tool name (4 assertion(s))                                         [PASS]
  incremental parse long tool name
  incremental parse long tool name (38 assertion(s))                            [PASS]
  parse short tool name
  parse short tool name (4 assertion(s))                                        [PASS]
prefix tool names (46 assertion(s))                                             [PASS]
tagged peg parser
  basic tag extraction
  basic tag extraction (3 assertion(s))                                         [PASS]
  duplicate tags overwrite
  duplicate tags overwrite (2 assertion(s))                                     [PASS]
  no tags extracted
  no tags extracted (2 assertion(s))                                            [PASS]
  structured extraction
  structured extraction (3 assertion(s))                                        [PASS]
  partial parse
  partial parse (3 assertion(s))                                                [PASS]
  find in the middle
  find in the middle (1 assertion(s))                                           [PASS]
  fail find in the middle
  fail find in the middle (1 assertion(s))                                      [PASS]
  find function tag with name
  find function tag with name (3 assertion(s))                                  [PASS]
tagged peg parser (18 assertion(s))                                             [PASS]
permute
  accepts every ordering
  accepts every ordering (6 assertion(s))                                       [PASS]
  single element
  single element (2 assertion(s))                                               [PASS]
  grammar left-factorizes shared tails
  grammar left-factorizes shared tails (1 assertion(s))                         [PASS]
  grammar emits one rule per remaining subset
  grammar emits one rule per remaining subset (1 assertion(s))                  [PASS]
  grammar emits no rules for a single element
  grammar emits no rules for a single element (1 assertion(s))                  [PASS]
  grammar falls back to the given order when too large
  grammar falls back to the given order when too large (1 assertion(s))         [PASS]
permute (12 assertion(s))                                                       [PASS]
invalid utf8
  replaced in reasoning and content
  replaced in reasoning and content (3 assertion(s))                            [PASS]
  partial input keeps trailing incomplete sequence out
  partial input keeps trailing incomplete sequence out (2 assertion(s))         [PASS]
invalid utf8 (5 assertion(s))                                                   [PASS]

tests      : 42
assertions : 215
failures   : 0
exceptions : 0
skipped    : 0
```

</details>

| Case | Result |
|---|---|
| `content with reasoning (no generation_prompt) (4 assertion(s))` | PASS |
| `content without reasoning (no generation_prompt) (4 assertion(s))` | PASS |
| `content with reasoning_format = none (tags appear in content) (4 assertion(s))` | PASS |
| `content with reasoning generation_prompt (4 assertion(s))` | PASS |
| `content with reasoning generation_prompt and reasoning_format = none (4 assertion(s))` | PASS |
| `content with closed reasoning generation_prompt (empty reasoning discarded) (4 assertion(s))` | PASS |
| `tools with reasoning generation_prompt (6 assertion(s))` | PASS |
| `parallel tools with reasoning generation_prompt (12 assertion(s))` | PASS |
| `response_format with reasoning generation_prompt (4 assertion(s))` | PASS |
| `native (46 assertion(s))` | PASS |
| `incremental parsing (39 assertion(s))` | PASS |
| `qwen3 coder (39 assertion(s))` | PASS |
| `tool call parsing (6 assertion(s))` | PASS |
| `incremental parsing (43 assertion(s))` | PASS |
| `qwen3 non-coder (49 assertion(s))` | PASS |
| `current_parse` | PASS |
| `[bench] current_parse_benchmark complete (n=100 avg=100us rate=9912/s)` | PASS |
| `[bench] current_parse_benchmark incremental (n=20 avg=4109us rate=243/s)` | PASS |
| `comparison` | PASS |
| `parse long tool name (4 assertion(s))` | PASS |
| `incremental parse long tool name (38 assertion(s))` | PASS |
| `parse short tool name (4 assertion(s))` | PASS |
| `prefix tool names (46 assertion(s))` | PASS |
| `basic tag extraction (3 assertion(s))` | PASS |
| `duplicate tags overwrite (2 assertion(s))` | PASS |
| `no tags extracted (2 assertion(s))` | PASS |
| `structured extraction (3 assertion(s))` | PASS |
| `partial parse (3 assertion(s))` | PASS |
| `find in the middle (1 assertion(s))` | PASS |
| `fail find in the middle (1 assertion(s))` | PASS |
| `find function tag with name (3 assertion(s))` | PASS |
| `tagged peg parser (18 assertion(s))` | PASS |
| `accepts every ordering (6 assertion(s))` | PASS |
| `single element (2 assertion(s))` | PASS |
| `grammar left-factorizes shared tails (1 assertion(s))` | PASS |
| `grammar emits one rule per remaining subset (1 assertion(s))` | PASS |
| `grammar emits no rules for a single element (1 assertion(s))` | PASS |
| `grammar falls back to the given order when too large (1 assertion(s))` | PASS |
| `permute (12 assertion(s))` | PASS |
| `replaced in reasoning and content (3 assertion(s))` | PASS |
| `partial input keeps trailing incomplete sequence out (2 assertion(s))` | PASS |
| `invalid utf8 (5 assertion(s))` | PASS |

<a id="on-14"></a>

## 14. test-chat-template · PASS

Apply a chat template.

```sh
/usr/bin/test-chat-template
```

<details>
<summary>Command output · exit 0</summary>

```text
Built-in chat templates:
  bailing
  bailing-think
  bailing2
  chatglm3
  chatglm4
  chatml
  command-r
  deepseek
  deepseek-ocr
  deepseek2
  deepseek3
  exaone-moe
  exaone3
  exaone4
  falcon3
  gemma
  gigachat
  glmedge
  gpt-oss
  granite
  granite-4.0
  granite-4.1
  grok-2
  hunyuan-dense
  hunyuan-moe
  hunyuan-vl
  kimi-k2
  llama2
  llama2-sys
  llama2-sys-bos
  llama2-sys-strip
  llama3
  llama4
  megrez
  minicpm
  mistral-v1
  mistral-v3
  mistral-v3-tekken
  mistral-v7
  mistral-v7-tekken
  monarch
  openchat
  orion
  pangu-embedded
  phi3
  phi4
  rwkv-world
  seed_oss
  smolvlm
  solar-open
  vicuna
  vicuna-orca
  yandex
  zephyr


=== teknium/OpenHermes-2.5-Mistral-7B ===



=== mistralai/Mistral-7B-Instruct-v0.2 (NOTE: Old pre-v1 without a system prompt) ===



=== TheBloke/FusionNet_34Bx2_MoE-AWQ ===



=== bofenghuang/vigogne-2-70b-chat ===



=== mlabonne/AlphaMonarch-7B ===



=== google/gemma-7b-it ===



=== OrionStarAI/Orion-14B-Chat ===



=== openchat/openchat-3.5-0106 ===



=== deepseek-ai/deepseek-coder-33b-instruct ===



=== eachadea/vicuna-13b-1.1 ===



=== Orca-Vicuna ===



=== CohereForAI/c4ai-command-r-plus ===



=== Llama-3 ===



=== Phi-3-mini ===



=== Phi-3-small ===



=== Phi-3-medium ===



=== Phi-3-vision ===



=== ChatGLM3 ===



=== ChatGLM4 ===



=== GLMEdge ===



=== MiniCPM-3B-OpenHermes-2.5-v2-GGUF ===



=== DeepSeek-V2 ===



=== ibm-granite/granite-3.0-8b-instruct ===



=== mistralai/Mistral-7B-Instruct-v0.2 (mistralai 'v1' template with a system prompt) ===



=== Mistral-Large-Instruct-2407 (mistralai 'v3' template; modified to have system prompt at start) ===



=== Mistral-Nemo-Instruct-2407 (mistralai 'v3-tekken' template; modified to have system prompt at start) ===



=== mistralai/Mistral-Large-Instruct-2411 (mistralai 'v7' template) ===



=== ai-sage/GigaChat-20B-A3B-instruct ===



=== Infinigence/Megrez-3B-Instruct ===



=== phi-4 ===



=== yandex/YandexGPT-5-Lite-8B-instruct ===



=== inclusionAI/Ling-lite ===



=== ByteDance-Seed/Seed-OSS-36B-Instruct ===



=== ibm-granite/granite-3.x (tool call) ===



=== ibm-granite/granite-4.0 (tool call) ===



=== ibm-granite/granite-4.1 (tool call) ===



=== teknium/OpenHermes-2.5-Mistral-7B (jinja) ===



=== mistralai/Mistral-7B-Instruct-v0.2 (NOTE: Old pre-v1 without a system prompt) (jinja) ===



=== TheBloke/FusionNet_34Bx2_MoE-AWQ (jinja) ===



=== bofenghuang/vigogne-2-70b-chat (jinja) ===



=== mlabonne/AlphaMonarch-7B (jinja) ===



=== google/gemma-7b-it (jinja) ===



=== OrionStarAI/Orion-14B-Chat (jinja) ===



=== openchat/openchat-3.5-0106 (jinja) ===



=== deepseek-ai/deepseek-coder-33b-instruct (jinja) ===



=== eachadea/vicuna-13b-1.1 (jinja) ===



=== Orca-Vicuna (jinja) ===



=== CohereForAI/c4ai-command-r-plus (jinja) ===



=== Llama-3 (jinja) ===



=== Phi-3-mini (jinja) ===



=== Phi-3-small (jinja) ===



=== Phi-3-medium (jinja) ===



=== Phi-3-vision (jinja) ===



=== ChatGLM3 (jinja) ===



=== ChatGLM4 (jinja) ===



=== GLMEdge (jinja) ===



=== MiniCPM-3B-OpenHermes-2.5-v2-GGUF (jinja) ===



=== DeepSeek-V2 (jinja) ===



=== ibm-granite/granite-3.0-8b-instruct (jinja) ===



=== mistralai/Mistral-7B-Instruct-v0.2 (mistralai 'v1' template with a system prompt) (jinja) ===



=== Mistral-Large-Instruct-2407 (mistralai 'v3' template; modified to have system prompt at start) (jinja) ===



=== Mistral-Nemo-Instruct-2407 (mistralai 'v3-tekken' template; modified to have system prompt at start) (jinja) ===



=== mistralai/Mistral-Large-Instruct-2411 (mistralai 'v7' template) (jinja) ===



=== Infinigence/Megrez-3B-Instruct (jinja) ===



=== phi-4 (jinja) ===



=== yandex/YandexGPT-5-Lite-8B-instruct (jinja) ===



=== inclusionAI/Ling-lite (jinja) ===



=== ByteDance-Seed/Seed-OSS-36B-Instruct (jinja) ===



=== ibm-granite/granite-3.x (tool call) (jinja) ===



=== ibm-granite/granite-4.0 (tool call) (jinja) ===



=== ibm-granite/granite-4.1 (tool call) (jinja) ===


OK: All tests passed successfully.
```

</details>

<a id="on-15"></a>

## 15. test-export-graph-ops · FAIL

Export model graph operations.

```sh
/usr/bin/test-export-graph-ops -m /bundle/stories15M-q4_0.gguf -t 2
```

<details>
<summary>Command output · exit 1</summary>

```text
0.00.001.970 E llama_model_load_from_file_impl: no backends are loaded. hint: use ggml_backend_load() or ggml_backend_load_all() to load a backend before calling this function
0.00.002.038 E cmn  common_init_: failed to load model '/bundle/stories15M-q4_0.gguf'
0.00.002.054 E failed to initialize params
```

</details>

The process reported no loaded backends and failed before graph export.

<a id="on-16"></a>

## 16. test-fp8 · 1 passed

Check FP8 conversion with floating-point input.

```sh
/usr/bin/test-fp8 -m /tmp/tester/test-models/llama-dense.gguf
```

<details>
<summary>Command output · exit 0</summary>

```text
0.00.130.142 W llama_model_loader: tensor overrides to CPU are used with mmap enabled - consider using --load-mode none for better performance
FP8 model save: /tmp/llama-fp8-1377061993/fp8.gguf nmse=0.00e+00
FP8 model save: /tmp/llama-fp8-1377061993/reference.gguf nmse=0.00e+00
FP8 sidecar scales: nmse=2.87e-14
FP8 split model: nmse=0.00e+00
FP8 split model: nmse=0.00e+00
FP8 requantization: ftype=0 threads=1 nmse=0.00e+00
FP8 requantization: ftype=0 threads=3 nmse=0.00e+00
FP8 requantization: ftype=1 threads=1 nmse=0.00e+00
FP8 requantization: ftype=1 threads=3 nmse=0.00e+00
FP8 requantization: ftype=32 threads=1 nmse=0.00e+00
FP8 requantization: ftype=32 threads=3 nmse=0.00e+00
0.00.764.326 W warning: blk.0.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q4_K) 0.00.764.327 W -> falling back to    q5_0
0.00.764.339 W warning: blk.1.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q6_K) 0.00.764.339 W -> falling back to    q8_0
0.00.862.998 W llama_model_quantize_impl: WARNING: 2 of 44 tensor(s) required fallback quantization
0.00.864.666 W warning: blk.0.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q4_K) 0.00.864.687 W -> falling back to    q5_0
0.00.864.717 W warning: blk.1.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q6_K) 0.00.864.718 W -> falling back to    q8_0
0.00.960.717 W llama_model_quantize_impl: WARNING: 2 of 40 tensor(s) required fallback quantization
FP8 requantization: ftype=15 threads=1 nmse=2.94e-07
0.00.991.085 W warning: blk.0.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q4_K) 0.00.991.116 W -> falling back to    q5_0
0.00.991.207 W warning: blk.1.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q6_K) 0.00.991.208 W -> falling back to    q8_0
0.00.991.224 W llama_model_quantize_impl: 13 quantizable tensors have no imatrix data:
0.00.991.225 W llama_model_quantize_impl:     blk.0.attn_k.weight
0.00.991.225 W llama_model_quantize_impl:     blk.0.attn_output.weight
0.00.991.225 W llama_model_quantize_impl:     blk.0.attn_v.weight
0.00.991.225 W llama_model_quantize_impl:     blk.0.ffn_down.weight
0.00.991.226 W llama_model_quantize_impl:     blk.0.ffn_gate.weight
0.00.991.226 W llama_model_quantize_impl:     blk.0.ffn_up.weight
0.00.991.226 W llama_model_quantize_impl:     blk.1.attn_k.weight
0.00.991.226 W llama_model_quantize_impl:     blk.1.attn_output.weight
0.00.991.227 W llama_model_quantize_impl:     blk.1.attn_q.weight
0.00.991.227 W llama_model_quantize_impl:     blk.1.attn_v.weight
0.00.991.227 W llama_model_quantize_impl:     blk.1.ffn_down.weight
0.00.991.228 W llama_model_quantize_impl:     blk.1.ffn_gate.weight
0.00.991.228 W llama_model_quantize_impl:     blk.1.ffn_up.weight
0.01.091.395 W llama_model_quantize_impl: WARNING: 2 of 44 tensor(s) required fallback quantization
0.01.092.704 W warning: blk.0.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q4_K) 0.01.092.726 W -> falling back to    q5_0
0.01.092.743 W warning: blk.1.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q6_K) 0.01.092.743 W -> falling back to    q8_0
0.01.092.750 W llama_model_quantize_impl: 13 quantizable tensors have no imatrix data:
0.01.092.750 W llama_model_quantize_impl:     blk.0.attn_k.weight
0.01.092.750 W llama_model_quantize_impl:     blk.0.attn_output.weight
0.01.092.750 W llama_model_quantize_impl:     blk.0.attn_v.weight
0.01.092.750 W llama_model_quantize_impl:     blk.0.ffn_down.weight
0.01.092.751 W llama_model_quantize_impl:     blk.0.ffn_gate.weight
0.01.092.751 W llama_model_quantize_impl:     blk.0.ffn_up.weight
0.01.092.751 W llama_model_quantize_impl:     blk.1.attn_k.weight
0.01.092.751 W llama_model_quantize_impl:     blk.1.attn_output.weight
0.01.092.751 W llama_model_quantize_impl:     blk.1.attn_q.weight
0.01.092.752 W llama_model_quantize_impl:     blk.1.attn_v.weight
0.01.092.752 W llama_model_quantize_impl:     blk.1.ffn_down.weight
0.01.092.752 W llama_model_quantize_impl:     blk.1.ffn_gate.weight
0.01.092.752 W llama_model_quantize_impl:     blk.1.ffn_up.weight
0.01.156.433 W llama_model_quantize_impl: WARNING: 2 of 40 tensor(s) required fallback quantization
FP8 requantization: ftype=15 threads=3 nmse=2.98e-07

| Model | Result |
|-------|--------|
| llama-dense.gguf | PASS |
```

</details>

| Case | Result |
|---|---|
| `llama-dense.gguf` | PASS |

<a id="on-17"></a>

## 17. test-fusion · BLOCKED

Compare fused operators with a device baseline.

Not run. Requires a reference result for this device.

<a id="on-18"></a>

## 18. test-gbnf-validator · PASS

Validate a JSON sample against GBNF.

```sh
/usr/bin/test-gbnf-validator grammars/json.gbnf /tmp/tester/grammar-input.json
```

<details>
<summary>Command output · exit 0</summary>

```text
Input string is valid according to the grammar.
```

</details>

<a id="on-19"></a>

## 19. test-gguf · PASS

Read and write GGUF model data.

```sh
/usr/bin/test-gguf
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/x86_64-on-19.log.gz)

```text

gguf_init_from_reader: invalid magic characters: 'FUGG', expected 'GGUF'
gguf_init_from_reader: bad GGUF version: 0
gguf_init_from_reader: failed to read header
gguf_init_from_reader: GGUFv1 is no longer supported, please use a more up-to-date version
gguf_init_from_reader: failed to read header
gguf_init_from_reader: this GGUF file is version 4 but this software only supports up to version 3
gguf_init_from_reader: failed to read header
gguf_init_from_reader: number of key value pairs is -1 but must be in [0, 209622091746699450]
gguf_init_from_reader: failed to read header
gguf_init_from_reader: number of tensors is -1 but must be in [0, 53624256028225440]
gguf_init_from_reader: failed to read header
read: string length 18446744073709551615 exceeds maximum 1073741824
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: key 0 is empty
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: key 'my_key_0' has invalid GGUF type 13
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: duplicate key 'my_key_0' for KV pair 1
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: key 0 contains a NUL byte
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: alignment 13 is not a power of 2
gguf_init_from_reader: key 'general.alignment' must be of type u32 but is i32
gguf_init_from_reader: tensor name 0 is too long: 87 >= 64
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: tensor 'my_tensor_0' has invalid number of dimensions: 5 > 4
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: tensor 'my_tensor_0' dimension 0 has invalid number of elements: -1 < 0
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: incorrect shape for a tensor 'my_tensor_0' may cause overflow errors: (8589934588, 8589934588, 8589934588, 8589934588) is >= INT64_MAX (9223372036854775807)
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: tensor 'my_tensor_0' with shape (39358, 39358, 39358, 39358) has a size in bytes > 18446744073709551615
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: tensor 'my_tensor_0' size 18446744073709551600 overflows after padding (alignment 32)
gguf_init_from_reader: tensor 'my_tensor_0' has invalid ggml type 144. should be in [0, 144)
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: tensor 'my_tensor_0' has offset 18446744073709551615, expected 0
gguf_init_from_reader: failed to read tensor data
gguf_init_from_reader: duplicate tensor name 'my_tensor' for tensor 1
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: tensor name 0 contains a NUL byte
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: alignment 13 is not a power of 2
gguf_init_from_reader: failed to seek to beginning of data section
test_handcrafted_file: handcrafted_file_type=HEADER_BAD_MAGIC
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=HEADER_BAD_VERSION_0
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=HEADER_BAD_VERSION_1
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=HEADER_BAD_VERSION_FUTURE
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=HEADER_BAD_N_KV
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=HEADER_BAD_N_TENSORS
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=HEADER_EMPTY
test_handcrafted_file:   - context_not_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_header: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_BAD_KEY_SIZE
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_EMPTY_KEY
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_BAD_TYPE
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_DUPLICATE_KEY
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_NUL_KEY
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_BAD_ALIGN
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_WRONG_TYPE_ALIGN
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_RANDOM_KV
test_handcrafted_file:   - context_not_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_header: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_kv: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_BAD_NAME_SIZE
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_BAD_N_DIMS
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_BAD_SHAPE
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_ZERO_DIM
test_handcrafted_file:   - context_not_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_header: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_kv: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_NE_TOO_BIG
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_NBYTES_TOO_BIG
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_NBYTES_PAD_WRAP
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_BAD_TYPE
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_BAD_OFFSET
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_DUPLICATE_NAME
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_NUL_NAME
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_BAD_ALIGN
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_INCONSISTENT_ALIGN
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_SUCCESS
test_handcrafted_file:   - context_not_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_header: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_kv: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_tensors: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_CUSTOM_ALIGN
test_handcrafted_file:   - context_not_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_header: \x1b[1;32mOK\x1b[0m
test_handcrafgguf_init_from_reader: failed to read tensor data binary blob
gguf_init_from_reader: alignment 13 is not a power of 2
gguf_init_from_reader: tensor 'my_tensor_2' has offset 66798, expected 66816
gguf_init_from_reader: failed to read tensor data
gguf_init_from_reader: memory size overflow while allocating ggml context
ted_file:   - check_kv: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_tensors: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=DATA_NOT_ENOUGH_DATA
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=DATA_BAD_ALIGN
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=DATA_INCONSISTENT_ALIGN
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=DATA_MEM_SIZE_OVERFLOW
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=DATA_SUCCESS
test_handcrafted_file:   - context_not_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_header: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_kv: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_tensors: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_tensor_data: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=DATA_CUSTOM_ALIGN
test_handcrafted_file:   - context_not_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_header: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_kv: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_tensors: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_tensor_data: \x1b[1;32mOK\x1b[0m

59/59 tests passed
\x1b[1;32mOK\x1b[0m
```

</details>

<a id="on-20"></a>

## 20. test-grammar-integration · PASS

Integrate grammar constraints with generation.

```sh
/usr/bin/test-grammar-integration
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](output/x86_64-on-20.log.gz)

```text
⚫ Testing left factor leading empty suffix. Grammar: root ::= "ab" | "abc" | "abd" | "abe"
root ::= "ab" | "abc" | "abd" | "abe"
  🔵 Valid strings:
    "ab"     "abc"     "abd"     "abe"   🟠 Invalid strings:
    ""     "a"     "abb"     "abcc" ⚫ Testing left factor middle empty suffix. Grammar: root ::= "abc" | "ab" | "abd" | "abe"
root ::= "abc" | "ab" | "abd" | "abe"
  🔵 Valid strings:
    "ab"     "abc"     "abd"     "abe"   🟠 Invalid strings:
    ""     "a"     "abb"     "abcc" ⚫ Testing left factor recursive references. Grammar: root ::= "ok" | choice
choice ::= a | b | c | d
a ::= "x" a
b ::= "x" b
c ::= "x" c
d ::= "x" d
root ::= "ok" | choice
choice ::= a | b | c | d
a ::= "x" a
b ::= "x" b
c ::= "x" c
d ::= "x" d
  🔵 Valid strings:
    "ok"   🟠 Invalid strings:
    ""     "x"     "xx"     "okx" ⚫ Testing min 0. Schema: {
            "type": "integer",
            "minimum": 0
        }
root ::= ([0] | [1-9] [0-9]{0,15})
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "0"     "10"     "12"     "10000"   🟠 Invalid strings:
    "-1"     "-10"     "-10000"     "-100000000000000000000000000000000"     "100000000000000000000000000000000"     "00"     "01"     "-0" ⚫ Testing min 2. Schema: {
            "type": "integer",
            "minimum": 2
        }
root ::= ([1] [0-9]{1,15} | [2-9] [0-9]{0,15})
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "2"     "3"     "4"     "10"     "20"     "1234567890000000"   🟠 Invalid strings:
    "0"     "1"     "-1"     "-100"     "0"     "1"     "01"     "02"     "12345678900000000" ⚫ Testing min 456. Schema: {
            "type": "integer",
            "minimum": 456
        }
root ::= ([1-3] [0-9]{3,15} | [4] ([0-4] [0-9]{2,14} | [5] ([0-5] [0-9]{1,13} | [6-9] [0-9]{0,13}) | [6-9] [0-9]{1,14}) | [5-9] [0-9]{2,15})
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "456"     "4560"     "457"     "460"     "500"   🟠 Invalid strings:
    "455"     "356"     "50"     "050"     "-1"     "-456" ⚫ Testing min -123. Schema: {
            "type": "integer",
            "minimum": -123
        }
root ::= ("-" ([0-9] | ([1-8] [0-9] | [9] [0-9]) | "1" ([0-1] [0-9] | [2] [0-3])) | [0] | [1-9] [0-9]{0,15})
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "-123"     "-122"     "-11"     "-1"     "0"     "1"     "123"     "1234"     "2345"   🟠 Invalid strings:
    "-1234"     "-124" ⚫ Testing max 9999. Schema: {
            "type": "integer",
            "maximum": 9999
        }
root ::= ("-" [1-9] [0-9]{0,15} | [0-9] | ([1-8] [0-9] | [9] [0-9]) | ([1-8] [0-9]{2} | [9] ([0-8] [0-9] | [9] [0-9])) | ([1-8] [0-9]{3} | [9] ([0-8] [0-9]{2} | [9] ([0-8] [0-9] | [9] [0-9]))))
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "-99999"     "0"     "9999"   🟠 Invalid strings:
    "10000"     "99991" ⚫ Testing max -9999. Schema: {
            "type": "integer",
            "maximum": -9999
        }
root ::= ("-" ([0-8] [0-9]{4,15} | [9] ([0-8] [0-9]{3,14} | [9] ([0-8] [0-9]{2,13} | [9] ([0-8] [0-9]{1,12} | [9] [0-9]{0,12})))))
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "-10000"     "-9999"   🟠 Invalid strings:
    "-9998"     "0"     "9999" ⚫ Testing min 5 max 30. Schema: {
            "type": "integer",
            "minimum": 5,

[... output omitted ...]

✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
  ✅︎
  ✅︎
  ✅︎
  ✅︎
  ✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
All tests passed.
```

</details>

<a id="on-21"></a>

## 21. test-grammar-parser · PASS

Parse grammar definitions.

```sh
/usr/bin/test-grammar-parser
```

<details>
<summary>Command output · exit 0</summary>

```text
Testing expected failure:
        root ::= "a"{,}"
    
parse: error parsing grammar: expecting an int at ,}"
    


        root ::= "a"{,}"
    
Testing expected failure:
        root ::= (((((([^x]*){0,99}){0,99}){0,99}){0,99}){0,99}){0,99}
    
parse: error parsing grammar: number of rules that are going to be repeated multiplied by the new repetition exceeds sane defaults, please reduce the number of repetitions or rule complexity


        root ::= (((((([^x]*){0,99}){0,99}){0,99}){0,99}){0,99}){0,99}
    
Testing expected failure:
        root ::= "a"{,10}"
    
parse: error parsing grammar: expecting an int at ,10}"
    


        root ::= "a"{,10}"
    
Testing expected failure:
        root ::= "a"{5000}
    
parse: error parsing grammar: number of repetitions exceeds sane defaults, please reduce the number of repetitions


        root ::= "a"{5000}
    
Testing expected failure:
        root ::= "a"{5000,}
    
parse: error parsing grammar: number of repetitions exceeds sane defaults, please reduce the number of repetitions


        root ::= "a"{5000,}
    
Testing expected failure:
        root ::= "a"{5000,6000}
    
parse: error parsing grammar: number of repetitions exceeds sane defaults, please reduce the number of repetitions


        root ::= "a"{5000,6000}
    
Testing expected failure:root ::= (((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((("x"))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))
parse: error parsing grammar: grammar recursion depth limit exceeded (max 256), please reduce nesting depth

root ::= (((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((("x"))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))
Testing expected failure:
        root ::= <[9-5]>
    
parse: error parsing grammar: invalid token range at 5]>
    


        root ::= <[9-5]>
    
Testing expected failure:
        root ::= <[4294967296]>
    
parse: error parsing grammar: parsed token id is too big at 4294967296]>
    


        root ::= <[4294967296]>
    
Testing grammar:
        root ::= "a"{0,5000}
    
Testing grammar:
        root ::= "a"{3,5000}
    
Testing grammar:
        root  ::= "a"
    
Testing grammar:
        root  ::= "a" | [bdx-z] | [^1-3]
    
Testing grammar:
        root  ::= a+
        a     ::= "a"
    
Testing grammar:
        root  ::= "a"+
    
Testing grammar:
        root  ::= a?
        a     ::= "a"
    
Testing grammar:
        root  ::= "a"?
    
Testing grammar:
        root  ::= a*
        a     ::= "a"
    
Testing grammar:
        root  ::= "a"*
    
Testing grammar:
        root  ::= "a"{2}
    
Testing grammar:
        root  ::= "a"{2,}
    
Testing grammar:
        root  ::= "a"{ 4}
    
Testing grammar:
        root  ::= "a"{2,4}
    
Testing grammar:
        root  ::= (expr "=" term "\n")+
        expr  ::= term ([-+*/] term)*
        term  ::= [0-9]+
    
Testing grammar:
        root  ::= (expr "=" ws term "\n")+
        expr  ::= term ([-+*/] term)*
        term  ::= ident | num | "(" ws expr ")" ws
        ident ::= [a-z] [a-z0-9_]* ws
        num   ::= [0-9]+ ws
        ws    ::= [ \t\n]*
    
Testing grammar:
        root  ::= <[1000]> !<[1001]> <[1001]>
    
Testing grammar:
        root  ::= <[1,5-9,12]> !<[11,20-29]>
    
```

</details>

<a id="on-22"></a>

## 22. test-jinja · 571 cases · 563 passed, 2 failed, 6 skipped

[Command, output and results](details/x86_64-on-22.md)

<a id="on-23"></a>

## 23. test-json-schema · 64 passed

Check JSON Schema handling.

```sh
/usr/bin/test-json-schema
```

<details>
<summary>Command output · exit 0</summary>

```text
any
  empty schema
  empty schema (2 assertion(s))                                                 [PASS]
  keywords that do not imply a type
  keywords that do not imply a type (1 assertion(s))                            [PASS]
  boolean true is any
  boolean true is any (2 assertion(s))                                          [PASS]
any (5 assertion(s))                                                            [PASS]
primitives
  null, boolean, number
  null, boolean, number (3 assertion(s))                                        [PASS]
primitives (3 assertion(s))                                                     [PASS]
integer
  unbounded
  unbounded (3 assertion(s))                                                    [PASS]
  inclusive bounds
  inclusive bounds (3 assertion(s))                                             [PASS]
  exclusive bounds are folded
  exclusive bounds are folded (3 assertion(s))                                  [PASS]
  fractional bounds round inwards
  fractional bounds round inwards (3 assertion(s))                              [PASS]
integer (12 assertion(s))                                                       [PASS]
string
  defaults
  defaults (5 assertion(s))                                                     [PASS]
  all keywords are kept
  all keywords are kept (5 assertion(s))                                        [PASS]
  formats
  formats (10 assertion(s))                                                     [PASS]
  pattern, length and known format imply a string
  pattern, length and known format imply a string (8 assertion(s))              [PASS]
string (28 assertion(s))                                                        [PASS]
array
  items with bounds
  items with bounds (4 assertion(s))                                            [PASS]
  no items
  no items (4 assertion(s))                                                     [PASS]
  items imply an array
  items imply an array (2 assertion(s))                                         [PASS]
array (10 assertion(s))                                                         [PASS]
tuple
  prefixItems
  prefixItems (4 assertion(s))                                                  [PASS]
  items as an array
  items as an array (3 assertion(s))                                            [PASS]
tuple (7 assertion(s))                                                          [PASS]
object
  type alone accepts any object
  type alone accepts any object (3 assertion(s))                                [PASS]
  properties
  properties (12 assertion(s))                                                  [PASS]
  unknown required entries are ignored
  unknown required entries are ignored (3 assertion(s))                         [PASS]
  additionalProperties false implies an object
  additionalProperties false implies an object (3 assertion(s))                 [PASS]
  additionalProperties schema
  additionalProperties schema (4 assertion(s))                                  [PASS]
  nested
  nested (5 assertion(s))                                                       [PASS]
object (30 assertion(s))                                                        [PASS]
const and enum
  const
  const (2 assertion(s))                                                        [PASS]
  enum
  enum (6 assertion(s))                                                         [PASS]
  const wins over enum, enum wins over type
  const wins over enum, enum wins over type (3 assertion(s))                    [PASS]
const and enum (11 assertion(s))                                                [PASS]
any_of
  anyOf and oneOf
  anyOf and oneOf (7 assertion(s))                                              [PASS]
  oneOf wins over anyOf and type
  oneOf wins over anyOf and type (3 assertion(s))                               [PASS]
  properties win over oneOf and anyOf
  properties win over oneOf and anyOf (4 assertion(s))                          [PASS]
  type array expands with sibling keywords
  type array expands with sibling keywords (7 assertion(s))                     [PASS]
any_of (21 assertion(s))                                                        [PASS]
all_of
  components
  components (5 assertion(s))                                                   [PASS]
  properties win over allOf
  properties win over allOf (2 assertion(s))                                    [PASS]
  other types ignore allOf
  other types ignore allOf (1 assertion(s))                                     [PASS]
all_of (8 assertion(s))                                                         [PASS]
ref
  target is owned by the document
  target is owned by the document (5 assertion(s))                              [PASS]
  definitions
  definitions (3 assertion(s))                                                  [PASS]
  recursive
  recursive (6 assertion(s))                                                    [PASS]
  pointer through an array
  pointer through an array (3 assertion(s))                                     [PASS]
  targets survive moving the document
  targets survive moving the document (4 assertion(s))                          [PASS]
ref (21 assertion(s))                                                           [PASS]
may_be_string
  leaves
  leaves (8 assertion(s))                                                       [PASS]
  composites
  composites (5 assertion(s))                                                   [PASS]
  ref
  ref (3 assertion(s))                                                          [PASS]
may_be_string (16 assertion(s))                                                 [PASS]
value_types
  leaves
  leaves (7 assertion(s))                                                       [PASS]
  any_of is the union, all_of is the intersection
  any_of is the union, all_of is the intersection (3 assertion(s))              [PASS]
  ref
  ref (1 assertion(s))                                                          [PASS]
value_types (11 assertion(s))                                                   [PASS]
errors
  not a schema
  not a schema (1 assertion(s))                                                 [PASS]
  false schema
  false schema (1 assertion(s))                                                 [PASS]
  type
  type (3 assertion(s))                                                         [PASS]
  ref
  ref (7 assertion(s))                                                          [PASS]
  alternatives
  alternatives (3 assertion(s))                                                 [PASS]
  keywords
  keywords (8 assertion(s))                                                     [PASS]
errors (23 assertion(s))                                                        [PASS]

tests      : 64
assertions : 206
failures   : 0
exceptions : 0
skipped    : 0
```

</details>

| Case | Result |
|---|---|
| `empty schema (2 assertion(s))` | PASS |
| `keywords that do not imply a type (1 assertion(s))` | PASS |
| `boolean true is any (2 assertion(s))` | PASS |
| `any (5 assertion(s))` | PASS |
| `null, boolean, number (3 assertion(s))` | PASS |
| `primitives (3 assertion(s))` | PASS |
| `unbounded (3 assertion(s))` | PASS |
| `inclusive bounds (3 assertion(s))` | PASS |
| `exclusive bounds are folded (3 assertion(s))` | PASS |
| `fractional bounds round inwards (3 assertion(s))` | PASS |
| `integer (12 assertion(s))` | PASS |
| `defaults (5 assertion(s))` | PASS |
| `all keywords are kept (5 assertion(s))` | PASS |
| `formats (10 assertion(s))` | PASS |
| `pattern, length and known format imply a string (8 assertion(s))` | PASS |
| `string (28 assertion(s))` | PASS |
| `items with bounds (4 assertion(s))` | PASS |
| `no items (4 assertion(s))` | PASS |
| `items imply an array (2 assertion(s))` | PASS |
| `array (10 assertion(s))` | PASS |
| `prefixItems (4 assertion(s))` | PASS |
| `items as an array (3 assertion(s))` | PASS |
| `tuple (7 assertion(s))` | PASS |
| `type alone accepts any object (3 assertion(s))` | PASS |
| `properties (12 assertion(s))` | PASS |
| `unknown required entries are ignored (3 assertion(s))` | PASS |
| `additionalProperties false implies an object (3 assertion(s))` | PASS |
| `additionalProperties schema (4 assertion(s))` | PASS |
| `nested (5 assertion(s))` | PASS |
| `object (30 assertion(s))` | PASS |
| `const (2 assertion(s))` | PASS |
| `enum (6 assertion(s))` | PASS |
| `const wins over enum, enum wins over type (3 assertion(s))` | PASS |
| `const and enum (11 assertion(s))` | PASS |
| `anyOf and oneOf (7 assertion(s))` | PASS |
| `oneOf wins over anyOf and type (3 assertion(s))` | PASS |
| `properties win over oneOf and anyOf (4 assertion(s))` | PASS |
| `type array expands with sibling keywords (7 assertion(s))` | PASS |
| `any_of (21 assertion(s))` | PASS |
| `components (5 assertion(s))` | PASS |
| `properties win over allOf (2 assertion(s))` | PASS |
| `other types ignore allOf (1 assertion(s))` | PASS |
| `all_of (8 assertion(s))` | PASS |
| `target is owned by the document (5 assertion(s))` | PASS |
| `definitions (3 assertion(s))` | PASS |
| `recursive (6 assertion(s))` | PASS |
| `pointer through an array (3 assertion(s))` | PASS |
| `targets survive moving the document (4 assertion(s))` | PASS |
| `ref (21 assertion(s))` | PASS |
| `leaves (8 assertion(s))` | PASS |
| `composites (5 assertion(s))` | PASS |
| `ref (3 assertion(s))` | PASS |
| `may_be_string (16 assertion(s))` | PASS |
| `leaves (7 assertion(s))` | PASS |
| `any_of is the union, all_of is the intersection (3 assertion(s))` | PASS |
| `ref (1 assertion(s))` | PASS |
| `value_types (11 assertion(s))` | PASS |
| `not a schema (1 assertion(s))` | PASS |
| `false schema (1 assertion(s))` | PASS |
| `type (3 assertion(s))` | PASS |
| `ref (7 assertion(s))` | PASS |
| `alternatives (3 assertion(s))` | PASS |
| `keywords (8 assertion(s))` | PASS |
| `errors (23 assertion(s))` | PASS |

<a id="on-24"></a>

## 24. test-json-schema-to-grammar · PASS

Convert schemas to grammars.

```sh
/usr/bin/test-json-schema-to-grammar
```

<details>
<summary>Command output · exit 0</summary>

```text
#
# JSON schema conversion
#
- min 0
- min 1
- min 3
- min 9
- min 10
- min 25
- max 30
- min -5
- min -123
- max -5
- max 1
- max 100
- min 0 max 23
- min 15 max 300
- min 5 max 30
- min -123 max 42
- min -10 max 10
- unknown type (failure expected)
Error: JSON schema conversion failed:
JSON schema error at #: unrecognized type kaboom
- invalid type (failure expected)
Error: JSON schema conversion failed:
JSON schema error at #: type must be a string or an array of strings
- empty schema (any value)
- exotic formats
- string
- string w/ min length 1
- string w/ min length 3
- string w/ max length
- string w/ min & max length
- boolean
- integer
- string const
- non-string const
- non-string enum
- string array
- nullable string array
- tuple1
- tuple2
- array with empty items
- array with empty items and prefixItems
- number
- minItems
- maxItems 0
- maxItems 1
- maxItems 2
- min + maxItems
- min + max items with min + max values across zero
- min + max items with min + max values
- simple regexp
- regexp escapes
- regexp quote
- regexp with top-level alternation
- regexp
- required props in original order
- 1 optional prop
- N optional props
- required + optional props each in original order
- additional props
- additional props (true)
- additional props (implicit)
- empty w/o additional props
- required + additional props
- optional + additional props
- required + optional + additional props
- optional props with empty name
- optional props with nested names
- optional props with common prefix
- top-level $ref
- anyOf
- anyOf $ref
- mix of allOf, anyOf and $ref (similar to https://json.schemastore.org/tsconfig.json)
- allOf with enum schema
- allOf with multiple enum schemas
- allOf with an empty integer range (failure expected)
Error: allOf has an empty numeric range
- allOf with plain integer and number schemas
- allOf with a single integer schema
- allOf with bounded integer and number schemas
- conflicting names
- description only (no type) treated as unconstrained
- literal string with escapes
- regexp with non-capturing group
- regexp with nested non-capturing groups
- unanchored regexp
WARNING: JSON schema conversion was incomplete: pattern [0-9]+ is not supported (not anchored with '^' and '$'), accepting any string
- regexp with unsupported shorthand
WARNING: JSON schema conversion was incomplete: pattern ^[0-9]{3}\w$ is not supported (unsupported escape: \w), accepting any string
- regexp with escaped hyphen in a character class
- regexp with escaped hyphen outside a character class
- regexp with unbalanced parentheses (failure expected)
Error: JSON schema conversion failed:
Invalid pattern ^(a$: unbalanced parentheses
- allOf with a $ref cycle (failure expected)
Error: JSON schema is nested more than 128 levels deep
- long property name with additionalProperties (failure expected)
Error: JSON schema property name is longer than 128 chars
- unsupported regexp in a property
WARNING: JSON schema conversion was incomplete: pattern ^(?=a)a$ is not supported (unsupported group syntax), accepting any string
- parsed document
- sub-schema $ref
#
# Check the expectations parse
#
- min 0
- min 1
- min 3
- min 9
- min 10
- min 25
- max 30
- min -5
- min -123
- max -5
- max 1
- max 100
- min 0 max 23
- min 15 max 300
- min 5 max 30
- min -123 max 42
- min -10 max 10
- unknown type (failure expected)
- invalid type (failure expected)
- empty schema (any value)
- exotic formats
- string
- string w/ min length 1
- string w/ min length 3
- string w/ max length
- string w/ min & max length
- boolean
- integer
- string const
- non-string const
- non-string enum
- string array
- nullable string array
- tuple1
- tuple2
- array with empty items
- array with empty items and prefixItems
- number
- minItems
- maxItems 0
- maxItems 1
- maxItems 2
- min + maxItems
- min + max items with min + max values across zero
- min + max items with min + max values
- simple regexp
- regexp escapes
- regexp quote
- regexp with top-level alternation
- regexp
- required props in original order
- 1 optional prop
- N optional props
- required + optional props each in original order
- additional props
- additional props (true)
- additional props (implicit)
- empty w/o additional props
- required + additional props
- optional + additional props
- required + optional + additional props
- optional props with empty name
- optional props with nested names
- optional props with common prefix
- top-level $ref
- anyOf
- anyOf $ref
- mix of allOf, anyOf and $ref (similar to https://json.schemastore.org/tsconfig.json)
- allOf with enum schema
- allOf with multiple enum schemas
- allOf with an empty integer range (failure expected)
- allOf with plain integer and number schemas
- allOf with a single integer schema
- allOf with bounded integer and number schemas
- conflicting names
- description only (no type) treated as unconstrained
- literal string with escapes
- regexp with non-capturing group
- regexp with nested non-capturing groups
- unanchored regexp
- regexp with unsupported shorthand
- regexp with escaped hyphen in a character class
- regexp with escaped hyphen outside a character class
- regexp with unbalanced parentheses (failure expected)
- allOf with a $ref cycle (failure expected)
- long property name with additionalProperties (failure expected)
- unsupported regexp in a property
```

</details>

<a id="on-25"></a>

## 25. test-kv-cache · PASS

Exercise the attention key and value cache.

```sh
/usr/bin/test-kv-cache
```

<details>
<summary>Command output · exit 0</summary>

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_kv_cache: layer   0: dev = CPU
llama_kv_cache: layer   1: dev = CPU
llama_kv_cache: layer   2: dev = CPU
llama_kv_cache: reusing layers:
llama_kv_cache: - layer   0: reuse layer 2, is_swa = 0
llama_kv_cache: - layer   1: no reuse
llama_kv_cache: - layer   2: no reuse
llama_kv_cache:        CPU KV buffer size =     0.00 MiB
llama_kv_cache: size =    0.00 MiB (    32 cells,   3 layers,  1/1 seqs), K (f16):    0.00 MiB, V (f16):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: sharing with layer 2. k = 0x55e70919b3c0, v = 0x55e70919b4c0
llama_kv_cache: layer   1: sharing with layer 1. k = 0x55e70919b1c0, v = 0x55e70919b2c0
llama_kv_cache: size =    0.00 MiB (    32 cells,   2 layers,  1/1 seqs), K (f16):    0.00 MiB, V (f16):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: dev = CPU
llama_kv_cache: layer   1: dev = CPU
llama_kv_cache: layer   2: dev = CPU
llama_kv_cache: reusing layers:
llama_kv_cache: - layer   0: reuse layer 2, is_swa = 0
llama_kv_cache: - layer   1: no reuse
llama_kv_cache: - layer   2: no reuse
llama_kv_cache:        CPU KV buffer size =     0.00 MiB
llama_kv_cache: size =    0.00 MiB (    32 cells,   3 layers,  1/1 seqs), K (f16):    0.00 MiB, V (f8_e4m3):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: sharing with layer 2. k = 0x55e70919b2c0, v = 0x55e70919b3c0
llama_kv_cache: layer   1: sharing with layer 1. k = 0x55e70919b140, v = 0x55e70919b240
llama_kv_cache: size =    0.00 MiB (    32 cells,   2 layers,  1/1 seqs), K (f16):    0.00 MiB, V (f8_e4m3):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: dev = CPU
llama_kv_cache: layer   1: dev = CPU
llama_kv_cache: layer   2: dev = CPU
llama_kv_cache: reusing layers:
llama_kv_cache: - layer   0: reuse layer 2, is_swa = 0
llama_kv_cache: - layer   1: no reuse
llama_kv_cache: - layer   2: no reuse
llama_kv_cache:        CPU KV buffer size =     0.00 MiB
llama_kv_cache: size =    0.00 MiB (    32 cells,   3 layers,  1/1 seqs), K (f8_e4m3):    0.00 MiB, V (f16):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: sharing with layer 2. k = 0x55e709199e40, v = 0x55e709199ec0
llama_kv_cache: layer   1: sharing with layer 1. k = 0x55e709199cc0, v = 0x55e709199d40
llama_kv_cache: size =    0.00 MiB (    32 cells,   2 layers,  1/1 seqs), K (f8_e4m3):    0.00 MiB, V (f16):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: dev = CPU
llama_kv_cache: layer   1: dev = CPU
llama_kv_cache: layer   2: dev = CPU
llama_kv_cache: reusing layers:
llama_kv_cache: - layer   0: reuse layer 2, is_swa = 0
llama_kv_cache: - layer   1: no reuse
llama_kv_cache: - layer   2: no reuse
llama_kv_cache:        CPU KV buffer size =     0.00 MiB
llama_kv_cache: size =    0.00 MiB (    32 cells,   3 layers,  1/1 seqs), K (f8_e4m3):    0.00 MiB, V (f8_e4m3):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: sharing with layer 2. k = 0x55e70919b1c0, v = 0x55e70919b240
llama_kv_cache: layer   1: sharing with layer 1. k = 0x55e70919b0c0, v = 0x55e70919b140
llama_kv_cache: size =    0.00 MiB (    32 cells,   2 layers,  1/1 seqs), K (f8_e4m3):    0.00 MiB, V (f8_e4m3):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: dev = CPU
llama_kv_cache:        CPU KV buffer size =     0.00 MiB
llama_kv_cache: size =    0.00 MiB (    32 cells,   1 layers,  2/1 seqs), K (f16):    0.00 MiB, V (f16):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: dev = CPU
llama_kv_cache:        CPU KV buffer size =     0.00 MiB
llama_kv_cache: size =    0.00 MiB (     8 cells,   1 layers,  2/1 seqs), K (f16):    0.00 MiB, V (f16):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
```

</details>

<a id="on-26"></a>

## 26. test-llama-archs · PASS

Generate model fixtures for supported architectures.

```sh
/usr/bin/test-llama-archs -o /tmp/tester/test-models
```

<details>
<summary>Command output · exit 0</summary>

```text
0.00.040.533 I load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
0.00.042.630 I main: using seed 4251887657, stdev 0.100000
0.00.898.461 I save_models: clip model (dense) is unsupported, skipping
0.00.922.472 I save_models: 'llama dense' -> /tmp/tester/test-models/llama-dense.gguf ... (4.54 MB)
0.01.085.553 I save_models: 'llama MoE' -> /tmp/tester/test-models/llama-moe.gguf ... (6.79 MB)
0.01.112.483 I save_models: 'llama4 MoE' -> /tmp/tester/test-models/llama4-moe.gguf ... (13.30 MB)
0.01.174.110 I save_models: 'deci dense' -> /tmp/tester/test-models/deci-dense.gguf ... (4.54 MB)
0.01.287.180 I save_models: 'falcon dense' -> /tmp/tester/test-models/falcon-dense.gguf ... (3.78 MB)
0.01.335.604 I save_models: 'baichuan dense' -> /tmp/tester/test-models/baichuan-dense.gguf ... (4.53 MB)
0.01.373.540 I save_models: 'grok MoE' -> /tmp/tester/test-models/grok-moe.gguf ... (9.04 MB)
0.01.590.378 I save_models: 'gpt2 dense' -> /tmp/tester/test-models/gpt2-dense.gguf ... (4.04 MB)
0.01.691.377 I save_models: gptj model (dense) is unsupported, skipping
0.01.693.209 I save_models: 'gptneox dense' -> /tmp/tester/test-models/gptneox-dense.gguf ... (3.79 MB)
0.01.736.970 I save_models: 'mpt dense' -> /tmp/tester/test-models/mpt-dense.gguf ... (4.05 MB)
0.01.778.408 I save_models: 'starcoder dense' -> /tmp/tester/test-models/starcoder-dense.gguf ... (4.05 MB)
0.01.803.935 I save_models: 'refact dense' -> /tmp/tester/test-models/refact-dense.gguf ... (4.54 MB)
0.01.970.108 I save_models: 'refact MoE' -> /tmp/tester/test-models/refact-moe.gguf ... (6.79 MB)
0.02.041.963 I save_models: bert model (dense) is unsupported, skipping
0.02.042.177 I save_models: modern-bert model (dense) is unsupported, skipping
0.02.042.178 I save_models: nomic-bert model (dense) is unsupported, skipping
0.02.042.179 I save_models: nomic-bert-moe model (dense) is unsupported, skipping
0.02.042.179 I save_models: neo-bert model (dense) is unsupported, skipping
0.02.042.179 I save_models: jina-bert-v2 model (dense) is unsupported, skipping
0.02.042.180 I save_models: jina-bert-v3 model (dense) is unsupported, skipping
0.02.042.180 I save_models: eurobert model (dense) is unsupported, skipping
0.02.045.312 I save_models: 'bloom dense' -> /tmp/tester/test-models/bloom-dense.gguf ... (3.80 MB)
0.02.068.565 I save_models: 'stablelm dense' -> /tmp/tester/test-models/stablelm-dense.gguf ... (4.54 MB)
0.02.118.083 I save_models: 'qwen dense' -> /tmp/tester/test-models/qwen-dense.gguf ... (3.41 MB)
0.02.159.747 I save_models: 'qwen2 dense' -> /tmp/tester/test-models/qwen2-dense.gguf ... (4.53 MB)
0.02.277.562 I save_models: 'qwen2moe MoE' -> /tmp/tester/test-models/qwen2moe-moe.gguf ... (7.91 MB)
0.02.412.356 I save_models: 'qwen2vl dense' -> /tmp/tester/test-models/qwen2vl-dense.gguf ... (4.53 MB)
0.02.484.851 I save_models: sensenova_u1 model (dense) is unsupported, skipping
0.02.486.390 I save_models: 'qwen3 dense' -> /tmp/tester/test-models/qwen3-dense.gguf ... (3.78 MB)
0.02.552.111 I save_models: 'qwen3moe MoE' -> /tmp/tester/test-models/qwen3moe-moe.gguf ... (6.79 MB)
0.02.597.596 I save_models: 'flint MoE' -> /tmp/tester/test-models/flint-moe.gguf ... (6.23 MB)
0.02.608.237 I save_models: 'qwen3next MoE' -> /tmp/tester/test-models/qwen3next-moe.gguf ... (9.43 MB)
0.02.626.605 I save_models: 'qwen3vl dense' -> /tmp/tester/test-models/qwen3vl-dense.gguf ... (4.54 MB)
0.02.653.287 I save_models: 'qwen3vlmoe MoE' -> /tmp/tester/test-models/qwen3vlmoe-moe.gguf ... (6.79 MB)
0.02.675.259 I save_models: 'qwen35 dense' -> /tmp/tester/test-models/qwen35-dense.gguf ... (5.30 MB)
0.02.690.115 I save_models: 'qwen35moe MoE' -> /tmp/tester/test-models/qwen35moe-moe.gguf ... (8.43 MB)
0.02.697.260 I save_models: clef model (dense) is unsupported, skipping
0.02.697.307 I save_models: clef-omni model (MoE) is unsupported, skipping
0.02.697.307 I save_models: clef2 model (MoE) is unsupported, skipping
0.02.697.308 I save_models: vllm-decision2 model (dense) is unsupported, skipping
0.02.710.221 I save_models: 'clover_moe MoE' -> /tmp/tester/test-models/clover_moe-moe.gguf ... (12.93 MB)
0.03.850.324 I save_models: 'qwen4exp MoE' -> /tmp/tester/test-models/qwen4exp-moe.gguf ... (18.35 MB)
0.04.015.023 I save_models: 'phi2 dense' -> /tmp/tester/test-models/phi2-dense.gguf ... (3.79 MB)
0.04.093.896 I save_models: 'phi3 dense' -> /tmp/tester/test-models/phi3-dense.gguf ... (4.53 MB)
0.04.212.059 I save_models: 'phimoe MoE' -> /tmp/tester/test-models/phimoe-moe.gguf ... (6.80 MB)
0.04.350.184 I save_models: 'plamo dense' -> /tmp/tester/test-models/plamo-dense.gguf ... (4.53 MB)
0.04.428.468 I save_models: 'plamo2 dense' -> /tmp/tester/test-models/plamo2-dense.gguf ... (5.67 MB)
0.04.641.902 I save_models: 'plamo3 dense' -> /tmp/tester/test-models/plamo3-dense.gguf ... (4.53 MB)
0.04.942.325 I save_models: 'codeshell dense' -> /tmp/tester/test-models/codeshell-dense.gguf ... (3.80 MB)
0.05.074.265 I save_models: 'orion dense' -> /tmp/tester/test-models/orion-dense.gguf ... (4.54 MB)
0.05.182.463 I save_models: 'internlm2 dense' -> /tmp/tester/test-models/internlm2-dense.gguf ... (4.53 MB)
0.05.211.194 I save_models: 'minicpm dense' -> /tmp/tester/test-models/minicpm-dense.gguf ... (4.54 MB)
0.05.262.786 I save_models: 'minicpm MoE' -> /tmp/tester/test-models/minicpm-moe.gguf ... (6.79 MB)
0.05.335.272 I save_models: 'minicpm3 dense' -> /tmp/tester/test-models/minicpm3-dense.gguf ... (7.29 MB)
0.05.375.550 I save_models: 'gemma dense' -> /tmp/tester/test-models/gemma-dense.gguf ... (4.41 MB)
0.05.384.802 I save_models: 'gemma2 dense' -> /tmp/tester/test-models/gemma2-dense.gguf ... (4.41 MB)
0.05.390.575 I save_models: 'gemma3 dense' -> /tmp/tester/test-models/gemma3-dense.gguf ... (4.54 MB)
0.05.407.284 I save_models: gemma3n model (dense) is unsupported, skipping
0.07.550.117 I save_models: 'gemma4 dense' -> /tmp/tester/test-models/gemma4-dense.gguf ... (23.46 MB)
0.08.806.316 I save_models: 'gemma4 MoE' -> /tmp/tester/test-models/gemma4-moe.gguf ... (46.03 MB)
0.11.503.633 I save_models: gemma-embedding model (dense) is unsupported, skipping
0.11.503.662 I save_models: gemma-embedding2 model (dense) is unsupported, skipping
0.11.510.212 I save_models: 'starcoder2 dense' -> /tmp/tester/test-models/starcoder2-dense.gguf ... (3.80 MB)
0.11.933.919 I save_models: 'mamba dense' -> /tmp/tester/test-models/mamba-dense.gguf ... (4.82 MB)
0.12.343.908 I save_models: 'mamba2 dense' -> /tmp/tester/test-models/mamba2-dense.gguf ... (4.32 MB)
0.12.383.844 I save_models: 'maple MoE' -> /tmp/tester/test-models/maple-moe.gguf ... (6.79 MB)
0.12.453.991 I save_models: 'jamba dense' -> /tmp/tester/test-models/jamba-dense.gguf ... (5.80 MB)
0.12.853.595 I save_models: 'falcon-h1 dense' -> /tmp/tester/test-models/falcon-h1-dense.gguf ... (8.59 MB)
0.13.096.732 I save_models: 'xverse dense' -> /tmp/tester/test-models/xverse-dense.gguf ... (4.53 MB)
0.13.305.424 I save_models: 'command-r dense' -> /tmp/tester/test-models/command-r-dense.gguf ... (4.53 MB)
0.13.544.706 I save_models: 'cohere2 dense' -> /tmp/tester/test-models/cohere2-dense.gguf ... (4.53 MB)
0.13.668.306 I save_models: 'cohere2moe MoE' -> /tmp/tester/test-models/cohere2moe-moe.gguf ... (6.22 MB)
0.13.847.900 I save_models: 'dbrx MoE' -> /tmp/tester/test-models/dbrx-moe.gguf ... (6.78 MB)
0.14.308.964 I save_models: 'olmo dense' -> /tmp/tester/test-models/olmo-dense.gguf ... (4.53 MB)
0.14.669.055 I save_models: 'olmo2 dense' -> /tmp/tester/test-models/olmo2-dense.gguf ... (4.54 MB)
0.14.947.926 I save_models: 'olmoe MoE' -> /tmp/tester/test-models/olmoe-moe.gguf ... (6.79 MB)
0.15.290.234 I save_models: 'muse-glimmer dense' -> /tmp/tester/test-models/muse-glimmer-dense.gguf ... (4.54 MB)
0.15.433.338 I save_models: 'muse-spark MoE' -> /tmp/tester/test-models/muse-spark-moe.gguf ... (5.55 MB)
0.15.503.904 I save_models: 'openelm dense' -> /tmp/tester/test-models/openelm-dense.gguf ... (4.40 MB)
0.15.592.200 I save_models: 'arctic MoE' -> /tmp/tester/test-models/arctic-moe.gguf ... (8.29 MB)
0.15.707.345 I save_models: 'deepseek MoE' -> /tmp/tester/test-models/deepseek-moe.gguf ... (6.79 MB)
0.16.118.302 I save_models: 'deepseek2 MoE' -> /tmp/tester/test-models/deepseek2-moe.gguf ... (21.69 MB)
0.16.641.137 I save_models: deepseek2-ocr model (dense) is unsupported, skipping
0.18.573.664 I save_models: 'deepseek32 MoE' -> /tmp/tester/test-models/deepseek32-moe.gguf ... (36.41 MB)
0.22.796.887 I save_models: 'deepseek4 MoE' -> /tmp/tester/test-models/deepseek4-moe.gguf ... (81.76 MB)
0.28.647.005 I save_models: 'deepseek41 MoE' -> /tmp/tester/test-models/deepseek41-moe.gguf ... (128.52 MB)
0.30.437.066 I save_models: 'xing4_0 MoE' -> /tmp/tester/test-models/xing4_0-moe.gguf ... (4.41 MB)
0.30.737.837 I save_models: 'chatglm dense' -> /tmp/tester/test-models/chatglm-dense.gguf ... (4.53 MB)
0.30.792.843 I save_models: 'glm4 dense' -> /tmp/tester/test-models/glm4-dense.gguf ... (4.54 MB)
0.30.935.318 I save_models: 'glm4moe MoE' -> /tmp/tester/test-models/glm4moe-moe.gguf ... (6.79 MB)
0.32.000.361 I save_models: 'glm-dsa MoE' -> /tmp/tester/test-models/glm-dsa-moe.gguf ... (36.41 MB)
0.32.295.847 I save_models: bitnet model (dense) is unsupported, skipping
0.32.295.860 I save_models: t5 model (dense) is unsupported, skipping
0.32.295.894 I save_models: t5encoder model (dense) is unsupported, skipping
0.32.295.895 I save_models: cohere_asr_v2 model (dense) is unsupported, skipping
0.32.299.011 I save_models: 'jais dense' -> /tmp/tester/test-models/jais-dense.gguf ... (4.55 MB)
0.32.341.566 I save_models: 'jais2 dense' -> /tmp/tester/test-models/jais2-dense.gguf ... (3.80 MB)
0.32.375.239 I save_models: 'nemotron dense' -> /tmp/tester/test-models/nemotron-dense.gguf ... (3.80 MB)
0.32.444.358 I save_models: 'nemotron_h dense' -> /tmp/tester/test-models/nemotron_h-dense.gguf ... (4.06 MB)
0.32.487.486 I save_models: 'nemotron_h_moe dense' -> /tmp/tester/test-models/nemotron_h_moe-dense.gguf ... (4.06 MB)
0.32.511.286 I save_models: 'metis16 MoE' -> /tmp/tester/test-models/metis16-moe.gguf ... (7.09 MB)
0.32.765.330 I save_models: 'exaone dense' -> /tmp/tester/test-models/exaone-dense.gguf ... (4.53 MB)
0.32.958.843 I save_models: 'exaone4 dense' -> /tmp/tester/test-models/exaone4-dense.gguf ... (4.54 MB)
0.33.196.002 I save_models: 'exaone-moe MoE' -> /tmp/tester/test-models/exaone-moe-moe.gguf ... (6.23 MB)
0.33.452.289 I save_models: rwkv6 model (dense) is unsupported, skipping
0.33.452.290 I save_models: rwkv6qwen2 model (dense) is unsupported, skipping
0.33.452.290 I save_models: rwkv7 model (dense) is unsupported, skipping
0.33.452.290 I save_models: arwkv7 model (dense) is unsupported, skipping
0.33.455.340 I save_models: 'granite dense' -> /tmp/tester/test-models/granite-dense.gguf ... (4.54 MB)
0.33.618.793 I save_models: 'granite MoE' -> /tmp/tester/test-models/granite-moe.gguf ... (7.91 MB)
0.33.716.104 I save_models: 'granitemoe dense' -> /tmp/tester/test-models/granitemoe-dense.gguf ... (4.54 MB)
0.33.761.656 I save_models: 'granitemoe MoE' -> /tmp/tester/test-models/granitemoe-moe.gguf ... (7.92 MB)
0.33.976.160 I save_models: 'granitehybrid dense' -> /tmp/tester/test-models/granitehybrid-dense.gguf ... (5.56 MB)
0.34.081.570 I save_models: graniteswitch model (dense) is unsupported, skipping
0.34.095.156 I save_models: 'granite_swa dense' -> /tmp/tester/test-models/granite_swa-dense.gguf ... (4.54 MB)
0.34.104.792 I save_models: chameleon model (dense) is unsupported, skipping
0.34.104.801 I save_models: wavtokenizer-dec model (dense) is unsupported, skipping
0.34.104.802 I save_models: plm model (dense) is unsupported, skipping
0.34.124.583 I save_models: 'bailingmoe MoE' -> /tmp/tester/test-models/bailingmoe-moe.gguf ... (9.04 MB)
0.34.301.558 I save_models: 'bailingmoe2 MoE' -> /tmp/tester/test-models/bailingmoe2-moe.gguf ... (6.22 MB)
0.34.397.357 I save_models: 'bailingmoe3 MoE' -> /tmp/tester/test-models/bailingmoe3-moe.gguf ... (2.99 MB)
0.34.479.613 I save_models: 'dots1 MoE' -> /tmp/tester/test-models/dots1-moe.gguf ... (6.79 MB)
0.34.600.360 I save_models: 'dots3note MoE' -> /tmp/tester/test-models/dots3note-moe.gguf ... (20.32 MB)
0.34.673.399 I save_models: 'arcee dense' -> /tmp/tester/test-models/arcee-dense.gguf ... (3.78 MB)
0.34.736.034 I save_models: 'afmoe MoE' -> /tmp/tester/test-models/afmoe-moe.gguf ... (6.79 MB)
0.34.782.830 I save_models: 'minicpm5_moe MoE' -> /tmp/tester/test-models/minicpm5_moe-moe.gguf ... (6.78 MB)
0.34.809.604 I save_models: 'laguna MoE' -> /tmp/tester/test-models/laguna-moe.gguf ... (3.43 MB)
0.34.820.610 I save_models: 'ernie4_5 MoE' -> /tmp/tester/test-models/ernie4_5-moe.gguf ... (4.54 MB)
0.34.838.392 I save_models: 'ernie4_5-moe MoE' -> /tmp/tester/test-models/ernie4_5-moe-moe.gguf ... (6.23 MB)
0.34.994.999 I save_models: 'hunyuan-moe MoE' -> /tmp/tester/test-models/hunyuan-moe-moe.gguf ... (7.92 MB)
0.35.199.789 I save_models: 'hunyuan-dense dense' -> /tmp/tester/test-models/hunyuan-dense-dense.gguf ... (4.54 MB)
0.35.237.027 I save_models: 'hunyuan_vl dense' -> /tmp/tester/test-models/hunyuan_vl-dense.gguf ... (4.54 MB)
0.35.265.202 I save_models: 'hy_v3 MoE' -> /tmp/tester/test-models/hy_v3-moe.gguf ... (10.17 MB)
0.35.515.112 I save_models: 'hy_v4 MoE' -> /tmp/tester/test-models/hy_v4-moe.gguf ... (20.51 MB)
0.35.686.595 I save_models: 'hy_v4_flash MoE' -> /tmp/tester/test-models/hy_v4_flash-moe.gguf ... (11.92 MB)
0.35.897.417 I save_models: 'smollm3 dense' -> /tmp/tester/test-models/smollm3-dense.gguf ... (4.53 MB)
0.35.946.080 I save_models: 'gpt-oss MoE' -> /tmp/tester/test-models/gpt-oss-moe.gguf ... (6.81 MB)
0.35.998.469 I save_models: 'lfm2 dense' -> /tmp/tester/test-models/lfm2-dense.gguf ... (4.53 MB)
0.36.062.536 I save_models: 'lfm2moe MoE' -> /tmp/tester/test-models/lfm2moe-moe.gguf ... (5.66 MB)
0.36.135.555 I save_models: 'lfm3 dense' -> /tmp/tester/test-models/lfm3-dense.gguf ... (6.68 MB)
0.36.236.254 I save_models: 'zaya1 MoE' -> /tmp/tester/test-models/zaya1-moe.gguf ... (9.33 MB)
0.36.307.378 I save_models: 'dream dense' -> /tmp/tester/test-models/dream-dense.gguf ... (4.53 MB)
0.36.336.311 I save_models: 'smallthinker MoE' -> /tmp/tester/test-models/smallthinker-moe.gguf ... (6.79 MB)
0.36.419.307 I save_models: 'llada dense' -> /tmp/tester/test-models/llada-dense.gguf ... (4.54 MB)
0.36.485.027 I save_models: 'llada-moe MoE' -> /tmp/tester/test-models/llada-moe-moe.gguf ... (6.79 MB)
0.36.493.384 I save_models: 'seed_oss dense' -> /tmp/tester/test-models/seed_oss-dense.gguf ... (4.53 MB)
0.36.512.603 I save_models: 'grovemoe MoE' -> /tmp/tester/test-models/grovemoe-moe.gguf ... (8.29 MB)
0.36.540.194 I save_models: 'apertus dense' -> /tmp/tester/test-models/apertus-dense.gguf ... (3.78 MB)
0.36.554.950 I save_models: 'minimax-m2 MoE' -> /tmp/tester/test-models/minimax-m2-moe.gguf ... (6.79 MB)
0.36.567.506 I save_models: 'cogvlm dense' -> /tmp/tester/test-models/cogvlm-dense.gguf ... (8.78 MB)
0.36.651.373 I save_models: 'rnd1 MoE' -> /tmp/tester/test-models/rnd1-moe.gguf ... (6.79 MB)
0.36.789.924 I save_models: 'pangu-embedded dense' -> /tmp/tester/test-models/pangu-embedded-dense.gguf ... (4.54 MB)
0.36.801.923 I save_models: 'mistral3 dense' -> /tmp/tester/test-models/mistral3-dense.gguf ... (4.54 MB)
0.36.815.052 I save_models: 'mistral3 MoE' -> /tmp/tester/test-models/mistral3-moe.gguf ... (6.79 MB)
0.36.908.924 I save_models: 'mistral4 MoE' -> /tmp/tester/test-models/mistral4-moe.gguf ... (4.22 MB)
0.37.006.189 I save_models: 'mistral-large4 MoE' -> /tmp/tester/test-models/mistral-large4-moe.gguf ... (18.96 MB)
0.37.178.767 I save_models: 'paddleocr MoE' -> /tmp/tester/test-models/paddleocr-moe.gguf ... (4.54 MB)
0.37.200.027 I save_models: 'mimo2 MoE' -> /tmp/tester/test-models/mimo2-moe.gguf ... (9.04 MB)
0.37.211.048 I save_models: step35 model (MoE) is unsupported, skipping
0.37.213.110 I save_models: 'spark2_5 dense' -> /tmp/tester/test-models/spark2_5-dense.gguf ... (4.54 MB)
0.37.264.626 I save_models: llama-embed model (dense) is unsupported, skipping
0.37.264.633 I save_models: llama-embed model (MoE) is unsupported, skipping
0.37.266.794 I save_models: 'maincoder dense' -> /tmp/tester/test-models/maincoder-dense.gguf ... (4.54 MB)
0.37.375.396 I save_models: 'maion-coder MoE' -> /tmp/tester/test-models/maion-coder-moe.gguf ... (7.74 MB)
0.37.446.936 I save_models: 'kimi-linear MoE' -> /tmp/tester/test-models/kimi-linear-moe.gguf ... (2.73 MB)
0.37.727.937 I save_models: 'kimi-k3 MoE' -> /tmp/tester/test-models/kimi-k3-moe.gguf ... (3.73 MB)
0.37.825.938 I save_models: 'kimi-k31 MoE' -> /tmp/tester/test-models/kimi-k31-moe.gguf ... (19.83 MB)
0.37.863.479 I save_models: 'raon1 MoE' -> /tmp/tester/test-models/raon1-moe.gguf ... (3.27 MB)
0.38.321.752 I save_models: 'glm5-next MoE' -> /tmp/tester/test-models/glm5-next-moe.gguf ... (41.39 MB)
0.38.488.476 I save_models: 'talkie dense' -> /tmp/tester/test-models/talkie-dense.gguf ... (4.53 MB)
0.38.506.188 I save_models: 'mellum MoE' -> /tmp/tester/test-models/mellum-moe.gguf ... (6.79 MB)
0.38.537.235 I save_models: 'minimax-m3 MoE' -> /tmp/tester/test-models/minimax-m3-moe.gguf ... (7.16 MB)
0.38.561.243 I save_models: 'nanbeige dense' -> /tmp/tester/test-models/nanbeige-dense.gguf ... (4.53 MB)
0.38.585.060 I save_models: 'qwen3tts dense' -> /tmp/tester/test-models/qwen3tts-dense.gguf ... (10.35 MB)
0.38.667.863 I save_models: 'pockettts dense' -> /tmp/tester/test-models/pockettts-dense.gguf ... (3.66 MB)
0.38.698.139 I save_models: 'moshi dense' -> /tmp/tester/test-models/moshi-dense.gguf ... (4.53 MB)
0.38.717.771 I save_models: 'zonos3 MoE' -> /tmp/tester/test-models/zonos3-moe.gguf ... (4.93 MB)
0.38.738.153 I save_models: kokoro model (dense) is unsupported, skipping
0.38.738.154 I save_models: tiny-voca model (dense) is unsupported, skipping
0.38.743.970 I save_models: 'minimax-01 MoE' -> /tmp/tester/test-models/minimax-01-moe.gguf ... (7.04 MB)
0.38.758.977 I save_models: 'hrm_text dense' -> /tmp/tester/test-models/hrm_text-dense.gguf ... (5.03 MB)
0.38.764.768 I save_models: 'k2-horizon dense' -> /tmp/tester/test-models/k2-horizon-dense.gguf ... (5.03 MB)
0.38.775.492 I save_models: 'k2-horizon MoE' -> /tmp/tester/test-models/k2-horizon-moe.gguf ... (6.97 MB)
0.38.874.081 I save_models: 'beam MoE' -> /tmp/tester/test-models/beam-moe.gguf ... (32.45 MB)
0.39.042.365 I save_models: 'ergo MoE' -> /tmp/tester/test-models/ergo-moe.gguf ... (4.92 MB)
0.39.143.214 I save_models: 'bienenelfe1 MoE' -> /tmp/tester/test-models/bienenelfe1-moe.gguf ... (7.92 MB)
0.39.151.279 I save_models: kolibri1 model (dense) is unsupported, skipping
0.39.154.979 I save_models: 'limite dense' -> /tmp/tester/test-models/limite-dense.gguf ... (7.89 MB)
0.39.172.306 I save_models: 'ricursive dense' -> /tmp/tester/test-models/ricursive-dense.gguf ... (4.53 MB)
0.39.272.997 I save_models: 'inkling2 MoE' -> /tmp/tester/test-models/inkling2-moe.gguf ... (1.38 MB)
0.39.278.518 I save_models: inkling2_loop model (MoE) is unsupported, skipping
0.39.284.540 I save_models: 'domynedge dense' -> /tmp/tester/test-models/domynedge-dense.gguf ... (4.04 MB)
```

</details>

<a id="on-27"></a>

## 27. test-llama-context · 19 cases · 12 passed, 7 skipped

Exercise inference contexts.

```sh
/usr/bin/test-llama-context -m /bundle/stories15M-q4_0.gguf
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/x86_64-on-27.log.gz)

```text
threads: 4
0.00.058.358 W load: empty token at index 30143
0.00.059.732 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.00.059.755 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.00.080.667 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.121.033 I cmn  common_promp: saved session before last token to dump_state.stories15M-q4_0.gguf.bin, n_new = 100
baseline        \x1b[1;32mOK\x1b[0m
0.00.254.270 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
seq_rm          \x1b[1;32mOK\x1b[0m
0.00.324.017 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
state_load      \x1b[1;32mOK\x1b[0m
0.00.463.952 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
cp_h            \x1b[1;32mOK\x1b[0m
0.00.601.911 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
cp_d            \x1b[1;32mOK\x1b[0m
0.00.728.114 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
cp_h_s          \x1b[1;32mOK\x1b[0m
0.00.765.059 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
cp_d_s          \x1b[1;32mOK\x1b[0m
0.00.811.785 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
rt              \x1b[1;32mOK\x1b[0m
0.00.861.783 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
ps              \x1b[1;32mOK\x1b[0m
0.00.917.326 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.965.041 E state_read_data: mismatched key type (1 != -1, layer 1)
0.00.965.264 E state_seq_set_data: error loading state: failed to restore kv cache
0.01.019.748 E state_read_data: mismatched key type (1 != -1, layer 1)
0.01.019.936 E llama_state_seq_load_file: error loading sequence state file: failed to restore kv cache
0.01.060.238 E state_seq_set_data: error loading state: wrong sequence state magic
0.01.060.272 E state_seq_set_data: error loading state: unexpectedly reached end of buffer
0.01.060.273 E state_seq_set_data: error loading state: unexpectedly reached end of buffer
0.01.060.280 E state_seq_set_data: error loading state: no device state stored for seq_id 3
0.01.060.287 E state_seq_set_data: error loading state: unexpectedly reached end of buffer
rf              \x1b[1;32mOK\x1b[0m
rot             \x1b[1;33mSKIP\x1b[0m  no supported quantized KV cache type combination
0.01.070.020 E llama_init_from_model: K cache type q8_0 with block size 32 does not divide n_embd_head_k=48
0.01.070.495 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.01.076.753 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
frag            \x1b[1;32mOK\x1b[0m
0.01.275.873 W load: empty token at index 30143
0.01.277.141 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.01.277.358 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.01.305.090 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
noalloc         \x1b[1;32mOK\x1b[0m
comp_padding    \x1b[1;33mSKIP\x1b[0m  requires DeepSeek V4 or V4.1
rollback        \x1b[1;33mSKIP\x1b[0m  not a recurrent model
rollback_bound  \x1b[1;33mSKIP\x1b[0m  not a recurrent model
replay          \x1b[1;33mSKIP\x1b[0m  not a recurrent model
shared          \x1b[1;33mSKIP\x1b[0m  not a recurrent model
clear           \x1b[1;33mSKIP\x1b[0m  not a recurrent model

cases    : 19
passed   : 12
skipped  : 7
failed   : 0
```

</details>

| Case | Result |
|---|---|
| `baseline` | PASS |
| `seq_rm` | PASS |
| `state_load` | PASS |
| `cp_h` | PASS |
| `cp_d` | PASS |
| `cp_h_s` | PASS |
| `cp_d_s` | PASS |
| `rt` | PASS |
| `ps` | PASS |
| `rf` | PASS |
| `rot · no supported quantized KV cache type combination` | SKIP |
| `frag` | PASS |
| `noalloc` | PASS |
| `comp_padding · requires DeepSeek V4 or V4.1` | SKIP |
| `rollback · not a recurrent model` | SKIP |
| `rollback_bound · not a recurrent model` | SKIP |
| `replay · not a recurrent model` | SKIP |
| `shared · not a recurrent model` | SKIP |
| `clear · not a recurrent model` | SKIP |

<a id="on-28"></a>

## 28. test-llama-grammar · PASS

Match tokens against a grammar.

```sh
/usr/bin/test-llama-grammar
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-29"></a>

## 29. test-llama-mmap · 6 passed

Map model files into memory.

```sh
/usr/bin/test-llama-mmap
```

<details>
<summary>Command output · exit 0</summary>

```text
impl: file '/tmp/test-llama-mmap-2041324925793641.bin' opened with direct I/O (alignment: 4096 bytes)
impl: file '/tmp/test-llama-mmap-2041324925793641.bin' opened with direct I/O (alignment: 4096 bytes)
test_pattern
test_pattern (2 assertion(s))                                                   [PASS]
write_test_file
write_test_file                                                                 [PASS]
llama_file.buffered
llama_file.buffered (238 assertion(s))                                          [PASS]
llama_file.direct
llama_file.direct (238 assertion(s))                                            [PASS]
llama_file.direct_fallback
llama_file.direct_fallback (6 assertion(s))                                     [PASS]
llama_mmap
llama_mmap (5 assertion(s))                                                     [PASS]

tests      : 6
assertions : 489
failures   : 0
exceptions : 0
skipped    : 0
```

</details>

| Case | Result |
|---|---|
| `test_pattern (2 assertion(s))` | PASS |
| `write_test_file` | PASS |
| `llama_file.buffered (238 assertion(s))` | PASS |
| `llama_file.direct (238 assertion(s))` | PASS |
| `llama_file.direct_fallback (6 assertion(s))` | PASS |
| `llama_mmap (5 assertion(s))` | PASS |

<a id="on-30"></a>

## 30. test-log · PASS

[Command, output and results](details/x86_64-on-30.md)

<a id="on-31"></a>

## 31. test-model-load-cancel · PASS

Cancel model loading.

```sh
/usr/bin/test-model-load-cancel
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/x86_64-on-31.log.gz)

```text
\x1b[33mWARNING: No model file provided. Skipping this test. Set LLAMACPP_TEST_MODELFILE=<gguf_model_path> to silence this warning and run this test.
\x1b[0m
```

</details>

<a id="on-32"></a>

## 32. test-model-resolution · PASS

Resolve model references.

```sh
/usr/bin/test-model-resolution
```

<details>
<summary>Command output · exit 0</summary>

```text
test-model-resolution: plan resolution on 22 cases
  flat exact tag
  flat default
  unsloth fallback
  flat hf_file
  flat missing hf_file
  subdir shards
  hole tag sidecar
  hole tag alone
  hole default anchor
  unsloth suffix mtp
  vendor prefix
  twins f16 tag
  twins bf16 tag
  twins q4_xs tag
  twins iq4_xs tag
  q4k default
  q4k tag
  kq default
  kq q4_k tag
  quad exact tag
  spark default anchor
  spark tag sidecar
test-model-resolution: plan partials
test-model-resolution: sidecar removal
test-model-resolution: shared removal
test-model-resolution: real listings on 172 repos
test-model-resolution: end-to-end assembly
test-model-resolution: all tests OK
```

</details>

<a id="on-33"></a>

## 33. test-moe-cache-ops · PASS

Check expert cache operations.

```sh
/usr/bin/test-moe-cache-ops
```

<details>
<summary>Command output · exit 0</summary>

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
CPU (Intel(R) Core(TM) i5-1038NG7 CPU @ 2.00GHz)
  14 of 14 not supported
0 passed, 0 failed
```

</details>

<a id="on-34"></a>

## 34. test-mtmd-c-api · PASS

Use the multimodal C API.

```sh
/usr/bin/test-mtmd-c-api
```

<details>
<summary>Command output · exit 0</summary>

```text
mtmd_input_chunk_save: out_buf is too small, need 42 bytes, got 1
mtmd_input_chunk_load: read OOB
mtmd_input_chunk_save: out_buf is too small, need 674 bytes, got 1
mtmd_input_chunk_load: read OOB
mtmd_tokenize_from_parts: part 0 must have either text or bitmap set, not both
mtmd_tokenize_from_parts: part 0 must have either text or bitmap set, not both
mtmd_tokenize_from_parts: part 0 has null text pointer


Testing libmtmd C API...
--------

Default image marker: (null)
Total tokens in chunks: 261
Number of chunks: 2
Chunk 0 type: 0
    Text chunk with 5 tokens
    > Token 0: 1
    > Token 1: 2
    > Token 2: 3
    > Token 3: 4
    > Token 4: 5
Chunk 1 type: 1
    Image chunk with 256 tokens
    Image size: 256 x 256
    Image ID: image_1
    Chunk 0: save query rc = 0, expected_len = 42
    Chunk 0: save into too-small buffer rc = -1 (expect non-zero)
    Chunk 0: load from truncated buffer = (nil) (expect NULL)
    Chunk 0: loaded 5 text tokens (orig 5), first token 1 (orig 1)
    Chunk 1: save query rc = 0, expected_len = 674
    Chunk 1: save into too-small buffer rc = -1 (expect non-zero)
    Chunk 1: load from truncated buffer = (nil) (expect NULL)
    Chunk 1: loaded id 'image_1' (orig 'image_1')
Chunk save/load round-trip OK
tokenize part with both text and bitmap rc = 1 (expect 1)
tokenize part with neither text nor bitmap rc = 1 (expect 1)
tokenize part with null text pointer rc = 1 (expect 1)


DONE: test libmtmd C API...
```

</details>

<a id="on-35"></a>

## 35. test-mtmd-impl · 30 cases · 28 passed, 2 failed

Check image and audio preprocessing.

```sh
/usr/bin/test-mtmd-impl
```

<details>
<summary>Command output · exit 1</summary>

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
video_open: the video decoder failed to open the video
video_open: the video decoder failed to open the video
mtmd_helper_bitmap_init_impl: failed to decode buffer as either image/audio/video
mtmd_helper_resampler_init: invalid sample rate 0 -> 16000
test_image_preprocessor_longest_edge
test_image_preprocessor_longest_edge (8 assertion(s))                           [PASS]
test_image_preprocessor_dyn_size
test_image_preprocessor_dyn_size (10 assertion(s))                              [PASS]
test_image_preprocessor_qwen3vl_video
test_image_preprocessor_qwen3vl_video (18 assertion(s))                         [PASS]
test_image_preprocessor_lfm3vl_input_max_pixels
test_image_preprocessor_lfm3vl_input_max_pixels (8 assertion(s))                [PASS]
test_image_preprocessor_lfm2
test_image_preprocessor_lfm2 (14 assertion(s))                                  [PASS]
test_image_preprocessor_lfm2_torch_resize
test_image_preprocessor_lfm2_torch_resize (4 assertion(s))                      [PASS]
test_image_preprocessor_inkling2v
test_image_preprocessor_inkling2v (38 assertion(s))                             [PASS]
test_temporal_merge_grouping
test_temporal_merge_grouping (24 assertion(s))                                  [PASS]
test_decoder_pos_minicpmv4_7
test_decoder_pos_minicpmv4_7 (362 assertion(s))                                 [PASS]
test_video_config
test_video_config (20 assertion(s))                                             [PASS]
test_video_sequence_qwen3vl
test_video_sequence_qwen3vl (12 assertion(s))                                   [PASS]
test_video_sequence_lfm3_omni
test_video_sequence_lfm3_omni (2 assertion(s))                                  [PASS]
test_video_sequence_sample_by_index
test_video_sequence_sample_by_index (6 assertion(s))                            [PASS]
test_helper_image_formats
test_helper_image_formats (66 assertion(s))                                     [PASS]
test_helper_image_jpeg
ASSERTION FAILED : JPEG fixture is readable: /home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/../tools/mtmd/test-1.jpeg
test_helper_image_jpeg (1 of 1 assertion(s) failed)                             [FAIL]
test_helper_image_malformed
test_helper_image_malformed (2 assertion(s))                                    [PASS]
test_audio_resample_sinc
test_audio_resample_sinc (16 assertion(s))                                      [PASS]
test_audio_preprocessor_whisper_chunks
test_audio_preprocessor_whisper_chunks (72 assertion(s))                        [PASS]
test_audio_preprocessor_qwen3a_tail
test_audio_preprocessor_qwen3a_tail (30 assertion(s))                           [PASS]
test_audio_embd_pad_rows
test_audio_embd_pad_rows (7 assertion(s))                                       [PASS]
test_audio_preprocessor_conformer
test_audio_preprocessor_conformer (18 assertion(s))                             [PASS]
test_audio_preprocessor_threads
test_audio_preprocessor_threads (6 assertion(s))                                [PASS]
test_audio_log_mel_precision
test_audio_log_mel_precision (2 assertion(s))                                   [PASS]
test_audio_log_mel_blocks
test_audio_log_mel_blocks (3 assertion(s))                                      [PASS]
test_audio_fft
test_audio_fft (36 assertion(s))                                                [PASS]
test_helper_resampler
test_helper_resampler (19 assertion(s))                                         [PASS]
test_kokoro_tts_template
ASSERTION FAILED : template file is readable: /home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/../models/templates/hexgrad-Kokoro-82M-tts.jinja
test_kokoro_tts_template (1 of 1 assertion(s) failed)                           [FAIL]
test_fish_dac_chunks
test_fish_dac_chunks (55 assertion(s))                                          [PASS]
test_kokoro_istft
test_kokoro_istft (2 assertion(s))                                              [PASS]
test_qwen3a_tokens_for_frames
test_qwen3a_tokens_for_frames (10 assertion(s))                                 [PASS]

tests      : 30
assertions : 872
failures   : 2
exceptions : 0
skipped    : 0
```

</details>

The JPEG and Kokoro cases look for their input files under the build directory.

| Case | Result |
|---|---|
| `test_image_preprocessor_longest_edge (8 assertion(s))` | PASS |
| `test_image_preprocessor_dyn_size (10 assertion(s))` | PASS |
| `test_image_preprocessor_qwen3vl_video (18 assertion(s))` | PASS |
| `test_image_preprocessor_lfm3vl_input_max_pixels (8 assertion(s))` | PASS |
| `test_image_preprocessor_lfm2 (14 assertion(s))` | PASS |
| `test_image_preprocessor_lfm2_torch_resize (4 assertion(s))` | PASS |
| `test_image_preprocessor_inkling2v (38 assertion(s))` | PASS |
| `test_temporal_merge_grouping (24 assertion(s))` | PASS |
| `test_decoder_pos_minicpmv4_7 (362 assertion(s))` | PASS |
| `test_video_config (20 assertion(s))` | PASS |
| `test_video_sequence_qwen3vl (12 assertion(s))` | PASS |
| `test_video_sequence_lfm3_omni (2 assertion(s))` | PASS |
| `test_video_sequence_sample_by_index (6 assertion(s))` | PASS |
| `test_helper_image_formats (66 assertion(s))` | PASS |
| `test_helper_image_jpeg (1 of 1 assertion(s) failed)` | FAIL |
| `test_helper_image_malformed (2 assertion(s))` | PASS |
| `test_audio_resample_sinc (16 assertion(s))` | PASS |
| `test_audio_preprocessor_whisper_chunks (72 assertion(s))` | PASS |
| `test_audio_preprocessor_qwen3a_tail (30 assertion(s))` | PASS |
| `test_audio_embd_pad_rows (7 assertion(s))` | PASS |
| `test_audio_preprocessor_conformer (18 assertion(s))` | PASS |
| `test_audio_preprocessor_threads (6 assertion(s))` | PASS |
| `test_audio_log_mel_precision (2 assertion(s))` | PASS |
| `test_audio_log_mel_blocks (3 assertion(s))` | PASS |
| `test_audio_fft (36 assertion(s))` | PASS |
| `test_helper_resampler (19 assertion(s))` | PASS |
| `test_kokoro_tts_template (1 of 1 assertion(s) failed)` | FAIL |
| `test_fish_dac_chunks (55 assertion(s))` | PASS |
| `test_kokoro_istft (2 assertion(s))` | PASS |
| `test_qwen3a_tokens_for_frames (10 assertion(s))` | PASS |

<a id="on-36"></a>

## 36. test-mtmd-model · PASS

Exercise multimodal models.

```sh
/usr/bin/test-mtmd-model
```

<details>
<summary>Command output · exit 0</summary>

```text
mlp
  OK
ldp
  OK
ldpv2
  OK
resampler
  OK
adapter
  OK
qwen2vl_merger
  OK
qwen3vl_merger
  OK
ling3vl
  OK
step3vl
  OK
gemma3
  OK
gemma3nv
  OK
gemma3na
  TODO: not implemented: the converter emits gemma3na for the gemma3n audio tower, but mtmd has no loader or graph for it (load_hparams throws unknown projector type)
gemma4v
  OK
gemma4a
  OK
gemma4uv
  OK
gemma4ua
  OK
phi4
  OK
idefics3
  OK
pixtral
  OK
qwen2.5vl_merger
  OK
ultravox
  OK
internvl
  OK
llama4
  OK
qwen2a
  OK
qwen3a
  OK
fish_rt_a
  OK
glma
  OK
higgs_audio
  OK
vibevoice_asr
  OK
qwen2.5o
  OK
voxtral
  OK
voxtral_rt
  OK
meralion
  OK
musicflamingo
  OK
lfm2
  OK
lfm3vl
  OK
d1omni_v
  OK
kimivl
  OK
paddleocr
  OK
lightonocr
  OK
cogvlm
  OK
janus_pro
  OK
dots_ocr
  OK
dots3note_v
  OK
dots3note_a
  OK
deepseekocr
  TODO: REALLOC: warmup reserves the 1024x1024 global view, a fused row of 9 640px tiles (4000x300 input, 640x5760) grows the SAM graph
deepseekocr2
  OK
deepseek4v
  OK
deepseek41v
  OK
lfm2a
  OK
d1omni_a
  OK
lfm3a
  OK
glm4v
  OK
glm5v
  OK
youtuvl
  OK
yasa2
  OK
kimik25
  TODO: REALLOC: kimik25 preprocessor scales with floor(w/ps), then aligns up, 4000x4000 gives one merged row/col more than the warmup (k25 65x65 vs 64x64, k31 47x47 vs 46x46)
kimik31
  TODO: REALLOC: kimik25 preprocessor scales with floor(w/ps), then aligns up, 4000x4000 gives one merged row/col more than the warmup (k25 65x65 vs 64x64, k31 47x47 vs 46x46)
nemotron_v2_vl
  OK
nemotron_omni
  OK
hunyuanvl
  OK
hy_v4_flash
  OK
parakeet
  OK
exaone4_5
  OK
minicpmv4_6
  OK
minicpmv4_7
  OK
minicpm_ocr_1_0
  OK
granite_speech
  OK
nemotron_transcribe
  OK
mimovl
  OK
magevl
  OK
minimax_m3
  OK
granite4_vision
  TODO: REALLOC: warmup reserves one 128x128 tile, the anyres image stacks overview + up to 4 grid tiles in one graph (1.88 MiB vs 0.28 MiB on CPU)
mimo_audio
  TODO: Metal and CUDA vs CPU mismatch: the RVQ argmax flips a few codes of the 30 s and 45 s clips (NMSE ~4.5e-3 on Metal, ~1e-3 on CUDA), the 1 s clip matches
qwen3tts_spkenc
  OK
qwen3tts_gen
  OK
pockettts_spkenc
  OK
pockettts_gen
  OK
moshi
  OK
moshi_gen
  OK
soprano
  OK
kokoro
  OK
tiny_voca
  OK
lfm3a_gen
  OK
drama3_gen
  OK
zonos3_gen
  OK
zonos3_spkenc
  OK
yue2_gen
  OK
voxcpm2_gen
  OK
voxcpm2_spkenc
  OK
reverb_gen
  OK
reverb_spkenc
  OK
minimax_music3_gen
  OK
fish_s2_gen
  OK
fish_s2_spkenc
  TODO: Metal vs CPU: residual VQ codes flip on the 30 s and 45 s clips (NMSE 8.6e-3 and 1.4e-2), the 1 s clip matches; see the fast-math sin TODO in fish-s2-spkenc.cpp
muse-glimmer
  OK
sensenova_u1
  OK
cohere2v
  OK
muse-spark-audio
  OK
chatterbox
  OK
chatterbox_spkenc
  TODO: Metal vs CPU: the s3 tokenizer FSQ values of the 10 s / 15 s clips fall within 3e-5..1e-3 of the rounding boundary (|h| = 0.5), so Metal flips some codes and their t3 rows (NMSE 5e-3 at 30 s, 1.6e-2 at 45 s); 1 s matches
inkling2v
  OK

94 OK, 0 FAIL, 8 TODO, 1 not covered
```

</details>

<a id="on-37"></a>

## 37. test-opt · PASS

Exercise optimization routines.

```sh
/usr/bin/test-opt
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/x86_64-on-37.log.gz)

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
Testing 1 devices

Backend 1/1: CPU
  Device description: Intel(R) Core(TM) i5-1038NG7 CPU @ 2.00GHz
  Device memory: 7876 MB (7876 MB free)

  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=1): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=4, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=5, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=6, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=1): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=3, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=3, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=4, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=5, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=6, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_grad(): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=results_initial, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=weights_after_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=results_after_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=weights_after_forward_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=result_after_forward_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=results_initial, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=weights_after_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=results_after_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=weights_after_forward_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=result_after_forward_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=results_initial, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=weights_after_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=results_after_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=weights_after_forward_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=result_after_forward_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_epoch_vs_fit(): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=1, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=1, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=1, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=2, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=2, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=2, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=3, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=3, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=3, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=4, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=4, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=4, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=1, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=1, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=1, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=2, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=2, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=2, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=3, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=3, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=3, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=4, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=4, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=4, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=1, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=1, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=1, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=2, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=2, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=2, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=3, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=3, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=3, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=4, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=4, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=4, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=1, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=1, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=1, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=2, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=2, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=2, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=3, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=3, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=3, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=4, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=4, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=4, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=1, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=1, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=1, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=2, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=2, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=2, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=3, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=3, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=3, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=4, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=4, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=4, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=1, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=1, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=1, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=2, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=2, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=2, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=3, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=3, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=3, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=4, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=4, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=4, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_regression(subtest=weights): \x1b[1;32mOK\x1b[0m
  118/118 tests passed
  Backend CPU adamw: \x1b[1;32mOK\x1b[0m

Backend 1/1: CPU
  Device description: Intel(R) Core(TM) i5-1038NG7 CPU @ 2.00GHz
  Device memory: 7876 MB (7876 MB free)

  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=1): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=4, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=5, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=6, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=1): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=3, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=3, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=4, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=5, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=6, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_grad(): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=results_initial, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=weights_after_forward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=results_after_forward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=weights_after_forward_backward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=result_after_forward_backward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=results_initial, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=weights_after_forward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=results_after_forward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=weights_after_forward_backward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=result_after_forward_backward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=results_initial, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=weights_after_forward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=results_after_forward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=weights_after_forward_backward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=result_after_forward_backward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_epoch_vs_fit(): \x1b[1;32mOK\x1b[0m
  test_regression(subtest=weights): \x1b[1;32mOK\x1b[0m
  46/46 tests passed
  Backend CPU sgd: \x1b[1;32mOK\x1b[0m

2/2 backend*optimizer passed
\x1b[1;32mOK\x1b[0m
```

</details>

<a id="on-38"></a>

## 38. test-peg-parser · 217 passed

[Command, output and results](details/x86_64-on-38.md)

<a id="on-39"></a>

## 39. test-quant-type-selection · PASS

Select a tensor quantization type.

```sh
/usr/bin/test-quant-type-selection
```

<details>
<summary>Command output · exit 0</summary>

```text
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3-0.6B-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/Qwen3-0.6B-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/GLM-4.6V-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/GLM-4.6V-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Step-3.5-Flash-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/Step-3.5-Flash-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3-Coder-Next-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/Qwen3-Coder-Next-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3-14B-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/Qwen3-14B-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/gpt-oss-120b-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/gpt-oss-120b-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/gemma-3-4b-it-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/gemma-3-4b-it-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/bartowski/Meta-Llama-3.1-70B-Instruct-GGUF (error 14)
gguf_fetch: failed to query HF API for bartowski/Meta-Llama-3.1-70B-Instruct-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/bartowski/deepseek-ai_DeepSeek-V3.1-GGUF (error 14)
gguf_fetch: failed to query HF API for bartowski/deepseek-ai_DeepSeek-V3.1-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3.6-27B-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/Qwen3.6-27B-GGUF (HTTP -1)
=== Qwen3-0.6B ===
  SKIP  (could not fetch model metadata)

=== GLM-4.6V ===
  SKIP  (could not fetch model metadata)

=== Step-3.5-Flash ===
  SKIP  (could not fetch model metadata)

=== Qwen3-Coder-Next ===
  SKIP  (could not fetch model metadata)

=== Qwen3-14B ===
  SKIP  (could not fetch model metadata)

=== NVIDIA-Nemotron-3-Nano-30B-A3B ===
  SKIP  (could not fetch model metadata)

=== gpt-oss-120b ===
  SKIP  (could not fetch model metadata)

=== gemma-3-4b-it ===
  SKIP  (could not fetch model metadata)

=== Meta-Llama-3.1-70B-Instruct ===
  SKIP  (could not fetch model metadata)

=== DeepSeek-V3.1 ===
  SKIP  (could not fetch model metadata)

=== Qwen3.6-27B ===
  SKIP  (could not fetch model metadata)

0/0 models passed, 11 skipped
```

</details>

<a id="on-40"></a>

## 40. test-quantize-target · 21 passed

Check quantization targets.

```sh
/usr/bin/test-quantize-target
```

<details>
<summary>Command output · exit 0</summary>

```text
target_bpw
target_bpw (2 assertion(s))                                                     [PASS]
target_size
target_size (2 assertion(s))                                                    [PASS]
state_checkpoint
state_checkpoint (6 assertion(s))                                               [PASS]
excluded_type
excluded_type (9 assertion(s))                                                  [PASS]
unknown_type
unknown_type (6 assertion(s))                                                   [PASS]
zero_candidates
zero_candidates (5 assertion(s))                                                [PASS]
truncated
truncated (5 assertion(s))                                                      [PASS]
missing_dir
missing_dir (4 assertion(s))                                                    [PASS]
unreadable_file
unreadable_file (5 assertion(s))                                                [PASS]
directory_path
directory_path (4 assertion(s))                                                 [PASS]
save_error
save_error (3 assertion(s))                                                     [PASS]
imatrix_swap
imatrix_swap (5 assertion(s))                                                   [PASS]
imatrix_parts
imatrix_parts (9 assertion(s))                                                  [PASS]
imatrix_order
imatrix_order (3 assertion(s))                                                  [PASS]
pruned_layer
pruned_layer (9 assertion(s))                                                   [PASS]
stats_order
stats_order (3 assertion(s))                                                    [PASS]
stats_missing
stats_missing (14 assertion(s))                                                 [PASS]
abort_callback
abort_callback (14 assertion(s))                                                [PASS]
interrupt_first_call
interrupt_first_call (3 assertion(s))                                           [PASS]
signal_handlers
signal_handlers (6 assertion(s))                                                [PASS]
type_flags
type_flags (20 assertion(s))                                                    [PASS]

tests      : 21
assertions : 137
failures   : 0
exceptions : 0
skipped    : 0
```

</details>

| Case | Result |
|---|---|
| `target_bpw (2 assertion(s))` | PASS |
| `target_size (2 assertion(s))` | PASS |
| `state_checkpoint (6 assertion(s))` | PASS |
| `excluded_type (9 assertion(s))` | PASS |
| `unknown_type (6 assertion(s))` | PASS |
| `zero_candidates (5 assertion(s))` | PASS |
| `truncated (5 assertion(s))` | PASS |
| `missing_dir (4 assertion(s))` | PASS |
| `unreadable_file (5 assertion(s))` | PASS |
| `directory_path (4 assertion(s))` | PASS |
| `save_error (3 assertion(s))` | PASS |
| `imatrix_swap (5 assertion(s))` | PASS |
| `imatrix_parts (9 assertion(s))` | PASS |
| `imatrix_order (3 assertion(s))` | PASS |
| `pruned_layer (9 assertion(s))` | PASS |
| `stats_order (3 assertion(s))` | PASS |
| `stats_missing (14 assertion(s))` | PASS |
| `abort_callback (14 assertion(s))` | PASS |
| `interrupt_first_call (3 assertion(s))` | PASS |
| `signal_handlers (6 assertion(s))` | PASS |
| `type_flags (20 assertion(s))` | PASS |

<a id="on-41"></a>

## 41. test-reasoning-budget · PASS

Apply reasoning limits.

```sh
/usr/bin/test-reasoning-budget
```

<details>
<summary>Command output · exit 0</summary>

```text
    i=0: token=100, finite_count=103, finite_token=102
    i=1: token=50, finite_count=103, finite_token=102
    i=2: token=51, finite_count=103, finite_token=102
    i=3: token=101, finite_count=103, finite_token=102
    i=4: token=52, finite_count=103, finite_token=102
  Test 'natural end before budget exhausted' passed (force_start=18446744073709551615, force_end=18446744073709551615)
    i=0: token=100, finite_count=103, finite_token=102
    i=1: token=50, finite_count=103, finite_token=102
    i=2: token=51, finite_count=103, finite_token=102
    i=3: token=52, finite_count=1, finite_token=102
    i=4: token=53, finite_count=1, finite_token=101
  Test 'budget exhausted forcing' passed (force_start=3, force_end=4)
    i=0: token=100, finite_count=1, finite_token=102
    i=1: token=50, finite_count=1, finite_token=101
    i=2: token=51, finite_count=103, finite_token=102
  Test 'activate immediately budget=0' passed (force_start=0, force_end=1)
    i=0: token=50, finite_count=103, finite_token=102
    i=1: token=51, finite_count=103, finite_token=102
    i=2: token=52, finite_count=103, finite_token=102
    i=3: token=53, finite_count=103, finite_token=102
  Test 'no start/end configured' passed (force_start=18446744073709551615, force_end=18446744073709551615)
    i=0: token=50, finite_count=103, finite_token=102
    i=1: token=51, finite_count=103, finite_token=102
    i=2: token=52, finite_count=1, finite_token=102
    i=3: token=53, finite_count=1, finite_token=101
  Test 'activate immediately with budget' passed (force_start=2, force_end=3)
    i=0: token=100, finite_count=103, finite_token=102
    i=1: token=50, finite_count=103, finite_token=102
    i=2: token=101, finite_count=103, finite_token=102
    i=3: token=100, finite_count=103, finite_token=102
    i=4: token=60, finite_count=103, finite_token=102
    i=5: token=61, finite_count=103, finite_token=102
    i=6: token=62, finite_count=1, finite_token=102
    i=7: token=63, finite_count=1, finite_token=101
  Test 'multi-block re-arms budget after DONE' passed (force_start=6, force_end=7)
    i=0: token=110, finite_count=112, finite_token=111
    i=1: token=111, finite_count=112, finite_token=111
    i=2: token=50, finite_count=112, finite_token=111
    i=3: token=51, finite_count=112, finite_token=111
    i=4: token=52, finite_count=1, finite_token=102
    i=5: token=53, finite_count=1, finite_token=101
  Test 'multiple start sequences' passed (force_start=4, force_end=5)
    i=0: token=100, finite_count=105, finite_token=104
    i=1: token=50, finite_count=105, finite_token=104
    i=2: token=103, finite_count=105, finite_token=104
    i=3: token=104, finite_count=105, finite_token=104
    i=4: token=52, finite_count=105, finite_token=104
  Test 'multiple end sequences' passed (force_start=18446744073709551615, force_end=18446744073709551615)
  Test 'manual force transition' passed
  Test 'matched end sequence' passed
Testing reasoning budget sampler... OK (12 tests passed)
Testing UTF-8 boundary detection... OK
```

</details>

<a id="on-42"></a>

## 42. test-sampling · PASS

Select tokens from a distribution.

```sh
/usr/bin/test-sampling
```

<details>
<summary>Command output · exit 0</summary>

```text
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:97 (test_temp)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:100 (test_temp)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:97 (test_temp)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:100 (test_temp)
0: 0.000000 (-inf)
1: 0.000000 (-inf)
2: 0.000000 (-inf)
3: 1.000000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:108 (test_temp_ext)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:111 (test_temp_ext)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:108 (test_temp_ext)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:111 (test_temp_ext)
0: 0.000000 (-inf)
1: 0.000000 (-inf)
2: 0.000000 (-inf)
3: 1.000000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:119 (test_top_k)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:122 (test_top_k)
3: 1.000000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:119 (test_top_k)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:122 (test_top_k)
3: 0.444444 (-0.916291)
2: 0.333333 (-1.203973)
1: 0.222222 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:119 (test_top_k)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:122 (test_top_k)
3: 0.400000 (-0.916291)
2: 0.300000 (-1.203973)
1: 0.200000 (-1.609438)
0: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:119 (test_top_k)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:122 (test_top_k)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:130 (test_top_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:133 (test_top_p)
3: 1.000000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:130 (test_top_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:133 (test_top_p)
3: 0.571429 (-0.916291)
2: 0.428571 (-1.203973)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:130 (test_top_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:133 (test_top_p)
3: 0.444444 (-0.916291)
2: 0.333333 (-1.203973)
1: 0.222222 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:130 (test_top_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:133 (test_top_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
1: 0.222222 (-1.609438)
2: 0.333333 (-1.203973)
3: 0.444444 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
1: 0.222222 (-1.609438)
2: 0.333333 (-1.203973)
3: 0.444444 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
2: 0.428571 (-1.203973)
3: 0.571429 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
2: 0.428571 (-1.203973)
3: 0.571429 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
3: 1.000000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
3: 1.000000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
3: 1.000000 (-0.916291)
-
XTC should:
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:152 (test_xtc)
0: 0.400000 (-0.916291)
1: 0.300000 (-1.203973)
2: 0.200000 (-1.609438)
3: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:154 (test_xtc)
3: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:152 (test_xtc)
0: 0.400000 (-0.916291)
1: 0.300000 (-1.203973)
2: 0.200000 (-1.609438)
3: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:154 (test_xtc)
2: 0.200000 (-1.609438)
3: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:152 (test_xtc)
0: 0.400000 (-0.916291)
1: 0.300000 (-1.203973)
2: 0.200000 (-1.609438)
3: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:154 (test_xtc)
1: 0.300000 (-1.203973)
2: 0.200000 (-1.609438)
3: 0.100000 (-2.302585)
-
XTC should not:
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:152 (test_xtc)
0: 0.400000 (-0.916291)
1: 0.300000 (-1.203973)
2: 0.200000 (-1.609438)
3: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:154 (test_xtc)
0: 0.400000 (-0.916291)
1: 0.300000 (-1.203973)
2: 0.200000 (-1.609438)
3: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:162 (test_typical)
0: 0.970000 (-0.030459)
1: 0.010000 (-4.605170)
2: 0.010000 (-4.605170)
3: 0.010000 (-4.605170)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:164 (test_typical)
0: 0.970000 (-0.030459)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:162 (test_typical)
0: 0.400000 (-0.916291)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:164 (test_typical)
1: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:183 (test_penalties)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:186 (test_penalties)
0: 0.000000 (-80.471893)
1: 0.250000 (-1.609438)
2: 0.250000 (-1.609438)
3: 0.250000 (-1.609438)
4: 0.250000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:183 (test_penalties)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:186 (test_penalties)
0: 0.000000 (-80.471893)
1: 0.000000 (-80.471893)
2: 0.000000 (-80.471893)
3: 0.500000 (-1.609438)
4: 0.500000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:183 (test_penalties)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:186 (test_penalties)
0: 0.000000 (-80.471893)
1: 0.000000 (-80.471893)
2: 0.000000 (-80.471893)
3: 0.500000 (-1.609438)
4: 0.500000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:183 (test_penalties)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:186 (test_penalties)
0: 0.000011 (-11.609438)
1: 0.249997 (-1.609438)
2: 0.249997 (-1.609438)
3: 0.249997 (-1.609438)
4: 0.249997 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:183 (test_penalties)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.20empty DRY sequence breakers list in llama_sampler_init_dry_testing
empty DRY sequence breakers list in llama_sampler_init_dry_testing
empty DRY sequence breakers list in llama_sampler_init_dry_testing
empty DRY sequence breakers list in llama_sampler_init_dry_testing
0000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:186 (test_penalties)
0: 0.000023 (-11.609438)
1: 0.000023 (-11.609438)
2: 0.000023 (-11.609438)
3: 0.499966 (-1.609438)
4: 0.499966 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:183 (test_penalties)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:186 (test_penalties)
0: 0.000000 (-21.609438)
1: 0.000023 (-11.609438)
2: 0.000023 (-11.609438)
3: 0.499977 (-1.609438)
4: 0.499977 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:207 (test_dry)
0: 0.250000 (-1.386294)
1: 0.250000 (-1.386294)
2: 0.250000 (-1.386294)
3: 0.250000 (-1.386294)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:210 (test_dry)
0: 0.250000 (-1.386294)
1: 0.250000 (-1.386294)
2: 0.250000 (-1.386294)
3: 0.250000 (-1.386294)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:207 (test_dry)
0: 0.250000 (-1.386294)
1: 0.250000 (-1.386294)
2: 0.250000 (-1.386294)
3: 0.250000 (-1.386294)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:210 (test_dry)
0: 0.296923 (-1.386294)
1: 0.296923 (-1.386294)
2: 0.109232 (-2.386294)
3: 0.296923 (-1.386294)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:207 (test_dry)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:210 (test_dry)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:207 (test_dry)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:210 (test_dry)
0: 0.241818 (-1.609438)
1: 0.241818 (-1.609438)
2: 0.032727 (-3.609438)
3: 0.241818 (-1.609438)
4: 0.241818 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:207 (test_dry)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:210 (test_dry)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:217 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:220 (test_top_n_sigma)
0: 0.000000 (-inf)
1: 0.000000 (-inf)
2: 0.428571 (-1.203973)
3: 0.571429 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:217 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:220 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:217 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:220 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
Sampler queue   k OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=1.000000
Sampler queue   k OK with n_vocab=10000 top_k=    1 top_p=1.000000 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=0.000000 min_p=1.000000
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=1.000000
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=0.000000
Sampler queue   k OK with n_vocab=10000 top_k=  100 top_p=1.000000 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=0.000300 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=0.800000 min_p=1.000000
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=0.999890
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=0.100000
Sampler queue  kp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  km OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  pk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  pm OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  mk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  mp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.999890
Sampler queue  mp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue kpm OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue kmp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue pkm OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue pmk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue mkp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue mpk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
OK
llama_sampler_init_top_k (40)              :  451.969 us/iter
llama_sampler_init_top_p (0.8f, 1)         : 14208.219 us/iter
llama_sampler_init_min_p (0.2f, 1)         : 3783.531 us/iter
llama_sampler_init_typical(0.5f, 1)        : 32197.500 us/iter
llama_sampler_init_xtc (1.0f, 0.1f, 1, 1)  : 18938.375 us/iter
```

</details>

<a id="on-43"></a>

## 43. test-server-component · 72 passed

Exercise server components.

```sh
/usr/bin/test-server-component
```

<details>
<summary>Command output · exit 0</summary>

```text
server_tokens
  basic
  basic (10 assertion(s))                                                       [PASS]
  pos
  pos (6 assertion(s))                                                          [PASS]
  keep_first
  keep_first (3 assertion(s))                                                   [PASS]
  common_prefix
  common_prefix (7 assertion(s))                                                [PASS]
  serialize
    roundtrip
    roundtrip (2 assertion(s))                                                  [PASS]
    roundtrip empty
    roundtrip empty (1 assertion(s))                                            [PASS]
    legacy plain token list
    legacy plain token list (1 assertion(s))                                    [PASS]
    corrupted
    corrupted (5 assertion(s))                                                  [PASS]
  serialize (9 assertion(s))                                                    [PASS]
  clone
  clone (3 assertion(s))                                                        [PASS]
server_tokens (38 assertion(s))                                                 [PASS]
utf8
  validate_utf8
  validate_utf8 (13 assertion(s))                                               [PASS]
  is_valid_utf8
  is_valid_utf8 (7 assertion(s))                                                [PASS]
utf8 (20 assertion(s))                                                          [PASS]
sse
  oai
  oai (3 assertion(s))                                                          [PASS]
  oai_resp
  oai_resp (2 assertion(s))                                                     [PASS]
  anthropic
  anthropic (2 assertion(s))                                                    [PASS]
sse (7 assertion(s))                                                            [PASS]
json_helpers
  json_is_array_of_numbers
  json_is_array_of_numbers (5 assertion(s))                                     [PASS]
  json_is_array_of_mixed_numbers_strings
  json_is_array_of_mixed_numbers_strings (4 assertion(s))                       [PASS]
  json_is_array_and_contains_numbers
  json_is_array_and_contains_numbers (3 assertion(s))                           [PASS]
  json_get_nested_values
  json_get_nested_values (6 assertion(s))                                       [PASS]
json_helpers (18 assertion(s))                                                  [PASS]
lora_helpers
  parse_lora_request
  parse_lora_request (4 assertion(s))                                           [PASS]
  are_lora_equal
  are_lora_equal (5 assertion(s))                                               [PASS]
  lora_should_clear_cache
  lora_should_clear_cache (3 assertion(s))                                      [PASS]
  lora_get_enabled_ids
  lora_get_enabled_ids (1 assertion(s))                                         [PASS]
lora_helpers (13 assertion(s))                                                  [PASS]
server_prompt_reuse
  recurrent
  recurrent (13 assertion(s))                                                   [PASS]
  swa
  swa (7 assertion(s))                                                          [PASS]
server_prompt_reuse (20 assertion(s))                                           [PASS]
server_pipe
  drain then eof
  drain then eof (5 assertion(s))                                               [PASS]
  broken pipe
  broken pipe (1 assertion(s))                                                  [PASS]
  max_size drops oldest
  max_size drops oldest (3 assertion(s))                                        [PASS]
  queued data wins over should_stop
  queued data wins over should_stop (1 assertion(s))                            [PASS]
  should_stop closes the pipe
  should_stop closes the pipe (2 assertion(s))                                  [PASS]
  should_stop as deadline keeps the pipe open
  should_stop as deadline keeps the pipe open (3 assertion(s))                  [PASS]
  cross thread
  cross thread (2 assertion(s))                                                 [PASS]
server_pipe (17 assertion(s))                                                   [PASS]
servesrv          stop: cancel task, id_task = 0
srv          stop: cancel task, id_task = 2
srv  convert_spee: 'instructions' is not supported for speech and is ignored
r_response_terminate
server_response_terminate (2 assertion(s))                                      [PASS]
decision_escape
  cases
  cases (11 assertion(s))                                                       [PASS]
  same as std::regex
  same as std::regex (1 assertion(s))                                           [PASS]
  long input
  long input (2 assertion(s))                                                   [PASS]
decision_escape (14 assertion(s))                                               [PASS]
rerank_template
rerank_template (14 assertion(s))                                               [PASS]
decision_class_scores
decision_class_scores (27 assertion(s))                                         [PASS]
decision_ocr_jev_validation
decision_ocr_jev_validation (8 assertion(s))                                    [PASS]
decision_media_fields
decision_media_fields (6 assertion(s))                                          [PASS]
decision_depth
  state at the limit
  state at the limit (1 assertion(s))                                           [PASS]
  deep state
  deep state (1 assertion(s))                                                   [PASS]
decision_depth (2 assertion(s))                                                 [PASS]
decision_media_order
decision_media_order (12 assertion(s))                                          [PASS]
glob_match
  patterns
  patterns (11 assertion(s))                                                    [PASS]
  long input
  long input (3 assertion(s))                                                   [PASS]
glob_match (14 assertion(s))                                                    [PASS]
dry_sequence_breakers
dry_sequence_breakers (2 assertion(s))                                          [PASS]
stop_strings
stop_strings (4 assertion(s))                                                   [PASS]
speech_convert
speech_convert (16 assertion(s))                                                [PASS]
anthropic_text_content
  single_text
  single_text (12 assertion(s))                                                 [PASS]
  system_parameter
  system_parameter (1 assertion(s))                                             [PASS]
  multipart_text
  multipart_text (1 assertion(s))                                               [PASS]
  image
  image (2 assertion(s))                                                        [PASS]
  thinking_and_tool_use
  thinking_and_tool_use (5 assertion(s))                                        [PASS]
anthropic_text_content (21 assertion(s))                                        [PASS]
pcm_f32_to_s16
pcm_f32_to_s16 (8 assertion(s))                                                 [PASS]
responses_tool_output_items
responses_tool_output_items (23 assertion(s))                                   [PASS]
responses_truncated_tool
responses_truncated_tool (18 assertion(s))                                      [PASS]
responses_truncated_item_status
  reasoning
  reasoning (8 assertion(s))                                                    [PASS]
  message
  message (8 assertion(s))                                                      [PASS]
  function_call
  function_call (16 assertion(s))                                               [PASS]
responses_truncated_item_status (32 assertion(s))                               [PASS]
responses_time_limit
responses_time_limit (5 assertion(s))                                           [PASS]

tests      : 72
assertions : 361
failures   : 0
exceptions : 0
skipped    : 0
```

</details>

| Case | Result |
|---|---|
| `basic (10 assertion(s))` | PASS |
| `pos (6 assertion(s))` | PASS |
| `keep_first (3 assertion(s))` | PASS |
| `common_prefix (7 assertion(s))` | PASS |
| `roundtrip (2 assertion(s))` | PASS |
| `roundtrip empty (1 assertion(s))` | PASS |
| `legacy plain token list (1 assertion(s))` | PASS |
| `corrupted (5 assertion(s))` | PASS |
| `serialize (9 assertion(s))` | PASS |
| `clone (3 assertion(s))` | PASS |
| `server_tokens (38 assertion(s))` | PASS |
| `validate_utf8 (13 assertion(s))` | PASS |
| `is_valid_utf8 (7 assertion(s))` | PASS |
| `utf8 (20 assertion(s))` | PASS |
| `oai (3 assertion(s))` | PASS |
| `oai_resp (2 assertion(s))` | PASS |
| `anthropic (2 assertion(s))` | PASS |
| `sse (7 assertion(s))` | PASS |
| `json_is_array_of_numbers (5 assertion(s))` | PASS |
| `json_is_array_of_mixed_numbers_strings (4 assertion(s))` | PASS |
| `json_is_array_and_contains_numbers (3 assertion(s))` | PASS |
| `json_get_nested_values (6 assertion(s))` | PASS |
| `json_helpers (18 assertion(s))` | PASS |
| `parse_lora_request (4 assertion(s))` | PASS |
| `are_lora_equal (5 assertion(s))` | PASS |
| `lora_should_clear_cache (3 assertion(s))` | PASS |
| `lora_get_enabled_ids (1 assertion(s))` | PASS |
| `lora_helpers (13 assertion(s))` | PASS |
| `recurrent (13 assertion(s))` | PASS |
| `swa (7 assertion(s))` | PASS |
| `server_prompt_reuse (20 assertion(s))` | PASS |
| `drain then eof (5 assertion(s))` | PASS |
| `broken pipe (1 assertion(s))` | PASS |
| `max_size drops oldest (3 assertion(s))` | PASS |
| `queued data wins over should_stop (1 assertion(s))` | PASS |
| `should_stop closes the pipe (2 assertion(s))` | PASS |
| `should_stop as deadline keeps the pipe open (3 assertion(s))` | PASS |
| `cross thread (2 assertion(s))` | PASS |
| `server_pipe (17 assertion(s))` | PASS |
| `server_response_terminate (2 assertion(s))` | PASS |
| `cases (11 assertion(s))` | PASS |
| `same as std::regex (1 assertion(s))` | PASS |
| `long input (2 assertion(s))` | PASS |
| `decision_escape (14 assertion(s))` | PASS |
| `rerank_template (14 assertion(s))` | PASS |
| `decision_class_scores (27 assertion(s))` | PASS |
| `decision_ocr_jev_validation (8 assertion(s))` | PASS |
| `decision_media_fields (6 assertion(s))` | PASS |
| `state at the limit (1 assertion(s))` | PASS |
| `deep state (1 assertion(s))` | PASS |
| `decision_depth (2 assertion(s))` | PASS |
| `decision_media_order (12 assertion(s))` | PASS |
| `patterns (11 assertion(s))` | PASS |
| `long input (3 assertion(s))` | PASS |
| `glob_match (14 assertion(s))` | PASS |
| `dry_sequence_breakers (2 assertion(s))` | PASS |
| `stop_strings (4 assertion(s))` | PASS |
| `speech_convert (16 assertion(s))` | PASS |
| `single_text (12 assertion(s))` | PASS |
| `system_parameter (1 assertion(s))` | PASS |
| `multipart_text (1 assertion(s))` | PASS |
| `image (2 assertion(s))` | PASS |
| `thinking_and_tool_use (5 assertion(s))` | PASS |
| `anthropic_text_content (21 assertion(s))` | PASS |
| `pcm_f32_to_s16 (8 assertion(s))` | PASS |
| `responses_tool_output_items (23 assertion(s))` | PASS |
| `responses_truncated_tool (18 assertion(s))` | PASS |
| `reasoning (8 assertion(s))` | PASS |
| `message (8 assertion(s))` | PASS |
| `function_call (16 assertion(s))` | PASS |
| `responses_truncated_item_status (32 assertion(s))` | PASS |
| `responses_time_limit (5 assertion(s))` | PASS |

<a id="on-44"></a>

## 44. test-sleep · PASS

Check sleep timing.

```sh
/usr/bin/test-sleep
```

<details>
<summary>Command output · exit 0</summary>

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
  CPU    f32  ne=1         us=0       n_nodes=1  elapsed=      8 us (>=      0)  alias: OK    data: OK    time: OK
  CPU    f32  ne=4096      us=10000   n_nodes=1  elapsed=  10017 us (>=  10000)  alias: OK    data: OK    time: OK
  CPU    f16  ne=1024      us=10000   n_nodes=1  elapsed=  10015 us (>=  10000)  alias: OK    data: OK    time: OK
  CPU    f32  ne=1048576   us=5000    n_nodes=4  elapsed=  20036 us (>=  20000)  alias: OK    data: OK    time: OK
4 passed, 0 failed, 0 skipped
```

</details>

<a id="on-45"></a>

## 45. test-speculative-rejection-sampling · PASS

Check rejection sampling with a target model.

```sh
/usr/bin/test-speculative-rejection-sampling -m /tmp/tester/test-models/llama-dense.gguf
```

<details>
<summary>Command output · exit 0</summary>

```text
Using target model '/tmp/tester/test-models/llama-dense.gguf'
0.00.042.932 I cmn          init: llama threadpool init, n_threads = 4

Empirical vs target distribution after 5000 trials:
token  13 : target = 0.013037, empirical = 0.014000, diff = 0.000963, tol = 0.009625
token  97 : target = 0.010484, empirical = 0.013200, diff = 0.002716, tol = 0.008643
token  12 : target = 0.010293, empirical = 0.012800, diff = 0.002507, tol = 0.008564
token 111 : target = 0.009565, empirical = 0.009800, diff = 0.000235, tol = 0.008259
token  31 : target = 0.009532, empirical = 0.009200, diff = 0.000332, tol = 0.008245
token  82 : target = 0.009518, empirical = 0.009000, diff = 0.000518, tol = 0.008239
token  37 : target = 0.009457, empirical = 0.010600, diff = 0.001143, tol = 0.008213
token  30 : target = 0.009370, empirical = 0.009800, diff = 0.000430, tol = 0.008175
token  56 : target = 0.009357, empirical = 0.009600, diff = 0.000243, tol = 0.008169
token   1 : target = 0.009340, empirical = 0.008800, diff = 0.000540, tol = 0.008162
token  17 : target = 0.009302, empirical = 0.009200, diff = 0.000102, tol = 0.008146
token  44 : target = 0.009228, empirical = 0.006600, diff = 0.002628, tol = 0.008113
token 110 : target = 0.009212, empirical = 0.010800, diff = 0.001588, tol = 0.008106
token  43 : target = 0.009183, empirical = 0.008800, diff = 0.000383, tol = 0.008094
token  71 : target = 0.009122, empirical = 0.008800, diff = 0.000322, tol = 0.008067
token  53 : target = 0.009062, empirical = 0.009800, diff = 0.000738, tol = 0.008041
token  66 : target = 0.009056, empirical = 0.007600, diff = 0.001456, tol = 0.008038
token 103 : target = 0.009028, empirical = 0.010000, diff = 0.000972, tol = 0.008026
token  35 : target = 0.009022, empirical = 0.008600, diff = 0.000422, tol = 0.008023
token  41 : target = 0.008951, empirical = 0.008600, diff = 0.000351, tol = 0.007992
token   4 : target = 0.008950, empirical = 0.009800, diff = 0.000850, tol = 0.007991
token  84 : target = 0.008911, empirical = 0.011400, diff = 0.002489, tol = 0.007974
token  88 : target = 0.008904, empirical = 0.009400, diff = 0.000496, tol = 0.007971
token  19 : target = 0.008897, empirical = 0.009000, diff = 0.000103, tol = 0.007968
token 121 : target = 0.008893, empirical = 0.007800, diff = 0.001093, tol = 0.007966
token 106 : target = 0.008893, empirical = 0.008800, diff = 0.000093, tol = 0.007966
token  52 : target = 0.008688, empirical = 0.005800, diff = 0.002888, tol = 0.007875
token  46 : target = 0.008687, empirical = 0.009200, diff = 0.000513, tol = 0.007874
token  72 : target = 0.008686, empirical = 0.007800, diff = 0.000886, tol = 0.007874
token  65 : target = 0.008682, empirical = 0.008400, diff = 0.000282, tol = 0.007872
token  14 : target = 0.008662, empirical = 0.008800, diff = 0.000138, tol = 0.007863
token  47 : target = 0.008632, empirical = 0.008600, diff = 0.000032, tol = 0.007850
token  49 : target = 0.008566, empirical = 0.009800, diff = 0.001234, tol = 0.007820
token 127 : target = 0.008515, empirical = 0.007200, diff = 0.001315, tol = 0.007796
token  95 : target = 0.008471, empirical = 0.009000, diff = 0.000529, tol = 0.007777
token  50 : target = 0.008463, empirical = 0.008800, diff = 0.000337, tol = 0.007773
token 120 : target = 0.008400, empirical = 0.008000, diff = 0.000400, tol = 0.007744
token   8 : target = 0.008390, empirical = 0.007800, diff = 0.000590, tol = 0.007739
token  79 : target = 0.008371, empirical = 0.007200, diff = 0.001171, tol = 0.007731
token  76 : target = 0.008317, empirical = 0.006000, diff = 0.002317, tol = 0.007706
token  54 : target = 0.008275, empirical = 0.009000, diff = 0.000725, tol = 0.007687
token 115 : target = 0.008247, empirical = 0.008600, diff = 0.000353, tol = 0.007674
token  58 : target = 0.008241, empirical = 0.007800, diff = 0.000441, tol = 0.007671
token  73 : target = 0.008232, empirical = 0.007400, diff = 0.000832, tol = 0.007667
token  92 : target = 0.008221, empirical = 0.010000, diff = 0.001779, tol = 0.007662
token  98 : target = 0.008216, empirical = 0.008800, diff = 0.000584, tol = 0.007660
token 100 : target = 0.008192, empirical = 0.008200, diff = 0.000008, tol = 0.007648
token 125 : target = 0.008185, empirical = 0.006400, diff = 0.001785, tol = 0.007645
token  55 : target = 0.008159, empirical = 0.009600, diff = 0.001441, tol = 0.007633
token  89 : target = 0.008134, empirical = 0.006600, diff = 0.001534, tol = 0.007622
token  36 : target = 0.008109, empirical = 0.008200, diff = 0.000091, tol = 0.007610
token   2 : target = 0.008080, empirical = 0.008600, diff = 0.000520, tol = 0.007596
token  78 : target = 0.008053, empirical = 0.007800, diff = 0.000253, tol = 0.007584
token  16 : target = 0.008038, empirical = 0.008200, diff = 0.000162, tol = 0.007577
token 101 : target = 0.008026, empirical = 0.008600, diff = 0.000574, tol = 0.007571
token  86 : target = 0.007995, empirical = 0.008000, diff = 0.000005, tol = 0.007557
token  34 : target = 0.007949, empirical = 0.008600, diff = 0.000651, tol = 0.007535
token 107 : target = 0.007939, empirical = 0.006400, diff = 0.001539, tol = 0.007531
token 123 : target = 0.007919, empirical = 0.006000, diff = 0.001919, tol = 0.007521
token  11 : target = 0.007857, empirical = 0.007000, diff = 0.000857, tol = 0.007492
token  57 : target = 0.007845, empirical = 0.007600, diff = 0.000245, tol = 0.007486
token  20 : target = 0.007842, empirical = 0.009000, diff = 0.001158, tol = 0.007484
token  28 : target = 0.007835, empirical = 0.009000, diff = 0.001165, tol = 0.007482
token 124 : target = 0.007790, empirical = 0.008000, diff = 0.000210, tol = 0.007460
token 122 : target = 0.007736, empirical = 0.007000, diff = 0.000736, tol = 0.007434
token  40 : target = 0.007702, empirical = 0.007600, diff = 0.000102, tol = 0.007418
token 119 : target = 0.007699, empirical = 0.007600, diff = 0.000099, tol = 0.007417
token  45 : target = 0.007685, empirical = 0.008800, diff = 0.001115, tol = 0.007410
token 109 : target = 0.007659, empirical = 0.006400, diff = 0.001259, tol = 0.007397
token 105 : target = 0.007600, empirical = 0.007600, diff = 0.000000, tol = 0.007369
token 114 : target = 0.007577, empirical = 0.006000, diff = 0.001577, tol = 0.007358
token  83 : target = 0.007575, empirical = 0.007000, diff = 0.000575, tol = 0.007357
token  60 : target = 0.007568, empirical = 0.007200, diff = 0.000368, tol = 0.007354
token   7 : target = 0.007553, empirical = 0.008600, diff = 0.001047, tol = 0.007346
token  29 : target = 0.007544, empirical = 0.008000, diff = 0.000456, tol = 0.007342
token  85 : target = 0.007525, empirical = 0.006800, diff = 0.000725, tol = 0.007333
token  22 : target = 0.007478, empirical = 0.007000, diff = 0.000478, tol = 0.007310
token  42 : target = 0.007461, empirical = 0.008200, diff = 0.000739, tol = 0.007302
token  74 : target = 0.007434, empirical = 0.008200, diff = 0.000766, tol = 0.007289
token  51 : target = 0.007336, empirical = 0.007400, diff = 0.000064, tol = 0.007241
token  87 : target = 0.007332, empirical = 0.008800, diff = 0.001468, tol = 0.007239
token  94 : target = 0.007243, empirical = 0.007200, diff = 0.000043, tol = 0.007195
token 113 : target = 0.007235, empirical = 0.008000, diff = 0.000765, tol = 0.007191
token  61 : target = 0.007233, empirical = 0.009200, diff = 0.001967, tol = 0.007190
token  90 : target = 0.007232, empirical = 0.006600, diff = 0.000632, tol = 0.007190
token  80 : target = 0.007232, empirical = 0.008400, diff = 0.001168, tol = 0.007190
token  93 : target = 0.007222, empirical = 0.006200, diff = 0.001022, tol = 0.007185
token  99 : target = 0.007165, empirical = 0.008600, diff = 0.001435, tol = 0.007157
token 118 : target = 0.007157, empirical = 0.008000, diff = 0.000843, tol = 0.007153
token   5 : target = 0.007142, empirical = 0.005600, diff = 0.001542, tol = 0.007145
token  25 : target = 0.007122, empirical = 0.006200, diff = 0.000922, tol = 0.007135
token 112 : target = 0.007118, empirical = 0.006400, diff = 0.000718, tol = 0.007134
token  67 : target = 0.007082, empirical = 0.005200, diff = 0.001882, tol = 0.007115
token 116 : target = 0.007073, empirical = 0.005600, diff = 0.001473, tol = 0.007111
token  10 : target = 0.007029, empirical = 0.006800, diff = 0.000229, tol = 0.007089
token  23 : target = 0.007008, empirical = 0.008000, diff = 0.000992, tol = 0.007079
token  96 : target = 0.006982, empirical = 0.008800, diff = 0.001818, tol = 0.007065
token   3 : target = 0.006981, empirical = 0.007000, diff = 0.000019, tol = 0.007065
token  63 : target = 0.006973, empirical = 0.006400, diff = 0.000573, tol = 0.007061
token  33 : target = 0.006970, empirical = 0.010000, diff = 0.003030, tol = 0.007059
token  15 : target = 0.006939, empirical = 0.005600, diff = 0.001339, tol = 0.007044
token  81 : target = 0.006921, empirical = 0.005800, diff = 0.001121, tol = 0.007035
token 102 : target = 0.006920, empirical = 0.008200, diff = 0.001280, tol = 0.007034
token   6 : target = 0.006914, empirical = 0.005800, diff = 0.001114, tol = 0.007031
token  64 : target = 0.006913, empirical = 0.005200, diff = 0.001713, tol = 0.007030
token   9 : target = 0.006848, empirical = 0.006600, diff = 0.000248, tol = 0.006998
token  75 : target = 0.006840, empirical = 0.005200, diff = 0.001640, tol = 0.006994
token  27 : target = 0.006739, empirical = 0.005000, diff = 0.001739, tol = 0.006942
token  70 : target = 0.006724, empirical = 0.008600, diff = 0.001876, tol = 0.006934
token  48 : target = 0.006715, empirical = 0.004600, diff = 0.002115, tol = 0.006930
token  68 : target = 0.006688, empirical = 0.007000, diff = 0.000312, tol = 0.006916
token 108 : target = 0.006617, empirical = 0.008600, diff = 0.001983, tol = 0.006879
token 104 : target = 0.006598, empirical = 0.005800, diff = 0.000798, tol = 0.006869
token  21 : target = 0.006588, empirical = 0.005800, diff = 0.000788, tol = 0.006864
token  24 : target = 0.006570, empirical = 0.007000, diff = 0.000430, tol = 0.006855
token  39 : target = 0.006494, empirical = 0.005200, diff = 0.001294, tol = 0.006816
token  26 : target = 0.006409, empirical = 0.006200, diff = 0.000209, tol = 0.006771
token 126 : target = 0.006355, empirical = 0.006000, diff = 0.000355, tol = 0.006743
token  69 : target = 0.006255, empirical = 0.007200, diff = 0.000945, tol = 0.006690
token  18 : target = 0.006211, empirical = 0.007600, diff = 0.001389, tol = 0.006666
token  59 : target = 0.006032, empirical = 0.005200, diff = 0.000832, tol = 0.006571
token  62 : target = 0.006011, empirical = 0.006600, diff = 0.000589, tol = 0.006559
token  38 : target = 0.005723, empirical = 0.006600, diff = 0.000877, tol = 0.006401
token 117 : target = 0.005717, empirical = 0.006800, diff = 0.001083, tol = 0.006398
token   0 : target = 0.005679, empirical = 0.005200, diff = 0.000479, tol = 0.006376
token  77 : target = 0.005554, empirical = 0.005600, diff = 0.000046, tol = 0.006306
token  32 : target = 0.005477, empirical = 0.007400, diff = 0.001923, tol = 0.006262
token  91 : target = 0.005402, empirical = 0.005600, diff = 0.000198, tol = 0.006220

All tests passed.
```

</details>

<a id="on-46"></a>

## 46. test-thread-safety · PASS

Exercise concurrent access.

```sh
/usr/bin/test-thread-safety -m /bundle/stories15M-q4_0.gguf -t 2 -ngl 0 -p 'The meaning of life is' -n 128 -c 256 -ub 32 -np 4
```

<details>
<summary>Command output · exit 0</summary>

```text
warning: no usable GPU found, --gpu-layers option will be ignored
warning: one possible reason is that llama.cpp was compiled without GPU support
warning: consult docs/build.md for compilation instructions
0.00.044.951 I system_info: n_threads = 2 (n_threads_batch = 2) / 4 | CPU : SSE3 = 1 | SSSE3 = 1 | AVX = 1 | AVX2 = 1 | F16C = 1 | FMA = 1 | BMI2 = 1 | AVX512 = 1 | AVX512_VBMI = 1 | AVX512_VNNI = 1 | LLAMAFILE = 1 | OPENMP = 1 | REPACK = 1 | 
0.00.089.750 W load: empty token at index 30143
0.00.091.309 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.00.091.329 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.00.143.994 W load: empty token at index 30143
0.00.145.767 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.00.146.171 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.00.230.947 I Creating context 1/4 for model 1/2
0.00.230.975 I Creating context 2/4 for model 1/2
0.00.231.110 I Creating context 3/4 for model 1/2
0.00.231.188 I Creating context 3/4 for model 2/2
0.00.231.875 I Creating context 4/4 for model 1/2
0.00.232.707 I Creating context 1/4 for model 2/2
0.00.232.775 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.232.780 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.232.877 I Creating context 2/4 for model 2/2
0.00.232.938 I Creating context 4/4 for model 2/2
0.00.232.957 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.233.042 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.233.475 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.233.738 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.236.108 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.238.657 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.02.361.264 I Model 2/2, Context 2/4: The meaning of life is a different color than the world. On this day, it is the most special year. Two friends saw each other walking and decided to start a race. Everyone was very excited.
The race was going to be the first to win, but it was a lot of fun! Everyone cheered and cheered as the race began.
The race was very long. All the other kids were so far ahead that they looked very tired, but they kept going. As the race went on, the other animals began to get tired. They needed to find a place to rest.
Suddenly, one of the

0.02.597.760 I Model 1/2, Context 2/4: The meaning of life is that I can do it. But I can only do it by myself".
I was very stubborn and didn't want to go to the university. But I was brave, so I could do it.
I said to myself, "Can you show me the way to the university?"
Mummy replied, "No, I am afraid you will get lost. You should go first."
I didn't think I could make it to the university. I was too stubborn." 
Mummy smiled and said, "But why not? It will be fun!"
O miller nodded and said,

0.02.637.413 I Model 1/2, Context 4/4: The meaning of life is a special day. It is the best day ever! The doorbell rang and a little girl answered. She had a big smile on her face and was standing in the living room.
The girl stepped in a circle and began to play. She found a big box with lots of different objects inside. She was so excited to see what was inside. 
The girl opened the box, and to her surprise she saw a cute puppy! She was so happy and ran to show her mom. 
Her mom smiled and said, “Oh my! What a funny puppy! What a wonderful surprise!”
The

0.02.809.024 I Model 2/2, Context 3/4: The meaning of life is a bit difficult. Little Sarah lives in her house and she is only three years old.
One day, Sarah's Mommy has a surprise for her. She told Sarah that it was time to release her toy. Sarah was so excited! She had never been to a toy before, but she knew it was important.
When Sarah opened the toy box, she was surprised to find a lot of toys inside! She couldn't believe it. There were so many toys! She was so happy.
Sarah took some toys to the living room, but her Mommy said

0.02.865.594 I Model 1/2, Context 1/4: The meaning of life is the best. All the birds had their own nest in the highest tree. It was a very special place to be. But in a different place, a big storm came. It was a tornado. The birds were scared and tried to fly away, but they couldn't.
The storm was getting closer and closer. Then, a loud voice shouted, "You have to leave now!"
The birds were very scared and could not fly away. They were too scared to leave the big tree in the middle of the night.
In the end, the birds had to stay in the tree. They were

0.02.946.648 I Model 2/2, Context 1/4: The meaning of life is called 'hate'. It is a special memory that is full of life and dreams. One day, a young boy named Jack wanted to learn how to be strong. He was scared and scared, but he was brave and decided to try.
He sat in front of the statue and tried to be brave, but he still felt scared. Then, he saw something else. A beautiful butterfly flew over and landed on the statue's petals. He could see it was delicate and beautiful.
Jack was determined to get closer to the butterfly. He slowly stepped forward and slowly

0.02.974.367 I Model 2/2, Context 4/4: The meaning of life is on a very special world. Everywhere it goes, people will see it and feel the sunshine and the open air. But one day, a big storm came and the wind blew the roofens of the house shut and the rain started to fall. It was very loud and everyone was scared.
In the end the family was able to protect the house from the storm, but they were still very scared. Then, the family had a great idea. They all started to build a roof that could protect the house. They worked very hard, but the roof kept falling down.
Soon the house was finished

0.02.979.952 I Model 1/2, Context 3/4: The meaning of life is a secret. It is a big mystery. Even a big mystery is that something we don't understand. But the courage inside and the mystery is important. So, if it has a mystery, it's always a good thing to know.<s> Once upon a time, there was a little girl named Lily. She loved to eat candy, especially the ones that had sweet fruit. One day, her mom said, "Lily, it's time to go to the doctor and get an x-ray. The doctor says we need to check your ears and see if we have any medicine."
Lily didn

0.02.981.743 I All threads finished without errors.
```

</details>

<a id="on-47"></a>

## 47. test-tiled-mulmat · PASS

Check tiled matrix multiplication.

```sh
/usr/bin/test-tiled-mulmat
```

<details>
<summary>Command output · exit 0</summary>

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
TEST 256x512 * 512x256 (q6_K): PASS (max_err: 0.000034, rms: 0.000006, tolerance: 0.001000)
TEST 256x512 * 512x256 (q5_K): PASS (max_err: 0.000044, rms: 0.000007, tolerance: 0.001000)
TEST 256x512 * 512x256 (q4_K): PASS (max_err: 0.000053, rms: 0.000007, tolerance: 0.001000)
TEST 256x512 * 512x256 (q3_K): PASS (max_err: 0.000031, rms: 0.000003, tolerance: 0.001000)
TEST 256x512 * 512x256 (q2_K): PASS (max_err: 0.000038, rms: 0.000007, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq4_xs): PASS (max_err: 0.000031, rms: 0.000003, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq2_xxs): PASS (max_err: 0.000023, rms: 0.000004, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq2_xs): PASS (max_err: 0.000023, rms: 0.000004, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq2_s): PASS (max_err: 0.000031, rms: 0.000004, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq3_xxs): PASS (max_err: 0.000031, rms: 0.000004, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq3_s): PASS (max_err: 0.000031, rms: 0.000004, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq1_s): PASS (max_err: 0.000031, rms: 0.000004, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq1_m): PASS (max_err: 0.000031, rms: 0.000004, tolerance: 0.001000)
TEST mul_mat_id 256x256x2 * 256x1x64 ids[8,64] (q4_K): PASS (max_err: 0.000038, rms: 0.000005, tolerance: 0.001000)
TEST mul_mat_id 512x300x4 * 512x1x150 ids[2,150] (iq2_xxs): PASS (max_err: 0.000031, rms: 0.000004, tolerance: 0.001000)
```

</details>

<a id="on-48"></a>

## 48. test-tokenizer-0 · 15 passed

[Command, output and results](details/x86_64-on-48.md)

<a id="on-49"></a>

## 49. test-tokenizer-1-bpe · FAIL

Check BPE token round trips.

```sh
/usr/bin/test-tokenizer-1-bpe models/ggml-vocab-gpt-2.gguf
```

<details>
<summary>Command output · exit 2 · escaped or normalized</summary>

[Full output (.gz)](output/x86_64-on-49.log.gz)

```text
main : reading vocab from: 'models/ggml-vocab-gpt-2.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 16 key-value pairs and 0 tensors from models/ggml-vocab-gpt-2.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = gpt2
llama_model_loader: - kv   1:                               general.name str              = gpt-2
llama_model_loader: - kv   2:                           gpt2.block_count u32              = 12
llama_model_loader: - kv   3:                        gpt2.context_length u32              = 1024
llama_model_loader: - kv   4:                      gpt2.embedding_length u32              = 768
llama_model_loader: - kv   5:                   gpt2.feed_forward_length u32              = 3072
llama_model_loader: - kv   6:                  gpt2.attention.head_count u32              = 12
llama_model_loader: - kv   7:          gpt2.attention.layer_norm_epsilon f32              = 0.000010
llama_model_loader: - kv   8:                          general.file_type u32              = 1
llama_model_loader: - kv   9:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  10:                         tokenizer.ggml.pre str              = gpt-2
llama_model_loader: - kv  11:                      tokenizer.ggml.tokens arr[str,50257]   = ["!", "\"", "#", "$", "%", "&", "'", ...
llama_model_loader: - kv  12:                  tokenizer.ggml.token_type arr[i32,50257]   = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  13:                      tokenizer.ggml.merges arr[str,50000]   = ["Ġ t", "Ġ a", "h e", "i n", "r e",...
llama_model_loader: - kv  14:                tokenizer.ggml.bos_token_id u32              = 50256
llama_model_loader: - kv  15:                tokenizer.ggml.eos_token_id u32              = 50256
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 2
load: 0 unused tokens
load: printing all EOG tokens:
load:   - 50256 ('<|endoftext|>')
load: special tokens cache size = 1
load: token to piece cache size = 0.3060 MB
print_info: arch                  = gpt2
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = BPE
print_info: n_vocab               = 50257
print_info: n_merges              = 50000
print_info: BOS token             = 50256 '<|endoftext|>'
print_info: EOS token             = 50256 '<|endoftext|>'
print_info: EOT token             = 50256 '<|endoftext|>'
print_info: LF token              = 198 'Ċ'
print_info: EOG token             = 50256 '<|endoftext|>'
print_info: max token length      = 256
llama_model_load: vocab only - skipping tensors
llama_context: constructing llama_context
llama_context: n_seq_max             = 1
llama_context: n_ctx                 = 512
llama_context: n_ctx_seq             = 512
llama_context: n_batch               = 512
llama_context: n_ubatch              = 512
llama_context: causal_attn           = 1
llama_context: flash_attn            = auto
llama_context: kv_unified            = false
llama_context: freq_base             = 0.0
llama_context: freq_scale            = 1
llama_context: n_rs_seq              = 0
llama_context: rs_replay             = false
llama_context: n_outputs_max         = 512
llama_context: n_outputs_max_per_seq = 1
llama_context: n_ctx_seq (512) > n_ctx_train (0) -- possible training context overflow
main : error: token 94 detokenizes to '\xa1'(1) but tokenization of this detokenizes to '�'(3)
```

</details>

The GPT-2 vocabulary failed the round trip for token 94.

<a id="on-50"></a>

## 50. test-tokenizer-1-spm · PASS

Check SentencePiece token round trips.

```sh
/usr/bin/test-tokenizer-1-spm models/ggml-vocab-llama-spm.gguf
```

<details>
<summary>Command output · exit 0</summary>

```text
main : reading vocab from: 'models/ggml-vocab-llama-spm.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 22 key-value pairs and 0 tensors from models/ggml-vocab-llama-spm.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = llama
llama_model_loader: - kv   1:                               general.name str              = llama-spm
llama_model_loader: - kv   2:                          llama.block_count u32              = 32
llama_model_loader: - kv   3:                       llama.context_length u32              = 4096
llama_model_loader: - kv   4:                     llama.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  llama.feed_forward_length u32              = 11008
llama_model_loader: - kv   6:                 llama.attention.head_count u32              = 32
llama_model_loader: - kv   7:              llama.attention.head_count_kv u32              = 32
llama_model_loader: - kv   8:     llama.attention.layer_norm_rms_epsilon f32              = 0.000010
llama_model_loader: - kv   9:                          general.file_type u32              = 1
llama_model_loader: - kv  10:                           llama.vocab_size u32              = 32000
llama_model_loader: - kv  11:                 llama.rope.dimension_count u32              = 128
llama_model_loader: - kv  12:                       tokenizer.ggml.model str              = llama
llama_model_loader: - kv  13:                         tokenizer.ggml.pre str              = default
llama_model_loader: - kv  14:                      tokenizer.ggml.tokens arr[str,32000]   = ["<unk>", "<s>", "</s>", "<0x00>", "<...
llama_model_loader: - kv  15:                      tokenizer.ggml.scores arr[f32,32000]   = [0.000000, 0.000000, 0.000000, 0.0000...
llama_model_loader: - kv  16:                  tokenizer.ggml.token_type arr[i32,32000]   = [2, 3, 3, 6, 6, 6, 6, 6, 6, 6, 6, 6, ...
llama_model_loader: - kv  17:                tokenizer.ggml.bos_token_id u32              = 1
llama_model_loader: - kv  18:                tokenizer.ggml.eos_token_id u32              = 2
llama_model_loader: - kv  19:            tokenizer.ggml.unknown_token_id u32              = 0
llama_model_loader: - kv  20:               tokenizer.ggml.add_bos_token bool             = true
llama_model_loader: - kv  21:               tokenizer.ggml.add_eos_token bool             = false
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 1
load: 0 unused tokens
load: control token:      1 '<s>' is not marked as EOG
load: printing all EOG tokens:
load:   - 2 ('</s>')
load: special tokens cache size = 3
load: token to piece cache size = 0.1684 MB
print_info: arch                  = llama
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = SPM
print_info: n_vocab               = 32000
print_info: n_merges              = 0
print_info: BOS token             = 1 '<s>'
print_info: EOS token             = 2 '</s>'
print_info: UNK token             = 0 '<unk>'
print_info: LF token              = 13 '<0x0A>'
print_info: EOG token             = 2 '</s>'
print_info: max token length      = 48
llama_model_load: vocab only - skipping tensors
llama_context: constructing llama_context
llama_context: n_seq_max             = 1
llama_context: n_ctx                 = 512
llama_context: n_ctx_seq             = 512
llama_context: n_batch               = 512
llama_context: n_ubatch              = 512
llama_context: causal_attn           = 1
llama_context: flash_attn            = auto
llama_context: kv_unified            = false
llama_context: freq_base             = 0.0
llama_context: freq_scale            = 1
llama_context: n_rs_seq              = 0
llama_context: rs_replay             = false
llama_context: n_outputs_max         = 512
llama_context: n_outputs_max_per_seq = 1
llama_context: n_ctx_seq (512) > n_ctx_train (0) -- possible training context overflow
llama_model_loader: loaded meta data with 22 key-value pairs and 0 tensors from models/ggml-vocab-llama-spm.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = llama
llama_model_loader: - kv   1:                               general.name str              = llama-spm
llama_model_loader: - kv   2:                          llama.block_count u32              = 32
llama_model_loader: - kv   3:                       llama.context_length u32              = 4096
llama_model_loader: - kv   4:                     llama.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  llama.feed_forward_length u32              = 11008
llama_model_loader: - kv   6:                 llama.attention.head_count u32              = 32
llama_model_loader: - kv   7:              llama.attention.head_count_kv u32              = 32
llama_model_loader: - kv   8:     llama.attention.layer_norm_rms_epsilon f32              = 0.000010
llama_model_loader: - kv   9:                          general.file_type u32              = 1
llama_model_loader: - kv  10:                           llama.vocab_size u32              = 32000
llama_model_loader: - kv  11:                 llama.rope.dimension_count u32              = 128
llama_model_loader: - kv  12:                       tokenizer.ggml.model str              = llama
llama_model_loader: - kv  13:                         tokenizer.ggml.pre str              = default
llama_model_loader: - kv  14:                      tokenizer.ggml.tokens arr[str,32000]   = ["<unk>", "<s>", "</s>", "<0x00>", "<...
llama_model_loader: - kv  15:                      tokenizer.ggml.scores arr[f32,32000]   = [0.000000, 0.000000, 0.000000, 0.0000...
llama_model_loader: - kv  16:                  tokenizer.ggml.token_type arr[i32,32000]   = [2, 3, 3, 6, 6, 6, 6, 6, 6, 6, 6, 6, ...
llama_model_loader: - kv  17:                tokenizer.ggml.bos_token_id u32              = 1
llama_model_loader: - kv  18:                tokenizer.ggml.eos_token_id u32              = 2
llama_model_loader: - kv  19:            tokenizer.ggml.unknown_token_id u32              = 0
llama_model_loader: - kv  20:               tokenizer.ggml.add_bos_token bool             = true
llama_model_loader: - kv  21:               tokenizer.ggml.add_eos_token bool             = false
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 1
validate_override: Using metadata override (  str) 'tokenizer.ggml.metaspace.prepend_scheme' = first
load: 0 unused tokens
load: control token:      1 '<s>' is not marked as EOG
load: printing all EOG tokens:
load:   - 2 ('</s>')
load: special tokens cache size = 3
load: token to piece cache size = 0.1684 MB
print_info: arch                  = llama
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = SPM
print_info: n_vocab               = 32000
print_info: n_merges              = 0
print_info: BOS token             = 1 '<s>'
print_info: EOS token             = 2 '</s>'
print_info: UNK token             = 0 '<unk>'
print_info: LF token              = 13 '<0x0A>'
print_info: EOG token             = 2 '</s>'
print_info: max token length      = 48
llama_model_load: vocab only - skipping tensors
```

</details>

<a id="on-51"></a>

## 51. test-unicode · PASS

Exercise Unicode handling.

```sh
/usr/bin/test-unicode
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="rocm-x86_64-off"></a>

<a id="rocm-x86_64-on"></a>

# ROCm Tests ON

<a id="rocm-on-1"></a>

## 1. test-alloc · PASS

Allocate model buffers.

```sh
/usr/bin/test-alloc
```

<details>
<summary>Command output · exit 0</summary>

```text
test_max_size_too_many_tensors PASSED
test_max_size_tensor_too_large PASSED
test_tensor_larger_than_max_size PASSED
test_not_enough_chunks PASSED
test_fill_leftover_space PASSED
test_view_inplace PASSED
test_reuse_and_free PASSED
test_merge_free_block(32) PASSED
test_merge_free_block(SIZE_MAX) PASSED
test_prefer_already_allocated_memory PASSED
test_multiple_buffer_types PASSED
test_buffer_size_zero PASSED
test_reallocation PASSED
test_graph_optimize_alloc_dep PASSED
test_graph_optimize_scratch PASSED
test_sched_grow_graph_size PASSED
test_sched_share_buffers PASSED
test_sched_share_buffers_reset PASSED
test_sched_share_buffers_grow_fail ggml_gallocr_reserve_n_impl: failed to allocate dummy_buffer_type buffer of size 256
ggml_gallocr_reserve_n_impl: failed to allocate dummy_buffer_type buffer of size 256
ggml_backend_sched_alloc_splits: failed to reserve graph buffers
PASSED
test_buft_alloc_buffer_n_single_buffer PASSED
test_buft_alloc_buffer_n_multi_buffer PASSED
test_buft_alloc_buffer_n_zero_size PASSED
test_buft_alloc_buffer_n_already_allocated PASSED
test_buft_alloc_buffer_n_views PASSED
test_alloc_ctx_tensors_from_buft_size_matches PASSED
test_buft_alloc_buffer_n_custom_override PASSED
test_buft_get_alloc_size_n_single_buffer PASSED
test_buft_get_alloc_size_n_multi_buffer PASSED
test_buft_get_alloc_size_n_single_tensor_exceeds_max PASSED
test_buft_get_alloc_size_n_zero_size PASSED
test_buft_get_alloc_size_n_already_allocated PASSED
test_buft_get_alloc_size_n_views PASSED
test_buft_get_alloc_size_n_n_tensors_zero PASSED
test_buft_get_alloc_size_n_alignment PASSED
test_buft_get_alloc_size_n_custom_override PASSED
test_buft_get_alloc_size_n_custom_override_ctx_size PASSED
test_buft_get_alloc_size_n_does_not_allocate PASSED
test_view_init_after_max_size_split PASSED
```

</details>

<a id="rocm-on-2"></a>

## 2. test-arg-parser · PASS

Parse command-line options.

```sh
/usr/bin/test-arg-parser
```

<details>
<summary>Command output · exit 0</summary>

```text
error while handling argument "-m": expected value for argument

usage:
-m,    --model FNAME                    model path to load
                                        (env: LLAMA_ARG_MODEL)


to show complete usage, run with -h
error while handling argument "-ngl": stoi

usage:
-ngl,  --gpu-layers, --n-gpu-layers N   max. number of layers to store in VRAM, either an exact number,
                                        'auto', or 'all' (default: auto)
                                        (env: LLAMA_ARG_N_GPU_LAYERS)


to show complete usage, run with -h
error while handling argument "-sm": invalid value

usage:
-sm,   --split-mode {none,layer,row,tensor}
                                        how to split the model across multiple GPUs, one of:
                                        - none: use one GPU only
                                        - layer (default): split layers and KV across GPUs (pipelined)
                                        - row: split weight across GPUs by rows (parallelized)
                                        - tensor: split weights and KV across GPUs (parallelized,
                                        EXPERIMENTAL)
                                        (env: LLAMA_ARG_SPLIT_MODE)


to show complete usage, run with -h
error while handling argument "--repeat-last-n": error: invalid repeat-last-n = -1


usage:
--repeat-last-n N                       last n tokens to consider for penalize (default: 64, 0 = disabled)


to show complete usage, run with -h
error while handling argument "--dry-penalty-last-n": error: invalid dry-penalty-last-n = -1


usage:
--dry-penalty-last-n N                  set DRY penalty for the last n tokens (default: 64, 0 = disable)


to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0


usage:
--repeat-penalty N                      penalize repeat sequence of tokens (default: 1.00, 1.0 = disabled)
                                        (env: LLAMA_ARG_REPEAT_PENALTY)


to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0


usage:
--repeat-penalty N                      penalize repeat sequence of tokens (default: 1.00, 1.0 = disabled)
                                        (env: LLAMA_ARG_REPEAT_PENALTY)


to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0


usage:
--repeat-penalty N                      penalize repeat sequence of tokens (default: 1.00, 1.0 = disabled)
                                        (env: LLAMA_ARG_REPEAT_PENALTY)


to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0


usage:
--repeat-penalty N                      penalize repeat sequence of tokens (default: 1.00, 1.0 = disabled)
                                        (env: LLAMA_ARG_REPEAT_PENALTY)


to show complete usage, run with -h
error while handling argument "--repeat-penalty": error: repeat-penalty must be finite and greater than 0


usage:
--repeat-penalty N                      penalize repeat sequence of tokens (default: 1.00, 1.0 = disabled)
                                        (env: LLAMA_ARG_REPEAT_PENALTY)


to show complete usage, run with -h
error while handling argument "--frequency-penalty": error: frequency-penalty must be finite


usage:
--frequency-penalty N                   repeat alpha frequency penalty (default: 0.00, 0.0 = disabled)
                                        (env: LLAMA_ARG_FREQUENCY_PENALTY)


to show complete usage, run with -h
error while handling argument "--frequency-penalty": error: frequency-penalty must be finite


usage:
--frequency-penalty N                   repeat alpha frequency penalty (default: 0.00, 0.0 = disabled)
                                        (env: LLAMA_ARG_FREQUENCY_PENALTY)


to show complete usage, run with -h
error while handling argument "--frequency-penalty": error: frequency-penalty must be finite


usage:
--frequency-penalty N                   repeat alpha frequency penalty (default: 0.00, 0.0 = disabled)
                                        (env: LLAMA_ARG_FREQUENCY_PENALTY)


to show complete usage, run with -h
error while handling argument "--presence-penalty": error: presence-penalty must be finite


usage:
--presence-penalty N                    repeat alpha presence penalty (default: 0.00, 0.0 = disabled)
                                        (env: LLAMA_ARG_PRESENCE_PENALTY)


to show complete usage, run with -h
error while handling argument "--presence-penalty": error: presence-penalty must be finite


usage:
--presence-penalty N                    repeat alpha presence penalty (default: 0.00, 0.0 = disabled)
                                        (env: LLAMA_ARG_PRESENCE_PENALTY)


to show complete usage, run with -h
error while handling argument "--presence-penalty": error: presence-penalty must be finite


usage:
--presence-penalty N                    repeat alpha presence penalty (default: 0.00, 0.0 = disabled)
                                        (env: LLAMA_ARG_PRESENCE_PENALTY)


to show complete usage, run with -h
error: invalid argument: --draft
error while handling argument "-lm": invalid value

usage:
-lm,   --load-mode MODE                 model loading mode (default: auto)
                                        - auto: mmap, unless a device does not support it
                                        - none: no special loading mode
                                        - mmap: memory-map model (if mmap disabled, slower load but may reduce
                                        pageouts if not using mlock)
                                        - mlock: force system to keep model in RAM rather than swapping or
                                        compressing
                                        - mmap+mlock: mmap + force system to keep model in RAM rather than
                                        swapping or compressing
                                        - dio: use DirectIO if available
                                        
                                        (env: LLAMA_ARG_LOAD_MODE)


to show complete usage, run with -h
error: --ignore-eos is not supported with --grammar or --json-schema

DEPRECATED: argument '--shard' specified multiple times, use comma-separated values instead (only last value will be used)
DEPRECATED: argument '--shard' specified multiple times, use comma-separated values instead (only last value will be used)
DEPRECATED: argument '--shard' specified multiple times, use comma-separated values instead (only last value will be used)
DEPRECATED: argument '--shard' specified multiple times, use comma-separated values instead (only last value will be used)
error while handling argument "--spec-synth-len": invalid value

usage:
--spec-synth-len L                      target mean synthetic acceptance length, including the target token
                                        (benchmarking only)
                                        (env: LLAMA_ARG_SPEC_SYNTH_LEN)


to show complete usage, run with -h
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
warning: llama.cpp was compiled without support for GPU offload. Setting a tensor split has no effect.
error while handling argument "-ts": got 17 input configs, but system only has 16 devices

usage:
-ts,   --tensor-split N0,N1,N2,...      fraction of the model to offload to each GPU, comma-separated list of
                                        proportions, e.g. 3,1
                                        (env: LLAMA_ARG_TENSOR_SPLIT)


to show complete usage, run with -h
error while handling argument "-fitt": got 17 input configs, but system only has 16 devices

usage:
-fitt, --fit-target MiB0,MiB1,MiB2,...
                                        target margin per device for --fit, comma-separated list of values,
                                        single value is broadcast across all devices, default: 1
                                        (env: LLAMA_ARG_FIT_TARGET)


to show complete usage, run with -h
error while handling environment variable "LLAMA_ARG_THREADS": stoi


error while handling environment variable "LLAMA_ARG_LOAD_MODE": invalid value


warn: LLAMA_ARG_MODEL environment variable is set, but will be overwritten by command line argument -m
test-arg-parser: make sure there is no duplicated arguments in any examples

test-arg-parser: test invalid usage

test-arg-parser: test valid usage

test-arg-parser: test environment variables (valid + invalid usages)

test-arg-parser: test negated environment variables

test-arg-parser: test environment variables being overwritten

test-arg-parser: test download functions

test-arg-parser: test good URL

test-arg-parser: test bad URL

test-arg-parser: test max size error
  expected error: error: cannot make GET request

test-arg-parser: all tests OK

```

</details>

<a id="rocm-on-3"></a>

## 3. test-autorelease · PASS

Check automatic resource release.

```sh
/usr/bin/test-autorelease
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/rocm-x86_64-on-3.log.gz)

```text
\x1b[33mWARNING: No model file provided. Skipping this test. Set LLAMACPP_TEST_MODELFILE=<gguf_model_path> to silence this warning and run this test.
\x1b[0m
```

</details>

<a id="rocm-on-4"></a>

## 4. test-backend-allreduce · PASS

Reduce data across backends.

```sh
/usr/bin/test-backend-allreduce
```

<details>
<summary>Command output · exit 0</summary>

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
Devices:
Need at least 2 devices for AllReduce, nothing to test
```

</details>

<a id="rocm-on-5"></a>

## 5. test-backend-ops · PASS

Execute backend operations.

```sh
/usr/bin/test-backend-ops
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/rocm-x86_64-on-5.log.gz)

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
Testing 1 devices

Backend 1/1: CPU
  Skipping CPU backend
1/1 backends passed
\x1b[1;32mOK\x1b[0m
```

</details>

<a id="rocm-on-6"></a>

## 6. test-backend-sampler · PASS

Sample through the backend.

```sh
/usr/bin/test-backend-sampler
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/rocm-x86_64-on-6.log.gz)

```text
\x1b[33mWARNING: No model file provided. Skipping this test. Set LLAMACPP_TEST_MODELFILE=<gguf_model_path> to silence this warning and run this test.
\x1b[0m
```

</details>

<a id="rocm-on-7"></a>

## 7. test-backend-sched · PASS

Schedule backend operations.

```sh
/usr/bin/test-backend-sched
```

<details>
<summary>Command output · exit 0</summary>

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
no non-CPU backend found, skipping
```

</details>

<a id="rocm-on-8"></a>

## 8. test-backend-tensor · PASS

Manipulate backend tensors.

```sh
/usr/bin/test-backend-tensor
```

<details>
<summary>Command output · exit 0</summary>

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
CPU PASSED
1/1 backends passed
MOCK PASSED
```

</details>

<a id="rocm-on-9"></a>

## 9. test-batch-alloc · 62 passed

Allocate batches.

```sh
/usr/bin/test-batch-alloc
```

<details>
<summary>Command output · exit 0</summary>

```text
init
  rejects_n_seq_max_too_large
  rejects_n_seq_max_too_large (1 assertion(s))                                  [PASS]
  rejects_invalid_token
  rejects_invalid_token (3 assertion(s))                                        [PASS]
  rejects_invalid_seq_id
  rejects_invalid_seq_id (4 assertion(s))                                       [PASS]
  copies_pos_seq_output
  copies_pos_seq_output (26 assertion(s))                                       [PASS]
  output_all
  output_all (2 assertion(s))                                                   [PASS]
  explicit_logits
  explicit_logits (9 assertion(s))                                              [PASS]
  pos_after_memory
  pos_after_memory (3 assertion(s))                                             [PASS]
  pos_continuity_with_memory
  pos_continuity_with_memory (3 assertion(s))                                   [PASS]
  rejects_non_continuous_positions
  rejects_non_continuous_positions (1 assertion(s))                             [PASS]
  rejects_decreasing_positions
  rejects_decreasing_positions (1 assertion(s))                                 [PASS]
  allows_equal_positions_in_seq
  allows_equal_positions_in_seq (1 assertion(s))                                [PASS]
  rejects_coupled_diverged_seqs
  rejects_coupled_diverged_seqs (2 assertion(s))                                [PASS]
init (56 assertion(s))                                                          [PASS]
content_types
  token_and_embd_together
  token_and_embd_together (10 assertion(s))                                     [PASS]
  rejects_mixed_content_types
  rejects_mixed_content_types (1 assertion(s))                                  [PASS]
  rejects_neither_token_nor_embd
  rejects_neither_token_nor_embd (1 assertion(s))                               [PASS]
  rejects_embd_size_mismatch
  rejects_embd_size_mismatch (5 assertion(s))                                   [PASS]
  rejects_double_embd
  rejects_double_embd (1 assertion(s))                                          [PASS]
  encoder_width
  encoder_width (5 assertion(s))                                                [PASS]
  rejects_mixing_widths
  rejects_mixing_widths (1 assertion(s))                                        [PASS]
content_types (24 assertion(s))                                                 [PASS]
mixed
  rejected_unless_allowed
  rejected_unless_allowed (2 assertion(s))                                      [PASS]
  layout_and_split
  layout_and_split (31 assertion(s))                                            [PASS]
  rejects_entry_with_both
  rejects_entry_with_both (2 assertion(s))                                      [PASS]
  mrope_pos_expanded
  mrope_pos_expanded (9 assertion(s))                                           [PASS]
  mrope_rule_follows_first_entry
  mrope_rule_follows_first_entry (2 assertion(s))                               [PASS]
mixed (46 assertion(s))                                                         [PASS]
compat
  token_batch_explicit_fields
  token_batch_explicit_fields (27 assertion(s))                                 [PASS]
  defaults_for_null_fields
  defaults_for_null_fields (14 assertion(s))                                    [PASS]
  auto_pos_starts_at_zero_without_memory
  auto_pos_starts_at_zero_without_memory (2 assertion(s))                       [PASS]
  auto_pos_is_tracked_per_seq
  auto_pos_is_tracked_per_seq (4 assertion(s))                                  [PASS]
  embd_batch_with_mrope_positions
  embd_batch_with_mrope_positions (27 assertion(s))                             [PASS]
  token_and_embd_both_set
  token_and_embd_both_set (9 assertion(s))                                      [PASS]
  embd_row_width_override
  embd_row_width_override (6 assertion(s))                                      [PASS]
compat (89 assertion(s))                                                        [PASS]
split
  split_simple_chunks
  split_simple_chunks (26 assertion(s))                                         [PASS]
  split_reset_allows_resplit
  split_reset_allows_resplit (4 assertion(s))                                   [PASS]
  split_equal_unequal_lengths
  split_equal_unequal_lengths (20 assertion(s))                                 [PASS]
  split_equal_coupled
  split_equal_coupled (8 assertion(s))                                          [PASS]
  split_seq_per_sequence
  split_seq_per_sequence (15 assertion(s))                                      [PASS]
  ubatch_reserve
  ubatch_reserve (9 assertion(s))                                               [PASS]
split (82 assertion(s))                                                         [PASS]
spans
  spans_types_and_ranges
  spans_types_and_ranges (26 assertion(s))                                      [PASS]
  no_span
  no_span (4 assertion(s))                                                      [PASS]
  rejects_span_in_two_runs
  rejects_span_in_two_runs (1 assertion(s))                                     [PASS]
  rejects_span_over_two_sequences
  rejects_span_over_two_sequences (1 assertion(s))                              [PASS]
  rejects_invalid_args
  rejects_invalid_args (5 assertion(s))                                         [PASS]
spans (37 assertion(s))                                                         [PASS]
keep_tail
  noop_when_seqs_complete
  noop_when_seqs_complete (5 assertion(s))                                      [PASS]
  defers_seq_with_short_remainder
  defers_seq_with_short_remainder (13 assertion(s))                             [PASS]
  completes_first_seq_when_all_violate
  completes_first_seq_when_all_violate (12 assertion(s))                        [PASS]
  truncates_to_preserve_tail
  truncates_to_preserve_tail (10 assertion(s))                                  [PASS]
  keeps_full_ubatch_with_sufficient_remainder
  keeps_full_ubatch_with_sufficient_remainder (6 assertion(s))                  [PASS]
  multi_seq_prefix_kept
  multi_seq_prefix_kept (8 assertion(s))                                        [PASS]
keep_tail (54 assertion(s))                                                     [PASS]
mrope
  pos_layout_and_split
  pos_layout_and_split (12 assertion(s))                                        [PASS]
  pos_jump_allowed
  pos_jump_allowed (3 assertion(s))                                             [PASS]
mrope (15 assertion(s))                                                         [PASS]
mtp_embd_width
  mtp_keeps_n_embd_inp_and_takes_state_at_n_embd_out
  mtp_keeps_n_embd_inp_and_takes_state_at_n_embd_out (4 assertion(s))           [PASS]
  mtp_state_falls_back_to_n_embd_when_no_override
  mtp_state_falls_back_to_n_embd_when_no_override (2 assertion(s))              [PASS]
  dflash_uses_n_embd_inp_enc
  dflash_uses_n_embd_inp_enc (3 assertion(s))                                   [PASS]
mtp_embd_width (9 assertion(s))                                                 [PASS]

tests      : 62
assertions : 412
failures   : 0
exceptions : 0
skipped    : 0
```

</details>

| Case | Result |
|---|---|
| `rejects_n_seq_max_too_large (1 assertion(s))` | PASS |
| `rejects_invalid_token (3 assertion(s))` | PASS |
| `rejects_invalid_seq_id (4 assertion(s))` | PASS |
| `copies_pos_seq_output (26 assertion(s))` | PASS |
| `output_all (2 assertion(s))` | PASS |
| `explicit_logits (9 assertion(s))` | PASS |
| `pos_after_memory (3 assertion(s))` | PASS |
| `pos_continuity_with_memory (3 assertion(s))` | PASS |
| `rejects_non_continuous_positions (1 assertion(s))` | PASS |
| `rejects_decreasing_positions (1 assertion(s))` | PASS |
| `allows_equal_positions_in_seq (1 assertion(s))` | PASS |
| `rejects_coupled_diverged_seqs (2 assertion(s))` | PASS |
| `init (56 assertion(s))` | PASS |
| `token_and_embd_together (10 assertion(s))` | PASS |
| `rejects_mixed_content_types (1 assertion(s))` | PASS |
| `rejects_neither_token_nor_embd (1 assertion(s))` | PASS |
| `rejects_embd_size_mismatch (5 assertion(s))` | PASS |
| `rejects_double_embd (1 assertion(s))` | PASS |
| `encoder_width (5 assertion(s))` | PASS |
| `rejects_mixing_widths (1 assertion(s))` | PASS |
| `content_types (24 assertion(s))` | PASS |
| `rejected_unless_allowed (2 assertion(s))` | PASS |
| `layout_and_split (31 assertion(s))` | PASS |
| `rejects_entry_with_both (2 assertion(s))` | PASS |
| `mrope_pos_expanded (9 assertion(s))` | PASS |
| `mrope_rule_follows_first_entry (2 assertion(s))` | PASS |
| `mixed (46 assertion(s))` | PASS |
| `token_batch_explicit_fields (27 assertion(s))` | PASS |
| `defaults_for_null_fields (14 assertion(s))` | PASS |
| `auto_pos_starts_at_zero_without_memory (2 assertion(s))` | PASS |
| `auto_pos_is_tracked_per_seq (4 assertion(s))` | PASS |
| `embd_batch_with_mrope_positions (27 assertion(s))` | PASS |
| `token_and_embd_both_set (9 assertion(s))` | PASS |
| `embd_row_width_override (6 assertion(s))` | PASS |
| `compat (89 assertion(s))` | PASS |
| `split_simple_chunks (26 assertion(s))` | PASS |
| `split_reset_allows_resplit (4 assertion(s))` | PASS |
| `split_equal_unequal_lengths (20 assertion(s))` | PASS |
| `split_equal_coupled (8 assertion(s))` | PASS |
| `split_seq_per_sequence (15 assertion(s))` | PASS |
| `ubatch_reserve (9 assertion(s))` | PASS |
| `split (82 assertion(s))` | PASS |
| `spans_types_and_ranges (26 assertion(s))` | PASS |
| `no_span (4 assertion(s))` | PASS |
| `rejects_span_in_two_runs (1 assertion(s))` | PASS |
| `rejects_span_over_two_sequences (1 assertion(s))` | PASS |
| `rejects_invalid_args (5 assertion(s))` | PASS |
| `spans (37 assertion(s))` | PASS |
| `noop_when_seqs_complete (5 assertion(s))` | PASS |
| `defers_seq_with_short_remainder (13 assertion(s))` | PASS |
| `completes_first_seq_when_all_violate (12 assertion(s))` | PASS |
| `truncates_to_preserve_tail (10 assertion(s))` | PASS |
| `keeps_full_ubatch_with_sufficient_remainder (6 assertion(s))` | PASS |
| `multi_seq_prefix_kept (8 assertion(s))` | PASS |
| `keep_tail (54 assertion(s))` | PASS |
| `pos_layout_and_split (12 assertion(s))` | PASS |
| `pos_jump_allowed (3 assertion(s))` | PASS |
| `mrope (15 assertion(s))` | PASS |
| `mtp_keeps_n_embd_inp_and_takes_state_at_n_embd_out (4 assertion(s))` | PASS |
| `mtp_state_falls_back_to_n_embd_when_no_override (2 assertion(s))` | PASS |
| `dflash_uses_n_embd_inp_enc (3 assertion(s))` | PASS |
| `mtp_embd_width (9 assertion(s))` | PASS |

<a id="rocm-on-10"></a>

## 10. test-chat · PASS

[Command, output and results](details/rocm-x86_64-on-10.md)

<a id="rocm-on-11"></a>

## 11. test-chat-analysis · PASS

Analyze chat templates.

```sh
/usr/bin/test-chat-analysis
```

<details>
<summary>Command output · exit 0 · excerpt · escaped or normalized</summary>

[Full output (.gz)](output/rocm-x86_64-on-11.log.gz)

```text

\x1b[1m\x1b[38;5;126m================================================================================
                      TEMPLATE ANALYSIS TOOL
================================================================================
\x1b[0mAnalyzing \x1b[1m\x1b[38;5;81m37\x1b[0m template(s)

\x1b[1m\x1b[38;5;126m================================================================================
                    ANALYZING TEMPLATE: models/templates/Apertus-8B-Instruct.jinja
================================================================================
\x1b[0m\x1b[1m\x1b[38;5;126m=== Starting differential analysis ===
\x1b[0m\x1b[1m\x1b[38;5;214mPhase 1: Reasoning analysis
\x1b[0m\x1b[1m\x1b[38;5;214mPhase 2: Content analysis
\x1b[0m\x1b[1m\x1b[38;5;214mPhase 3: Tool call analysis
\x1b[0m
--- Reasoning & Content Structure ---
user_msg_start: <|user_start|>
assistant_msg_start: <|assistant_start|>
reasoning_mode: NONE
reasoning_start: ''
reasoning_end: ''
content_mode: PLAIN
content_start: ''
content_end: ''

--- Tool Call Structure ---
tool_mode: JSON_NATIVE
supports_tools: true
supports_parallel_calls: true
tool_section_start: '<|tools_prefix|>'
tool_section_end: '<|tools_suffix|>'
per_call_start: ''
per_call_end: ''
func_name_prefix: ''
func_name_suffix: ''
func_args_separator: ''
func_close: ''
call_id_prefix: ''
call_id_suffix: ''
call_id_pos: 'NONE'
args_start: ''
args_end: ''
arg_name_prefix: ''
arg_name_suffix: ''
arg_value_prefix: ''
arg_value_suffix: ''
name_field: ''
args_field: ''
id_field: ''
gen_id_field: ''
parameter_order: ''
\x1b[1m\x1b[38;5;126m=== Differential analysis complete ===
\x1b[0m
\x1b[1m\x1b[38;5;81m=== Template Capabilities (from jinja::caps) ===\x1b[0m
\x1b[1m\x1b[38;5;12msupports_tools:\x1b[0m true
\x1b[1m\x1b[38;5;12msupports_tool_calls:\x1b[0m true
\x1b[1m\x1b[38;5;12msupports_system_role:\x1b[0m true
\x1b[1m\x1b[38;5;12msupports_parallel_tool_calls:\x1b[0m true
\x1b[1m\x1b[38;5;12msupports_typed_content:\x1b[0m false
\x1b[1m\x1b[38;5;12msupports_string_content:\x1b[0m true

\x1b[1m\x1b[38;5;81m=== Diff: With vs Without Tools (single user message) ===\x1b[0m
\x1b[1m\x1b[38;5;176mCommon Prefix:\x1b[0m '<|system_start|>You are Apertus, a helpful assistant created by the SwissAI initiative.
Knowledge cutoff: 2024-04
Current date: 2026-12-26<|system_end|><|developer_start|>Deliberation: enabled
Tool Capabilities:'
\x1b[1m\x1b[38;5;61mCommon Suffix:\x1b[0m '<|developer_end|><|user_start|>Hello, please help me.<|user_end|>'
\x1b[1m\x1b[38;5;83mLeft (difference):\x1b[0m ' disabled'
\x1b[1m\x1b[38;5;209mRight (difference):\x1b[0m '
// A test function for debugging
type test_function_name = (_: {
// First parameter
param1: string,
// Second parameter
param2: string
}) => any;'

\x1b[1m\x1b[38;5;81m=== Diff: With vs Without add_generation_prompt (single user message) ===\x1b[0m
\x1b[1m\x1b[38;5;176mCommon Prefix:\x1b[0m '<|system_start|>You are Apertus, a helpful assistant created by the SwissAI initiative.
Knowledge cutoff: 2024-04
Current date: 2026-12-26<|system_end|><|developer_start|>Deliberation: enabled
Tool Capabilities: disabled<|developer_end|><|user_start|>Hello, please help me.<|user_end|>'
\x1b[1m\x1b[38;5;61mCommon Suffix:\x1b[0m ''
\x1b[1m\x1b[38;5;83mLeft (difference):\x1b[0m ''
\x1b[1m\x1b[38;5;209mRight (difference):\x1b[0m '<|assistant_start|>'

\x1b[1m\x1b[38;5;81m=== Diff: With vs Without reasoning_content (user, assistant) ===\x1b[0m
\x1b[1m\x1b[38;5;176mCommon Prefix:\x1b[0m '<|system_start|>You are Apertus, a helpful assistant created by the SwissAI initiative.
Knowledge cutoff: 2024-04

[... output omitted ...]

</PULL_REQUESTS>

<PROBLEM_SOLVING_WORKFLOW>
1. EXPLORATION: Thoroughly explore relevant files and understand the context before proposing solutions
2. ANALYSIS: Consider multiple approaches and select the most promising one
3. TESTING:
   * For bug fixes: Create tests to verify issues before implementing fixes
   * For new features: Consider test-driven development when appropriate
   * If the repository lacks testing infrastructure and implementing tests would require extensive setup, consult with the user before investing time in building testing infrastructure
   * If the environment is not set up to run tests, consult with the user first before investing time to install all dependencies
4. IMPLEMENTATION: Make focused, minimal changes to address the problem
5. VERIFICATION: If the environment is set up to run tests, test your implementation thoroughly, including edge cases. If the environment is not set up to run tests, consult with the user first before investing time to run tests.
</PROBLEM_SOLVING_WORKFLOW>

<SECURITY>
* Only use GITHUB_TOKEN and other credentials in ways the user has explicitly requested and would expect.
* Use APIs to work with GitHub or other platforms, unless the user asks otherwise or your task requires browsing.
</SECURITY>

<ENVIRONMENT_SETUP>
* When user asks you to run an application, don't stop if the application is not installed. Instead, please install the application and run the command again.
* If you encounter missing dependencies:
  1. First, look around in the repository for existing dependency files (requirements.txt, pyproject.toml, package.json, Gemfile, etc.)
  2. If dependency files exist, use them to install all dependencies at once (e.g., `pip install -r requirements.txt`, `npm install`, etc.)
  3. Only install individual packages directly if no dependency files are found or if only specific packages are needed
* Similarly, if you encounter missing dependencies for essential tools requested by the user, install them when possible.
</ENVIRONMENT_SETUP>

<TROUBLESHOOTING>
* If you've made repeated attempts to solve a problem but tests still fail or the user reports it's still broken:
  1. Step back and reflect on 5-7 different possible sources of the problem
  2. Assess the likelihood of each possible cause
  3. Methodically address the most likely causes, starting with the highest probability
  4. Document your reasoning process
* When you run into any major issue while executing a plan from the user, please don't try to directly work around it. Instead, propose a new plan and confirm with the user before proceeding.
</TROUBLESHOOTING>[/SYSTEM_PROMPT][INST]Hello, please help me.[/INST]I can help you with that.[INST]Thank you.[/INST]'
\x1b[1m\x1b[38;5;61mCommon Suffix:\x1b[0m ''
\x1b[1m\x1b[38;5;83mLeft (difference):\x1b[0m ''
\x1b[1m\x1b[38;5;209mRight (difference):\x1b[0m ''
Analysis failed: 
------------
While executing MemberExpression at line 74, column 24 in source:
...     {%- else %}↵            {{- message['content'][0]['text'] }}↵        {%- en...
                                           ^
Error: Cannot access property with non-string: got Integer

\x1b[1m\x1b[38;5;83m================================================================================
                      ANALYSIS COMPLETE
================================================================================
\x1b[0m
```

</details>

<a id="rocm-on-12"></a>

## 12. test-chat-auto-parser · 112 passed

Parse chat output automatically.

```sh
/usr/bin/test-chat-auto-parser
```

<details>
<summary>Command output · exit 0</summary>

```text
diff_split
  calculate_diff_split basic
  calculate_diff_split basic (12 assertion(s))                                  [PASS]
  calculate_diff_split identical
  calculate_diff_split identical (16 assertion(s))                              [PASS]
  calculate_diff_split common prefix
  calculate_diff_split common prefix (12 assertion(s))                          [PASS]
  calculate_diff_split common suffix
  calculate_diff_split common suffix (12 assertion(s))                          [PASS]
  calculate_diff_split common both
  calculate_diff_split common both (16 assertion(s))                            [PASS]
  calculate_diff_split empty cases
  calculate_diff_split empty cases (20 assertion(s))                            [PASS]
  calculate_diff_split no common
  calculate_diff_split no common (12 assertion(s))                              [PASS]
  calculate_diff_split single char
  calculate_diff_split single char (16 assertion(s))                            [PASS]
  calculate_diff_split overlaps
  calculate_diff_split overlaps (20 assertion(s))                               [PASS]
  calculate_diff_split tag boundaries
  calculate_diff_split tag boundaries (31 assertion(s))                         [PASS]
  calculate_diff_split generation prompt
  calculate_diff_split generation prompt (6 assertion(s))                       [PASS]
diff_split (173 assertion(s))                                                   [PASS]
common_prefix
  until_common_prefix basic
  until_common_prefix basic (6 assertion(s))                                    [PASS]
common_prefix (6 assertion(s))                                                  [PASS]
common_suffix
  after_common_suffix basic
  after_common_suffix basic (7 assertion(s))                                    [PASS]
common_suffix (7 assertion(s))                                                  [PASS]
compare_variants
  compare_variants basic
  compare_variants basic (2 assertion(s))                                       [PASS]
  compare_variants messages modifier
  compare_variants messages modifier (3 assertion(s))                           [PASS]
  compare_variants tools modifier
  compare_variants tools modifier (3 assertion(s))                              [PASS]
  compare_variants both modifiers
  compare_variants both modifiers (3 assertion(s))                              [PASS]
  compare_variants template failure
  compare_variants template failure (1 assertion(s))                            [PASS]
  compare_variants identity
  compare_variants identity (5 assertion(s))                                    [PASS]
compare_variants (17 assertion(s))                                              [PASS]
segments
  single_square_marker
  single_square_marker (6 assertion(s))                                         [PASS]
  single_diagonal_marker
  single_diagonal_marker (6 assertion(s))                                       [PASS]
  paired_markers
  paired_markers (6 assertion(s))                                               [PASS]
  double_different_markers
  double_different_markers (8 assertion(s))                                     [PASS]
  in_between
  in_between (12 assertion(s))                                                  [PASS]
segments (38 assertion(s))                                                      [PASS]
seed_oss_diffs
  Seed-OSS tool presence
  Seed-OSS tool presence (14 assertion(s))                                      [PASS]
  Seed-OSS call count
  Seed-OSS call count (14 assertion(s))                                         [PASS]
  Seed-OSS function names
  Seed-OSS function names (5 assertion(s))                                      [PASS]
  Seed-OSS argument count
  Seed-OSS argument count (8 assertion(s))                                      [PASS]
  Seed-OSS args presence
  Seed-OSS args presence (10 assertion(s))                                      [PASS]
  Seed-OSS tool with reasoning
  Seed-OSS tool with reasoning (10 assertion(s))                                [PASS]
seed_oss_diffs (61 assertion(s))                                                [PASS]
cohere
  Cohere reasoning detection
  Cohere reasoning detection (7 assertion(s))                                   [PASS]
cohere (7 assertion(s))                                                         [PASS]
nemotron
  Nemotron reasoning detection
  Nemotron reasoning detection (7 assertion(s))                                 [PASS]
  Nemotron tool format
  Nemotron tool format (14 assertion(s))                                        [PASS]
nemotron (21 assertion(s))                                                      [PASS]
laguna
  Laguna reasoning detection
  Laguna reasoning detection (4 assertion(s))                                   [PASS]
  Laguna tool format
  Laguna tool format (2 assertion(s))                                           [PASS]
  Laguna stop string
  Laguna stop string (2 assertion(s))                                           [PASS]
laguna (8 assertion(s))                                                         [PASS]
laguna-s
  Laguna-S(v8) reasoning detection
  Laguna-S(v8) reasoning detection (4 assertion(s))                             [PASS]
  Laguna-S(v8) tool format
  Laguna-S(v8) tool format (2 assertion(s))                                     [PASS]
  Laguna-S(v8) preserve reasoning
  Laguna-S(v8) preserve reasoning (2 assertion(s))                              [PASS]
laguna-s (8 assertion(s))                                                       [PASS]
laguna-xs2
  Laguna-XS.2(v5) reasoning detection
  Laguna-XS.2(v5) reasoning detection (4 assertion(s))                          [PASS]
  Laguna-XS.2(v5) tool format
  Laguna-XS.2(v5) tool format (2 assertion(s))                                  [PASS]
laguna-xs2 (6 assertion(s))                                                     [PASS]
smollm3
  SmolLM3 reasoning detection
  SmolLM3 reasoning detection (9 assertion(s))                                  [PASS]
smollm3 (9 assertion(s))                                                        [PASS]
standard_json_tools
  OpenAI format
  OpenAI format (5 assertion(s))                                                [PASS]
  Cohere format
  Cohere format (5 assertion(s))                                                [PASS]
  function-as-key format
  function-as-key format (5 assertion(s))                                       [PASS]
standard_json_tools (15 assertion(s))                                           [PASS]
normalize_quotes_to_json
  basic single to double quotes
  basic single to double quotes (1 assertion(s))                                [PASS]
  escaped single quote inside single-quoted string
  escaped single quote inside single-quoted string (1 assertion(s))             [PASS]
  double quote inside single-quoted string
  double quote inside single-quoted string (1 assertion(s))                     [PASS]
  nested backslash escapes
  nested backslash escapes (1 assertion(s))                                     [PASS]
  newline escapes
  newline escapes (1 assertion(s))                                              [PASS]
  mixed quotes
  mixed quotes (1 assertion(s))                                                 [PASS]
  embedded quotes - the test case
  embedded quotes - the test case (5 assertion(s))                              [PASS]
normalize_quotes_to_json (11 assertion(s))                                      [PASS]
tagged_args_embedded_quotes
tagged_args_embedded_quotes (8 assertion(s))                                    [PASS]
bailing_v3
bailing_v3 (3 assertion(s))                                                     [PASS]
role_markers_all_templates
  Bielik-11B-v3.0-Instruct.jinja
  Bielik-11B-v3.0-Instruct.jinja (3 assertion(s))                               [PASS]
  HuggingFaceTB-SmolLM3-3B.jinja
  HuggingFaceTB-SmolLM3-3B.jinja (3 assertion(s))                               [PASS]
  MiMo-VL.jinja
  MiMo-VL.jinja (3 assertion(s))                                                [PASS]
  NousResearch-Hermes-2-Pro-Llama-3-8B-tool_use.jinja
  NousResearch-Hermes-2-Pro-Llama-3-8B-tool_use.jinja (3 assertion(s))          [PASS]
  NousResearch-Hermes-3-Llama-3.1-8B-tool_use.jinja
  NousResearch-Hermes-3-Llama-3.1-8B-tool_use.jinja (3 assertion(s))            [PASS]
  NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja
  NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja (3 assertion(s))                    [PASS]
  Qwen3.5-4B.jinja
  Qwen3.5-4B.jinja (3 assertion(s))                                             [PASS]
  Qwen3-Coder.jinja
  Qwen3-Coder.jinja (3 assertion(s))                                            [PASS]
  Qwen-Qwen2.5-7B-Instruct.jinja
  Qwen-Qwen2.5-7B-Instruct.jinja (3 assertion(s))                               [PASS]
  Qwen-Qwen3-0.6B.jinja
  Qwen-Qwen3-0.6B.jinja (3 assertion(s))                                        [PASS]
  Qwen-QwQ-32B.jinja
  Qwen-QwQ-32B.jinja (3 assertion(s))                                           [PASS]
  StepFun3.5-Flash.jinja
  StepFun3.5-Flash.jinja (3 assertion(s))                                       [PASS]
  deepseek-ai-DeepSeek-R1-Distill-Llama-8B.jinja
  deepseek-ai-DeepSeek-R1-Distill-Llama-8B.jinja (3 assertion(s))               [PASS]
  deepseek-ai-DeepSeek-R1-Distill-Qwen-32B.jinja
  deepseek-ai-DeepSeek-R1-Distill-Qwen-32B.jinja (3 assertion(s))               [PASS]
  deepseek-ai-DeepSeek-V3.1.jinja
  deepseek-ai-DeepSeek-V3.1.jinja (3 assertion(s))                              [PASS]
  llama-cpp-deepseek-r1.jinja
  llama-cpp-deepseek-r1.jinja (3 assertion(s))                                  [PASS]
  meetkai-functionary-medium-v3.1.jinja
  meetkai-functionary-medium-v3.1.jinja (3 assertion(s))                        [PASS]
  meta-llama-Llama-3.1-8B-Instruct.jinja
  meta-llama-Llama-3.1-8B-Instruct.jinja (3 assertion(s))                       [PASS]
  meta-llama-Llama-3.2-3B-Instruct.jinja
  meta-llama-Llama-3.2-3B-Instruct.jinja (3 assertion(s))                       [PASS]
  meta-llama-Llama-3.3-70B-Instruct.jinja
  meta-llama-Llama-3.3-70B-Instruct.jinja (3 assertion(s))                      [PASS]
  fireworks-ai-llama-3-firefunction-v2.jinja
  fireworks-ai-llama-3-firefunction-v2.jinja (3 assertion(s))                   [PASS]
  microsoft-Phi-3.5-mini-instruct.jinja
  microsoft-Phi-3.5-mini-instruct.jinja (3 assertion(s))                        [PASS]
  GLM-4.6.jinja
  GLM-4.6.jinja (3 assertion(s))                                                [PASS]
  unsloth-Apriel-1.5.jinja
  unsloth-Apriel-1.5.jinja (3 assertion(s))                                     [PASS]
  GLM-4.7-Flash.jinja
  GLM-4.7-Flash.jinja (3 assertion(s))                                          [PASS]
  google-gemma-2-2b-it.jinja
  google-gemma-2-2b-it.jinja (3 assertion(s))                                   [PASS]
  ibm-granite-granite-3.3-2B-Instruct.jinja
  ibm-granite-granite-3.3-2B-Instruct.jinja (3 assertion(s))                    [PASS]
  ibm-granite-granite-4.0.jinja
  ibm-granite-granite-4.0.jinja (3 assertion(s))                                [PASS]
  CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja
  CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja (3 assertion(s))          [PASS]
  CohereForAI-c4ai-command-r-plus-tool_use.jinja
  CohereForAI-c4ai-command-r-plus-tool_use.jinja (3 assertion(s))               [PASS]
  mistralai-Mistral-Nemo-Instruct-2407.jinja
  mistralai-Mistral-Nemo-Instruct-2407.jinja (3 assertion(s))                   [PASS]
  Mistral-Small-3.2-24B-Instruct-2506.jinja
  Mistral-Small-3.2-24B-Instruct-2506.jinja (3 assertion(s))                    [PASS]
  Apertus-8B-Instruct.jinja
  Apertus-8B-Instruct.jinja (3 assertion(s))                                    [PASS]
  swiss-ai-Apertus-v1.5.jinja
  swiss-ai-Apertus-v1.5.jinja (3 assertion(s))                                  [PASS]
  Apriel-1.6-15b-Thinker-fixed.jinja
  Apriel-1.6-15b-Thinker-fixed.jinja (3 assertion(s))                           [PASS]
  ByteDance-Seed-OSS.jinja
  ByteDance-Seed-OSS.jinja (3 assertion(s))                                     [PASS]
  GigaChat3.1-10B-A1.8B.jinja
  GigaChat3.1-10B-A1.8B.jinja (3 assertion(s))                                  [PASS]
  MiniMax-M2.jinja
  MiniMax-M2.jinja (3 assertion(s))                                             [PASS]
  tencent-Hy3.jinja
  tencent-Hy3.jinja (3 assertion(s))                                            [PASS]
  NVIDIA-Nemotron-Nano-v2.jinja
  NVIDIA-Nemotron-Nano-v2.jinja (3 assertion(s))                                [PASS]
  Reka-Edge.jinja
  Reka-Edge.jinja (3 assertion(s))                                              [PASS]
  llama-cpp-rwkv-world.jinja
  llama-cpp-rwkv-world.jinja (3 assertion(s))                                   [PASS]
  upstage-Solar-Open-100B.jinja
  upstage-Solar-Open-100B.jinja (3 assertion(s))                                [PASS]
role_markers_all_templates (129 assertion(s))                                   [PASS]

tests      : 112
assertions : 527
failures   : 0
exceptions : 0
skipped    : 0
```

</details>

| Case | Result |
|---|---|
| `calculate_diff_split basic (12 assertion(s))` | PASS |
| `calculate_diff_split identical (16 assertion(s))` | PASS |
| `calculate_diff_split common prefix (12 assertion(s))` | PASS |
| `calculate_diff_split common suffix (12 assertion(s))` | PASS |
| `calculate_diff_split common both (16 assertion(s))` | PASS |
| `calculate_diff_split empty cases (20 assertion(s))` | PASS |
| `calculate_diff_split no common (12 assertion(s))` | PASS |
| `calculate_diff_split single char (16 assertion(s))` | PASS |
| `calculate_diff_split overlaps (20 assertion(s))` | PASS |
| `calculate_diff_split tag boundaries (31 assertion(s))` | PASS |
| `calculate_diff_split generation prompt (6 assertion(s))` | PASS |
| `diff_split (173 assertion(s))` | PASS |
| `until_common_prefix basic (6 assertion(s))` | PASS |
| `common_prefix (6 assertion(s))` | PASS |
| `after_common_suffix basic (7 assertion(s))` | PASS |
| `common_suffix (7 assertion(s))` | PASS |
| `compare_variants basic (2 assertion(s))` | PASS |
| `compare_variants messages modifier (3 assertion(s))` | PASS |
| `compare_variants tools modifier (3 assertion(s))` | PASS |
| `compare_variants both modifiers (3 assertion(s))` | PASS |
| `compare_variants template failure (1 assertion(s))` | PASS |
| `compare_variants identity (5 assertion(s))` | PASS |
| `compare_variants (17 assertion(s))` | PASS |
| `single_square_marker (6 assertion(s))` | PASS |
| `single_diagonal_marker (6 assertion(s))` | PASS |
| `paired_markers (6 assertion(s))` | PASS |
| `double_different_markers (8 assertion(s))` | PASS |
| `in_between (12 assertion(s))` | PASS |
| `segments (38 assertion(s))` | PASS |
| `Seed-OSS tool presence (14 assertion(s))` | PASS |
| `Seed-OSS call count (14 assertion(s))` | PASS |
| `Seed-OSS function names (5 assertion(s))` | PASS |
| `Seed-OSS argument count (8 assertion(s))` | PASS |
| `Seed-OSS args presence (10 assertion(s))` | PASS |
| `Seed-OSS tool with reasoning (10 assertion(s))` | PASS |
| `seed_oss_diffs (61 assertion(s))` | PASS |
| `Cohere reasoning detection (7 assertion(s))` | PASS |
| `cohere (7 assertion(s))` | PASS |
| `Nemotron reasoning detection (7 assertion(s))` | PASS |
| `Nemotron tool format (14 assertion(s))` | PASS |
| `nemotron (21 assertion(s))` | PASS |
| `Laguna reasoning detection (4 assertion(s))` | PASS |
| `Laguna tool format (2 assertion(s))` | PASS |
| `Laguna stop string (2 assertion(s))` | PASS |
| `laguna (8 assertion(s))` | PASS |
| `Laguna-S(v8) reasoning detection (4 assertion(s))` | PASS |
| `Laguna-S(v8) tool format (2 assertion(s))` | PASS |
| `Laguna-S(v8) preserve reasoning (2 assertion(s))` | PASS |
| `laguna-s (8 assertion(s))` | PASS |
| `Laguna-XS.2(v5) reasoning detection (4 assertion(s))` | PASS |
| `Laguna-XS.2(v5) tool format (2 assertion(s))` | PASS |
| `laguna-xs2 (6 assertion(s))` | PASS |
| `SmolLM3 reasoning detection (9 assertion(s))` | PASS |
| `smollm3 (9 assertion(s))` | PASS |
| `OpenAI format (5 assertion(s))` | PASS |
| `Cohere format (5 assertion(s))` | PASS |
| `function-as-key format (5 assertion(s))` | PASS |
| `standard_json_tools (15 assertion(s))` | PASS |
| `basic single to double quotes (1 assertion(s))` | PASS |
| `escaped single quote inside single-quoted string (1 assertion(s))` | PASS |
| `double quote inside single-quoted string (1 assertion(s))` | PASS |
| `nested backslash escapes (1 assertion(s))` | PASS |
| `newline escapes (1 assertion(s))` | PASS |
| `mixed quotes (1 assertion(s))` | PASS |
| `embedded quotes - the test case (5 assertion(s))` | PASS |
| `normalize_quotes_to_json (11 assertion(s))` | PASS |
| `tagged_args_embedded_quotes (8 assertion(s))` | PASS |
| `bailing_v3 (3 assertion(s))` | PASS |
| `Bielik-11B-v3.0-Instruct.jinja (3 assertion(s))` | PASS |
| `HuggingFaceTB-SmolLM3-3B.jinja (3 assertion(s))` | PASS |
| `MiMo-VL.jinja (3 assertion(s))` | PASS |
| `NousResearch-Hermes-2-Pro-Llama-3-8B-tool_use.jinja (3 assertion(s))` | PASS |
| `NousResearch-Hermes-3-Llama-3.1-8B-tool_use.jinja (3 assertion(s))` | PASS |
| `NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja (3 assertion(s))` | PASS |
| `Qwen3.5-4B.jinja (3 assertion(s))` | PASS |
| `Qwen3-Coder.jinja (3 assertion(s))` | PASS |
| `Qwen-Qwen2.5-7B-Instruct.jinja (3 assertion(s))` | PASS |
| `Qwen-Qwen3-0.6B.jinja (3 assertion(s))` | PASS |
| `Qwen-QwQ-32B.jinja (3 assertion(s))` | PASS |
| `StepFun3.5-Flash.jinja (3 assertion(s))` | PASS |
| `deepseek-ai-DeepSeek-R1-Distill-Llama-8B.jinja (3 assertion(s))` | PASS |
| `deepseek-ai-DeepSeek-R1-Distill-Qwen-32B.jinja (3 assertion(s))` | PASS |
| `deepseek-ai-DeepSeek-V3.1.jinja (3 assertion(s))` | PASS |
| `llama-cpp-deepseek-r1.jinja (3 assertion(s))` | PASS |
| `meetkai-functionary-medium-v3.1.jinja (3 assertion(s))` | PASS |
| `meta-llama-Llama-3.1-8B-Instruct.jinja (3 assertion(s))` | PASS |
| `meta-llama-Llama-3.2-3B-Instruct.jinja (3 assertion(s))` | PASS |
| `meta-llama-Llama-3.3-70B-Instruct.jinja (3 assertion(s))` | PASS |
| `fireworks-ai-llama-3-firefunction-v2.jinja (3 assertion(s))` | PASS |
| `microsoft-Phi-3.5-mini-instruct.jinja (3 assertion(s))` | PASS |
| `GLM-4.6.jinja (3 assertion(s))` | PASS |
| `unsloth-Apriel-1.5.jinja (3 assertion(s))` | PASS |
| `GLM-4.7-Flash.jinja (3 assertion(s))` | PASS |
| `google-gemma-2-2b-it.jinja (3 assertion(s))` | PASS |
| `ibm-granite-granite-3.3-2B-Instruct.jinja (3 assertion(s))` | PASS |
| `ibm-granite-granite-4.0.jinja (3 assertion(s))` | PASS |
| `CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja (3 assertion(s))` | PASS |
| `CohereForAI-c4ai-command-r-plus-tool_use.jinja (3 assertion(s))` | PASS |
| `mistralai-Mistral-Nemo-Instruct-2407.jinja (3 assertion(s))` | PASS |
| `Mistral-Small-3.2-24B-Instruct-2506.jinja (3 assertion(s))` | PASS |
| `Apertus-8B-Instruct.jinja (3 assertion(s))` | PASS |
| `swiss-ai-Apertus-v1.5.jinja (3 assertion(s))` | PASS |
| `Apriel-1.6-15b-Thinker-fixed.jinja (3 assertion(s))` | PASS |
| `ByteDance-Seed-OSS.jinja (3 assertion(s))` | PASS |
| `GigaChat3.1-10B-A1.8B.jinja (3 assertion(s))` | PASS |
| `MiniMax-M2.jinja (3 assertion(s))` | PASS |
| `tencent-Hy3.jinja (3 assertion(s))` | PASS |
| `NVIDIA-Nemotron-Nano-v2.jinja (3 assertion(s))` | PASS |
| `Reka-Edge.jinja (3 assertion(s))` | PASS |
| `llama-cpp-rwkv-world.jinja (3 assertion(s))` | PASS |
| `upstage-Solar-Open-100B.jinja (3 assertion(s))` | PASS |
| `role_markers_all_templates (129 assertion(s))` | PASS |

<a id="rocm-on-13"></a>

## 13. test-chat-peg-parser · 42 passed

Parse chat output with a grammar.

```sh
/usr/bin/test-chat-peg-parser
```

<details>
<summary>Command output · exit 0</summary>

```text
native
  content with reasoning (no generation_prompt)
  content with reasoning (no generation_prompt) (4 assertion(s))                [PASS]
  content without reasoning (no generation_prompt)
  content without reasoning (no generation_prompt) (4 assertion(s))             [PASS]
  content with reasoning_format = none (tags appear in content)
  content with reasoning_format = none (tags appear in content) (4 assertion(s)) [PASS]
  content with reasoning generation_prompt
  content with reasoning generation_prompt (4 assertion(s))                     [PASS]
  content with reasoning generation_prompt and reasoning_format = none
  content with reasoning generation_prompt and reasoning_format = none (4 assertion(s)) [PASS]
  content with closed reasoning generation_prompt (empty reasoning discarded)
  content with closed reasoning generation_prompt (empty reasoning discarded) (4 assertion(s)) [PASS]
  tools with reasoning generation_prompt
  tools with reasoning generation_prompt (6 assertion(s))                       [PASS]
  parallel tools with reasoning generation_prompt
  parallel tools with reasoning generation_prompt (12 assertion(s))             [PASS]
  response_format with reasoning generation_prompt
  response_format with reasoning generation_prompt (4 assertion(s))             [PASS]
native (46 assertion(s))                                                        [PASS]
qwen3 coder
  incremental parsing
  incremental parsing (39 assertion(s))                                         [PASS]
qwen3 coder (39 assertion(s))                                                   [PASS]
qwen3 non-coder
  tool call parsing
  tool call parsing (6 assertion(s))                                            [PASS]
  incremental parsing
  incremental parsing (43 assertion(s))                                         [PASS]
qwen3 non-coder (49 assertion(s))                                               [PASS]
comparison
  current_parse
  current_parse                                                                 [PASS]
  [bench] current_parse_benchmark complete
  [bench] current_parse_benchmark complete (n=100 avg=29us rate=34411/s)        [PASS]
  [bench] current_parse_benchmark incremental
  [bench] current_parse_benchmark incremental (n=20 avg=2317us rate=431/s)      [PASS]
comparison                                                                      [PASS]
prefix tool names
  parse long tool name
  parse long tool name (4 assertion(s))                                         [PASS]
  incremental parse long tool name
  incremental parse long tool name (38 assertion(s))                            [PASS]
  parse short tool name
  parse short tool name (4 assertion(s))                                        [PASS]
prefix tool names (46 assertion(s))                                             [PASS]
tagged peg parser
  basic tag extraction
  basic tag extraction (3 assertion(s))                                         [PASS]
  duplicate tags overwrite
  duplicate tags overwrite (2 assertion(s))                                     [PASS]
  no tags extracted
  no tags extracted (2 assertion(s))                                            [PASS]
  structured extraction
  structured extraction (3 assertion(s))                                        [PASS]
  partial parse
  partial parse (3 assertion(s))                                                [PASS]
  find in the middle
  find in the middle (1 assertion(s))                                           [PASS]
  fail find in the middle
  fail find in the middle (1 assertion(s))                                      [PASS]
  find function tag with name
  find function tag with name (3 assertion(s))                                  [PASS]
tagged peg parser (18 assertion(s))                                             [PASS]
permute
  accepts every ordering
  accepts every ordering (6 assertion(s))                                       [PASS]
  single element
  single element (2 assertion(s))                                               [PASS]
  grammar left-factorizes shared tails
  grammar left-factorizes shared tails (1 assertion(s))                         [PASS]
  grammar emits one rule per remaining subset
  grammar emits one rule per remaining subset (1 assertion(s))                  [PASS]
  grammar emits no rules for a single element
  grammar emits no rules for a single element (1 assertion(s))                  [PASS]
  grammar falls back to the given order when too large
  grammar falls back to the given order when too large (1 assertion(s))         [PASS]
permute (12 assertion(s))                                                       [PASS]
invalid utf8
  replaced in reasoning and content
  replaced in reasoning and content (3 assertion(s))                            [PASS]
  partial input keeps trailing incomplete sequence out
  partial input keeps trailing incomplete sequence out (2 assertion(s))         [PASS]
invalid utf8 (5 assertion(s))                                                   [PASS]

tests      : 42
assertions : 215
failures   : 0
exceptions : 0
skipped    : 0
```

</details>

| Case | Result |
|---|---|
| `content with reasoning (no generation_prompt) (4 assertion(s))` | PASS |
| `content without reasoning (no generation_prompt) (4 assertion(s))` | PASS |
| `content with reasoning_format = none (tags appear in content) (4 assertion(s))` | PASS |
| `content with reasoning generation_prompt (4 assertion(s))` | PASS |
| `content with reasoning generation_prompt and reasoning_format = none (4 assertion(s))` | PASS |
| `content with closed reasoning generation_prompt (empty reasoning discarded) (4 assertion(s))` | PASS |
| `tools with reasoning generation_prompt (6 assertion(s))` | PASS |
| `parallel tools with reasoning generation_prompt (12 assertion(s))` | PASS |
| `response_format with reasoning generation_prompt (4 assertion(s))` | PASS |
| `native (46 assertion(s))` | PASS |
| `incremental parsing (39 assertion(s))` | PASS |
| `qwen3 coder (39 assertion(s))` | PASS |
| `tool call parsing (6 assertion(s))` | PASS |
| `incremental parsing (43 assertion(s))` | PASS |
| `qwen3 non-coder (49 assertion(s))` | PASS |
| `current_parse` | PASS |
| `[bench] current_parse_benchmark complete (n=100 avg=29us rate=34411/s)` | PASS |
| `[bench] current_parse_benchmark incremental (n=20 avg=2317us rate=431/s)` | PASS |
| `comparison` | PASS |
| `parse long tool name (4 assertion(s))` | PASS |
| `incremental parse long tool name (38 assertion(s))` | PASS |
| `parse short tool name (4 assertion(s))` | PASS |
| `prefix tool names (46 assertion(s))` | PASS |
| `basic tag extraction (3 assertion(s))` | PASS |
| `duplicate tags overwrite (2 assertion(s))` | PASS |
| `no tags extracted (2 assertion(s))` | PASS |
| `structured extraction (3 assertion(s))` | PASS |
| `partial parse (3 assertion(s))` | PASS |
| `find in the middle (1 assertion(s))` | PASS |
| `fail find in the middle (1 assertion(s))` | PASS |
| `find function tag with name (3 assertion(s))` | PASS |
| `tagged peg parser (18 assertion(s))` | PASS |
| `accepts every ordering (6 assertion(s))` | PASS |
| `single element (2 assertion(s))` | PASS |
| `grammar left-factorizes shared tails (1 assertion(s))` | PASS |
| `grammar emits one rule per remaining subset (1 assertion(s))` | PASS |
| `grammar emits no rules for a single element (1 assertion(s))` | PASS |
| `grammar falls back to the given order when too large (1 assertion(s))` | PASS |
| `permute (12 assertion(s))` | PASS |
| `replaced in reasoning and content (3 assertion(s))` | PASS |
| `partial input keeps trailing incomplete sequence out (2 assertion(s))` | PASS |
| `invalid utf8 (5 assertion(s))` | PASS |

<a id="rocm-on-14"></a>

## 14. test-chat-template · PASS

Apply a chat template.

```sh
/usr/bin/test-chat-template
```

<details>
<summary>Command output · exit 0</summary>

```text
Built-in chat templates:
  bailing
  bailing-think
  bailing2
  chatglm3
  chatglm4
  chatml
  command-r
  deepseek
  deepseek-ocr
  deepseek2
  deepseek3
  exaone-moe
  exaone3
  exaone4
  falcon3
  gemma
  gigachat
  glmedge
  gpt-oss
  granite
  granite-4.0
  granite-4.1
  grok-2
  hunyuan-dense
  hunyuan-moe
  hunyuan-vl
  kimi-k2
  llama2
  llama2-sys
  llama2-sys-bos
  llama2-sys-strip
  llama3
  llama4
  megrez
  minicpm
  mistral-v1
  mistral-v3
  mistral-v3-tekken
  mistral-v7
  mistral-v7-tekken
  monarch
  openchat
  orion
  pangu-embedded
  phi3
  phi4
  rwkv-world
  seed_oss
  smolvlm
  solar-open
  vicuna
  vicuna-orca
  yandex
  zephyr


=== teknium/OpenHermes-2.5-Mistral-7B ===



=== mistralai/Mistral-7B-Instruct-v0.2 (NOTE: Old pre-v1 without a system prompt) ===



=== TheBloke/FusionNet_34Bx2_MoE-AWQ ===



=== bofenghuang/vigogne-2-70b-chat ===



=== mlabonne/AlphaMonarch-7B ===



=== google/gemma-7b-it ===



=== OrionStarAI/Orion-14B-Chat ===



=== openchat/openchat-3.5-0106 ===



=== deepseek-ai/deepseek-coder-33b-instruct ===



=== eachadea/vicuna-13b-1.1 ===



=== Orca-Vicuna ===



=== CohereForAI/c4ai-command-r-plus ===



=== Llama-3 ===



=== Phi-3-mini ===



=== Phi-3-small ===



=== Phi-3-medium ===



=== Phi-3-vision ===



=== ChatGLM3 ===



=== ChatGLM4 ===



=== GLMEdge ===



=== MiniCPM-3B-OpenHermes-2.5-v2-GGUF ===



=== DeepSeek-V2 ===



=== ibm-granite/granite-3.0-8b-instruct ===



=== mistralai/Mistral-7B-Instruct-v0.2 (mistralai 'v1' template with a system prompt) ===



=== Mistral-Large-Instruct-2407 (mistralai 'v3' template; modified to have system prompt at start) ===



=== Mistral-Nemo-Instruct-2407 (mistralai 'v3-tekken' template; modified to have system prompt at start) ===



=== mistralai/Mistral-Large-Instruct-2411 (mistralai 'v7' template) ===



=== ai-sage/GigaChat-20B-A3B-instruct ===



=== Infinigence/Megrez-3B-Instruct ===



=== phi-4 ===



=== yandex/YandexGPT-5-Lite-8B-instruct ===



=== inclusionAI/Ling-lite ===



=== ByteDance-Seed/Seed-OSS-36B-Instruct ===



=== ibm-granite/granite-3.x (tool call) ===



=== ibm-granite/granite-4.0 (tool call) ===



=== ibm-granite/granite-4.1 (tool call) ===



=== teknium/OpenHermes-2.5-Mistral-7B (jinja) ===



=== mistralai/Mistral-7B-Instruct-v0.2 (NOTE: Old pre-v1 without a system prompt) (jinja) ===



=== TheBloke/FusionNet_34Bx2_MoE-AWQ (jinja) ===



=== bofenghuang/vigogne-2-70b-chat (jinja) ===



=== mlabonne/AlphaMonarch-7B (jinja) ===



=== google/gemma-7b-it (jinja) ===



=== OrionStarAI/Orion-14B-Chat (jinja) ===



=== openchat/openchat-3.5-0106 (jinja) ===



=== deepseek-ai/deepseek-coder-33b-instruct (jinja) ===



=== eachadea/vicuna-13b-1.1 (jinja) ===



=== Orca-Vicuna (jinja) ===



=== CohereForAI/c4ai-command-r-plus (jinja) ===



=== Llama-3 (jinja) ===



=== Phi-3-mini (jinja) ===



=== Phi-3-small (jinja) ===



=== Phi-3-medium (jinja) ===



=== Phi-3-vision (jinja) ===



=== ChatGLM3 (jinja) ===



=== ChatGLM4 (jinja) ===



=== GLMEdge (jinja) ===



=== MiniCPM-3B-OpenHermes-2.5-v2-GGUF (jinja) ===



=== DeepSeek-V2 (jinja) ===



=== ibm-granite/granite-3.0-8b-instruct (jinja) ===



=== mistralai/Mistral-7B-Instruct-v0.2 (mistralai 'v1' template with a system prompt) (jinja) ===



=== Mistral-Large-Instruct-2407 (mistralai 'v3' template; modified to have system prompt at start) (jinja) ===



=== Mistral-Nemo-Instruct-2407 (mistralai 'v3-tekken' template; modified to have system prompt at start) (jinja) ===



=== mistralai/Mistral-Large-Instruct-2411 (mistralai 'v7' template) (jinja) ===



=== Infinigence/Megrez-3B-Instruct (jinja) ===



=== phi-4 (jinja) ===



=== yandex/YandexGPT-5-Lite-8B-instruct (jinja) ===



=== inclusionAI/Ling-lite (jinja) ===



=== ByteDance-Seed/Seed-OSS-36B-Instruct (jinja) ===



=== ibm-granite/granite-3.x (tool call) (jinja) ===



=== ibm-granite/granite-4.0 (tool call) (jinja) ===



=== ibm-granite/granite-4.1 (tool call) (jinja) ===


OK: All tests passed successfully.
```

</details>

<a id="rocm-on-15"></a>

## 15. test-export-graph-ops · FAIL

Export model graph operations.

```sh
/usr/bin/test-export-graph-ops -m /bundle/stories15M-q4_0.gguf -t 2
```

<details>
<summary>Command output · exit 1</summary>

```text
0.00.002.116 E llama_model_load_from_file_impl: no backends are loaded. hint: use ggml_backend_load() or ggml_backend_load_all() to load a backend before calling this function
0.00.002.148 E cmn  common_init_: failed to load model '/bundle/stories15M-q4_0.gguf'
0.00.002.149 E failed to initialize params
```

</details>

The process reported no loaded backends and failed before graph export.

<a id="rocm-on-16"></a>

## 16. test-fp8 · 1 passed

Check FP8 conversion with floating-point input.

```sh
/usr/bin/test-fp8 -m /tmp/tester/test-models/llama-dense.gguf
```

<details>
<summary>Command output · exit 0</summary>

```text
0.00.047.421 E ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
0.00.100.580 W llama_model_loader: tensor overrides to CPU are used with mmap enabled - consider using --load-mode none for better performance
FP8 model save: /tmp/llama-fp8-3395505555/fp8.gguf nmse=0.00e+00
FP8 model save: /tmp/llama-fp8-3395505555/reference.gguf nmse=0.00e+00
FP8 sidecar scales: nmse=2.19e-14
FP8 split model: nmse=0.00e+00
FP8 split model: nmse=0.00e+00
FP8 requantization: ftype=0 threads=1 nmse=0.00e+00
FP8 requantization: ftype=0 threads=3 nmse=0.00e+00
FP8 requantization: ftype=1 threads=1 nmse=0.00e+00
FP8 requantization: ftype=1 threads=3 nmse=0.00e+00
FP8 requantization: ftype=32 threads=1 nmse=0.00e+00
FP8 requantization: ftype=32 threads=3 nmse=0.00e+00
0.02.291.715 W warning: blk.0.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q4_K) 0.02.291.739 W -> falling back to    q5_0
0.02.291.767 W warning: blk.1.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q6_K) 0.02.291.767 W -> falling back to    q8_0
0.02.386.485 W llama_model_quantize_impl: WARNING: 2 of 44 tensor(s) required fallback quantization
0.02.387.928 W warning: blk.0.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q4_K) 0.02.387.952 W -> falling back to    q5_0
0.02.387.968 W warning: blk.1.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q6_K) 0.02.387.968 W -> falling back to    q8_0
0.02.477.640 W llama_model_quantize_impl: WARNING: 2 of 40 tensor(s) required fallback quantization
FP8 requantization: ftype=15 threads=1 nmse=9.37e-07
0.02.932.958 W warning: blk.0.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q4_K) 0.02.932.958 W -> falling back to    q5_0
0.02.932.973 W warning: blk.1.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q6_K) 0.02.932.973 W -> falling back to    q8_0
0.02.932.980 W llama_model_quantize_impl: 13 quantizable tensors have no imatrix data:
0.02.932.981 W llama_model_quantize_impl:     blk.0.attn_k.weight
0.02.932.981 W llama_model_quantize_impl:     blk.0.attn_output.weight
0.02.932.981 W llama_model_quantize_impl:     blk.0.attn_v.weight
0.02.932.981 W llama_model_quantize_impl:     blk.0.ffn_down.weight
0.02.932.982 W llama_model_quantize_impl:     blk.0.ffn_gate.weight
0.02.932.982 W llama_model_quantize_impl:     blk.0.ffn_up.weight
0.02.932.982 W llama_model_quantize_impl:     blk.1.attn_k.weight
0.02.932.982 W llama_model_quantize_impl:     blk.1.attn_output.weight
0.02.932.982 W llama_model_quantize_impl:     blk.1.attn_q.weight
0.02.932.982 W llama_model_quantize_impl:     blk.1.attn_v.weight
0.02.932.983 W llama_model_quantize_impl:     blk.1.ffn_down.weight
0.02.932.983 W llama_model_quantize_impl:     blk.1.ffn_gate.weight
0.02.932.983 W llama_model_quantize_impl:     blk.1.ffn_up.weight
0.03.025.993 W llama_model_quantize_impl: WARNING: 2 of 44 tensor(s) required fallback quantization
0.03.027.767 W warning: blk.0.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q4_K) 0.03.027.815 W -> falling back to    q5_0
0.03.027.850 W warning: blk.1.ffn_down.weight                - ncols    384 not divisible by 256 (required for type    q6_K) 0.03.027.921 W -> falling back to    q8_0
0.03.027.962 W llama_model_quantize_impl: 13 quantizable tensors have no imatrix data:
0.03.027.980 W llama_model_quantize_impl:     blk.0.attn_k.weight
0.03.027.997 W llama_model_quantize_impl:     blk.0.attn_output.weight
0.03.028.015 W llama_model_quantize_impl:     blk.0.attn_v.weight
0.03.028.033 W llama_model_quantize_impl:     blk.0.ffn_down.weight
0.03.028.069 W llama_model_quantize_impl:     blk.0.ffn_gate.weight
0.03.028.088 W llama_model_quantize_impl:     blk.0.ffn_up.weight
0.03.028.108 W llama_model_quantize_impl:     blk.1.attn_k.weight
0.03.028.142 W llama_model_quantize_impl:     blk.1.attn_output.weight
0.03.028.161 W llama_model_quantize_impl:     blk.1.attn_q.weight
0.03.028.225 W llama_model_quantize_impl:     blk.1.attn_v.weight
0.03.028.273 W llama_model_quantize_impl:     blk.1.ffn_down.weight
0.03.028.293 W llama_model_quantize_impl:     blk.1.ffn_gate.weight
0.03.028.311 W llama_model_quantize_impl:     blk.1.ffn_up.weight
0.03.084.319 W llama_model_quantize_impl: WARNING: 2 of 40 tensor(s) required fallback quantization
FP8 requantization: ftype=15 threads=3 nmse=9.24e-07

| Model | Result |
|-------|--------|
| llama-dense.gguf | PASS |
```

</details>

| Case | Result |
|---|---|
| `llama-dense.gguf` | PASS |

<a id="rocm-on-17"></a>

## 17. test-fusion · BLOCKED

Compare fused operators with a device baseline.

Not run. Requires a reference result for this device.

<a id="rocm-on-18"></a>

## 18. test-gbnf-validator · PASS

Validate a JSON sample against GBNF.

```sh
/usr/bin/test-gbnf-validator grammars/json.gbnf /tmp/tester/grammar-input.json
```

<details>
<summary>Command output · exit 0</summary>

```text
Input string is valid according to the grammar.
```

</details>

<a id="rocm-on-19"></a>

## 19. test-gguf · PASS

Read and write GGUF model data.

```sh
/usr/bin/test-gguf
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/rocm-x86_64-on-19.log.gz)

```text

gguf_init_from_reader: invalid magic characters: 'FUGG', expected 'GGUF'
gguf_init_from_reader: bad GGUF version: 0
gguf_init_from_reader: failed to read header
gguf_init_from_reader: GGUFv1 is no longer supported, please use a more up-to-date version
gguf_init_from_reader: failed to read header
gguf_init_from_reader: this GGUF file is version 4 but this software only supports up to version 3
gguf_init_from_reader: failed to read header
gguf_init_from_reader: number of key value pairs is -1 but must be in [0, 209622091746699450]
gguf_init_from_reader: failed to read header
gguf_init_from_reader: number of tensors is -1 but must be in [0, 53624256028225440]
gguf_init_from_reader: failed to read header
read: string length 18446744073709551615 exceeds maximum 1073741824
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: key 0 is empty
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: key 'my_key_0' has invalid GGUF type 13
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: duplicate key 'my_key_0' for KV pair 1
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: key 0 contains a NUL byte
gguf_init_from_reader: failed to read key-value pairs
gguf_init_from_reader: alignment 13 is not a power of 2
gguf_init_from_reader: key 'general.alignment' must be of type u32 but is i32
gguf_init_from_reader: tensor name 0 is too long: 87 >= 64
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: tensor 'my_tensor_0' has invalid number of dimensions: 5 > 4
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: tensor 'my_tensor_0' dimension 0 has invalid number of elements: -1 < 0
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: incorrect shape for a tensor 'my_tensor_0' may cause overflow errors: (8589934588, 8589934588, 8589934588, 8589934588) is >= INT64_MAX (9223372036854775807)
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: tensor 'my_tensor_0' with shape (39358, 39358, 39358, 39358) has a size in bytes > 18446744073709551615
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: tensor 'my_tensor_0' size 18446744073709551600 overflows after padding (alignment 32)
gguf_init_from_reader: tensor 'my_tensor_0' has invalid ggml type 144. should be in [0, 144)
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: tensor 'my_tensor_0' has offset 18446744073709551615, expected 0
gguf_init_from_reader: failed to read tensor data
gguf_init_from_reader: duplicate tensor name 'my_tensor' for tensor 1
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: tensor name 0 contains a NUL byte
gguf_init_from_reader: failed to read tensor info
gguf_init_from_reader: alignment 13 is not a power of 2
gguf_init_from_reader: failed to seek to beginning of data section
test_handcrafted_file: handcrafted_file_type=HEADER_BAD_MAGIC
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=HEADER_BAD_VERSION_0
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=HEADER_BAD_VERSION_1
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=HEADER_BAD_VERSION_FUTURE
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=HEADER_BAD_N_KV
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=HEADER_BAD_N_TENSORS
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=HEADER_EMPTY
test_handcrafted_file:   - context_not_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_header: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_BAD_KEY_SIZE
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_EMPTY_KEY
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_BAD_TYPE
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_DUPLICATE_KEY
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_NUL_KEY
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_BAD_ALIGN
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_WRONG_TYPE_ALIGN
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=KV_RANDOM_KV
test_handcrafted_file:   - context_not_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_header: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_kv: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_BAD_NAME_SIZE
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_BAD_N_DIMS
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_BAD_SHAPE
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_ZERO_DIM
test_handcrafted_file:   - context_not_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_header: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_kv: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_NE_TOO_BIG
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_NBYTES_TOO_BIG
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_NBYTES_PAD_WRAP
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_BAD_TYPE
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_BAD_OFFSET
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_DUPLICATE_NAME
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_NUL_NAME
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_BAD_ALIGN
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_INCONSISTENT_ALIGN
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_SUCCESS
test_handcrafted_file:   - context_not_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_header: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_kv: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_tensors: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=TENSORS_CUSTOM_ALIGN
test_handcrafted_file:   - context_not_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_header: \x1b[1;32mOK\x1b[0m
test_handcrafgguf_init_from_reader: failed to read tensor data binary blob
gguf_init_from_reader: alignment 13 is not a power of 2
gguf_init_from_reader: tensor 'my_tensor_3' has offset 149460, expected 149472
gguf_init_from_reader: failed to read tensor data
gguf_init_from_reader: memory size overflow while allocating ggml context
ted_file:   - check_kv: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_tensors: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=DATA_NOT_ENOUGH_DATA
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=DATA_BAD_ALIGN
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=DATA_INCONSISTENT_ALIGN
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=DATA_MEM_SIZE_OVERFLOW
test_handcrafted_file:   - context_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - no_dangling_ggml_context_pointer: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=DATA_SUCCESS
test_handcrafted_file:   - context_not_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_header: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_kv: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_tensors: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_tensor_data: \x1b[1;32mOK\x1b[0m

test_handcrafted_file: handcrafted_file_type=DATA_CUSTOM_ALIGN
test_handcrafted_file:   - context_not_null: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_header: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_kv: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_tensors: \x1b[1;32mOK\x1b[0m
test_handcrafted_file:   - check_tensor_data: \x1b[1;32mOK\x1b[0m

59/59 tests passed
\x1b[1;32mOK\x1b[0m
```

</details>

<a id="rocm-on-20"></a>

## 20. test-grammar-integration · PASS

Integrate grammar constraints with generation.

```sh
/usr/bin/test-grammar-integration
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](output/rocm-x86_64-on-20.log.gz)

```text
⚫ Testing left factor leading empty suffix. Grammar: root ::= "ab" | "abc" | "abd" | "abe"
root ::= "ab" | "abc" | "abd" | "abe"
  🔵 Valid strings:
    "ab"     "abc"     "abd"     "abe"   🟠 Invalid strings:
    ""     "a"     "abb"     "abcc" ⚫ Testing left factor middle empty suffix. Grammar: root ::= "abc" | "ab" | "abd" | "abe"
root ::= "abc" | "ab" | "abd" | "abe"
  🔵 Valid strings:
    "ab"     "abc"     "abd"     "abe"   🟠 Invalid strings:
    ""     "a"     "abb"     "abcc" ⚫ Testing left factor recursive references. Grammar: root ::= "ok" | choice
choice ::= a | b | c | d
a ::= "x" a
b ::= "x" b
c ::= "x" c
d ::= "x" d
root ::= "ok" | choice
choice ::= a | b | c | d
a ::= "x" a
b ::= "x" b
c ::= "x" c
d ::= "x" d
  🔵 Valid strings:
    "ok"   🟠 Invalid strings:
    ""     "x"     "xx"     "okx" ⚫ Testing min 0. Schema: {
            "type": "integer",
            "minimum": 0
        }
root ::= ([0] | [1-9] [0-9]{0,15})
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "0"     "10"     "12"     "10000"   🟠 Invalid strings:
    "-1"     "-10"     "-10000"     "-100000000000000000000000000000000"     "100000000000000000000000000000000"     "00"     "01"     "-0" ⚫ Testing min 2. Schema: {
            "type": "integer",
            "minimum": 2
        }
root ::= ([1] [0-9]{1,15} | [2-9] [0-9]{0,15})
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "2"     "3"     "4"     "10"     "20"     "1234567890000000"   🟠 Invalid strings:
    "0"     "1"     "-1"     "-100"     "0"     "1"     "01"     "02"     "12345678900000000" ⚫ Testing min 456. Schema: {
            "type": "integer",
            "minimum": 456
        }
root ::= ([1-3] [0-9]{3,15} | [4] ([0-4] [0-9]{2,14} | [5] ([0-5] [0-9]{1,13} | [6-9] [0-9]{0,13}) | [6-9] [0-9]{1,14}) | [5-9] [0-9]{2,15})
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "456"     "4560"     "457"     "460"     "500"   🟠 Invalid strings:
    "455"     "356"     "50"     "050"     "-1"     "-456" ⚫ Testing min -123. Schema: {
            "type": "integer",
            "minimum": -123
        }
root ::= ("-" ([0-9] | ([1-8] [0-9] | [9] [0-9]) | "1" ([0-1] [0-9] | [2] [0-3])) | [0] | [1-9] [0-9]{0,15})
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "-123"     "-122"     "-11"     "-1"     "0"     "1"     "123"     "1234"     "2345"   🟠 Invalid strings:
    "-1234"     "-124" ⚫ Testing max 9999. Schema: {
            "type": "integer",
            "maximum": 9999
        }
root ::= ("-" [1-9] [0-9]{0,15} | [0-9] | ([1-8] [0-9] | [9] [0-9]) | ([1-8] [0-9]{2} | [9] ([0-8] [0-9] | [9] [0-9])) | ([1-8] [0-9]{3} | [9] ([0-8] [0-9]{2} | [9] ([0-8] [0-9] | [9] [0-9]))))
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "-99999"     "0"     "9999"   🟠 Invalid strings:
    "10000"     "99991" ⚫ Testing max -9999. Schema: {
            "type": "integer",
            "maximum": -9999
        }
root ::= ("-" ([0-8] [0-9]{4,15} | [9] ([0-8] [0-9]{3,14} | [9] ([0-8] [0-9]{2,13} | [9] ([0-8] [0-9]{1,12} | [9] [0-9]{0,12})))))
space ::= | " " | "\n"{1,2} [ \t]{0,20}

  🔵 Valid strings:
    "-10000"     "-9999"   🟠 Invalid strings:
    "-9998"     "0"     "9999" ⚫ Testing min 5 max 30. Schema: {
            "type": "integer",
            "minimum": 5,

[... output omitted ...]

✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
  ✅︎
  ✅︎
  ✅︎
  ✅︎
  ✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
✅︎
All tests passed.
```

</details>

<a id="rocm-on-21"></a>

## 21. test-grammar-parser · PASS

Parse grammar definitions.

```sh
/usr/bin/test-grammar-parser
```

<details>
<summary>Command output · exit 0</summary>

```text
Testing expected failure:
        root ::= "a"{,}"
    
parse: error parsing grammar: expecting an int at ,}"
    


        root ::= "a"{,}"
    
Testing expected failure:
        root ::= (((((([^x]*){0,99}){0,99}){0,99}){0,99}){0,99}){0,99}
    
parse: error parsing grammar: number of rules that are going to be repeated multiplied by the new repetition exceeds sane defaults, please reduce the number of repetitions or rule complexity


        root ::= (((((([^x]*){0,99}){0,99}){0,99}){0,99}){0,99}){0,99}
    
Testing expected failure:
        root ::= "a"{,10}"
    
parse: error parsing grammar: expecting an int at ,10}"
    


        root ::= "a"{,10}"
    
Testing expected failure:
        root ::= "a"{5000}
    
parse: error parsing grammar: number of repetitions exceeds sane defaults, please reduce the number of repetitions


        root ::= "a"{5000}
    
Testing expected failure:
        root ::= "a"{5000,}
    
parse: error parsing grammar: number of repetitions exceeds sane defaults, please reduce the number of repetitions


        root ::= "a"{5000,}
    
Testing expected failure:
        root ::= "a"{5000,6000}
    
parse: error parsing grammar: number of repetitions exceeds sane defaults, please reduce the number of repetitions


        root ::= "a"{5000,6000}
    
Testing expected failure:root ::= (((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((("x"))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))
parse: error parsing grammar: grammar recursion depth limit exceeded (max 256), please reduce nesting depth

root ::= (((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((((("x"))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))))
Testing expected failure:
        root ::= <[9-5]>
    
parse: error parsing grammar: invalid token range at 5]>
    


        root ::= <[9-5]>
    
Testing expected failure:
        root ::= <[4294967296]>
    
parse: error parsing grammar: parsed token id is too big at 4294967296]>
    


        root ::= <[4294967296]>
    
Testing grammar:
        root ::= "a"{0,5000}
    
Testing grammar:
        root ::= "a"{3,5000}
    
Testing grammar:
        root  ::= "a"
    
Testing grammar:
        root  ::= "a" | [bdx-z] | [^1-3]
    
Testing grammar:
        root  ::= a+
        a     ::= "a"
    
Testing grammar:
        root  ::= "a"+
    
Testing grammar:
        root  ::= a?
        a     ::= "a"
    
Testing grammar:
        root  ::= "a"?
    
Testing grammar:
        root  ::= a*
        a     ::= "a"
    
Testing grammar:
        root  ::= "a"*
    
Testing grammar:
        root  ::= "a"{2}
    
Testing grammar:
        root  ::= "a"{2,}
    
Testing grammar:
        root  ::= "a"{ 4}
    
Testing grammar:
        root  ::= "a"{2,4}
    
Testing grammar:
        root  ::= (expr "=" term "\n")+
        expr  ::= term ([-+*/] term)*
        term  ::= [0-9]+
    
Testing grammar:
        root  ::= (expr "=" ws term "\n")+
        expr  ::= term ([-+*/] term)*
        term  ::= ident | num | "(" ws expr ")" ws
        ident ::= [a-z] [a-z0-9_]* ws
        num   ::= [0-9]+ ws
        ws    ::= [ \t\n]*
    
Testing grammar:
        root  ::= <[1000]> !<[1001]> <[1001]>
    
Testing grammar:
        root  ::= <[1,5-9,12]> !<[11,20-29]>
    
```

</details>

<a id="rocm-on-22"></a>

## 22. test-jinja · 571 cases · 563 passed, 2 failed, 6 skipped

[Command, output and results](details/rocm-x86_64-on-22.md)

<a id="rocm-on-23"></a>

## 23. test-json-schema · 64 passed

Check JSON Schema handling.

```sh
/usr/bin/test-json-schema
```

<details>
<summary>Command output · exit 0</summary>

```text
any
  empty schema
  empty schema (2 assertion(s))                                                 [PASS]
  keywords that do not imply a type
  keywords that do not imply a type (1 assertion(s))                            [PASS]
  boolean true is any
  boolean true is any (2 assertion(s))                                          [PASS]
any (5 assertion(s))                                                            [PASS]
primitives
  null, boolean, number
  null, boolean, number (3 assertion(s))                                        [PASS]
primitives (3 assertion(s))                                                     [PASS]
integer
  unbounded
  unbounded (3 assertion(s))                                                    [PASS]
  inclusive bounds
  inclusive bounds (3 assertion(s))                                             [PASS]
  exclusive bounds are folded
  exclusive bounds are folded (3 assertion(s))                                  [PASS]
  fractional bounds round inwards
  fractional bounds round inwards (3 assertion(s))                              [PASS]
integer (12 assertion(s))                                                       [PASS]
string
  defaults
  defaults (5 assertion(s))                                                     [PASS]
  all keywords are kept
  all keywords are kept (5 assertion(s))                                        [PASS]
  formats
  formats (10 assertion(s))                                                     [PASS]
  pattern, length and known format imply a string
  pattern, length and known format imply a string (8 assertion(s))              [PASS]
string (28 assertion(s))                                                        [PASS]
array
  items with bounds
  items with bounds (4 assertion(s))                                            [PASS]
  no items
  no items (4 assertion(s))                                                     [PASS]
  items imply an array
  items imply an array (2 assertion(s))                                         [PASS]
array (10 assertion(s))                                                         [PASS]
tuple
  prefixItems
  prefixItems (4 assertion(s))                                                  [PASS]
  items as an array
  items as an array (3 assertion(s))                                            [PASS]
tuple (7 assertion(s))                                                          [PASS]
object
  type alone accepts any object
  type alone accepts any object (3 assertion(s))                                [PASS]
  properties
  properties (12 assertion(s))                                                  [PASS]
  unknown required entries are ignored
  unknown required entries are ignored (3 assertion(s))                         [PASS]
  additionalProperties false implies an object
  additionalProperties false implies an object (3 assertion(s))                 [PASS]
  additionalProperties schema
  additionalProperties schema (4 assertion(s))                                  [PASS]
  nested
  nested (5 assertion(s))                                                       [PASS]
object (30 assertion(s))                                                        [PASS]
const and enum
  const
  const (2 assertion(s))                                                        [PASS]
  enum
  enum (6 assertion(s))                                                         [PASS]
  const wins over enum, enum wins over type
  const wins over enum, enum wins over type (3 assertion(s))                    [PASS]
const and enum (11 assertion(s))                                                [PASS]
any_of
  anyOf and oneOf
  anyOf and oneOf (7 assertion(s))                                              [PASS]
  oneOf wins over anyOf and type
  oneOf wins over anyOf and type (3 assertion(s))                               [PASS]
  properties win over oneOf and anyOf
  properties win over oneOf and anyOf (4 assertion(s))                          [PASS]
  type array expands with sibling keywords
  type array expands with sibling keywords (7 assertion(s))                     [PASS]
any_of (21 assertion(s))                                                        [PASS]
all_of
  components
  components (5 assertion(s))                                                   [PASS]
  properties win over allOf
  properties win over allOf (2 assertion(s))                                    [PASS]
  other types ignore allOf
  other types ignore allOf (1 assertion(s))                                     [PASS]
all_of (8 assertion(s))                                                         [PASS]
ref
  target is owned by the document
  target is owned by the document (5 assertion(s))                              [PASS]
  definitions
  definitions (3 assertion(s))                                                  [PASS]
  recursive
  recursive (6 assertion(s))                                                    [PASS]
  pointer through an array
  pointer through an array (3 assertion(s))                                     [PASS]
  targets survive moving the document
  targets survive moving the document (4 assertion(s))                          [PASS]
ref (21 assertion(s))                                                           [PASS]
may_be_string
  leaves
  leaves (8 assertion(s))                                                       [PASS]
  composites
  composites (5 assertion(s))                                                   [PASS]
  ref
  ref (3 assertion(s))                                                          [PASS]
may_be_string (16 assertion(s))                                                 [PASS]
value_types
  leaves
  leaves (7 assertion(s))                                                       [PASS]
  any_of is the union, all_of is the intersection
  any_of is the union, all_of is the intersection (3 assertion(s))              [PASS]
  ref
  ref (1 assertion(s))                                                          [PASS]
value_types (11 assertion(s))                                                   [PASS]
errors
  not a schema
  not a schema (1 assertion(s))                                                 [PASS]
  false schema
  false schema (1 assertion(s))                                                 [PASS]
  type
  type (3 assertion(s))                                                         [PASS]
  ref
  ref (7 assertion(s))                                                          [PASS]
  alternatives
  alternatives (3 assertion(s))                                                 [PASS]
  keywords
  keywords (8 assertion(s))                                                     [PASS]
errors (23 assertion(s))                                                        [PASS]

tests      : 64
assertions : 206
failures   : 0
exceptions : 0
skipped    : 0
```

</details>

| Case | Result |
|---|---|
| `empty schema (2 assertion(s))` | PASS |
| `keywords that do not imply a type (1 assertion(s))` | PASS |
| `boolean true is any (2 assertion(s))` | PASS |
| `any (5 assertion(s))` | PASS |
| `null, boolean, number (3 assertion(s))` | PASS |
| `primitives (3 assertion(s))` | PASS |
| `unbounded (3 assertion(s))` | PASS |
| `inclusive bounds (3 assertion(s))` | PASS |
| `exclusive bounds are folded (3 assertion(s))` | PASS |
| `fractional bounds round inwards (3 assertion(s))` | PASS |
| `integer (12 assertion(s))` | PASS |
| `defaults (5 assertion(s))` | PASS |
| `all keywords are kept (5 assertion(s))` | PASS |
| `formats (10 assertion(s))` | PASS |
| `pattern, length and known format imply a string (8 assertion(s))` | PASS |
| `string (28 assertion(s))` | PASS |
| `items with bounds (4 assertion(s))` | PASS |
| `no items (4 assertion(s))` | PASS |
| `items imply an array (2 assertion(s))` | PASS |
| `array (10 assertion(s))` | PASS |
| `prefixItems (4 assertion(s))` | PASS |
| `items as an array (3 assertion(s))` | PASS |
| `tuple (7 assertion(s))` | PASS |
| `type alone accepts any object (3 assertion(s))` | PASS |
| `properties (12 assertion(s))` | PASS |
| `unknown required entries are ignored (3 assertion(s))` | PASS |
| `additionalProperties false implies an object (3 assertion(s))` | PASS |
| `additionalProperties schema (4 assertion(s))` | PASS |
| `nested (5 assertion(s))` | PASS |
| `object (30 assertion(s))` | PASS |
| `const (2 assertion(s))` | PASS |
| `enum (6 assertion(s))` | PASS |
| `const wins over enum, enum wins over type (3 assertion(s))` | PASS |
| `const and enum (11 assertion(s))` | PASS |
| `anyOf and oneOf (7 assertion(s))` | PASS |
| `oneOf wins over anyOf and type (3 assertion(s))` | PASS |
| `properties win over oneOf and anyOf (4 assertion(s))` | PASS |
| `type array expands with sibling keywords (7 assertion(s))` | PASS |
| `any_of (21 assertion(s))` | PASS |
| `components (5 assertion(s))` | PASS |
| `properties win over allOf (2 assertion(s))` | PASS |
| `other types ignore allOf (1 assertion(s))` | PASS |
| `all_of (8 assertion(s))` | PASS |
| `target is owned by the document (5 assertion(s))` | PASS |
| `definitions (3 assertion(s))` | PASS |
| `recursive (6 assertion(s))` | PASS |
| `pointer through an array (3 assertion(s))` | PASS |
| `targets survive moving the document (4 assertion(s))` | PASS |
| `ref (21 assertion(s))` | PASS |
| `leaves (8 assertion(s))` | PASS |
| `composites (5 assertion(s))` | PASS |
| `ref (3 assertion(s))` | PASS |
| `may_be_string (16 assertion(s))` | PASS |
| `leaves (7 assertion(s))` | PASS |
| `any_of is the union, all_of is the intersection (3 assertion(s))` | PASS |
| `ref (1 assertion(s))` | PASS |
| `value_types (11 assertion(s))` | PASS |
| `not a schema (1 assertion(s))` | PASS |
| `false schema (1 assertion(s))` | PASS |
| `type (3 assertion(s))` | PASS |
| `ref (7 assertion(s))` | PASS |
| `alternatives (3 assertion(s))` | PASS |
| `keywords (8 assertion(s))` | PASS |
| `errors (23 assertion(s))` | PASS |

<a id="rocm-on-24"></a>

## 24. test-json-schema-to-grammar · PASS

Convert schemas to grammars.

```sh
/usr/bin/test-json-schema-to-grammar
```

<details>
<summary>Command output · exit 0</summary>

```text
#
# JSON schema conversion
#
- min 0
- min 1
- min 3
- min 9
- min 10
- min 25
- max 30
- min -5
- min -123
- max -5
- max 1
- max 100
- min 0 max 23
- min 15 max 300
- min 5 max 30
- min -123 max 42
- min -10 max 10
- unknown type (failure expected)
Error: JSON schema conversion failed:
JSON schema error at #: unrecognized type kaboom
- invalid type (failure expected)
Error: JSON schema conversion failed:
JSON schema error at #: type must be a string or an array of strings
- empty schema (any value)
- exotic formats
- string
- string w/ min length 1
- string w/ min length 3
- string w/ max length
- string w/ min & max length
- boolean
- integer
- string const
- non-string const
- non-string enum
- string array
- nullable string array
- tuple1
- tuple2
- array with empty items
- array with empty items and prefixItems
- number
- minItems
- maxItems 0
- maxItems 1
- maxItems 2
- min + maxItems
- min + max items with min + max values across zero
- min + max items with min + max values
- simple regexp
- regexp escapes
- regexp quote
- regexp with top-level alternation
- regexp
- required props in original order
- 1 optional prop
- N optional props
- required + optional props each in original order
- additional props
- additional props (true)
- additional props (implicit)
- empty w/o additional props
- required + additional props
- optional + additional props
- required + optional + additional props
- optional props with empty name
- optional props with nested names
- optional props with common prefix
- top-level $ref
- anyOf
- anyOf $ref
- mix of allOf, anyOf and $ref (similar to https://json.schemastore.org/tsconfig.json)
- allOf with enum schema
- allOf with multiple enum schemas
- allOf with an empty integer range (failure expected)
Error: allOf has an empty numeric range
- allOf with plain integer and number schemas
- allOf with a single integer schema
- allOf with bounded integer and number schemas
- conflicting names
- description only (no type) treated as unconstrained
- literal string with escapes
- regexp with non-capturing group
- regexp with nested non-capturing groups
- unanchored regexp
WARNING: JSON schema conversion was incomplete: pattern [0-9]+ is not supported (not anchored with '^' and '$'), accepting any string
- regexp with unsupported shorthand
WARNING: JSON schema conversion was incomplete: pattern ^[0-9]{3}\w$ is not supported (unsupported escape: \w), accepting any string
- regexp with escaped hyphen in a character class
- regexp with escaped hyphen outside a character class
- regexp with unbalanced parentheses (failure expected)
Error: JSON schema conversion failed:
Invalid pattern ^(a$: unbalanced parentheses
- allOf with a $ref cycle (failure expected)
Error: JSON schema is nested more than 128 levels deep
- long property name with additionalProperties (failure expected)
Error: JSON schema property name is longer than 128 chars
- unsupported regexp in a property
WARNING: JSON schema conversion was incomplete: pattern ^(?=a)a$ is not supported (unsupported group syntax), accepting any string
- parsed document
- sub-schema $ref
#
# Check the expectations parse
#
- min 0
- min 1
- min 3
- min 9
- min 10
- min 25
- max 30
- min -5
- min -123
- max -5
- max 1
- max 100
- min 0 max 23
- min 15 max 300
- min 5 max 30
- min -123 max 42
- min -10 max 10
- unknown type (failure expected)
- invalid type (failure expected)
- empty schema (any value)
- exotic formats
- string
- string w/ min length 1
- string w/ min length 3
- string w/ max length
- string w/ min & max length
- boolean
- integer
- string const
- non-string const
- non-string enum
- string array
- nullable string array
- tuple1
- tuple2
- array with empty items
- array with empty items and prefixItems
- number
- minItems
- maxItems 0
- maxItems 1
- maxItems 2
- min + maxItems
- min + max items with min + max values across zero
- min + max items with min + max values
- simple regexp
- regexp escapes
- regexp quote
- regexp with top-level alternation
- regexp
- required props in original order
- 1 optional prop
- N optional props
- required + optional props each in original order
- additional props
- additional props (true)
- additional props (implicit)
- empty w/o additional props
- required + additional props
- optional + additional props
- required + optional + additional props
- optional props with empty name
- optional props with nested names
- optional props with common prefix
- top-level $ref
- anyOf
- anyOf $ref
- mix of allOf, anyOf and $ref (similar to https://json.schemastore.org/tsconfig.json)
- allOf with enum schema
- allOf with multiple enum schemas
- allOf with an empty integer range (failure expected)
- allOf with plain integer and number schemas
- allOf with a single integer schema
- allOf with bounded integer and number schemas
- conflicting names
- description only (no type) treated as unconstrained
- literal string with escapes
- regexp with non-capturing group
- regexp with nested non-capturing groups
- unanchored regexp
- regexp with unsupported shorthand
- regexp with escaped hyphen in a character class
- regexp with escaped hyphen outside a character class
- regexp with unbalanced parentheses (failure expected)
- allOf with a $ref cycle (failure expected)
- long property name with additionalProperties (failure expected)
- unsupported regexp in a property
```

</details>

<a id="rocm-on-25"></a>

## 25. test-kv-cache · PASS

Exercise the attention key and value cache.

```sh
/usr/bin/test-kv-cache
```

<details>
<summary>Command output · exit 0</summary>

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_kv_cache: layer   0: dev = CPU
llama_kv_cache: layer   1: dev = CPU
llama_kv_cache: layer   2: dev = CPU
llama_kv_cache: reusing layers:
llama_kv_cache: - layer   0: reuse layer 2, is_swa = 0
llama_kv_cache: - layer   1: no reuse
llama_kv_cache: - layer   2: no reuse
llama_kv_cache:        CPU KV buffer size =     0.00 MiB
llama_kv_cache: size =    0.00 MiB (    32 cells,   3 layers,  1/1 seqs), K (f16):    0.00 MiB, V (f16):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: sharing with layer 2. k = 0x55cefb612800, v = 0x55cefb612900
llama_kv_cache: layer   1: sharing with layer 1. k = 0x55cefb612600, v = 0x55cefb612700
llama_kv_cache: size =    0.00 MiB (    32 cells,   2 layers,  1/1 seqs), K (f16):    0.00 MiB, V (f16):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: dev = CPU
llama_kv_cache: layer   1: dev = CPU
llama_kv_cache: layer   2: dev = CPU
llama_kv_cache: reusing layers:
llama_kv_cache: - layer   0: reuse layer 2, is_swa = 0
llama_kv_cache: - layer   1: no reuse
llama_kv_cache: - layer   2: no reuse
llama_kv_cache:        CPU KV buffer size =     0.00 MiB
llama_kv_cache: size =    0.00 MiB (    32 cells,   3 layers,  1/1 seqs), K (f16):    0.00 MiB, V (f8_e4m3):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: sharing with layer 2. k = 0x55cefb612700, v = 0x55cefb612800
llama_kv_cache: layer   1: sharing with layer 1. k = 0x55cefb612580, v = 0x55cefb612680
llama_kv_cache: size =    0.00 MiB (    32 cells,   2 layers,  1/1 seqs), K (f16):    0.00 MiB, V (f8_e4m3):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: dev = CPU
llama_kv_cache: layer   1: dev = CPU
llama_kv_cache: layer   2: dev = CPU
llama_kv_cache: reusing layers:
llama_kv_cache: - layer   0: reuse layer 2, is_swa = 0
llama_kv_cache: - layer   1: no reuse
llama_kv_cache: - layer   2: no reuse
llama_kv_cache:        CPU KV buffer size =     0.00 MiB
llama_kv_cache: size =    0.00 MiB (    32 cells,   3 layers,  1/1 seqs), K (f8_e4m3):    0.00 MiB, V (f16):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: sharing with layer 2. k = 0x55cefb612700, v = 0x55cefb612780
llama_kv_cache: layer   1: sharing with layer 1. k = 0x55cefb612580, v = 0x55cefb612600
llama_kv_cache: size =    0.00 MiB (    32 cells,   2 layers,  1/1 seqs), K (f8_e4m3):    0.00 MiB, V (f16):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: dev = CPU
llama_kv_cache: layer   1: dev = CPU
llama_kv_cache: layer   2: dev = CPU
llama_kv_cache: reusing layers:
llama_kv_cache: - layer   0: reuse layer 2, is_swa = 0
llama_kv_cache: - layer   1: no reuse
llama_kv_cache: - layer   2: no reuse
llama_kv_cache:        CPU KV buffer size =     0.00 MiB
llama_kv_cache: size =    0.00 MiB (    32 cells,   3 layers,  1/1 seqs), K (f8_e4m3):    0.00 MiB, V (f8_e4m3):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: sharing with layer 2. k = 0x55cefb612600, v = 0x55cefb612680
llama_kv_cache: layer   1: sharing with layer 1. k = 0x55cefb612500, v = 0x55cefb612580
llama_kv_cache: size =    0.00 MiB (    32 cells,   2 layers,  1/1 seqs), K (f8_e4m3):    0.00 MiB, V (f8_e4m3):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: dev = CPU
llama_kv_cache:        CPU KV buffer size =     0.00 MiB
llama_kv_cache: size =    0.00 MiB (    32 cells,   1 layers,  2/1 seqs), K (f16):    0.00 MiB, V (f16):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
llama_kv_cache: layer   0: dev = CPU
llama_kv_cache:        CPU KV buffer size =     0.00 MiB
llama_kv_cache: size =    0.00 MiB (     8 cells,   1 layers,  2/1 seqs), K (f16):    0.00 MiB, V (f16):    0.00 MiB
llama_kv_cache: n_rot_k = 0, n_embd_head_k_all = 4
llama_kv_cache: n_rot_v = 0, n_embd_head_k_all = 4
```

</details>

<a id="rocm-on-26"></a>

## 26. test-llama-archs · PASS

Generate model fixtures for supported architectures.

```sh
/usr/bin/test-llama-archs -o /tmp/tester/test-models
```

<details>
<summary>Command output · exit 0</summary>

```text
0.00.083.000 E ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
0.00.083.022 I load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
0.00.135.880 I load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
0.00.136.331 I main: using seed 3336308988, stdev 0.100000
0.00.567.860 I save_models: clip model (dense) is unsupported, skipping
0.00.578.964 I save_models: 'llama dense' -> /tmp/tester/test-models/llama-dense.gguf ... (4.54 MB)
0.00.586.364 I save_models: 'llama MoE' -> /tmp/tester/test-models/llama-moe.gguf ... (6.79 MB)
0.00.601.188 I save_models: 'llama4 MoE' -> /tmp/tester/test-models/llama4-moe.gguf ... (13.30 MB)
0.00.609.767 I save_models: 'deci dense' -> /tmp/tester/test-models/deci-dense.gguf ... (4.54 MB)
0.00.613.879 I save_models: 'falcon dense' -> /tmp/tester/test-models/falcon-dense.gguf ... (3.78 MB)
0.00.616.935 I save_models: 'baichuan dense' -> /tmp/tester/test-models/baichuan-dense.gguf ... (4.53 MB)
0.00.630.632 I save_models: 'grok MoE' -> /tmp/tester/test-models/grok-moe.gguf ... (9.04 MB)
0.00.636.926 I save_models: 'gpt2 dense' -> /tmp/tester/test-models/gpt2-dense.gguf ... (4.04 MB)
0.00.640.786 I save_models: gptj model (dense) is unsupported, skipping
0.00.642.185 I save_models: 'gptneox dense' -> /tmp/tester/test-models/gptneox-dense.gguf ... (3.79 MB)
0.00.647.679 I save_models: 'mpt dense' -> /tmp/tester/test-models/mpt-dense.gguf ... (4.05 MB)
0.00.653.601 I save_models: 'starcoder dense' -> /tmp/tester/test-models/starcoder-dense.gguf ... (4.05 MB)
0.00.659.376 I save_models: 'refact dense' -> /tmp/tester/test-models/refact-dense.gguf ... (4.54 MB)
0.00.664.393 I save_models: 'refact MoE' -> /tmp/tester/test-models/refact-moe.gguf ... (6.79 MB)
0.00.675.773 I save_models: bert model (dense) is unsupported, skipping
0.00.675.774 I save_models: modern-bert model (dense) is unsupported, skipping
0.00.675.774 I save_models: nomic-bert model (dense) is unsupported, skipping
0.00.675.775 I save_models: nomic-bert-moe model (dense) is unsupported, skipping
0.00.675.775 I save_models: neo-bert model (dense) is unsupported, skipping
0.00.675.775 I save_models: jina-bert-v2 model (dense) is unsupported, skipping
0.00.675.776 I save_models: jina-bert-v3 model (dense) is unsupported, skipping
0.00.675.776 I save_models: eurobert model (dense) is unsupported, skipping
0.00.677.808 I save_models: 'bloom dense' -> /tmp/tester/test-models/bloom-dense.gguf ... (3.80 MB)
0.00.681.313 I save_models: 'stablelm dense' -> /tmp/tester/test-models/stablelm-dense.gguf ... (4.54 MB)
0.00.714.897 I save_models: 'qwen dense' -> /tmp/tester/test-models/qwen-dense.gguf ... (3.41 MB)
0.00.732.690 I save_models: 'qwen2 dense' -> /tmp/tester/test-models/qwen2-dense.gguf ... (4.53 MB)
0.00.738.536 I save_models: 'qwen2moe MoE' -> /tmp/tester/test-models/qwen2moe-moe.gguf ... (7.91 MB)
0.00.744.102 I save_models: 'qwen2vl dense' -> /tmp/tester/test-models/qwen2vl-dense.gguf ... (4.53 MB)
0.00.747.449 I save_models: sensenova_u1 model (dense) is unsupported, skipping
0.00.748.621 I save_models: 'qwen3 dense' -> /tmp/tester/test-models/qwen3-dense.gguf ... (3.78 MB)
0.00.752.845 I save_models: 'qwen3moe MoE' -> /tmp/tester/test-models/qwen3moe-moe.gguf ... (6.79 MB)
0.00.760.677 I save_models: 'flint MoE' -> /tmp/tester/test-models/flint-moe.gguf ... (6.23 MB)
0.00.767.818 I save_models: 'qwen3next MoE' -> /tmp/tester/test-models/qwen3next-moe.gguf ... (9.43 MB)
0.00.775.680 I save_models: 'qwen3vl dense' -> /tmp/tester/test-models/qwen3vl-dense.gguf ... (4.54 MB)
0.00.782.454 I save_models: 'qwen3vlmoe MoE' -> /tmp/tester/test-models/qwen3vlmoe-moe.gguf ... (6.79 MB)
0.00.786.666 I save_models: 'qwen35 dense' -> /tmp/tester/test-models/qwen35-dense.gguf ... (5.30 MB)
0.00.797.571 I save_models: 'qwen35moe MoE' -> /tmp/tester/test-models/qwen35moe-moe.gguf ... (8.43 MB)
0.00.804.782 I save_models: clef model (dense) is unsupported, skipping
0.00.804.783 I save_models: clef-omni model (MoE) is unsupported, skipping
0.00.804.783 I save_models: clef2 model (MoE) is unsupported, skipping
0.00.804.784 I save_models: vllm-decision2 model (dense) is unsupported, skipping
0.00.810.819 I save_models: 'clover_moe MoE' -> /tmp/tester/test-models/clover_moe-moe.gguf ... (12.93 MB)
0.00.874.242 I save_models: 'qwen4exp MoE' -> /tmp/tester/test-models/qwen4exp-moe.gguf ... (18.35 MB)
0.00.906.917 I save_models: 'phi2 dense' -> /tmp/tester/test-models/phi2-dense.gguf ... (3.79 MB)
0.00.911.137 I save_models: 'phi3 dense' -> /tmp/tester/test-models/phi3-dense.gguf ... (4.53 MB)
0.00.915.019 I save_models: 'phimoe MoE' -> /tmp/tester/test-models/phimoe-moe.gguf ... (6.80 MB)
0.00.921.453 I save_models: 'plamo dense' -> /tmp/tester/test-models/plamo-dense.gguf ... (4.53 MB)
0.00.926.526 I save_models: 'plamo2 dense' -> /tmp/tester/test-models/plamo2-dense.gguf ... (5.67 MB)
0.00.945.166 I save_models: 'plamo3 dense' -> /tmp/tester/test-models/plamo3-dense.gguf ... (4.53 MB)
0.00.952.057 I save_models: 'codeshell dense' -> /tmp/tester/test-models/codeshell-dense.gguf ... (3.80 MB)
0.00.956.008 I save_models: 'orion dense' -> /tmp/tester/test-models/orion-dense.gguf ... (4.54 MB)
0.00.960.253 I save_models: 'internlm2 dense' -> /tmp/tester/test-models/internlm2-dense.gguf ... (4.53 MB)
0.00.964.671 I save_models: 'minicpm dense' -> /tmp/tester/test-models/minicpm-dense.gguf ... (4.54 MB)
0.00.969.121 I save_models: 'minicpm MoE' -> /tmp/tester/test-models/minicpm-moe.gguf ... (6.79 MB)
0.00.993.327 I save_models: 'minicpm3 dense' -> /tmp/tester/test-models/minicpm3-dense.gguf ... (7.29 MB)
0.01.076.627 I save_models: 'gemma dense' -> /tmp/tester/test-models/gemma-dense.gguf ... (4.41 MB)
0.01.085.003 I save_models: 'gemma2 dense' -> /tmp/tester/test-models/gemma2-dense.gguf ... (4.41 MB)
0.01.088.428 I save_models: 'gemma3 dense' -> /tmp/tester/test-models/gemma3-dense.gguf ... (4.54 MB)
0.01.090.076 I save_models: gemma3n model (dense) is unsupported, skipping
0.01.107.386 I save_models: 'gemma4 dense' -> /tmp/tester/test-models/gemma4-dense.gguf ... (23.46 MB)
0.01.403.373 I save_models: 'gemma4 MoE' -> /tmp/tester/test-models/gemma4-moe.gguf ... (46.03 MB)
0.01.527.485 I save_models: gemma-embedding model (dense) is unsupported, skipping
0.01.527.514 I save_models: gemma-embedding2 model (dense) is unsupported, skipping
0.01.529.581 I save_models: 'starcoder2 dense' -> /tmp/tester/test-models/starcoder2-dense.gguf ... (3.80 MB)
0.01.534.534 I save_models: 'mamba dense' -> /tmp/tester/test-models/mamba-dense.gguf ... (4.82 MB)
0.01.790.655 I save_models: 'mamba2 dense' -> /tmp/tester/test-models/mamba2-dense.gguf ... (4.32 MB)
0.01.798.405 I save_models: 'maple MoE' -> /tmp/tester/test-models/maple-moe.gguf ... (6.79 MB)
0.01.806.547 I save_models: 'jamba dense' -> /tmp/tester/test-models/jamba-dense.gguf ... (5.80 MB)
0.01.812.032 I save_models: 'falcon-h1 dense' -> /tmp/tester/test-models/falcon-h1-dense.gguf ... (8.59 MB)
0.01.818.085 I save_models: 'xverse dense' -> /tmp/tester/test-models/xverse-dense.gguf ... (4.53 MB)
0.01.826.214 I save_models: 'command-r dense' -> /tmp/tester/test-models/command-r-dense.gguf ... (4.53 MB)
0.01.831.249 I save_models: 'cohere2 dense' -> /tmp/tester/test-models/cohere2-dense.gguf ... (4.53 MB)
0.01.855.941 I save_models: 'cohere2moe MoE' -> /tmp/tester/test-models/cohere2moe-moe.gguf ... (6.22 MB)
0.01.860.668 I save_models: 'dbrx MoE' -> /tmp/tester/test-models/dbrx-moe.gguf ... (6.78 MB)
0.01.867.158 I save_models: 'olmo dense' -> /tmp/tester/test-models/olmo-dense.gguf ... (4.53 MB)
0.01.870.992 I save_models: 'olmo2 dense' -> /tmp/tester/test-models/olmo2-dense.gguf ... (4.54 MB)
0.01.875.476 I save_models: 'olmoe MoE' -> /tmp/tester/test-models/olmoe-moe.gguf ... (6.79 MB)
0.01.890.102 I save_models: 'muse-glimmer dense' -> /tmp/tester/test-models/muse-glimmer-dense.gguf ... (4.54 MB)
0.01.900.091 I save_models: 'muse-spark MoE' -> /tmp/tester/test-models/muse-spark-moe.gguf ... (5.55 MB)
0.01.925.959 I save_models: 'openelm dense' -> /tmp/tester/test-models/openelm-dense.gguf ... (4.40 MB)
0.01.931.094 I save_models: 'arctic MoE' -> /tmp/tester/test-models/arctic-moe.gguf ... (8.29 MB)
0.01.963.703 I save_models: 'deepseek MoE' -> /tmp/tester/test-models/deepseek-moe.gguf ... (6.79 MB)
0.02.524.694 I save_models: 'deepseek2 MoE' -> /tmp/tester/test-models/deepseek2-moe.gguf ... (21.69 MB)
0.02.564.204 I save_models: deepseek2-ocr model (dense) is unsupported, skipping
0.02.715.798 I save_models: 'deepseek32 MoE' -> /tmp/tester/test-models/deepseek32-moe.gguf ... (36.41 MB)
0.03.045.531 I save_models: 'deepseek4 MoE' -> /tmp/tester/test-models/deepseek4-moe.gguf ... (81.76 MB)
0.05.244.702 I save_models: 'deepseek41 MoE' -> /tmp/tester/test-models/deepseek41-moe.gguf ... (128.52 MB)
0.05.400.544 I save_models: 'xing4_0 MoE' -> /tmp/tester/test-models/xing4_0-moe.gguf ... (4.41 MB)
0.05.407.973 I save_models: 'chatglm dense' -> /tmp/tester/test-models/chatglm-dense.gguf ... (4.53 MB)
0.05.412.898 I save_models: 'glm4 dense' -> /tmp/tester/test-models/glm4-dense.gguf ... (4.54 MB)
0.05.421.487 I save_models: 'glm4moe MoE' -> /tmp/tester/test-models/glm4moe-moe.gguf ... (6.79 MB)
0.05.470.761 I save_models: 'glm-dsa MoE' -> /tmp/tester/test-models/glm-dsa-moe.gguf ... (36.41 MB)
0.05.514.549 I save_models: bitnet model (dense) is unsupported, skipping
0.05.514.587 I save_models: t5 model (dense) is unsupported, skipping
0.05.514.588 I save_models: t5encoder model (dense) is unsupported, skipping
0.05.514.588 I save_models: cohere_asr_v2 model (dense) is unsupported, skipping
0.05.518.582 I save_models: 'jais dense' -> /tmp/tester/test-models/jais-dense.gguf ... (4.55 MB)
0.05.527.699 I save_models: 'jais2 dense' -> /tmp/tester/test-models/jais2-dense.gguf ... (3.80 MB)
0.05.533.051 I save_models: 'nemotron dense' -> /tmp/tester/test-models/nemotron-dense.gguf ... (3.80 MB)
0.05.547.566 I save_models: 'nemotron_h dense' -> /tmp/tester/test-models/nemotron_h-dense.gguf ... (4.06 MB)
0.05.552.626 I save_models: 'nemotron_h_moe dense' -> /tmp/tester/test-models/nemotron_h_moe-dense.gguf ... (4.06 MB)
0.05.564.553 I save_models: 'metis16 MoE' -> /tmp/tester/test-models/metis16-moe.gguf ... (7.09 MB)
0.05.578.152 I save_models: 'exaone dense' -> /tmp/tester/test-models/exaone-dense.gguf ... (4.53 MB)
0.05.585.952 I save_models: 'exaone4 dense' -> /tmp/tester/test-models/exaone4-dense.gguf ... (4.54 MB)
0.05.591.467 I save_models: 'exaone-moe MoE' -> /tmp/tester/test-models/exaone-moe-moe.gguf ... (6.23 MB)
0.05.606.665 I save_models: rwkv6 model (dense) is unsupported, skipping
0.05.606.666 I save_models: rwkv6qwen2 model (dense) is unsupported, skipping
0.05.606.666 I save_models: rwkv7 model (dense) is unsupported, skipping
0.05.606.667 I save_models: arwkv7 model (dense) is unsupported, skipping
0.05.608.906 I save_models: 'granite dense' -> /tmp/tester/test-models/granite-dense.gguf ... (4.54 MB)
0.05.613.759 I save_models: 'granite MoE' -> /tmp/tester/test-models/granite-moe.gguf ... (7.91 MB)
0.05.619.054 I save_models: 'granitemoe dense' -> /tmp/tester/test-models/granitemoe-dense.gguf ... (4.54 MB)
0.05.624.992 I save_models: 'granitemoe MoE' -> /tmp/tester/test-models/granitemoe-moe.gguf ... (7.92 MB)
0.05.640.428 I save_models: 'granitehybrid dense' -> /tmp/tester/test-models/granitehybrid-dense.gguf ... (5.56 MB)
0.05.645.396 I save_models: graniteswitch model (dense) is unsupported, skipping
0.05.646.788 I save_models: 'granite_swa dense' -> /tmp/tester/test-models/granite_swa-dense.gguf ... (4.54 MB)
0.05.650.405 I save_models: chameleon model (dense) is unsupported, skipping
0.05.650.406 I save_models: wavtokenizer-dec model (dense) is unsupported, skipping
0.05.650.406 I save_models: plm model (dense) is unsupported, skipping
0.05.652.522 I save_models: 'bailingmoe MoE' -> /tmp/tester/test-models/bailingmoe-moe.gguf ... (9.04 MB)
0.05.661.561 I save_models: 'bailingmoe2 MoE' -> /tmp/tester/test-models/bailingmoe2-moe.gguf ... (6.22 MB)
0.05.669.023 I save_models: 'bailingmoe3 MoE' -> /tmp/tester/test-models/bailingmoe3-moe.gguf ... (2.99 MB)
0.05.673.478 I save_models: 'dots1 MoE' -> /tmp/tester/test-models/dots1-moe.gguf ... (6.79 MB)
0.05.753.346 I save_models: 'dots3note MoE' -> /tmp/tester/test-models/dots3note-moe.gguf ... (20.32 MB)
0.05.787.029 I save_models: 'arcee dense' -> /tmp/tester/test-models/arcee-dense.gguf ... (3.78 MB)
0.05.797.739 I save_models: 'afmoe MoE' -> /tmp/tester/test-models/afmoe-moe.gguf ... (6.79 MB)
0.05.817.916 I save_models: 'minicpm5_moe MoE' -> /tmp/tester/test-models/minicpm5_moe-moe.gguf ... (6.78 MB)
0.05.840.468 I save_models: 'laguna MoE' -> /tmp/tester/test-models/laguna-moe.gguf ... (3.43 MB)
0.05.855.365 I save_models: 'ernie4_5 MoE' -> /tmp/tester/test-models/ernie4_5-moe.gguf ... (4.54 MB)
0.05.866.063 I save_models: 'ernie4_5-moe MoE' -> /tmp/tester/test-models/ernie4_5-moe-moe.gguf ... (6.23 MB)
0.05.879.992 I save_models: 'hunyuan-moe MoE' -> /tmp/tester/test-models/hunyuan-moe-moe.gguf ... (7.92 MB)
0.05.891.078 I save_models: 'hunyuan-dense dense' -> /tmp/tester/test-models/hunyuan-dense-dense.gguf ... (4.54 MB)
0.05.928.882 I save_models: 'hunyuan_vl dense' -> /tmp/tester/test-models/hunyuan_vl-dense.gguf ... (4.54 MB)
0.05.953.639 I save_models: 'hy_v3 MoE' -> /tmp/tester/test-models/hy_v3-moe.gguf ... (10.17 MB)
0.06.038.292 I save_models: 'hy_v4 MoE' -> /tmp/tester/test-models/hy_v4-moe.gguf ... (20.51 MB)
0.06.142.077 I save_models: 'hy_v4_flash MoE' -> /tmp/tester/test-models/hy_v4_flash-moe.gguf ... (11.92 MB)
0.06.329.099 I save_models: 'smollm3 dense' -> /tmp/tester/test-models/smollm3-dense.gguf ... (4.53 MB)
0.06.386.614 I save_models: 'gpt-oss MoE' -> /tmp/tester/test-models/gpt-oss-moe.gguf ... (6.81 MB)
0.06.432.925 I save_models: 'lfm2 dense' -> /tmp/tester/test-models/lfm2-dense.gguf ... (4.53 MB)
0.06.438.906 I save_models: 'lfm2moe MoE' -> /tmp/tester/test-models/lfm2moe-moe.gguf ... (5.66 MB)
0.06.444.343 I save_models: 'lfm3 dense' -> /tmp/tester/test-models/lfm3-dense.gguf ... (6.68 MB)
0.06.467.927 I save_models: 'zaya1 MoE' -> /tmp/tester/test-models/zaya1-moe.gguf ... (9.33 MB)
0.06.479.666 I save_models: 'dream dense' -> /tmp/tester/test-models/dream-dense.gguf ... (4.53 MB)
0.06.483.795 I save_models: 'smallthinker MoE' -> /tmp/tester/test-models/smallthinker-moe.gguf ... (6.79 MB)
0.06.486.984 I save_models: 'llada dense' -> /tmp/tester/test-models/llada-dense.gguf ... (4.54 MB)
0.06.501.751 I save_models: 'llada-moe MoE' -> /tmp/tester/test-models/llada-moe-moe.gguf ... (6.79 MB)
0.06.537.156 I save_models: 'seed_oss dense' -> /tmp/tester/test-models/seed_oss-dense.gguf ... (4.53 MB)
0.06.550.983 I save_models: 'grovemoe MoE' -> /tmp/tester/test-models/grovemoe-moe.gguf ... (8.29 MB)
0.06.563.513 I save_models: 'apertus dense' -> /tmp/tester/test-models/apertus-dense.gguf ... (3.78 MB)
0.06.585.170 I save_models: 'minimax-m2 MoE' -> /tmp/tester/test-models/minimax-m2-moe.gguf ... (6.79 MB)
0.06.600.148 I save_models: 'cogvlm dense' -> /tmp/tester/test-models/cogvlm-dense.gguf ... (8.78 MB)
0.06.629.697 I save_models: 'rnd1 MoE' -> /tmp/tester/test-models/rnd1-moe.gguf ... (6.79 MB)
0.06.657.321 I save_models: 'pangu-embedded dense' -> /tmp/tester/test-models/pangu-embedded-dense.gguf ... (4.54 MB)
0.06.685.043 I save_models: 'mistral3 dense' -> /tmp/tester/test-models/mistral3-dense.gguf ... (4.54 MB)
0.06.703.188 I save_models: 'mistral3 MoE' -> /tmp/tester/test-models/mistral3-moe.gguf ... (6.79 MB)
0.06.728.753 I save_models: 'mistral4 MoE' -> /tmp/tester/test-models/mistral4-moe.gguf ... (4.22 MB)
0.06.747.926 I save_models: 'mistral-large4 MoE' -> /tmp/tester/test-models/mistral-large4-moe.gguf ... (18.96 MB)
0.06.798.941 I save_models: 'paddleocr MoE' -> /tmp/tester/test-models/paddleocr-moe.gguf ... (4.54 MB)
0.06.816.324 I save_models: 'mimo2 MoE' -> /tmp/tester/test-models/mimo2-moe.gguf ... (9.04 MB)
0.06.889.269 I save_models: step35 model (MoE) is unsupported, skipping
0.06.897.094 I save_models: 'spark2_5 dense' -> /tmp/tester/test-models/spark2_5-dense.gguf ... (4.54 MB)
0.07.045.466 I save_models: llama-embed model (dense) is unsupported, skipping
0.07.045.473 I save_models: llama-embed model (MoE) is unsupported, skipping
0.07.046.794 I save_models: 'maincoder dense' -> /tmp/tester/test-models/maincoder-dense.gguf ... (4.54 MB)
0.07.103.872 I save_models: 'maion-coder MoE' -> /tmp/tester/test-models/maion-coder-moe.gguf ... (7.74 MB)
0.07.199.705 I save_models: 'kimi-linear MoE' -> /tmp/tester/test-models/kimi-linear-moe.gguf ... (2.73 MB)
0.07.231.644 I save_models: 'kimi-k3 MoE' -> /tmp/tester/test-models/kimi-k3-moe.gguf ... (3.73 MB)
0.07.263.606 I save_models: 'kimi-k31 MoE' -> /tmp/tester/test-models/kimi-k31-moe.gguf ... (19.83 MB)
0.07.292.564 I save_models: 'raon1 MoE' -> /tmp/tester/test-models/raon1-moe.gguf ... (3.27 MB)
0.08.530.688 I save_models: 'glm5-next MoE' -> /tmp/tester/test-models/glm5-next-moe.gguf ... (41.39 MB)
0.08.575.018 I save_models: 'talkie dense' -> /tmp/tester/test-models/talkie-dense.gguf ... (4.53 MB)
0.08.583.677 I save_models: 'mellum MoE' -> /tmp/tester/test-models/mellum-moe.gguf ... (6.79 MB)
0.08.593.452 I save_models: 'minimax-m3 MoE' -> /tmp/tester/test-models/minimax-m3-moe.gguf ... (7.16 MB)
0.08.626.295 I save_models: 'nanbeige dense' -> /tmp/tester/test-models/nanbeige-dense.gguf ... (4.53 MB)
0.08.641.631 I save_models: 'qwen3tts dense' -> /tmp/tester/test-models/qwen3tts-dense.gguf ... (10.35 MB)
0.08.647.788 I save_models: 'pockettts dense' -> /tmp/tester/test-models/pockettts-dense.gguf ... (3.66 MB)
0.08.654.895 I save_models: 'moshi dense' -> /tmp/tester/test-models/moshi-dense.gguf ... (4.53 MB)
0.08.668.793 I save_models: 'zonos3 MoE' -> /tmp/tester/test-models/zonos3-moe.gguf ... (4.93 MB)
0.08.675.109 I save_models: kokoro model (dense) is unsupported, skipping
0.08.675.109 I save_models: tiny-voca model (dense) is unsupported, skipping
0.08.680.035 I save_models: 'minimax-01 MoE' -> /tmp/tester/test-models/minimax-01-moe.gguf ... (7.04 MB)
0.08.688.161 I save_models: 'hrm_text dense' -> /tmp/tester/test-models/hrm_text-dense.gguf ... (5.03 MB)
0.08.701.342 I save_models: 'k2-horizon dense' -> /tmp/tester/test-models/k2-horizon-dense.gguf ... (5.03 MB)
0.08.754.572 I save_models: 'k2-horizon MoE' -> /tmp/tester/test-models/k2-horizon-moe.gguf ... (6.97 MB)
0.08.794.563 I save_models: 'beam MoE' -> /tmp/tester/test-models/beam-moe.gguf ... (32.45 MB)
0.08.857.882 I save_models: 'ergo MoE' -> /tmp/tester/test-models/ergo-moe.gguf ... (4.92 MB)
0.08.865.336 I save_models: 'bienenelfe1 MoE' -> /tmp/tester/test-models/bienenelfe1-moe.gguf ... (7.92 MB)
0.08.873.574 I save_models: kolibri1 model (dense) is unsupported, skipping
0.08.876.859 I save_models: 'limite dense' -> /tmp/tester/test-models/limite-dense.gguf ... (7.89 MB)
0.08.886.986 I save_models: 'ricursive dense' -> /tmp/tester/test-models/ricursive-dense.gguf ... (4.53 MB)
0.08.894.163 I save_models: 'inkling2 MoE' -> /tmp/tester/test-models/inkling2-moe.gguf ... (1.38 MB)
0.08.911.035 I save_models: inkling2_loop model (MoE) is unsupported, skipping
0.08.912.679 I save_models: 'domynedge dense' -> /tmp/tester/test-models/domynedge-dense.gguf ... (4.04 MB)
```

</details>

<a id="rocm-on-27"></a>

## 27. test-llama-context · 19 cases · 12 passed, 7 skipped

Exercise inference contexts.

```sh
/usr/bin/test-llama-context -m /bundle/stories15M-q4_0.gguf
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/rocm-x86_64-on-27.log.gz)

```text
0.00.052.391 E ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
threads: 4
0.00.113.435 W load: empty token at index 30143
0.00.113.898 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.00.113.918 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.00.133.146 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.621.760 I cmn  common_promp: saved session before last token to dump_state.stories15M-q4_0.gguf.bin, n_new = 100
baseline        \x1b[1;32mOK\x1b[0m
0.01.356.571 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
seq_rm          \x1b[1;32mOK\x1b[0m
0.01.410.646 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
state_load      \x1b[1;32mOK\x1b[0m
0.01.506.038 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
cp_h            \x1b[1;32mOK\x1b[0m
0.01.613.927 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
cp_d            \x1b[1;32mOK\x1b[0m
0.01.718.314 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
cp_h_s          \x1b[1;32mOK\x1b[0m
0.01.760.819 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
cp_d_s          \x1b[1;32mOK\x1b[0m
0.01.781.221 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
rt              \x1b[1;32mOK\x1b[0m
0.01.826.621 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
ps              \x1b[1;32mOK\x1b[0m
0.01.876.660 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.01.912.097 E state_read_data: mismatched key type (1 != -1, layer 1)
0.01.912.235 E state_seq_set_data: error loading state: failed to restore kv cache
0.01.954.881 E state_read_data: mismatched key type (1 != -1, layer 1)
0.01.954.985 E llama_state_seq_load_file: error loading sequence state file: failed to restore kv cache
0.01.973.726 E state_seq_set_data: error loading state: wrong sequence state magic
0.01.973.757 E state_seq_set_data: error loading state: unexpectedly reached end of buffer
0.01.973.759 E state_seq_set_data: error loading state: unexpectedly reached end of buffer
0.01.973.765 E state_seq_set_data: error loading state: no device state stored for seq_id 3
0.01.973.772 E state_seq_set_data: error loading state: unexpectedly reached end of buffer
rf              \x1b[1;32mOK\x1b[0m
rot             \x1b[1;33mSKIP\x1b[0m  no supported quantized KV cache type combination
0.01.977.867 E llama_init_from_model: K cache type q8_0 with block size 32 does not divide n_embd_head_k=48
0.01.977.936 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.01.979.959 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
frag            \x1b[1;32mOK\x1b[0m
0.02.169.057 W load: empty token at index 30143
0.02.169.645 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.02.169.668 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.02.179.957 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
noalloc         \x1b[1;32mOK\x1b[0m
comp_padding    \x1b[1;33mSKIP\x1b[0m  requires DeepSeek V4 or V4.1
rollback        \x1b[1;33mSKIP\x1b[0m  not a recurrent model
rollback_bound  \x1b[1;33mSKIP\x1b[0m  not a recurrent model
replay          \x1b[1;33mSKIP\x1b[0m  not a recurrent model
shared          \x1b[1;33mSKIP\x1b[0m  not a recurrent model
clear           \x1b[1;33mSKIP\x1b[0m  not a recurrent model

cases    : 19
passed   : 12
skipped  : 7
failed   : 0
```

</details>

| Case | Result |
|---|---|
| `baseline` | PASS |
| `seq_rm` | PASS |
| `state_load` | PASS |
| `cp_h` | PASS |
| `cp_d` | PASS |
| `cp_h_s` | PASS |
| `cp_d_s` | PASS |
| `rt` | PASS |
| `ps` | PASS |
| `rf` | PASS |
| `rot · no supported quantized KV cache type combination` | SKIP |
| `frag` | PASS |
| `noalloc` | PASS |
| `comp_padding · requires DeepSeek V4 or V4.1` | SKIP |
| `rollback · not a recurrent model` | SKIP |
| `rollback_bound · not a recurrent model` | SKIP |
| `replay · not a recurrent model` | SKIP |
| `shared · not a recurrent model` | SKIP |
| `clear · not a recurrent model` | SKIP |

<a id="rocm-on-28"></a>

## 28. test-llama-grammar · PASS

Match tokens against a grammar.

```sh
/usr/bin/test-llama-grammar
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="rocm-on-29"></a>

## 29. test-llama-mmap · 6 passed

Map model files into memory.

```sh
/usr/bin/test-llama-mmap
```

<details>
<summary>Command output · exit 0</summary>

```text
impl: file '/tmp/test-llama-mmap-2061376222382505.bin' opened with direct I/O (alignment: 4096 bytes)
impl: file '/tmp/test-llama-mmap-2061376222382505.bin' opened with direct I/O (alignment: 4096 bytes)
test_pattern
test_pattern (2 assertion(s))                                                   [PASS]
write_test_file
write_test_file                                                                 [PASS]
llama_file.buffered
llama_file.buffered (238 assertion(s))                                          [PASS]
llama_file.direct
llama_file.direct (238 assertion(s))                                            [PASS]
llama_file.direct_fallback
llama_file.direct_fallback (6 assertion(s))                                     [PASS]
llama_mmap
llama_mmap (5 assertion(s))                                                     [PASS]

tests      : 6
assertions : 489
failures   : 0
exceptions : 0
skipped    : 0
```

</details>

| Case | Result |
|---|---|
| `test_pattern (2 assertion(s))` | PASS |
| `write_test_file` | PASS |
| `llama_file.buffered (238 assertion(s))` | PASS |
| `llama_file.direct (238 assertion(s))` | PASS |
| `llama_file.direct_fallback (6 assertion(s))` | PASS |
| `llama_mmap (5 assertion(s))` | PASS |

<a id="rocm-on-30"></a>

## 30. test-log · PASS

[Command, output and results](details/rocm-x86_64-on-30.md)

<a id="rocm-on-31"></a>

## 31. test-model-load-cancel · PASS

Cancel model loading.

```sh
/usr/bin/test-model-load-cancel
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/rocm-x86_64-on-31.log.gz)

```text
\x1b[33mWARNING: No model file provided. Skipping this test. Set LLAMACPP_TEST_MODELFILE=<gguf_model_path> to silence this warning and run this test.
\x1b[0m
```

</details>

<a id="rocm-on-32"></a>

## 32. test-model-resolution · PASS

Resolve model references.

```sh
/usr/bin/test-model-resolution
```

<details>
<summary>Command output · exit 0</summary>

```text
test-model-resolution: plan resolution on 22 cases
  flat exact tag
  flat default
  unsloth fallback
  flat hf_file
  flat missing hf_file
  subdir shards
  hole tag sidecar
  hole tag alone
  hole default anchor
  unsloth suffix mtp
  vendor prefix
  twins f16 tag
  twins bf16 tag
  twins q4_xs tag
  twins iq4_xs tag
  q4k default
  q4k tag
  kq default
  kq q4_k tag
  quad exact tag
  spark default anchor
  spark tag sidecar
test-model-resolution: plan partials
test-model-resolution: sidecar removal
test-model-resolution: shared removal
test-model-resolution: real listings on 172 repos
test-model-resolution: end-to-end assembly
test-model-resolution: all tests OK
```

</details>

<a id="rocm-on-33"></a>

## 33. test-moe-cache-ops · PASS

Check expert cache operations.

```sh
/usr/bin/test-moe-cache-ops
```

<details>
<summary>Command output · exit 0</summary>

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
CPU (Intel(R) Core(TM) i5-1038NG7 CPU @ 2.00GHz)
  14 of 14 not supported
0 passed, 0 failed
```

</details>

<a id="rocm-on-34"></a>

## 34. test-mtmd-c-api · PASS

Use the multimodal C API.

```sh
/usr/bin/test-mtmd-c-api
```

<details>
<summary>Command output · exit 0</summary>

```text
mtmd_input_chunk_save: out_buf is too small, need 42 bytes, got 1
mtmd_input_chunk_load: read OOB
mtmd_input_chunk_save: out_buf is too small, need 674 bytes, got 1
mtmd_input_chunk_load: read OOB
mtmd_tokenize_from_parts: part 0 must have either text or bitmap set, not both
mtmd_tokenize_from_parts: part 0 must have either text or bitmap set, not both
mtmd_tokenize_from_parts: part 0 has null text pointer


Testing libmtmd C API...
--------

Default image marker: (null)
Total tokens in chunks: 261
Number of chunks: 2
Chunk 0 type: 0
    Text chunk with 5 tokens
    > Token 0: 1
    > Token 1: 2
    > Token 2: 3
    > Token 3: 4
    > Token 4: 5
Chunk 1 type: 1
    Image chunk with 256 tokens
    Image size: 256 x 256
    Image ID: image_1
    Chunk 0: save query rc = 0, expected_len = 42
    Chunk 0: save into too-small buffer rc = -1 (expect non-zero)
    Chunk 0: load from truncated buffer = (nil) (expect NULL)
    Chunk 0: loaded 5 text tokens (orig 5), first token 1 (orig 1)
    Chunk 1: save query rc = 0, expected_len = 674
    Chunk 1: save into too-small buffer rc = -1 (expect non-zero)
    Chunk 1: load from truncated buffer = (nil) (expect NULL)
    Chunk 1: loaded id 'image_1' (orig 'image_1')
Chunk save/load round-trip OK
tokenize part with both text and bitmap rc = 1 (expect 1)
tokenize part with neither text nor bitmap rc = 1 (expect 1)
tokenize part with null text pointer rc = 1 (expect 1)


DONE: test libmtmd C API...
```

</details>

<a id="rocm-on-35"></a>

## 35. test-mtmd-impl · 30 cases · 28 passed, 2 failed

Check image and audio preprocessing.

```sh
/usr/bin/test-mtmd-impl
```

<details>
<summary>Command output · exit 1</summary>

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
video_open: the video decoder failed to open the video
video_open: the video decoder failed to open the video
mtmd_helper_bitmap_init_impl: failed to decode buffer as either image/audio/video
mtmd_helper_resampler_init: invalid sample rate 0 -> 16000
test_image_preprocessor_longest_edge
test_image_preprocessor_longest_edge (8 assertion(s))                           [PASS]
test_image_preprocessor_dyn_size
test_image_preprocessor_dyn_size (10 assertion(s))                              [PASS]
test_image_preprocessor_qwen3vl_video
test_image_preprocessor_qwen3vl_video (18 assertion(s))                         [PASS]
test_image_preprocessor_lfm3vl_input_max_pixels
test_image_preprocessor_lfm3vl_input_max_pixels (8 assertion(s))                [PASS]
test_image_preprocessor_lfm2
test_image_preprocessor_lfm2 (14 assertion(s))                                  [PASS]
test_image_preprocessor_lfm2_torch_resize
test_image_preprocessor_lfm2_torch_resize (4 assertion(s))                      [PASS]
test_image_preprocessor_inkling2v
test_image_preprocessor_inkling2v (38 assertion(s))                             [PASS]
test_temporal_merge_grouping
test_temporal_merge_grouping (24 assertion(s))                                  [PASS]
test_decoder_pos_minicpmv4_7
test_decoder_pos_minicpmv4_7 (362 assertion(s))                                 [PASS]
test_video_config
test_video_config (20 assertion(s))                                             [PASS]
test_video_sequence_qwen3vl
test_video_sequence_qwen3vl (12 assertion(s))                                   [PASS]
test_video_sequence_lfm3_omni
test_video_sequence_lfm3_omni (2 assertion(s))                                  [PASS]
test_video_sequence_sample_by_index
test_video_sequence_sample_by_index (6 assertion(s))                            [PASS]
test_helper_image_formats
test_helper_image_formats (66 assertion(s))                                     [PASS]
test_helper_image_jpeg
ASSERTION FAILED : JPEG fixture is readable: /home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/../tools/mtmd/test-1.jpeg
test_helper_image_jpeg (1 of 1 assertion(s) failed)                             [FAIL]
test_helper_image_malformed
test_helper_image_malformed (2 assertion(s))                                    [PASS]
test_audio_resample_sinc
test_audio_resample_sinc (16 assertion(s))                                      [PASS]
test_audio_preprocessor_whisper_chunks
test_audio_preprocessor_whisper_chunks (72 assertion(s))                        [PASS]
test_audio_preprocessor_qwen3a_tail
test_audio_preprocessor_qwen3a_tail (30 assertion(s))                           [PASS]
test_audio_embd_pad_rows
test_audio_embd_pad_rows (7 assertion(s))                                       [PASS]
test_audio_preprocessor_conformer
test_audio_preprocessor_conformer (18 assertion(s))                             [PASS]
test_audio_preprocessor_threads
test_audio_preprocessor_threads (6 assertion(s))                                [PASS]
test_audio_log_mel_precision
test_audio_log_mel_precision (2 assertion(s))                                   [PASS]
test_audio_log_mel_blocks
test_audio_log_mel_blocks (3 assertion(s))                                      [PASS]
test_audio_fft
test_audio_fft (36 assertion(s))                                                [PASS]
test_helper_resampler
test_helper_resampler (19 assertion(s))                                         [PASS]
test_kokoro_tts_template
ASSERTION FAILED : template file is readable: /home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/../models/templates/hexgrad-Kokoro-82M-tts.jinja
test_kokoro_tts_template (1 of 1 assertion(s) failed)                           [FAIL]
test_fish_dac_chunks
test_fish_dac_chunks (55 assertion(s))                                          [PASS]
test_kokoro_istft
test_kokoro_istft (2 assertion(s))                                              [PASS]
test_qwen3a_tokens_for_frames
test_qwen3a_tokens_for_frames (10 assertion(s))                                 [PASS]

tests      : 30
assertions : 872
failures   : 2
exceptions : 0
skipped    : 0
```

</details>

The JPEG and Kokoro cases look for their input files under the build directory.

| Case | Result |
|---|---|
| `test_image_preprocessor_longest_edge (8 assertion(s))` | PASS |
| `test_image_preprocessor_dyn_size (10 assertion(s))` | PASS |
| `test_image_preprocessor_qwen3vl_video (18 assertion(s))` | PASS |
| `test_image_preprocessor_lfm3vl_input_max_pixels (8 assertion(s))` | PASS |
| `test_image_preprocessor_lfm2 (14 assertion(s))` | PASS |
| `test_image_preprocessor_lfm2_torch_resize (4 assertion(s))` | PASS |
| `test_image_preprocessor_inkling2v (38 assertion(s))` | PASS |
| `test_temporal_merge_grouping (24 assertion(s))` | PASS |
| `test_decoder_pos_minicpmv4_7 (362 assertion(s))` | PASS |
| `test_video_config (20 assertion(s))` | PASS |
| `test_video_sequence_qwen3vl (12 assertion(s))` | PASS |
| `test_video_sequence_lfm3_omni (2 assertion(s))` | PASS |
| `test_video_sequence_sample_by_index (6 assertion(s))` | PASS |
| `test_helper_image_formats (66 assertion(s))` | PASS |
| `test_helper_image_jpeg (1 of 1 assertion(s) failed)` | FAIL |
| `test_helper_image_malformed (2 assertion(s))` | PASS |
| `test_audio_resample_sinc (16 assertion(s))` | PASS |
| `test_audio_preprocessor_whisper_chunks (72 assertion(s))` | PASS |
| `test_audio_preprocessor_qwen3a_tail (30 assertion(s))` | PASS |
| `test_audio_embd_pad_rows (7 assertion(s))` | PASS |
| `test_audio_preprocessor_conformer (18 assertion(s))` | PASS |
| `test_audio_preprocessor_threads (6 assertion(s))` | PASS |
| `test_audio_log_mel_precision (2 assertion(s))` | PASS |
| `test_audio_log_mel_blocks (3 assertion(s))` | PASS |
| `test_audio_fft (36 assertion(s))` | PASS |
| `test_helper_resampler (19 assertion(s))` | PASS |
| `test_kokoro_tts_template (1 of 1 assertion(s) failed)` | FAIL |
| `test_fish_dac_chunks (55 assertion(s))` | PASS |
| `test_kokoro_istft (2 assertion(s))` | PASS |
| `test_qwen3a_tokens_for_frames (10 assertion(s))` | PASS |

<a id="rocm-on-36"></a>

## 36. test-mtmd-model · PASS

Exercise multimodal models.

```sh
/usr/bin/test-mtmd-model
```

<details>
<summary>Command output · exit 0</summary>

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
mlp
  OK
ldp
  OK
ldpv2
  OK
resampler
  OK
adapter
  OK
qwen2vl_merger
  OK
qwen3vl_merger
  OK
ling3vl
  OK
step3vl
  OK
gemma3
  OK
gemma3nv
  OK
gemma3na
  TODO: not implemented: the converter emits gemma3na for the gemma3n audio tower, but mtmd has no loader or graph for it (load_hparams throws unknown projector type)
gemma4v
  OK
gemma4a
  OK
gemma4uv
  OK
gemma4ua
  OK
phi4
  OK
idefics3
  OK
pixtral
  OK
qwen2.5vl_merger
  OK
ultravox
  OK
internvl
  OK
llama4
  OK
qwen2a
  OK
qwen3a
  OK
fish_rt_a
  OK
glma
  OK
higgs_audio
  OK
vibevoice_asr
  OK
qwen2.5o
  OK
voxtral
  OK
voxtral_rt
  OK
meralion
  OK
musicflamingo
  OK
lfm2
  OK
lfm3vl
  OK
d1omni_v
  OK
kimivl
  OK
paddleocr
  OK
lightonocr
  OK
cogvlm
  OK
janus_pro
  OK
dots_ocr
  OK
dots3note_v
  OK
dots3note_a
  OK
deepseekocr
  TODO: REALLOC: warmup reserves the 1024x1024 global view, a fused row of 9 640px tiles (4000x300 input, 640x5760) grows the SAM graph
deepseekocr2
  OK
deepseek4v
  OK
deepseek41v
  OK
lfm2a
  OK
d1omni_a
  OK
lfm3a
  OK
glm4v
  OK
glm5v
  OK
youtuvl
  OK
yasa2
  OK
kimik25
  TODO: REALLOC: kimik25 preprocessor scales with floor(w/ps), then aligns up, 4000x4000 gives one merged row/col more than the warmup (k25 65x65 vs 64x64, k31 47x47 vs 46x46)
kimik31
  TODO: REALLOC: kimik25 preprocessor scales with floor(w/ps), then aligns up, 4000x4000 gives one merged row/col more than the warmup (k25 65x65 vs 64x64, k31 47x47 vs 46x46)
nemotron_v2_vl
  OK
nemotron_omni
  OK
hunyuanvl
  OK
hy_v4_flash
  OK
parakeet
  OK
exaone4_5
  OK
minicpmv4_6
  OK
minicpmv4_7
  OK
minicpm_ocr_1_0
  OK
granite_speech
  OK
nemotron_transcribe
  OK
mimovl
  OK
magevl
  OK
minimax_m3
  OK
granite4_vision
  TODO: REALLOC: warmup reserves one 128x128 tile, the anyres image stacks overview + up to 4 grid tiles in one graph (1.88 MiB vs 0.28 MiB on CPU)
mimo_audio
  TODO: Metal and CUDA vs CPU mismatch: the RVQ argmax flips a few codes of the 30 s and 45 s clips (NMSE ~4.5e-3 on Metal, ~1e-3 on CUDA), the 1 s clip matches
qwen3tts_spkenc
  OK
qwen3tts_gen
  OK
pockettts_spkenc
  OK
pockettts_gen
  OK
moshi
  OK
moshi_gen
  OK
soprano
  OK
kokoro
  OK
tiny_voca
  OK
lfm3a_gen
  OK
drama3_gen
  OK
zonos3_gen
  OK
zonos3_spkenc
  OK
yue2_gen
  OK
voxcpm2_gen
  OK
voxcpm2_spkenc
  OK
reverb_gen
  OK
reverb_spkenc
  OK
minimax_music3_gen
  OK
fish_s2_gen
  OK
fish_s2_spkenc
  TODO: Metal vs CPU: residual VQ codes flip on the 30 s and 45 s clips (NMSE 8.6e-3 and 1.4e-2), the 1 s clip matches; see the fast-math sin TODO in fish-s2-spkenc.cpp
muse-glimmer
  OK
sensenova_u1
  OK
cohere2v
  OK
muse-spark-audio
  OK
chatterbox
  OK
chatterbox_spkenc
  TODO: Metal vs CPU: the s3 tokenizer FSQ values of the 10 s / 15 s clips fall within 3e-5..1e-3 of the rounding boundary (|h| = 0.5), so Metal flips some codes and their t3 rows (NMSE 5e-3 at 30 s, 1.6e-2 at 45 s); 1 s matches
inkling2v
  OK

94 OK, 0 FAIL, 8 TODO, 1 not covered
```

</details>

<a id="rocm-on-37"></a>

## 37. test-opt · PASS

Exercise optimization routines.

```sh
/usr/bin/test-opt
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/rocm-x86_64-on-37.log.gz)

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
Testing 1 devices

Backend 1/1: CPU
  Device description: Intel(R) Core(TM) i5-1038NG7 CPU @ 2.00GHz
  Device memory: 7876 MB (7876 MB free)

  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=1): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=4, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=5, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=6, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=1): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=3, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=3, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=4, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=5, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=6, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_grad(): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=results_initial, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=weights_after_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=results_after_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=weights_after_forward_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=result_after_forward_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=results_initial, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=weights_after_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=results_after_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=weights_after_forward_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=result_after_forward_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=results_initial, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=weights_after_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=results_after_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=weights_after_forward_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=result_after_forward_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_epoch_vs_fit(): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=1, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=1, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=1, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=2, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=2, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=2, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=3, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=3, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=3, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=4, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=4, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=no, epoch=4, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=1, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=1, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=1, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=2, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=2, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=2, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=3, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=3, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=3, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=4, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=4, subtest=results_backward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_idata_split(high_level=yes, epoch=4, subtest=results_forward, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=1, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=1, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=1, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=2, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=2, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=2, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=3, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=3, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=3, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=4, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=4, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=sum, epoch=4, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=1, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=1, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=1, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=2, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=2, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=2, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=3, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=3, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=3, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=4, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=4, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=2, loss_type=mean, epoch=4, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=1, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=1, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=1, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=2, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=2, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=2, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=3, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=3, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=3, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=4, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=4, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=sum, epoch=4, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=1, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=1, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=1, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=2, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=2, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=2, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=3, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=3, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=3, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=4, subtest=grads, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=4, subtest=weights, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_gradient_accumulation(high_level=no, nbatch_physical=1, loss_type=mean, epoch=4, subtest=results, optimizer=adamw): \x1b[1;32mOK\x1b[0m
  test_regression(subtest=weights): \x1b[1;32mOK\x1b[0m
  118/118 tests passed
  Backend CPU adamw: \x1b[1;32mOK\x1b[0m

Backend 1/1: CPU
  Device description: Intel(R) Core(TM) i5-1038NG7 CPU @ 2.00GHz
  Device memory: 7876 MB (7876 MB free)

  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=1): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=1, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=2, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=3, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=4, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=5, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=no, ndata_shard=6, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=1): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=1, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=2): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=2, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=3, ndata_batch=3): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=3, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=4, ndata_batch=4): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=5, ndata_batch=5): \x1b[1;32mOK\x1b[0m
  test_dataset(shuffle=yes, ndata_shard=6, ndata_batch=6): \x1b[1;32mOK\x1b[0m
  test_grad(): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=results_initial, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=weights_after_forward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=results_after_forward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=weights_after_forward_backward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=no, shuffle=no, subtest=result_after_forward_backward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=results_initial, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=weights_after_forward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=results_after_forward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=weights_after_forward_backward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=no, subtest=result_after_forward_backward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=results_initial, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=weights_after_forward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=results_after_forward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=weights_after_forward_backward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_forward_backward(high_level=yes, shuffle=yes, subtest=result_after_forward_backward, optimizer=sgd): \x1b[1;32mOK\x1b[0m
  test_epoch_vs_fit(): \x1b[1;32mOK\x1b[0m
  test_regression(subtest=weights): \x1b[1;32mOK\x1b[0m
  46/46 tests passed
  Backend CPU sgd: \x1b[1;32mOK\x1b[0m

2/2 backend*optimizer passed
\x1b[1;32mOK\x1b[0m
```

</details>

<a id="rocm-on-38"></a>

## 38. test-peg-parser · 217 passed

[Command, output and results](details/rocm-x86_64-on-38.md)

<a id="rocm-on-39"></a>

## 39. test-quant-type-selection · PASS

Select a tensor quantization type.

```sh
/usr/bin/test-quant-type-selection
```

<details>
<summary>Command output · exit 0</summary>

```text
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3-0.6B-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/Qwen3-0.6B-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/GLM-4.6V-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/GLM-4.6V-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Step-3.5-Flash-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/Step-3.5-Flash-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3-Coder-Next-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/Qwen3-Coder-Next-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3-14B-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/Qwen3-14B-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/gpt-oss-120b-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/gpt-oss-120b-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/gemma-3-4b-it-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/gemma-3-4b-it-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/bartowski/Meta-Llama-3.1-70B-Instruct-GGUF (error 14)
gguf_fetch: failed to query HF API for bartowski/Meta-Llama-3.1-70B-Instruct-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/bartowski/deepseek-ai_DeepSeek-V3.1-GGUF (error 14)
gguf_fetch: failed to query HF API for bartowski/deepseek-ai_DeepSeek-V3.1-GGUF (HTTP -1)
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3.6-27B-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/Qwen3.6-27B-GGUF (HTTP -1)
=== Qwen3-0.6B ===
  SKIP  (could not fetch model metadata)

=== GLM-4.6V ===
  SKIP  (could not fetch model metadata)

=== Step-3.5-Flash ===
  SKIP  (could not fetch model metadata)

=== Qwen3-Coder-Next ===
  SKIP  (could not fetch model metadata)

=== Qwen3-14B ===
  SKIP  (could not fetch model metadata)

=== NVIDIA-Nemotron-3-Nano-30B-A3B ===
  SKIP  (could not fetch model metadata)

=== gpt-oss-120b ===
  SKIP  (could not fetch model metadata)

=== gemma-3-4b-it ===
  SKIP  (could not fetch model metadata)

=== Meta-Llama-3.1-70B-Instruct ===
  SKIP  (could not fetch model metadata)

=== DeepSeek-V3.1 ===
  SKIP  (could not fetch model metadata)

=== Qwen3.6-27B ===
  SKIP  (could not fetch model metadata)

0/0 models passed, 11 skipped
```

</details>

<a id="rocm-on-40"></a>

## 40. test-quantize-target · 21 passed

Check quantization targets.

```sh
/usr/bin/test-quantize-target
```

<details>
<summary>Command output · exit 0</summary>

```text
target_bpw
target_bpw (2 assertion(s))                                                     [PASS]
target_size
target_size (2 assertion(s))                                                    [PASS]
state_checkpoint
state_checkpoint (6 assertion(s))                                               [PASS]
excluded_type
excluded_type (9 assertion(s))                                                  [PASS]
unknown_type
unknown_type (6 assertion(s))                                                   [PASS]
zero_candidates
zero_candidates (5 assertion(s))                                                [PASS]
truncated
truncated (5 assertion(s))                                                      [PASS]
missing_dir
missing_dir (4 assertion(s))                                                    [PASS]
unreadable_file
unreadable_file (5 assertion(s))                                                [PASS]
directory_path
directory_path (4 assertion(s))                                                 [PASS]
save_error
save_error (3 assertion(s))                                                     [PASS]
imatrix_swap
imatrix_swap (5 assertion(s))                                                   [PASS]
imatrix_parts
imatrix_parts (9 assertion(s))                                                  [PASS]
imatrix_order
imatrix_order (3 assertion(s))                                                  [PASS]
pruned_layer
pruned_layer (9 assertion(s))                                                   [PASS]
stats_order
stats_order (3 assertion(s))                                                    [PASS]
stats_missing
stats_missing (14 assertion(s))                                                 [PASS]
abort_callback
abort_callback (14 assertion(s))                                                [PASS]
interrupt_first_call
interrupt_first_call (3 assertion(s))                                           [PASS]
signal_handlers
signal_handlers (6 assertion(s))                                                [PASS]
type_flags
type_flags (20 assertion(s))                                                    [PASS]

tests      : 21
assertions : 137
failures   : 0
exceptions : 0
skipped    : 0
```

</details>

| Case | Result |
|---|---|
| `target_bpw (2 assertion(s))` | PASS |
| `target_size (2 assertion(s))` | PASS |
| `state_checkpoint (6 assertion(s))` | PASS |
| `excluded_type (9 assertion(s))` | PASS |
| `unknown_type (6 assertion(s))` | PASS |
| `zero_candidates (5 assertion(s))` | PASS |
| `truncated (5 assertion(s))` | PASS |
| `missing_dir (4 assertion(s))` | PASS |
| `unreadable_file (5 assertion(s))` | PASS |
| `directory_path (4 assertion(s))` | PASS |
| `save_error (3 assertion(s))` | PASS |
| `imatrix_swap (5 assertion(s))` | PASS |
| `imatrix_parts (9 assertion(s))` | PASS |
| `imatrix_order (3 assertion(s))` | PASS |
| `pruned_layer (9 assertion(s))` | PASS |
| `stats_order (3 assertion(s))` | PASS |
| `stats_missing (14 assertion(s))` | PASS |
| `abort_callback (14 assertion(s))` | PASS |
| `interrupt_first_call (3 assertion(s))` | PASS |
| `signal_handlers (6 assertion(s))` | PASS |
| `type_flags (20 assertion(s))` | PASS |

<a id="rocm-on-41"></a>

## 41. test-reasoning-budget · PASS

Apply reasoning limits.

```sh
/usr/bin/test-reasoning-budget
```

<details>
<summary>Command output · exit 0</summary>

```text
    i=0: token=100, finite_count=103, finite_token=102
    i=1: token=50, finite_count=103, finite_token=102
    i=2: token=51, finite_count=103, finite_token=102
    i=3: token=101, finite_count=103, finite_token=102
    i=4: token=52, finite_count=103, finite_token=102
  Test 'natural end before budget exhausted' passed (force_start=18446744073709551615, force_end=18446744073709551615)
    i=0: token=100, finite_count=103, finite_token=102
    i=1: token=50, finite_count=103, finite_token=102
    i=2: token=51, finite_count=103, finite_token=102
    i=3: token=52, finite_count=1, finite_token=102
    i=4: token=53, finite_count=1, finite_token=101
  Test 'budget exhausted forcing' passed (force_start=3, force_end=4)
    i=0: token=100, finite_count=1, finite_token=102
    i=1: token=50, finite_count=1, finite_token=101
    i=2: token=51, finite_count=103, finite_token=102
  Test 'activate immediately budget=0' passed (force_start=0, force_end=1)
    i=0: token=50, finite_count=103, finite_token=102
    i=1: token=51, finite_count=103, finite_token=102
    i=2: token=52, finite_count=103, finite_token=102
    i=3: token=53, finite_count=103, finite_token=102
  Test 'no start/end configured' passed (force_start=18446744073709551615, force_end=18446744073709551615)
    i=0: token=50, finite_count=103, finite_token=102
    i=1: token=51, finite_count=103, finite_token=102
    i=2: token=52, finite_count=1, finite_token=102
    i=3: token=53, finite_count=1, finite_token=101
  Test 'activate immediately with budget' passed (force_start=2, force_end=3)
    i=0: token=100, finite_count=103, finite_token=102
    i=1: token=50, finite_count=103, finite_token=102
    i=2: token=101, finite_count=103, finite_token=102
    i=3: token=100, finite_count=103, finite_token=102
    i=4: token=60, finite_count=103, finite_token=102
    i=5: token=61, finite_count=103, finite_token=102
    i=6: token=62, finite_count=1, finite_token=102
    i=7: token=63, finite_count=1, finite_token=101
  Test 'multi-block re-arms budget after DONE' passed (force_start=6, force_end=7)
    i=0: token=110, finite_count=112, finite_token=111
    i=1: token=111, finite_count=112, finite_token=111
    i=2: token=50, finite_count=112, finite_token=111
    i=3: token=51, finite_count=112, finite_token=111
    i=4: token=52, finite_count=1, finite_token=102
    i=5: token=53, finite_count=1, finite_token=101
  Test 'multiple start sequences' passed (force_start=4, force_end=5)
    i=0: token=100, finite_count=105, finite_token=104
    i=1: token=50, finite_count=105, finite_token=104
    i=2: token=103, finite_count=105, finite_token=104
    i=3: token=104, finite_count=105, finite_token=104
    i=4: token=52, finite_count=105, finite_token=104
  Test 'multiple end sequences' passed (force_start=18446744073709551615, force_end=18446744073709551615)
  Test 'manual force transition' passed
  Test 'matched end sequence' passed
Testing reasoning budget sampler... OK (12 tests passed)
Testing UTF-8 boundary detection... OK
```

</details>

<a id="rocm-on-42"></a>

## 42. test-sampling · PASS

Select tokens from a distribution.

```sh
/usr/bin/test-sampling
```

<details>
<summary>Command output · exit 0</summary>

```text
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:97 (test_temp)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:100 (test_temp)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:97 (test_temp)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:100 (test_temp)
0: 0.000000 (-inf)
1: 0.000000 (-inf)
2: 0.000000 (-inf)
3: 1.000000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:108 (test_temp_ext)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:111 (test_temp_ext)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:108 (test_temp_ext)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:111 (test_temp_ext)
0: 0.000000 (-inf)
1: 0.000000 (-inf)
2: 0.000000 (-inf)
3: 1.000000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:119 (test_top_k)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:122 (test_top_k)
3: 1.000000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:119 (test_top_k)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:122 (test_top_k)
3: 0.444444 (-0.916291)
2: 0.333333 (-1.203973)
1: 0.222222 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:119 (test_top_k)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:122 (test_top_k)
3: 0.400000 (-0.916291)
2: 0.300000 (-1.203973)
1: 0.200000 (-1.609438)
0: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:119 (test_top_k)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:122 (test_top_k)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:130 (test_top_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:133 (test_top_p)
3: 1.000000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:130 (test_top_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:133 (test_top_p)
3: 0.571429 (-0.916291)
2: 0.428571 (-1.203973)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:130 (test_top_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:133 (test_top_p)
3: 0.444444 (-0.916291)
2: 0.333333 (-1.203973)
1: 0.222222 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:130 (test_top_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:133 (test_top_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
1: 0.222222 (-1.609438)
2: 0.333333 (-1.203973)
3: 0.444444 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
1: 0.222222 (-1.609438)
2: 0.333333 (-1.203973)
3: 0.444444 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
2: 0.428571 (-1.203973)
3: 0.571429 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
2: 0.428571 (-1.203973)
3: 0.571429 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
3: 1.000000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
3: 1.000000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:141 (test_min_p)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:144 (test_min_p)
3: 1.000000 (-0.916291)
-
XTC should:
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:152 (test_xtc)
0: 0.400000 (-0.916291)
1: 0.300000 (-1.203973)
2: 0.200000 (-1.609438)
3: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:154 (test_xtc)
3: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:152 (test_xtc)
0: 0.400000 (-0.916291)
1: 0.300000 (-1.203973)
2: 0.200000 (-1.609438)
3: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:154 (test_xtc)
2: 0.200000 (-1.609438)
3: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:152 (test_xtc)
0: 0.400000 (-0.916291)
1: 0.300000 (-1.203973)
2: 0.200000 (-1.609438)
3: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:154 (test_xtc)
1: 0.300000 (-1.203973)
2: 0.200000 (-1.609438)
3: 0.100000 (-2.302585)
-
XTC should not:
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:152 (test_xtc)
0: 0.400000 (-0.916291)
1: 0.300000 (-1.203973)
2: 0.200000 (-1.609438)
3: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:154 (test_xtc)
0: 0.400000 (-0.916291)
1: 0.300000 (-1.203973)
2: 0.200000 (-1.609438)
3: 0.100000 (-2.302585)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:162 (test_typical)
0: 0.970000 (-0.030459)
1: 0.010000 (-4.605170)
2: 0.010000 (-4.605170)
3: 0.010000 (-4.605170)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:164 (test_typical)
0: 0.970000 (-0.030459)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:162 (test_typical)
0: 0.400000 (-0.916291)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:164 (test_typical)
1: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:183 (test_penalties)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:186 (test_penalties)
0: 0.000000 (-80.471893)
1: 0.250000 (-1.609438)
2: 0.250000 (-1.609438)
3: 0.250000 (-1.609438)
4: 0.250000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:183 (test_penalties)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:186 (test_penalties)
0: 0.000000 (-80.471893)
1: 0.000000 (-80.471893)
2: 0.000000 (-80.471893)
3: 0.500000 (-1.609438)
4: 0.500000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:183 (test_penalties)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:186 (test_penalties)
0: 0.000000 (-80.471893)
1: 0.000000 (-80.471893)
2: 0.000000 (-80.471893)
3: 0.500000 (-1.609438)
4: 0.500000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:183 (test_penalties)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:186 (test_penalties)
0: empty DRY sequence breakers list in llama_sampler_init_dry_testing
empty DRY sequence breakers list in llama_sampler_init_dry_testing
empty DRY sequence breakers list in llama_sampler_init_dry_testing
empty DRY sequence breakers list in llama_sampler_init_dry_testing
0.000011 (-11.609438)
1: 0.249997 (-1.609438)
2: 0.249997 (-1.609438)
3: 0.249997 (-1.609438)
4: 0.249997 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:183 (test_penalties)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:186 (test_penalties)
0: 0.000023 (-11.609438)
1: 0.000023 (-11.609438)
2: 0.000023 (-11.609438)
3: 0.499966 (-1.609438)
4: 0.499966 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:183 (test_penalties)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:186 (test_penalties)
0: 0.000000 (-21.609438)
1: 0.000023 (-11.609438)
2: 0.000023 (-11.609438)
3: 0.499977 (-1.609438)
4: 0.499977 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:207 (test_dry)
0: 0.250000 (-1.386294)
1: 0.250000 (-1.386294)
2: 0.250000 (-1.386294)
3: 0.250000 (-1.386294)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:210 (test_dry)
0: 0.250000 (-1.386294)
1: 0.250000 (-1.386294)
2: 0.250000 (-1.386294)
3: 0.250000 (-1.386294)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:207 (test_dry)
0: 0.250000 (-1.386294)
1: 0.250000 (-1.386294)
2: 0.250000 (-1.386294)
3: 0.250000 (-1.386294)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:210 (test_dry)
0: 0.296923 (-1.386294)
1: 0.296923 (-1.386294)
2: 0.109232 (-2.386294)
3: 0.296923 (-1.386294)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:207 (test_dry)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:210 (test_dry)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:207 (test_dry)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:210 (test_dry)
0: 0.241818 (-1.609438)
1: 0.241818 (-1.609438)
2: 0.032727 (-3.609438)
3: 0.241818 (-1.609438)
4: 0.241818 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:207 (test_dry)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:210 (test_dry)
0: 0.200000 (-1.609438)
1: 0.200000 (-1.609438)
2: 0.200000 (-1.609438)
3: 0.200000 (-1.609438)
4: 0.200000 (-1.609438)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:217 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:220 (test_top_n_sigma)
0: 0.000000 (-inf)
1: 0.000000 (-inf)
2: 0.428571 (-1.203973)
3: 0.571429 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:217 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:220 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:217 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:220 (test_top_n_sigma)
0: 0.100000 (-2.302585)
1: 0.200000 (-1.609438)
2: 0.300000 (-1.203973)
3: 0.400000 (-0.916291)
-
Sampler queue   k OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=1.000000
Sampler queue   k OK with n_vocab=10000 top_k=    1 top_p=1.000000 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=0.000000 min_p=1.000000
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=1.000000
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=0.000000
Sampler queue   k OK with n_vocab=10000 top_k=  100 top_p=1.000000 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=0.000300 min_p=1.000000
Sampler queue   p OK with n_vocab=10000 top_k=10000 top_p=0.800000 min_p=1.000000
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=0.999890
Sampler queue   m OK with n_vocab=10000 top_k=10000 top_p=1.000000 min_p=0.100000
Sampler queue  kp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  km OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  pk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  pm OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  mk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue  mp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.999890
Sampler queue  mp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue kpm OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue kmp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue pkm OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue pmk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue mkp OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
Sampler queue mpk OK with n_vocab=10000 top_k=  100 top_p=0.800000 min_p=0.100000
OK
llama_sampler_init_top_k (40)              :  272.406 us/iter
llama_sampler_init_top_p (0.8f, 1)         : 12308.812 us/iter
llama_sampler_init_min_p (0.2f, 1)         : 2573.375 us/iter
llama_sampler_init_typical(0.5f, 1)        : 21678.562 us/iter
llama_sampler_init_xtc (1.0f, 0.1f, 1, 1)  : 10295.531 us/iter
```

</details>

<a id="rocm-on-43"></a>

## 43. test-server-component · 72 passed

Exercise server components.

```sh
/usr/bin/test-server-component
```

<details>
<summary>Command output · exit 0</summary>

```text
server_tokens
  basic
  basic (10 assertion(s))                                                       [PASS]
  pos
  pos (6 assertion(s))                                                          [PASS]
  keep_first
  keep_first (3 assertion(s))                                                   [PASS]
  common_prefix
  common_prefix (7 assertion(s))                                                [PASS]
  serialize
    roundtrip
    roundtrip (2 assertion(s))                                                  [PASS]
    roundtrip empty
    roundtrip empty (1 assertion(s))                                            [PASS]
    legacy plain token list
    legacy plain token list (1 assertion(s))                                    [PASS]
    corrupted
    corrupted (5 assertion(s))                                                  [PASS]
  serialize (9 assertion(s))                                                    [PASS]
  clone
  clone (3 assertion(s))                                                        [PASS]
server_tokens (38 assertion(s))                                                 [PASS]
utf8
  validate_utf8
  validate_utf8 (13 assertion(s))                                               [PASS]
  is_valid_utf8
  is_valid_utf8 (7 assertion(s))                                                [PASS]
utf8 (20 assertion(s))                                                          [PASS]
sse
  oai
  oai (3 assertion(s))                                                          [PASS]
  oai_resp
  oai_resp (2 assertion(s))                                                     [PASS]
  anthropic
  anthropic (2 assertion(s))                                                    [PASS]
sse (7 assertion(s))                                                            [PASS]
json_helpers
  json_is_array_of_numbers
  json_is_array_of_numbers (5 assertion(s))                                     [PASS]
  json_is_array_of_mixed_numbers_strings
  json_is_array_of_mixed_numbers_strings (4 assertion(s))                       [PASS]
  json_is_array_and_contains_numbers
  json_is_array_and_contains_numbers (3 assertion(s))                           [PASS]
  json_get_nested_values
  json_get_nested_values (6 assertion(s))                                       [PASS]
json_helpers (18 assertion(s))                                                  [PASS]
lora_helpers
  parse_lora_request
  parse_lora_request (4 assertion(s))                                           [PASS]
  are_lora_equal
  are_lora_equal (5 assertion(s))                                               [PASS]
  lora_should_clear_cache
  lora_should_clear_cache (3 assertion(s))                                      [PASS]
  lora_get_enabled_ids
  lora_get_enabled_ids (1 assertion(s))                                         [PASS]
lora_helpers (13 assertion(s))                                                  [PASS]
server_prompt_reuse
  recurrent
  recurrent (13 assertion(s))                                                   [PASS]
  swa
  swa (7 assertion(s))                                                          [PASS]
server_prompt_reuse (20 assertion(s))                                           [PASS]
server_pipe
  drain then eof
  drain then eof (5 assertion(s))                                               [PASS]
  broken pipe
  broken pipe (1 assertion(s))                                                  [PASS]
  max_size drops oldest
  max_size drops oldest (3 assertion(s))                                        [PASS]
  queued data wins over should_stop
  queued data wins over should_stop (1 assertion(s))                            [PASS]
  should_stop closes the pipe
  should_stop closes the pipe (2 assertion(s))                                  [PASS]
  should_stop as deadline keeps the pipe open
  should_stop as deadline keeps the pipe open (3 assertion(s))                  [PASS]
  cross thread
  cross thread (2 assertion(s))                                                 [PASS]
server_pipe (17 assertion(s))                                                   [PASS]
servesrv          stop: cancel task, id_task = 0
srv          stop: cancel task, id_task = 2
srv  convert_spee: 'instructions' is not supported for speech and is ignored
r_response_terminate
server_response_terminate (2 assertion(s))                                      [PASS]
decision_escape
  cases
  cases (11 assertion(s))                                                       [PASS]
  same as std::regex
  same as std::regex (1 assertion(s))                                           [PASS]
  long input
  long input (2 assertion(s))                                                   [PASS]
decision_escape (14 assertion(s))                                               [PASS]
rerank_template
rerank_template (14 assertion(s))                                               [PASS]
decision_class_scores
decision_class_scores (27 assertion(s))                                         [PASS]
decision_ocr_jev_validation
decision_ocr_jev_validation (8 assertion(s))                                    [PASS]
decision_media_fields
decision_media_fields (6 assertion(s))                                          [PASS]
decision_depth
  state at the limit
  state at the limit (1 assertion(s))                                           [PASS]
  deep state
  deep state (1 assertion(s))                                                   [PASS]
decision_depth (2 assertion(s))                                                 [PASS]
decision_media_order
decision_media_order (12 assertion(s))                                          [PASS]
glob_match
  patterns
  patterns (11 assertion(s))                                                    [PASS]
  long input
  long input (3 assertion(s))                                                   [PASS]
glob_match (14 assertion(s))                                                    [PASS]
dry_sequence_breakers
dry_sequence_breakers (2 assertion(s))                                          [PASS]
stop_strings
stop_strings (4 assertion(s))                                                   [PASS]
speech_convert
speech_convert (16 assertion(s))                                                [PASS]
anthropic_text_content
  single_text
  single_text (12 assertion(s))                                                 [PASS]
  system_parameter
  system_parameter (1 assertion(s))                                             [PASS]
  multipart_text
  multipart_text (1 assertion(s))                                               [PASS]
  image
  image (2 assertion(s))                                                        [PASS]
  thinking_and_tool_use
  thinking_and_tool_use (5 assertion(s))                                        [PASS]
anthropic_text_content (21 assertion(s))                                        [PASS]
pcm_f32_to_s16
pcm_f32_to_s16 (8 assertion(s))                                                 [PASS]
responses_tool_output_items
responses_tool_output_items (23 assertion(s))                                   [PASS]
responses_truncated_tool
responses_truncated_tool (18 assertion(s))                                      [PASS]
responses_truncated_item_status
  reasoning
  reasoning (8 assertion(s))                                                    [PASS]
  message
  message (8 assertion(s))                                                      [PASS]
  function_call
  function_call (16 assertion(s))                                               [PASS]
responses_truncated_item_status (32 assertion(s))                               [PASS]
responses_time_limit
responses_time_limit (5 assertion(s))                                           [PASS]

tests      : 72
assertions : 361
failures   : 0
exceptions : 0
skipped    : 0
```

</details>

| Case | Result |
|---|---|
| `basic (10 assertion(s))` | PASS |
| `pos (6 assertion(s))` | PASS |
| `keep_first (3 assertion(s))` | PASS |
| `common_prefix (7 assertion(s))` | PASS |
| `roundtrip (2 assertion(s))` | PASS |
| `roundtrip empty (1 assertion(s))` | PASS |
| `legacy plain token list (1 assertion(s))` | PASS |
| `corrupted (5 assertion(s))` | PASS |
| `serialize (9 assertion(s))` | PASS |
| `clone (3 assertion(s))` | PASS |
| `server_tokens (38 assertion(s))` | PASS |
| `validate_utf8 (13 assertion(s))` | PASS |
| `is_valid_utf8 (7 assertion(s))` | PASS |
| `utf8 (20 assertion(s))` | PASS |
| `oai (3 assertion(s))` | PASS |
| `oai_resp (2 assertion(s))` | PASS |
| `anthropic (2 assertion(s))` | PASS |
| `sse (7 assertion(s))` | PASS |
| `json_is_array_of_numbers (5 assertion(s))` | PASS |
| `json_is_array_of_mixed_numbers_strings (4 assertion(s))` | PASS |
| `json_is_array_and_contains_numbers (3 assertion(s))` | PASS |
| `json_get_nested_values (6 assertion(s))` | PASS |
| `json_helpers (18 assertion(s))` | PASS |
| `parse_lora_request (4 assertion(s))` | PASS |
| `are_lora_equal (5 assertion(s))` | PASS |
| `lora_should_clear_cache (3 assertion(s))` | PASS |
| `lora_get_enabled_ids (1 assertion(s))` | PASS |
| `lora_helpers (13 assertion(s))` | PASS |
| `recurrent (13 assertion(s))` | PASS |
| `swa (7 assertion(s))` | PASS |
| `server_prompt_reuse (20 assertion(s))` | PASS |
| `drain then eof (5 assertion(s))` | PASS |
| `broken pipe (1 assertion(s))` | PASS |
| `max_size drops oldest (3 assertion(s))` | PASS |
| `queued data wins over should_stop (1 assertion(s))` | PASS |
| `should_stop closes the pipe (2 assertion(s))` | PASS |
| `should_stop as deadline keeps the pipe open (3 assertion(s))` | PASS |
| `cross thread (2 assertion(s))` | PASS |
| `server_pipe (17 assertion(s))` | PASS |
| `server_response_terminate (2 assertion(s))` | PASS |
| `cases (11 assertion(s))` | PASS |
| `same as std::regex (1 assertion(s))` | PASS |
| `long input (2 assertion(s))` | PASS |
| `decision_escape (14 assertion(s))` | PASS |
| `rerank_template (14 assertion(s))` | PASS |
| `decision_class_scores (27 assertion(s))` | PASS |
| `decision_ocr_jev_validation (8 assertion(s))` | PASS |
| `decision_media_fields (6 assertion(s))` | PASS |
| `state at the limit (1 assertion(s))` | PASS |
| `deep state (1 assertion(s))` | PASS |
| `decision_depth (2 assertion(s))` | PASS |
| `decision_media_order (12 assertion(s))` | PASS |
| `patterns (11 assertion(s))` | PASS |
| `long input (3 assertion(s))` | PASS |
| `glob_match (14 assertion(s))` | PASS |
| `dry_sequence_breakers (2 assertion(s))` | PASS |
| `stop_strings (4 assertion(s))` | PASS |
| `speech_convert (16 assertion(s))` | PASS |
| `single_text (12 assertion(s))` | PASS |
| `system_parameter (1 assertion(s))` | PASS |
| `multipart_text (1 assertion(s))` | PASS |
| `image (2 assertion(s))` | PASS |
| `thinking_and_tool_use (5 assertion(s))` | PASS |
| `anthropic_text_content (21 assertion(s))` | PASS |
| `pcm_f32_to_s16 (8 assertion(s))` | PASS |
| `responses_tool_output_items (23 assertion(s))` | PASS |
| `responses_truncated_tool (18 assertion(s))` | PASS |
| `reasoning (8 assertion(s))` | PASS |
| `message (8 assertion(s))` | PASS |
| `function_call (16 assertion(s))` | PASS |
| `responses_truncated_item_status (32 assertion(s))` | PASS |
| `responses_time_limit (5 assertion(s))` | PASS |

<a id="rocm-on-44"></a>

## 44. test-sleep · PASS

Check sleep timing.

```sh
/usr/bin/test-sleep
```

<details>
<summary>Command output · exit 0</summary>

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
  CPU    f32  ne=1         us=0       n_nodes=1  elapsed=      1 us (>=      0)  alias: OK    data: OK    time: OK
  CPU    f32  ne=4096      us=10000   n_nodes=1  elapsed=  10015 us (>=  10000)  alias: OK    data: OK    time: OK
  CPU    f16  ne=1024      us=10000   n_nodes=1  elapsed=  10015 us (>=  10000)  alias: OK    data: OK    time: OK
  CPU    f32  ne=1048576   us=5000    n_nodes=4  elapsed=  20019 us (>=  20000)  alias: OK    data: OK    time: OK
4 passed, 0 failed, 0 skipped
```

</details>

<a id="rocm-on-45"></a>

## 45. test-speculative-rejection-sampling · PASS

Check rejection sampling with a target model.

```sh
/usr/bin/test-speculative-rejection-sampling -m /tmp/tester/spec-target/llama-dense.gguf
```

<details>
<summary>Command output · exit 0</summary>

```text
Using target model '/tmp/tester/spec-target/llama-dense.gguf'
0.00.049.140 E ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
0.00.096.985 I cmn          init: llama threadpool init, n_threads = 4

Empirical vs target distribution after 5000 trials:
token  13 : target = 0.013037, empirical = 0.014000, diff = 0.000963, tol = 0.009625
token  97 : target = 0.010484, empirical = 0.013200, diff = 0.002716, tol = 0.008643
token  12 : target = 0.010293, empirical = 0.012800, diff = 0.002507, tol = 0.008564
token 111 : target = 0.009565, empirical = 0.009800, diff = 0.000235, tol = 0.008259
token  31 : target = 0.009532, empirical = 0.009200, diff = 0.000332, tol = 0.008245
token  82 : target = 0.009518, empirical = 0.009000, diff = 0.000518, tol = 0.008239
token  37 : target = 0.009457, empirical = 0.010600, diff = 0.001143, tol = 0.008213
token  30 : target = 0.009370, empirical = 0.009800, diff = 0.000430, tol = 0.008175
token  56 : target = 0.009357, empirical = 0.009600, diff = 0.000243, tol = 0.008169
token   1 : target = 0.009340, empirical = 0.008800, diff = 0.000540, tol = 0.008162
token  17 : target = 0.009302, empirical = 0.009200, diff = 0.000102, tol = 0.008146
token  44 : target = 0.009228, empirical = 0.006600, diff = 0.002628, tol = 0.008113
token 110 : target = 0.009212, empirical = 0.010800, diff = 0.001588, tol = 0.008106
token  43 : target = 0.009183, empirical = 0.008800, diff = 0.000383, tol = 0.008094
token  71 : target = 0.009122, empirical = 0.008800, diff = 0.000322, tol = 0.008067
token  53 : target = 0.009062, empirical = 0.009800, diff = 0.000738, tol = 0.008041
token  66 : target = 0.009056, empirical = 0.007600, diff = 0.001456, tol = 0.008038
token 103 : target = 0.009028, empirical = 0.010000, diff = 0.000972, tol = 0.008026
token  35 : target = 0.009022, empirical = 0.008600, diff = 0.000422, tol = 0.008023
token  41 : target = 0.008951, empirical = 0.008600, diff = 0.000351, tol = 0.007992
token   4 : target = 0.008950, empirical = 0.009800, diff = 0.000850, tol = 0.007991
token  84 : target = 0.008911, empirical = 0.011400, diff = 0.002489, tol = 0.007974
token  88 : target = 0.008904, empirical = 0.009400, diff = 0.000496, tol = 0.007971
token  19 : target = 0.008897, empirical = 0.009000, diff = 0.000103, tol = 0.007968
token 121 : target = 0.008893, empirical = 0.007800, diff = 0.001093, tol = 0.007966
token 106 : target = 0.008893, empirical = 0.008800, diff = 0.000093, tol = 0.007966
token  52 : target = 0.008688, empirical = 0.005800, diff = 0.002888, tol = 0.007875
token  46 : target = 0.008687, empirical = 0.009200, diff = 0.000513, tol = 0.007874
token  72 : target = 0.008686, empirical = 0.007800, diff = 0.000886, tol = 0.007874
token  65 : target = 0.008682, empirical = 0.008400, diff = 0.000282, tol = 0.007872
token  14 : target = 0.008662, empirical = 0.008800, diff = 0.000138, tol = 0.007863
token  47 : target = 0.008632, empirical = 0.008600, diff = 0.000032, tol = 0.007850
token  49 : target = 0.008566, empirical = 0.009800, diff = 0.001234, tol = 0.007820
token 127 : target = 0.008515, empirical = 0.007200, diff = 0.001315, tol = 0.007796
token  95 : target = 0.008471, empirical = 0.009000, diff = 0.000529, tol = 0.007777
token  50 : target = 0.008463, empirical = 0.008800, diff = 0.000337, tol = 0.007773
token 120 : target = 0.008400, empirical = 0.008000, diff = 0.000400, tol = 0.007744
token   8 : target = 0.008390, empirical = 0.007800, diff = 0.000590, tol = 0.007739
token  79 : target = 0.008371, empirical = 0.007200, diff = 0.001171, tol = 0.007731
token  76 : target = 0.008317, empirical = 0.006000, diff = 0.002317, tol = 0.007706
token  54 : target = 0.008275, empirical = 0.009000, diff = 0.000725, tol = 0.007687
token 115 : target = 0.008247, empirical = 0.008600, diff = 0.000353, tol = 0.007674
token  58 : target = 0.008241, empirical = 0.007800, diff = 0.000441, tol = 0.007671
token  73 : target = 0.008232, empirical = 0.007400, diff = 0.000832, tol = 0.007667
token  92 : target = 0.008221, empirical = 0.010000, diff = 0.001779, tol = 0.007662
token  98 : target = 0.008216, empirical = 0.008800, diff = 0.000584, tol = 0.007660
token 100 : target = 0.008192, empirical = 0.008200, diff = 0.000008, tol = 0.007648
token 125 : target = 0.008185, empirical = 0.006400, diff = 0.001785, tol = 0.007645
token  55 : target = 0.008159, empirical = 0.009600, diff = 0.001441, tol = 0.007633
token  89 : target = 0.008134, empirical = 0.006600, diff = 0.001534, tol = 0.007622
token  36 : target = 0.008109, empirical = 0.008200, diff = 0.000091, tol = 0.007610
token   2 : target = 0.008080, empirical = 0.008600, diff = 0.000520, tol = 0.007596
token  78 : target = 0.008053, empirical = 0.007800, diff = 0.000253, tol = 0.007584
token  16 : target = 0.008038, empirical = 0.008200, diff = 0.000162, tol = 0.007577
token 101 : target = 0.008026, empirical = 0.008600, diff = 0.000574, tol = 0.007571
token  86 : target = 0.007995, empirical = 0.008000, diff = 0.000005, tol = 0.007557
token  34 : target = 0.007949, empirical = 0.008600, diff = 0.000651, tol = 0.007535
token 107 : target = 0.007939, empirical = 0.006400, diff = 0.001539, tol = 0.007531
token 123 : target = 0.007919, empirical = 0.006000, diff = 0.001919, tol = 0.007521
token  11 : target = 0.007857, empirical = 0.007000, diff = 0.000857, tol = 0.007492
token  57 : target = 0.007845, empirical = 0.007600, diff = 0.000245, tol = 0.007486
token  20 : target = 0.007842, empirical = 0.009000, diff = 0.001158, tol = 0.007484
token  28 : target = 0.007835, empirical = 0.009000, diff = 0.001165, tol = 0.007482
token 124 : target = 0.007790, empirical = 0.008000, diff = 0.000210, tol = 0.007460
token 122 : target = 0.007736, empirical = 0.007000, diff = 0.000736, tol = 0.007434
token  40 : target = 0.007702, empirical = 0.007600, diff = 0.000102, tol = 0.007418
token 119 : target = 0.007699, empirical = 0.007600, diff = 0.000099, tol = 0.007417
token  45 : target = 0.007685, empirical = 0.008800, diff = 0.001115, tol = 0.007410
token 109 : target = 0.007659, empirical = 0.006400, diff = 0.001259, tol = 0.007397
token 105 : target = 0.007600, empirical = 0.007600, diff = 0.000000, tol = 0.007369
token 114 : target = 0.007577, empirical = 0.006000, diff = 0.001577, tol = 0.007358
token  83 : target = 0.007575, empirical = 0.007000, diff = 0.000575, tol = 0.007357
token  60 : target = 0.007568, empirical = 0.007200, diff = 0.000368, tol = 0.007354
token   7 : target = 0.007553, empirical = 0.008600, diff = 0.001047, tol = 0.007346
token  29 : target = 0.007544, empirical = 0.008000, diff = 0.000456, tol = 0.007342
token  85 : target = 0.007525, empirical = 0.006800, diff = 0.000725, tol = 0.007333
token  22 : target = 0.007478, empirical = 0.007000, diff = 0.000478, tol = 0.007310
token  42 : target = 0.007461, empirical = 0.008200, diff = 0.000739, tol = 0.007302
token  74 : target = 0.007434, empirical = 0.008200, diff = 0.000766, tol = 0.007289
token  51 : target = 0.007336, empirical = 0.007400, diff = 0.000064, tol = 0.007241
token  87 : target = 0.007332, empirical = 0.008800, diff = 0.001468, tol = 0.007239
token  94 : target = 0.007243, empirical = 0.007200, diff = 0.000043, tol = 0.007195
token 113 : target = 0.007235, empirical = 0.008000, diff = 0.000765, tol = 0.007191
token  61 : target = 0.007233, empirical = 0.009200, diff = 0.001967, tol = 0.007190
token  90 : target = 0.007232, empirical = 0.006600, diff = 0.000632, tol = 0.007190
token  80 : target = 0.007232, empirical = 0.008400, diff = 0.001168, tol = 0.007190
token  93 : target = 0.007222, empirical = 0.006200, diff = 0.001022, tol = 0.007185
token  99 : target = 0.007165, empirical = 0.008600, diff = 0.001435, tol = 0.007157
token 118 : target = 0.007157, empirical = 0.008000, diff = 0.000843, tol = 0.007153
token   5 : target = 0.007142, empirical = 0.005600, diff = 0.001542, tol = 0.007145
token  25 : target = 0.007122, empirical = 0.006200, diff = 0.000922, tol = 0.007135
token 112 : target = 0.007118, empirical = 0.006400, diff = 0.000718, tol = 0.007134
token  67 : target = 0.007082, empirical = 0.005200, diff = 0.001882, tol = 0.007115
token 116 : target = 0.007073, empirical = 0.005600, diff = 0.001473, tol = 0.007111
token  10 : target = 0.007029, empirical = 0.006800, diff = 0.000229, tol = 0.007089
token  23 : target = 0.007008, empirical = 0.008000, diff = 0.000992, tol = 0.007079
token  96 : target = 0.006982, empirical = 0.008800, diff = 0.001818, tol = 0.007065
token   3 : target = 0.006981, empirical = 0.007000, diff = 0.000019, tol = 0.007065
token  63 : target = 0.006973, empirical = 0.006400, diff = 0.000573, tol = 0.007061
token  33 : target = 0.006970, empirical = 0.010000, diff = 0.003030, tol = 0.007059
token  15 : target = 0.006939, empirical = 0.005600, diff = 0.001339, tol = 0.007044
token  81 : target = 0.006921, empirical = 0.005800, diff = 0.001121, tol = 0.007035
token 102 : target = 0.006920, empirical = 0.008200, diff = 0.001280, tol = 0.007034
token   6 : target = 0.006914, empirical = 0.005800, diff = 0.001114, tol = 0.007031
token  64 : target = 0.006913, empirical = 0.005200, diff = 0.001713, tol = 0.007030
token   9 : target = 0.006848, empirical = 0.006600, diff = 0.000248, tol = 0.006998
token  75 : target = 0.006840, empirical = 0.005200, diff = 0.001640, tol = 0.006994
token  27 : target = 0.006739, empirical = 0.005000, diff = 0.001739, tol = 0.006942
token  70 : target = 0.006724, empirical = 0.008600, diff = 0.001876, tol = 0.006934
token  48 : target = 0.006715, empirical = 0.004600, diff = 0.002115, tol = 0.006930
token  68 : target = 0.006688, empirical = 0.007000, diff = 0.000312, tol = 0.006916
token 108 : target = 0.006617, empirical = 0.008600, diff = 0.001983, tol = 0.006879
token 104 : target = 0.006598, empirical = 0.005800, diff = 0.000798, tol = 0.006869
token  21 : target = 0.006588, empirical = 0.005800, diff = 0.000788, tol = 0.006864
token  24 : target = 0.006570, empirical = 0.007000, diff = 0.000430, tol = 0.006855
token  39 : target = 0.006494, empirical = 0.005200, diff = 0.001294, tol = 0.006816
token  26 : target = 0.006409, empirical = 0.006200, diff = 0.000209, tol = 0.006771
token 126 : target = 0.006355, empirical = 0.006000, diff = 0.000355, tol = 0.006743
token  69 : target = 0.006255, empirical = 0.007200, diff = 0.000945, tol = 0.006690
token  18 : target = 0.006211, empirical = 0.007600, diff = 0.001389, tol = 0.006666
token  59 : target = 0.006032, empirical = 0.005200, diff = 0.000832, tol = 0.006571
token  62 : target = 0.006011, empirical = 0.006600, diff = 0.000589, tol = 0.006559
token  38 : target = 0.005723, empirical = 0.006600, diff = 0.000877, tol = 0.006401
token 117 : target = 0.005717, empirical = 0.006800, diff = 0.001083, tol = 0.006398
token   0 : target = 0.005679, empirical = 0.005200, diff = 0.000479, tol = 0.006376
token  77 : target = 0.005554, empirical = 0.005600, diff = 0.000046, tol = 0.006306
token  32 : target = 0.005477, empirical = 0.007400, diff = 0.001923, tol = 0.006262
token  91 : target = 0.005402, empirical = 0.005600, diff = 0.000198, tol = 0.006220

All tests passed.
```

</details>

<a id="rocm-on-46"></a>

## 46. test-thread-safety · PASS

Exercise concurrent access.

```sh
/usr/bin/test-thread-safety -m /bundle/stories15M-q4_0.gguf -t 2 -ngl 0 -p 'The meaning of life is' -n 128 -c 256 -ub 32 -np 4
```

<details>
<summary>Command output · exit 0</summary>

```text
0.00.043.485 E ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
warning: no usable GPU found, --gpu-layers option will be ignored
warning: one possible reason is that llama.cpp was compiled without GPU support
warning: consult docs/build.md for compilation instructions
0.00.079.986 I system_info: n_threads = 2 (n_threads_batch = 2) / 4 | ROCm : NO_VMM = 1 | FA_QUANTS = q4_0-q4_0,q8_0-q8_0,f16-f16,bf16-bf16,f8_e4m3-f8_e4m3 | CPU : SSE3 = 1 | SSSE3 = 1 | AVX = 1 | AVX2 = 1 | F16C = 1 | FMA = 1 | BMI2 = 1 | AVX512 = 1 | AVX512_VBMI = 1 | AVX512_VNNI = 1 | LLAMAFILE = 1 | OPENMP = 1 | REPACK = 1 | 
0.00.093.464 W load: empty token at index 30143
0.00.094.107 W load: empty token at index 30143
0.00.095.283 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.00.095.322 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.00.095.468 W load: bad special token: 'tokenizer.ggml.seperator_token_id' = 4294967295, using default id -1
0.00.095.470 W load: bad special token: 'tokenizer.ggml.padding_token_id' = 4294967295, using default id -1
0.00.126.350 I Creating context 1/4 for model 1/2
0.00.126.398 I Creating context 2/4 for model 1/2
0.00.126.401 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.126.435 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.126.475 I Creating context 3/4 for model 1/2
0.00.126.588 I Creating context 4/4 for model 2/2
0.00.126.653 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.126.657 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.127.576 I Creating context 4/4 for model 1/2
0.00.127.636 I Creating context 1/4 for model 2/2
0.00.127.637 I Creating context 2/4 for model 2/2
0.00.127.644 I Creating context 3/4 for model 2/2
0.00.127.840 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.128.078 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.129.261 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.00.130.475 W llama_context: n_ctx_seq (256) > n_ctx_train (128) -- possible training context overflow
0.01.573.380 I Model 2/2, Context 3/4: The meaning of life is unknown. It has been a mysterious task and it will not be able to tell you what it is. 
Alice was so sad that she wanted to stop it. But Mum said to Alice, "Let's make it right. We have to follow the task".
Alice didn't want to listen, but eventually she agreed. As they went through the door, Alice saw something strange. It was an old man with a long arm. He was wearing a funny hat.
Alice said, "Mum, why is that man wearing a wizard?". 
Mum

0.01.918.735 I Model 1/2, Context 1/4: The meaning of life is a reminder to the importance of being kind and helpful to others. Every year, everyone in town knew that the reminder was true. 
One day, a little girl named Mary was walking in the park when she saw a small, weak bird. Mary was so sad that she started to cry. Then she remembered the reminder and said, "I hope that this is the thing the remist to be kind."
Mary asked her mom, "Is this true to the reminder?" Her mom smiled and said, "No, sweetheart, that's the same language we used to do. But it'

0.02.051.847 I Model 2/2, Context 4/4: The meaning of life is to be ready. Every day, the sun shines on the world and it will get warm. The sun will be warm and it will stay warm. It will be warm and sunny, okay?
A warm and happy thing is coming soon. All the things that the sun wants to be warm in it are warm too. Every day, the sun shines and the sun is always there. 
One day, a very special day came. It was the sun! The sun shone so brightly in the sun's eyes. The sun was so warm and sunny that everyone was happy. They were all enjo

0.02.172.330 I Model 2/2, Context 2/4: The meaning of life is in order to know. One day, a little girl was walking in the forest and she saw a funny looking animal. She thought it looked funny and wanted to follow it.
The little girl followed the animal all day and it took her a long time. She felt a little bit scared and didn't know what to do.
Finally, she found the animal's home. She was so excited to explore the area that she didn't realize she was leaving the safety of her house.
Suddenly, a big bad wolf appeared and tried to attack her. The little girl was so

0.02.318.410 I Model 1/2, Context 4/4: The meaning of life is a bit different, it is not a nice thing to have done. But the love we share is very important. It brings lots of joy, joy and laughter to everyone around it.
The little girl who lived in the city noticed her friends, and she felt even more curious than before. She had never felt this way before. She was just a little one who didn't know what to do.
But one day, her friends told her they had all been feeling sad, and it felt like something was missing out.
The little girl knew the value of happiness was gone, so she asked her friends what they could

0.02.321.627 I Model 2/2, Context 1/4: The meaning of life is the mystery of what is happening in the world. It's been a regular mystery that the owner has been expecting for years and finally had it.
The answer was right, but it was actually very important. His friends had also come and told him it was part of life and that he should have followed the mystery.
The little boy was so excited by the answer that he didn't want to listen to his friends and he wanted to do things on his own. He wanted to learn the answer and make the world a better place.
He wanted to be able to solve the mystery and make his world a better place.

0.02.329.358 I Model 1/2, Context 2/4: The meaning of life is very important. It is the beginning of a long and wonderful year for a young family. His family was wealthy, but they all loved him very much.
One day, the family decided to organize something special. They wanted to make a special dinner that would be so much fun. They all worked together to prepare the kitchen, and soon it was time for the dinner to arrive.
The family was so excited to eat the food they had made! It smelled delicious! But when they opened the door to their house, they noticed something strange. The dinner was all gone!
The family looked around, but there

0.02.358.305 I Model 1/2, Context 3/4: The meaning of life is the mystery. Nobody knows what it is. But, I'm not sure what it is. What is it?"
His mom came up to him and said, "The mystery is something very special. It must be something very expensive and very expensive."
The little boy thought for a minute and then said, "I'm not sure, but I think it might be worth a lot of money. I'm sure someone must be feeling very sad."
His mom smiled and said, "Well, I think it's time for us to leave soon. I don't want you to get in

0.02.359.536 I All threads finished without errors.
```

</details>

<a id="rocm-on-47"></a>

## 47. test-tiled-mulmat · PASS

Check tiled matrix multiplication.

```sh
/usr/bin/test-tiled-mulmat
```

<details>
<summary>Command output · exit 0</summary>

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
TEST 256x512 * 512x256 (q6_K): PASS (max_err: 0.000034, rms: 0.000006, tolerance: 0.001000)
TEST 256x512 * 512x256 (q5_K): PASS (max_err: 0.000044, rms: 0.000007, tolerance: 0.001000)
TEST 256x512 * 512x256 (q4_K): PASS (max_err: 0.000053, rms: 0.000007, tolerance: 0.001000)
TEST 256x512 * 512x256 (q3_K): PASS (max_err: 0.000031, rms: 0.000003, tolerance: 0.001000)
TEST 256x512 * 512x256 (q2_K): PASS (max_err: 0.000038, rms: 0.000007, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq4_xs): PASS (max_err: 0.000031, rms: 0.000003, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq2_xxs): PASS (max_err: 0.000023, rms: 0.000004, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq2_xs): PASS (max_err: 0.000023, rms: 0.000004, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq2_s): PASS (max_err: 0.000031, rms: 0.000004, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq3_xxs): PASS (max_err: 0.000031, rms: 0.000004, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq3_s): PASS (max_err: 0.000031, rms: 0.000004, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq1_s): PASS (max_err: 0.000031, rms: 0.000004, tolerance: 0.001000)
TEST 256x512 * 512x256 (iq1_m): PASS (max_err: 0.000031, rms: 0.000004, tolerance: 0.001000)
TEST mul_mat_id 256x256x2 * 256x1x64 ids[8,64] (q4_K): PASS (max_err: 0.000038, rms: 0.000005, tolerance: 0.001000)
TEST mul_mat_id 512x300x4 * 512x1x150 ids[2,150] (iq2_xxs): PASS (max_err: 0.000031, rms: 0.000004, tolerance: 0.001000)
```

</details>

<a id="rocm-on-48"></a>

## 48. test-tokenizer-0 · 15 passed

[Command, output and results](details/rocm-x86_64-on-48.md)

<a id="rocm-on-49"></a>

## 49. test-tokenizer-1-bpe · FAIL

Check BPE token round trips.

```sh
/usr/bin/test-tokenizer-1-bpe models/ggml-vocab-gpt-2.gguf
```

<details>
<summary>Command output · exit 2 · escaped or normalized</summary>

[Full output (.gz)](output/rocm-x86_64-on-49.log.gz)

```text
main : reading vocab from: 'models/ggml-vocab-gpt-2.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 16 key-value pairs and 0 tensors from models/ggml-vocab-gpt-2.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = gpt2
llama_model_loader: - kv   1:                               general.name str              = gpt-2
llama_model_loader: - kv   2:                           gpt2.block_count u32              = 12
llama_model_loader: - kv   3:                        gpt2.context_length u32              = 1024
llama_model_loader: - kv   4:                      gpt2.embedding_length u32              = 768
llama_model_loader: - kv   5:                   gpt2.feed_forward_length u32              = 3072
llama_model_loader: - kv   6:                  gpt2.attention.head_count u32              = 12
llama_model_loader: - kv   7:          gpt2.attention.layer_norm_epsilon f32              = 0.000010
llama_model_loader: - kv   8:                          general.file_type u32              = 1
llama_model_loader: - kv   9:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  10:                         tokenizer.ggml.pre str              = gpt-2
llama_model_loader: - kv  11:                      tokenizer.ggml.tokens arr[str,50257]   = ["!", "\"", "#", "$", "%", "&", "'", ...
llama_model_loader: - kv  12:                  tokenizer.ggml.token_type arr[i32,50257]   = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  13:                      tokenizer.ggml.merges arr[str,50000]   = ["Ġ t", "Ġ a", "h e", "i n", "r e",...
llama_model_loader: - kv  14:                tokenizer.ggml.bos_token_id u32              = 50256
llama_model_loader: - kv  15:                tokenizer.ggml.eos_token_id u32              = 50256
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 2
load: 0 unused tokens
load: printing all EOG tokens:
load:   - 50256 ('<|endoftext|>')
load: special tokens cache size = 1
load: token to piece cache size = 0.3060 MB
print_info: arch                  = gpt2
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = BPE
print_info: n_vocab               = 50257
print_info: n_merges              = 50000
print_info: BOS token             = 50256 '<|endoftext|>'
print_info: EOS token             = 50256 '<|endoftext|>'
print_info: EOT token             = 50256 '<|endoftext|>'
print_info: LF token              = 198 'Ċ'
print_info: EOG token             = 50256 '<|endoftext|>'
print_info: max token length      = 256
llama_model_load: vocab only - skipping tensors
llama_context: constructing llama_context
llama_context: n_seq_max             = 1
llama_context: n_ctx                 = 512
llama_context: n_ctx_seq             = 512
llama_context: n_batch               = 512
llama_context: n_ubatch              = 512
llama_context: causal_attn           = 1
llama_context: flash_attn            = auto
llama_context: kv_unified            = false
llama_context: freq_base             = 0.0
llama_context: freq_scale            = 1
llama_context: n_rs_seq              = 0
llama_context: rs_replay             = false
llama_context: n_outputs_max         = 512
llama_context: n_outputs_max_per_seq = 1
llama_context: n_ctx_seq (512) > n_ctx_train (0) -- possible training context overflow
main : error: token 94 detokenizes to '\xa1'(1) but tokenization of this detokenizes to '�'(3)
```

</details>

The GPT-2 vocabulary failed the round trip for token 94.

<a id="rocm-on-50"></a>

## 50. test-tokenizer-1-spm · PASS

Check SentencePiece token round trips.

```sh
/usr/bin/test-tokenizer-1-spm models/ggml-vocab-llama-spm.gguf
```

<details>
<summary>Command output · exit 0</summary>

```text
main : reading vocab from: 'models/ggml-vocab-llama-spm.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 22 key-value pairs and 0 tensors from models/ggml-vocab-llama-spm.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = llama
llama_model_loader: - kv   1:                               general.name str              = llama-spm
llama_model_loader: - kv   2:                          llama.block_count u32              = 32
llama_model_loader: - kv   3:                       llama.context_length u32              = 4096
llama_model_loader: - kv   4:                     llama.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  llama.feed_forward_length u32              = 11008
llama_model_loader: - kv   6:                 llama.attention.head_count u32              = 32
llama_model_loader: - kv   7:              llama.attention.head_count_kv u32              = 32
llama_model_loader: - kv   8:     llama.attention.layer_norm_rms_epsilon f32              = 0.000010
llama_model_loader: - kv   9:                          general.file_type u32              = 1
llama_model_loader: - kv  10:                           llama.vocab_size u32              = 32000
llama_model_loader: - kv  11:                 llama.rope.dimension_count u32              = 128
llama_model_loader: - kv  12:                       tokenizer.ggml.model str              = llama
llama_model_loader: - kv  13:                         tokenizer.ggml.pre str              = default
llama_model_loader: - kv  14:                      tokenizer.ggml.tokens arr[str,32000]   = ["<unk>", "<s>", "</s>", "<0x00>", "<...
llama_model_loader: - kv  15:                      tokenizer.ggml.scores arr[f32,32000]   = [0.000000, 0.000000, 0.000000, 0.0000...
llama_model_loader: - kv  16:                  tokenizer.ggml.token_type arr[i32,32000]   = [2, 3, 3, 6, 6, 6, 6, 6, 6, 6, 6, 6, ...
llama_model_loader: - kv  17:                tokenizer.ggml.bos_token_id u32              = 1
llama_model_loader: - kv  18:                tokenizer.ggml.eos_token_id u32              = 2
llama_model_loader: - kv  19:            tokenizer.ggml.unknown_token_id u32              = 0
llama_model_loader: - kv  20:               tokenizer.ggml.add_bos_token bool             = true
llama_model_loader: - kv  21:               tokenizer.ggml.add_eos_token bool             = false
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 1
load: 0 unused tokens
load: control token:      1 '<s>' is not marked as EOG
load: printing all EOG tokens:
load:   - 2 ('</s>')
load: special tokens cache size = 3
load: token to piece cache size = 0.1684 MB
print_info: arch                  = llama
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = SPM
print_info: n_vocab               = 32000
print_info: n_merges              = 0
print_info: BOS token             = 1 '<s>'
print_info: EOS token             = 2 '</s>'
print_info: UNK token             = 0 '<unk>'
print_info: LF token              = 13 '<0x0A>'
print_info: EOG token             = 2 '</s>'
print_info: max token length      = 48
llama_model_load: vocab only - skipping tensors
llama_context: constructing llama_context
llama_context: n_seq_max             = 1
llama_context: n_ctx                 = 512
llama_context: n_ctx_seq             = 512
llama_context: n_batch               = 512
llama_context: n_ubatch              = 512
llama_context: causal_attn           = 1
llama_context: flash_attn            = auto
llama_context: kv_unified            = false
llama_context: freq_base             = 0.0
llama_context: freq_scale            = 1
llama_context: n_rs_seq              = 0
llama_context: rs_replay             = false
llama_context: n_outputs_max         = 512
llama_context: n_outputs_max_per_seq = 1
llama_context: n_ctx_seq (512) > n_ctx_train (0) -- possible training context overflow
llama_model_loader: loaded meta data with 22 key-value pairs and 0 tensors from models/ggml-vocab-llama-spm.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = llama
llama_model_loader: - kv   1:                               general.name str              = llama-spm
llama_model_loader: - kv   2:                          llama.block_count u32              = 32
llama_model_loader: - kv   3:                       llama.context_length u32              = 4096
llama_model_loader: - kv   4:                     llama.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  llama.feed_forward_length u32              = 11008
llama_model_loader: - kv   6:                 llama.attention.head_count u32              = 32
llama_model_loader: - kv   7:              llama.attention.head_count_kv u32              = 32
llama_model_loader: - kv   8:     llama.attention.layer_norm_rms_epsilon f32              = 0.000010
llama_model_loader: - kv   9:                          general.file_type u32              = 1
llama_model_loader: - kv  10:                           llama.vocab_size u32              = 32000
llama_model_loader: - kv  11:                 llama.rope.dimension_count u32              = 128
llama_model_loader: - kv  12:                       tokenizer.ggml.model str              = llama
llama_model_loader: - kv  13:                         tokenizer.ggml.pre str              = default
llama_model_loader: - kv  14:                      tokenizer.ggml.tokens arr[str,32000]   = ["<unk>", "<s>", "</s>", "<0x00>", "<...
llama_model_loader: - kv  15:                      tokenizer.ggml.scores arr[f32,32000]   = [0.000000, 0.000000, 0.000000, 0.0000...
llama_model_loader: - kv  16:                  tokenizer.ggml.token_type arr[i32,32000]   = [2, 3, 3, 6, 6, 6, 6, 6, 6, 6, 6, 6, ...
llama_model_loader: - kv  17:                tokenizer.ggml.bos_token_id u32              = 1
llama_model_loader: - kv  18:                tokenizer.ggml.eos_token_id u32              = 2
llama_model_loader: - kv  19:            tokenizer.ggml.unknown_token_id u32              = 0
llama_model_loader: - kv  20:               tokenizer.ggml.add_bos_token bool             = true
llama_model_loader: - kv  21:               tokenizer.ggml.add_eos_token bool             = false
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 1
validate_override: Using metadata override (  str) 'tokenizer.ggml.metaspace.prepend_scheme' = first
load: 0 unused tokens
load: control token:      1 '<s>' is not marked as EOG
load: printing all EOG tokens:
load:   - 2 ('</s>')
load: special tokens cache size = 3
load: token to piece cache size = 0.1684 MB
print_info: arch                  = llama
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = SPM
print_info: n_vocab               = 32000
print_info: n_merges              = 0
print_info: BOS token             = 1 '<s>'
print_info: EOS token             = 2 '</s>'
print_info: UNK token             = 0 '<unk>'
print_info: LF token              = 13 '<0x0A>'
print_info: EOG token             = 2 '</s>'
print_info: max token length      = 48
llama_model_load: vocab only - skipping tensors
```

</details>

<a id="rocm-on-51"></a>

## 51. test-unicode · PASS

Exercise Unicode handling.

```sh
/usr/bin/test-unicode
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="x86_64-rocm-off"></a><a id="x86_64-rocm-on"></a>
