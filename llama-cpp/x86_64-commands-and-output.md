# llama-cpp · x86_64 · Record some test commands, actual outputs and results

**Installed tests** · With `-DLLAMA_TESTS_INSTALL=ON`, the CPU and ROCm packages each install 51 test programs in `/usr/bin`. The counts below apply to each flavor separately.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 51 | 1,232 | 1,215 | 13 | 4 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 51 | 1,232 | 1,215 | 13 | 4 |

In each flavor, 46 programs passed and four failed. `test-fusion` could not run without a trusted reference CSV for the device. GPU execution was not verified.

- All four failed cases came from `test-jinja` and `test-mtmd-impl`. They looked for three templates and a JPEG under the build directory.
- Two other programs failed before reporting individual cases. `test-export-graph-ops` found no loaded backend, and `test-tokenizer-1-bpe` failed the round trip for token 94.
- The suite skipped six unimplemented Jinja features and seven checks that required different model or cache capabilities.

The commands below ran from `/tmp/tester` unless a command specifies another directory.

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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-1.log.gz)

```text
test_max_size_too_many_tensors PASSED
test_max_size_tensor_too_large PASSED
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-2.log.gz)

```text
error while handling argument "-m": expected value for argument
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-9.log.gz)

```text
init
  rejects_n_seq_max_too_large
[…]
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
<summary>Command output · exit 0 · excerpt · escaped or normalized · excerpt</summary>

[Full output](output/x86_64-on-11.log.gz)

```text

\x1b[1m\x1b[38;5;126m================================================================================
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-12.log.gz)

```text
diff_split
  calculate_diff_split basic
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-13.log.gz)

```text
native
  content with reasoning (no generation_prompt)
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-14.log.gz)

```text
Built-in chat templates:
  bailing
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-16.log.gz)

```text
0.00.130.142 W llama_model_loader: tensor overrides to CPU are used with mmap enabled - consider using --load-mode none for better performance
FP8 model save: /tmp/llama-fp8-1377061993/fp8.gguf nmse=0.00e+00
[…]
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
<summary>Command output · exit 0 · escaped or normalized · excerpt</summary>

[Full output](output/x86_64-on-19.log.gz)

```text

gguf_init_from_reader: invalid magic characters: 'FUGG', expected 'GGUF'
[…]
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
<summary>Command output · exit 0 · excerpt · excerpt</summary>

[Full output](output/x86_64-on-20.log.gz)

```text
⚫ Testing left factor leading empty suffix. Grammar: root ::= "ab" | "abc" | "abd" | "abe"
root ::= "ab" | "abc" | "abd" | "abe"
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-21.log.gz)

```text
Testing expected failure:
        root ::= "a"{,}"
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-23.log.gz)

```text
any
  empty schema
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-24.log.gz)

```text
#
# JSON schema conversion
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-25.log.gz)

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_kv_cache: layer   0: dev = CPU
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-26.log.gz)

```text
0.00.040.533 I load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
0.00.042.630 I main: using seed 4251887657, stdev 0.100000
[…]
_models: 'inkling2 MoE' -> /tmp/tester/test-models/inkling2-moe.gguf ... (1.38 MB)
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
<summary>Command output · exit 0 · escaped or normalized · excerpt</summary>

[Full output](output/x86_64-on-27.log.gz)

```text
threads: 4
0.00.058.358 W load: empty token at index 30143
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-29.log.gz)

```text
impl: file '/tmp/test-llama-mmap-2041324925793641.bin' opened with direct I/O (alignment: 4096 bytes)
impl: file '/tmp/test-llama-mmap-2041324925793641.bin' opened with direct I/O (alignment: 4096 bytes)
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-34.log.gz)

```text
mtmd_input_chunk_save: out_buf is too small, need 42 bytes, got 1
mtmd_input_chunk_load: read OOB
[…]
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
<summary>Command output · exit 1 · excerpt</summary>

[Full output](output/x86_64-on-35.log.gz)

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
video_open: the video decoder failed to open the video
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-36.log.gz)

```text
mlp
  OK
[…]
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
<summary>Command output · exit 0 · escaped or normalized · excerpt</summary>

[Full output](output/x86_64-on-37.log.gz)

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
Testing 1 devices
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-39.log.gz)

```text
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3-0.6B-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/Qwen3-0.6B-GGUF (HTTP -1)
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-40.log.gz)

```text
target_bpw
target_bpw (2 assertion(s))                                                     [PASS]
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-41.log.gz)

```text
    i=0: token=100, finite_count=103, finite_token=102
    i=1: token=50, finite_count=103, finite_token=102
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-42.log.gz)

```text
/home/abuild/rpmbuild/BUILD/llama-cpp-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:97 (test_temp)
0: 0.100000 (-2.302585)
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-43.log.gz)

```text
server_tokens
  basic
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-45.log.gz)

```text
Using target model '/tmp/tester/test-models/llama-dense.gguf'
0.00.042.932 I cmn          init: llama threadpool init, n_threads = 4
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-46.log.gz)

```text
warning: no usable GPU found, --gpu-layers option will be ignored
warning: one possible reason is that llama.cpp was compiled without GPU support
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-47.log.gz)

```text
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
TEST 256x512 * 512x256 (q6_K): PASS (max_err: 0.000034, rms: 0.000006, tolerance: 0.001000)
[…]
: 0.000004, tolerance: 0.001000)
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
<summary>Command output · exit 2 · escaped or normalized · excerpt</summary>

[Full output](output/x86_64-on-49.log.gz)

```text
main : reading vocab from: 'models/ggml-vocab-gpt-2.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/x86_64-on-50.log.gz)

```text
main : reading vocab from: 'models/ggml-vocab-llama-spm.gguf'
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-1.log.gz)

```text
test_max_size_too_many_tensors PASSED
test_max_size_tensor_too_large PASSED
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-2.log.gz)

```text
error while handling argument "-m": expected value for argument
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-9.log.gz)

```text
init
  rejects_n_seq_max_too_large
[…]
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
<summary>Command output · exit 0 · excerpt · escaped or normalized · excerpt</summary>

[Full output](output/rocm-x86_64-on-11.log.gz)

```text

\x1b[1m\x1b[38;5;126m================================================================================
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-12.log.gz)

```text
diff_split
  calculate_diff_split basic
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-13.log.gz)

```text
native
  content with reasoning (no generation_prompt)
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-14.log.gz)

```text
Built-in chat templates:
  bailing
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-16.log.gz)

```text
0.00.047.421 E ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
0.00.100.580 W llama_model_loader: tensor overrides to CPU are used with mmap enabled - consider using --load-mode no
[…]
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
<summary>Command output · exit 0 · escaped or normalized · excerpt</summary>

[Full output](output/rocm-x86_64-on-19.log.gz)

```text

gguf_init_from_reader: invalid magic characters: 'FUGG', expected 'GGUF'
[…]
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
<summary>Command output · exit 0 · excerpt · excerpt</summary>

[Full output](output/rocm-x86_64-on-20.log.gz)

```text
⚫ Testing left factor leading empty suffix. Grammar: root ::= "ab" | "abc" | "abd" | "abe"
root ::= "ab" | "abc" | "abd" | "abe"
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-21.log.gz)

```text
Testing expected failure:
        root ::= "a"{,}"
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-23.log.gz)

```text
any
  empty schema
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-24.log.gz)

```text
#
# JSON schema conversion
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-25.log.gz)

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-26.log.gz)

```text
0.00.083.000 E ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
0.00.083.022 I load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
[…]
_models: 'inkling2 MoE' -> /tmp/tester/test-models/inkling2-moe.gguf ... (1.38 MB)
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
<summary>Command output · exit 0 · escaped or normalized · excerpt</summary>

[Full output](output/rocm-x86_64-on-27.log.gz)

```text
0.00.052.391 E ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
threads: 4
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-29.log.gz)

```text
impl: file '/tmp/test-llama-mmap-2061376222382505.bin' opened with direct I/O (alignment: 4096 bytes)
impl: file '/tmp/test-llama-mmap-2061376222382505.bin' opened with direct I/O (alignment: 4096 bytes)
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-34.log.gz)

```text
mtmd_input_chunk_save: out_buf is too small, need 42 bytes, got 1
mtmd_input_chunk_load: read OOB
[…]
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
<summary>Command output · exit 1 · excerpt</summary>

[Full output](output/rocm-x86_64-on-35.log.gz)

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-36.log.gz)

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
mlp
[…]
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
<summary>Command output · exit 0 · escaped or normalized · excerpt</summary>

[Full output](output/rocm-x86_64-on-37.log.gz)

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-39.log.gz)

```text
gguf_fetch: HTTP request failed for https://huggingface.co/api/models/ggml-org/Qwen3-0.6B-GGUF (error 14)
gguf_fetch: failed to query HF API for ggml-org/Qwen3-0.6B-GGUF (HTTP -1)
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-40.log.gz)

```text
target_bpw
target_bpw (2 assertion(s))                                                     [PASS]
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-41.log.gz)

```text
    i=0: token=100, finite_count=103, finite_token=102
    i=1: token=50, finite_count=103, finite_token=102
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-42.log.gz)

```text
/home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/test-sampling.cpp:97 (test_temp)
0: 0.100000 (-2.302585)
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-43.log.gz)

```text
server_tokens
  basic
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-45.log.gz)

```text
Using target model '/tmp/tester/spec-target/llama-dense.gguf'
0.00.049.140 E ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-46.log.gz)

```text
0.00.043.485 E ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
warning: no usable GPU found, --gpu-layers option will be ignored
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-47.log.gz)

```text
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
[…]
: 0.000004, tolerance: 0.001000)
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
<summary>Command output · exit 2 · escaped or normalized · excerpt</summary>

[Full output](output/rocm-x86_64-on-49.log.gz)

```text
main : reading vocab from: 'models/ggml-vocab-gpt-2.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
[…]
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
<summary>Command output · exit 0 · excerpt</summary>

[Full output](output/rocm-x86_64-on-50.log.gz)

```text
main : reading vocab from: 'models/ggml-vocab-llama-spm.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
[…]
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
