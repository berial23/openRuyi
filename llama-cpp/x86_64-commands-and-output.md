# llama-cpp 1.2.0 · x86_64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/llama-cpp)

Exercise installed model, tokenizer, sampling and backend test programs.

> **Rebased candidate · OBS revision 4.** These results cover the local candidate `f08063d5ec`. The PR still points to `ee4af27a34`. [Earlier report](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/llama-cpp/README.md)

Test environment · openRuyi Creek container on a Fedora 44 VMware VM. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#x86_64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64/x86_64/llama-cpp/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#x86_64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64-tests-on/x86_64/llama-cpp/_log?nostream=1) | PASS | present | PASS | 51 entries (46 passed, 4 failed, 1 limited) · 1,232 cases (1,215 passed, 4 failed, 13 skipped) |
| [ROCm OFF](#rocm-x86_64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64/x86_64/llama-cpp:rocm/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ROCm ON](#rocm-x86_64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64-tests-on/x86_64/llama-cpp:rocm/_log?nostream=1) | PASS | present | PASS | 51 entries (46 passed, 4 failed, 1 limited) · 1,232 cases (1,215 passed, 4 failed, 13 skipped) |

Graph export reported no loaded backend. Jinja, multimodal and BPE checks failed. Fusion requires a trusted device baseline. ROCm results cover the packaged binaries only. The containers had no GPU access.

<a id="x86_64-off"></a>

## Tests OFF

Build-time checks · 100% tests passed out of 57.

[Build log](evidence/x86_64-off-build.log.gz) · [Run archive](evidence/x86_64-off-run.tar.gz) · [install.log](evidence/x86_64-off-install.log.gz) · [container.log](evidence/x86_64-off-container.log.gz)


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/llama-cpp-1.2.0-1.1.nor.it20261201off.x86_64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' llama-cpp
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
/usr/bin/llama-cli --version
```

</details>

<a id="x86_64-on"></a>

## Tests ON

Build-time checks · 100% tests passed out of 57.

[Build log](evidence/x86_64-on-build.log.gz) · [Run archive](evidence/x86_64-on-run.tar.gz) · [install.log](evidence/x86_64-on-install.log.gz) · [container.log](evidence/x86_64-on-container.log.gz) · [Context run](evidence/extra-llama-args.tar.gz) · [FP8 run](evidence/extra-llama-dense.tar.gz) · [Sampling run](evidence/extra-llama-spec.tar.gz) · [Tokenizer run](evidence/extra-tokenizer-cpu.tar.gz)

The initial vocabulary glob included four unregistered models without reference data. The tokenizer row uses the 15 registered 1.2.0 CTest commands, including the decode option. Both runs are archived.

The context, sampling and FP8 rows use the model-specific runs linked above. The original calls lacked a model. The FP8 check requires floating-point input.

### Installed tests · ON

50 of 51 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>test-alloc</code>](#on-1) | PASS | — | — | Allocate model buffers |
| [<code>test-arg-parser</code>](#on-2) | PASS | — | — | Parse command-line options |
| [<code>test-autorelease</code>](#on-3) | PASS | — | — | Check automatic resource release |
| [<code>test-backend-allreduce</code>](#on-4) | PASS | — | — | Reduce data across backends |
| [<code>test-backend-ops</code>](#on-5) | PASS | — | — | Execute backend operations |
| [<code>test-backend-sampler</code>](#on-6) | PASS | — | — | Sample through the backend |
| [<code>test-backend-sched</code>](#on-7) | PASS | — | — | Schedule backend operations |
| [<code>test-backend-tensor</code>](#on-8) | PASS | — | — | Manipulate backend tensors |
| [<code>test-batch-alloc</code>](#on-9) | PASS | 62 | 62 passed | Allocate batches |
| [<code>test-chat</code>](#on-10) | PASS | — | — | Format chat messages |
| [<code>test-chat-analysis</code>](#on-11) | PASS | — | — | Analyze chat templates |
| [<code>test-chat-auto-parser</code>](#on-12) | PASS | 112 | 112 passed | Parse chat output automatically |
| [<code>test-chat-peg-parser</code>](#on-13) | PASS | 42 | 42 passed | Parse chat output with a grammar |
| [<code>test-chat-template</code>](#on-14) | PASS | — | — | Apply a chat template |
| [<code>test-export-graph-ops</code>](#on-15) | FAIL | — | — | Export model graph operations |
| [<code>test-fp8</code>](#on-16) | PASS | 1 | 1 passed | Check FP8 conversion with floating-point input |
| [<code>test-fusion</code>](#on-17) | BLOCKED | — | — | Compare fused operators with a device baseline |
| [<code>test-gbnf-validator</code>](#on-18) | PASS | — | — | Validate a JSON sample against GBNF |
| [<code>test-gguf</code>](#on-19) | PASS | — | — | Read and write GGUF model data |
| [<code>test-grammar-integration</code>](#on-20) | PASS | — | — | Integrate grammar constraints with generation |
| [<code>test-grammar-parser</code>](#on-21) | PASS | — | — | Parse grammar definitions |
| [<code>test-jinja</code>](#on-22) | FAIL | 571 | 563 passed, 2 failed, 6 skipped | Render and validate Jinja templates |
| [<code>test-json-schema</code>](#on-23) | PASS | 64 | 64 passed | Check JSON Schema handling |
| [<code>test-json-schema-to-grammar</code>](#on-24) | PASS | — | — | Convert schemas to grammars |
| [<code>test-kv-cache</code>](#on-25) | PASS | — | — | Exercise the attention key and value cache |
| [<code>test-llama-archs</code>](#on-26) | PASS | — | — | Generate model fixtures for supported architectures |
| [<code>test-llama-context</code>](#on-27) | PASS | 19 | 12 passed, 7 skipped | Exercise inference contexts |
| [<code>test-llama-grammar</code>](#on-28) | PASS | — | — | Match tokens against a grammar |
| [<code>test-llama-mmap</code>](#on-29) | PASS | 6 | 6 passed | Map model files into memory |
| [<code>test-log</code>](#on-30) | PASS | — | — | Check logging behavior |
| [<code>test-model-load-cancel</code>](#on-31) | PASS | — | — | Cancel model loading |
| [<code>test-model-resolution</code>](#on-32) | PASS | — | — | Resolve model references |
| [<code>test-moe-cache-ops</code>](#on-33) | PASS | — | — | Check expert cache operations |
| [<code>test-mtmd-c-api</code>](#on-34) | PASS | — | — | Use the multimodal C API |
| [<code>test-mtmd-impl</code>](#on-35) | FAIL | 30 | 28 passed, 2 failed | Check image and audio preprocessing |
| [<code>test-mtmd-model</code>](#on-36) | PASS | — | — | Exercise multimodal models |
| [<code>test-opt</code>](#on-37) | PASS | — | — | Exercise optimization routines |
| [<code>test-peg-parser</code>](#on-38) | PASS | 217 | 217 passed | Check grammar parsing |
| [<code>test-quant-type-selection</code>](#on-39) | PASS | — | — | Select a tensor quantization type |
| [<code>test-quantize-target</code>](#on-40) | PASS | 21 | 21 passed | Check quantization targets |
| [<code>test-reasoning-budget</code>](#on-41) | PASS | — | — | Apply reasoning limits |
| [<code>test-sampling</code>](#on-42) | PASS | — | — | Select tokens from a distribution |
| [<code>test-server-component</code>](#on-43) | PASS | 72 | 72 passed | Exercise server components |
| [<code>test-sleep</code>](#on-44) | PASS | — | — | Check sleep timing |
| [<code>test-speculative-rejection-sampling</code>](#on-45) | PASS | — | — | Check rejection sampling with a target model |
| [<code>test-thread-safety</code>](#on-46) | PASS | — | — | Exercise concurrent access |
| [<code>test-tiled-mulmat</code>](#on-47) | PASS | — | — | Check tiled matrix multiplication |
| [<code>test-tokenizer-0</code>](#on-48) | PASS | 15 | 15 passed | Compare tokenization with reference outputs |
| [<code>test-tokenizer-1-bpe</code>](#on-49) | FAIL | — | — | Check BPE token round trips |
| [<code>test-tokenizer-1-spm</code>](#on-50) | PASS | — | — | Check SentencePiece token round trips |
| [<code>test-unicode</code>](#on-51) | PASS | — | — | Exercise Unicode handling |

Cases share the command and process exit shown above them unless listed individually.

<a id="on-1"></a>

### 1. test-alloc

**PASS** · exit 0 · UID 2000 · <code>entry-00000.log</code>

```sh
/usr/bin/test-alloc
```

<a id="on-2"></a>

### 2. test-arg-parser

**PASS** · exit 0 · UID 2000 · <code>entry-00001.log</code>

```sh
/usr/bin/test-arg-parser
```

<a id="on-3"></a>

### 3. test-autorelease

**PASS** · exit 0 · UID 2000 · <code>entry-00002.log</code>

```sh
/usr/bin/test-autorelease
```

<a id="on-4"></a>

### 4. test-backend-allreduce

**PASS** · exit 0 · UID 2000 · <code>entry-00003.log</code>

```sh
/usr/bin/test-backend-allreduce
```

<a id="on-5"></a>

### 5. test-backend-ops

**PASS** · exit 0 · UID 2000 · <code>entry-00004.log</code>

```sh
/usr/bin/test-backend-ops
```

<a id="on-6"></a>

### 6. test-backend-sampler

**PASS** · exit 0 · UID 2000 · <code>entry-00005.log</code>

```sh
/usr/bin/test-backend-sampler
```

<a id="on-7"></a>

### 7. test-backend-sched

**PASS** · exit 0 · UID 2000 · <code>entry-00006.log</code>

```sh
/usr/bin/test-backend-sched
```

<a id="on-8"></a>

### 8. test-backend-tensor

**PASS** · exit 0 · UID 2000 · <code>entry-00007.log</code>

```sh
/usr/bin/test-backend-tensor
```

<a id="on-9"></a>

### 9. test-batch-alloc

**PASS** · exit 0 · 62 unit test results · 62 passed · UID 2000 · <code>entry-00008.log</code>

```sh
/usr/bin/test-batch-alloc
```

Runner totals · 62 tests, 412 assertions, 0 failures, 0 exceptions, 0 skipped.


Case results · [1–62](cases/x86_64-on-9-1.md)

<a id="on-10"></a>

### 10. test-chat

**PASS** · exit 0 · UID 2000 · <code>entry-00009.log</code>

```sh
/usr/bin/test-chat
```

<a id="on-11"></a>

### 11. test-chat-analysis

**PASS** · exit 0 · UID 2000 · <code>entry-00010.log</code>

```sh
/usr/bin/test-chat-analysis
```

<a id="on-12"></a>

### 12. test-chat-auto-parser

**PASS** · exit 0 · 112 unit test results · 112 passed · UID 2000 · <code>entry-00011.log</code>

```sh
/usr/bin/test-chat-auto-parser
```

Runner totals · 112 tests, 527 assertions, 0 failures, 0 exceptions, 0 skipped.


Case results · [1–112](cases/x86_64-on-12-1.md)

<a id="on-13"></a>

### 13. test-chat-peg-parser

**PASS** · exit 0 · 42 unit test results · 42 passed · UID 2000 · <code>entry-00012.log</code>

```sh
/usr/bin/test-chat-peg-parser
```

Runner totals · 42 tests, 215 assertions, 0 failures, 0 exceptions, 0 skipped.


| Case | Result |
|---|---|
| <code>content with reasoning (no generation_prompt) (4 assertion(s))</code> | PASS |
| <code>content without reasoning (no generation_prompt) (4 assertion(s))</code> | PASS |
| <code>content with reasoning_format = none (tags appear in content) (4 assertion(s))</code> | PASS |
| <code>content with reasoning generation_prompt (4 assertion(s))</code> | PASS |
| <code>content with reasoning generation_prompt and reasoning_format = none (4 assertion(s))</code> | PASS |
| <code>content with closed reasoning generation_prompt (empty reasoning discarded) (4 assertion(s))</code> | PASS |
| <code>tools with reasoning generation_prompt (6 assertion(s))</code> | PASS |
| <code>parallel tools with reasoning generation_prompt (12 assertion(s))</code> | PASS |
| <code>response_format with reasoning generation_prompt (4 assertion(s))</code> | PASS |
| <code>native (46 assertion(s))</code> | PASS |
| <code>incremental parsing (39 assertion(s))</code> | PASS |
| <code>qwen3 coder (39 assertion(s))</code> | PASS |
| <code>tool call parsing (6 assertion(s))</code> | PASS |
| <code>incremental parsing (43 assertion(s))</code> | PASS |
| <code>qwen3 non-coder (49 assertion(s))</code> | PASS |
| <code>current_parse</code> | PASS |
| <code>[bench] current_parse_benchmark complete (n=100 avg=100us rate=9912/s)</code> | PASS |
| <code>[bench] current_parse_benchmark incremental (n=20 avg=4109us rate=243/s)</code> | PASS |
| <code>comparison</code> | PASS |
| <code>parse long tool name (4 assertion(s))</code> | PASS |
| <code>incremental parse long tool name (38 assertion(s))</code> | PASS |
| <code>parse short tool name (4 assertion(s))</code> | PASS |
| <code>prefix tool names (46 assertion(s))</code> | PASS |
| <code>basic tag extraction (3 assertion(s))</code> | PASS |
| <code>duplicate tags overwrite (2 assertion(s))</code> | PASS |
| <code>no tags extracted (2 assertion(s))</code> | PASS |
| <code>structured extraction (3 assertion(s))</code> | PASS |
| <code>partial parse (3 assertion(s))</code> | PASS |
| <code>find in the middle (1 assertion(s))</code> | PASS |
| <code>fail find in the middle (1 assertion(s))</code> | PASS |
| <code>find function tag with name (3 assertion(s))</code> | PASS |
| <code>tagged peg parser (18 assertion(s))</code> | PASS |
| <code>accepts every ordering (6 assertion(s))</code> | PASS |
| <code>single element (2 assertion(s))</code> | PASS |
| <code>grammar left-factorizes shared tails (1 assertion(s))</code> | PASS |
| <code>grammar emits one rule per remaining subset (1 assertion(s))</code> | PASS |
| <code>grammar emits no rules for a single element (1 assertion(s))</code> | PASS |
| <code>grammar falls back to the given order when too large (1 assertion(s))</code> | PASS |
| <code>permute (12 assertion(s))</code> | PASS |
| <code>replaced in reasoning and content (3 assertion(s))</code> | PASS |
| <code>partial input keeps trailing incomplete sequence out (2 assertion(s))</code> | PASS |
| <code>invalid utf8 (5 assertion(s))</code> | PASS |

<a id="on-14"></a>

### 14. test-chat-template

**PASS** · exit 0 · UID 2000 · <code>entry-00013.log</code>

```sh
/usr/bin/test-chat-template
```

<a id="on-15"></a>

### 15. test-export-graph-ops

**FAIL** · exit 1 · UID 2000 · <code>entry-00014.log</code>

```sh
/usr/bin/test-export-graph-ops -m /bundle/stories15M-q4_0.gguf -t 2
```

The process reported no loaded backends and failed before graph export.

<a id="on-16"></a>

### 16. test-fp8

**PASS** · exit 0 · 1 model results · 1 passed · UID 2000 · <code>extra-llama-dense/entry-00000.log</code>

```sh
/usr/bin/test-fp8 -m /tmp/tester/test-models/llama-dense.gguf
```


| Case | Result |
|---|---|
| <code>llama-dense.gguf</code> | PASS |

<a id="on-17"></a>

### 17. test-fusion

**BLOCKED** · not run

Installed path · <code>/usr/bin/test-fusion</code>

Fusion regression checking requires a trusted device-specific baseline CSV; generating it from the binary under test cannot establish a regression result.

<a id="on-18"></a>

### 18. test-gbnf-validator

**PASS** · exit 0 · UID 2000 · <code>entry-00017.log</code>

```sh
/usr/bin/test-gbnf-validator grammars/json.gbnf /tmp/tester/grammar-input.json
```

<a id="on-19"></a>

### 19. test-gguf

**PASS** · exit 0 · UID 2000 · <code>entry-00018.log</code>

```sh
/usr/bin/test-gguf
```

<a id="on-20"></a>

### 20. test-grammar-integration

**PASS** · exit 0 · UID 2000 · <code>entry-00019.log</code>

```sh
/usr/bin/test-grammar-integration
```

<a id="on-21"></a>

### 21. test-grammar-parser

**PASS** · exit 0 · UID 2000 · <code>entry-00020.log</code>

```sh
/usr/bin/test-grammar-parser
```

<a id="on-22"></a>

### 22. test-jinja

**FAIL** · exit 1 · 571 unit test results · 563 passed, 2 failed, 6 skipped · UID 2000 · <code>entry-00021.log</code>

```sh
/usr/bin/test-jinja
```

Two TTS cases try to open the ZONOS3 and Music3 templates under the original OBS build directory.

Runner totals · 571 tests, 1751 assertions, 2 failures, 0 exceptions, 6 skipped.


Case results · [1–571 (2 failed)](cases/x86_64-on-22-1.md)

<a id="on-23"></a>

### 23. test-json-schema

**PASS** · exit 0 · 64 unit test results · 64 passed · UID 2000 · <code>entry-00022.log</code>

```sh
/usr/bin/test-json-schema
```

Runner totals · 64 tests, 206 assertions, 0 failures, 0 exceptions, 0 skipped.


Case results · [1–64](cases/x86_64-on-23-1.md)

<a id="on-24"></a>

### 24. test-json-schema-to-grammar

**PASS** · exit 0 · UID 2000 · <code>entry-00023.log</code>

```sh
/usr/bin/test-json-schema-to-grammar
```

<a id="on-25"></a>

### 25. test-kv-cache

**PASS** · exit 0 · UID 2000 · <code>entry-00024.log</code>

```sh
/usr/bin/test-kv-cache
```

<a id="on-26"></a>

### 26. test-llama-archs

**PASS** · exit 0 · <code>generate-upstream-dummy-models.log</code>

```sh
/usr/bin/test-llama-archs -o /tmp/tester/test-models
```

<a id="on-27"></a>

### 27. test-llama-context

**PASS** · exit 0 · 19 context results · 12 passed, 7 skipped · UID 2000 · <code>extra-llama-args/entry-00001.log</code>

```sh
/usr/bin/test-llama-context -m /bundle/stories15M-q4_0.gguf
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>baseline</code> | PASS |
| <code>seq_rm</code> | PASS |
| <code>state_load</code> | PASS |
| <code>cp_h</code> | PASS |
| <code>cp_d</code> | PASS |
| <code>cp_h_s</code> | PASS |
| <code>cp_d_s</code> | PASS |
| <code>rt</code> | PASS |
| <code>ps</code> | PASS |
| <code>rf</code> | PASS |
| <code>rot · no supported quantized KV cache type combination</code> | SKIP |
| <code>frag</code> | PASS |
| <code>noalloc</code> | PASS |
| <code>comp_padding · requires DeepSeek V4 or V4.1</code> | SKIP |
| <code>rollback · not a recurrent model</code> | SKIP |
| <code>rollback_bound · not a recurrent model</code> | SKIP |
| <code>replay · not a recurrent model</code> | SKIP |
| <code>shared · not a recurrent model</code> | SKIP |
| <code>clear · not a recurrent model</code> | SKIP |

<a id="on-28"></a>

### 28. test-llama-grammar

**PASS** · exit 0 · UID 2000 · <code>entry-00027.log</code>

```sh
/usr/bin/test-llama-grammar
```

<a id="on-29"></a>

### 29. test-llama-mmap

**PASS** · exit 0 · 6 unit test results · 6 passed · UID 2000 · <code>entry-00028.log</code>

```sh
/usr/bin/test-llama-mmap
```

Runner totals · 6 tests, 489 assertions, 0 failures, 0 exceptions, 0 skipped.


| Case | Result |
|---|---|
| <code>test_pattern (2 assertion(s))</code> | PASS |
| <code>write_test_file</code> | PASS |
| <code>llama_file.buffered (238 assertion(s))</code> | PASS |
| <code>llama_file.direct (238 assertion(s))</code> | PASS |
| <code>llama_file.direct_fallback (6 assertion(s))</code> | PASS |
| <code>llama_mmap (5 assertion(s))</code> | PASS |

<a id="on-30"></a>

### 30. test-log

**PASS** · exit 0 · UID 2000 · <code>entry-00029.log</code>

```sh
/usr/bin/test-log
```

<a id="on-31"></a>

### 31. test-model-load-cancel

**PASS** · exit 0 · UID 2000 · <code>entry-00030.log</code>

```sh
/usr/bin/test-model-load-cancel
```

<a id="on-32"></a>

### 32. test-model-resolution

**PASS** · exit 0 · UID 2000 · <code>entry-00031.log</code>

```sh
/usr/bin/test-model-resolution
```

<a id="on-33"></a>

### 33. test-moe-cache-ops

**PASS** · exit 0 · UID 2000 · <code>entry-00032.log</code>

```sh
/usr/bin/test-moe-cache-ops
```

<a id="on-34"></a>

### 34. test-mtmd-c-api

**PASS** · exit 0 · UID 2000 · <code>entry-00033.log</code>

```sh
/usr/bin/test-mtmd-c-api
```

<a id="on-35"></a>

### 35. test-mtmd-impl

**FAIL** · exit 1 · 30 unit test results · 28 passed, 2 failed · UID 2000 · <code>entry-00034.log</code>

```sh
/usr/bin/test-mtmd-impl
```

The JPEG and Kokoro cases look for their input files under the original OBS build directory.

Runner totals · 30 tests, 872 assertions, 2 failures, 0 exceptions, 0 skipped.


| Case | Result |
|---|---|
| <code>test_image_preprocessor_longest_edge (8 assertion(s))</code> | PASS |
| <code>test_image_preprocessor_dyn_size (10 assertion(s))</code> | PASS |
| <code>test_image_preprocessor_qwen3vl_video (18 assertion(s))</code> | PASS |
| <code>test_image_preprocessor_lfm3vl_input_max_pixels (8 assertion(s))</code> | PASS |
| <code>test_image_preprocessor_lfm2 (14 assertion(s))</code> | PASS |
| <code>test_image_preprocessor_lfm2_torch_resize (4 assertion(s))</code> | PASS |
| <code>test_image_preprocessor_inkling2v (38 assertion(s))</code> | PASS |
| <code>test_temporal_merge_grouping (24 assertion(s))</code> | PASS |
| <code>test_decoder_pos_minicpmv4_7 (362 assertion(s))</code> | PASS |
| <code>test_video_config (20 assertion(s))</code> | PASS |
| <code>test_video_sequence_qwen3vl (12 assertion(s))</code> | PASS |
| <code>test_video_sequence_lfm3_omni (2 assertion(s))</code> | PASS |
| <code>test_video_sequence_sample_by_index (6 assertion(s))</code> | PASS |
| <code>test_helper_image_formats (66 assertion(s))</code> | PASS |
| <code>test_helper_image_jpeg (1 of 1 assertion(s) failed)</code> | FAIL |
| <code>test_helper_image_malformed (2 assertion(s))</code> | PASS |
| <code>test_audio_resample_sinc (16 assertion(s))</code> | PASS |
| <code>test_audio_preprocessor_whisper_chunks (72 assertion(s))</code> | PASS |
| <code>test_audio_preprocessor_qwen3a_tail (30 assertion(s))</code> | PASS |
| <code>test_audio_embd_pad_rows (7 assertion(s))</code> | PASS |
| <code>test_audio_preprocessor_conformer (18 assertion(s))</code> | PASS |
| <code>test_audio_preprocessor_threads (6 assertion(s))</code> | PASS |
| <code>test_audio_log_mel_precision (2 assertion(s))</code> | PASS |
| <code>test_audio_log_mel_blocks (3 assertion(s))</code> | PASS |
| <code>test_audio_fft (36 assertion(s))</code> | PASS |
| <code>test_helper_resampler (19 assertion(s))</code> | PASS |
| <code>test_kokoro_tts_template (1 of 1 assertion(s) failed)</code> | FAIL |
| <code>test_fish_dac_chunks (55 assertion(s))</code> | PASS |
| <code>test_kokoro_istft (2 assertion(s))</code> | PASS |
| <code>test_qwen3a_tokens_for_frames (10 assertion(s))</code> | PASS |

<a id="on-36"></a>

### 36. test-mtmd-model

**PASS** · exit 0 · UID 2000 · <code>entry-00035.log</code>

```sh
/usr/bin/test-mtmd-model
```

<a id="on-37"></a>

### 37. test-opt

**PASS** · exit 0 · UID 2000 · <code>entry-00036.log</code>

```sh
/usr/bin/test-opt
```

<a id="on-38"></a>

### 38. test-peg-parser

**PASS** · exit 0 · 217 unit test results · 217 passed · UID 2000 · <code>entry-00037.log</code>

```sh
/usr/bin/test-peg-parser
```

Runner totals · 217 tests, 284 assertions, 0 failures, 0 exceptions, 0 skipped.


Case results · [1–217](cases/x86_64-on-38-1.md)

<a id="on-39"></a>

### 39. test-quant-type-selection

**PASS** · exit 0 · UID 2000 · <code>entry-00038.log</code>

```sh
/usr/bin/test-quant-type-selection
```

<a id="on-40"></a>

### 40. test-quantize-target

**PASS** · exit 0 · 21 unit test results · 21 passed · UID 2000 · <code>entry-00039.log</code>

```sh
/usr/bin/test-quantize-target
```

Runner totals · 21 tests, 137 assertions, 0 failures, 0 exceptions, 0 skipped.


| Case | Result |
|---|---|
| <code>target_bpw (2 assertion(s))</code> | PASS |
| <code>target_size (2 assertion(s))</code> | PASS |
| <code>state_checkpoint (6 assertion(s))</code> | PASS |
| <code>excluded_type (9 assertion(s))</code> | PASS |
| <code>unknown_type (6 assertion(s))</code> | PASS |
| <code>zero_candidates (5 assertion(s))</code> | PASS |
| <code>truncated (5 assertion(s))</code> | PASS |
| <code>missing_dir (4 assertion(s))</code> | PASS |
| <code>unreadable_file (5 assertion(s))</code> | PASS |
| <code>directory_path (4 assertion(s))</code> | PASS |
| <code>save_error (3 assertion(s))</code> | PASS |
| <code>imatrix_swap (5 assertion(s))</code> | PASS |
| <code>imatrix_parts (9 assertion(s))</code> | PASS |
| <code>imatrix_order (3 assertion(s))</code> | PASS |
| <code>pruned_layer (9 assertion(s))</code> | PASS |
| <code>stats_order (3 assertion(s))</code> | PASS |
| <code>stats_missing (14 assertion(s))</code> | PASS |
| <code>abort_callback (14 assertion(s))</code> | PASS |
| <code>interrupt_first_call (3 assertion(s))</code> | PASS |
| <code>signal_handlers (6 assertion(s))</code> | PASS |
| <code>type_flags (20 assertion(s))</code> | PASS |

<a id="on-41"></a>

### 41. test-reasoning-budget

**PASS** · exit 0 · UID 2000 · <code>entry-00040.log</code>

```sh
/usr/bin/test-reasoning-budget
```

<a id="on-42"></a>

### 42. test-sampling

**PASS** · exit 0 · UID 2000 · <code>entry-00041.log</code>

```sh
/usr/bin/test-sampling
```

<a id="on-43"></a>

### 43. test-server-component

**PASS** · exit 0 · 72 unit test results · 72 passed · UID 2000 · <code>entry-00042.log</code>

```sh
/usr/bin/test-server-component
```

Runner totals · 72 tests, 361 assertions, 0 failures, 0 exceptions, 0 skipped.


Case results · [1–72](cases/x86_64-on-43-1.md)

<a id="on-44"></a>

### 44. test-sleep

**PASS** · exit 0 · UID 2000 · <code>entry-00043.log</code>

```sh
/usr/bin/test-sleep
```

<a id="on-45"></a>

### 45. test-speculative-rejection-sampling

**PASS** · exit 0 · UID 2000 · <code>extra-llama-spec/entry-00000.log</code>

```sh
/usr/bin/test-speculative-rejection-sampling -m /tmp/tester/test-models/llama-dense.gguf
```

<a id="on-46"></a>

### 46. test-thread-safety

**PASS** · exit 0 · UID 2000 · <code>entry-00045.log</code>

```sh
/usr/bin/test-thread-safety -m /bundle/stories15M-q4_0.gguf -t 2 -ngl 0 -p 'The meaning of life is' -n 128 -c 256 -ub 32 -np 4
```

<a id="on-47"></a>

### 47. test-tiled-mulmat

**PASS** · exit 0 · UID 2000 · <code>entry-00046.log</code>

```sh
/usr/bin/test-tiled-mulmat
```

<a id="on-48"></a>

### 48. test-tokenizer-0

**PASS** · exit 0 · 15 vocabulary results · 15 passed · UID 2000 · <code>extra-tokenizer-cpu/entry-00000.log</code>

<details>
<summary>Wrapper invocation</summary>

```sh
python3 -c 'import json,subprocess,sys,pathlib
rows=[]
for args in json.loads(sys.argv[1]):
 command=['"'"'/usr/bin/test-tokenizer-0'"'"',*args]
 print('"'"'COMMAND'"'"',json.dumps(command),flush=True)
 child=subprocess.run(command)
 row={'"'"'command'"'"':command,'"'"'exit_code'"'"':child.returncode}
 rows.append(row)
 print('"'"'RESULT'"'"',json.dumps(row),flush=True)
pathlib.Path('"'"'/tmp/tester/tokenizer-case-results.json'"'"').write_text(json.dumps(rows,indent=2)+'"'"'\n'"'"')
sys.exit(0 if all(r['"'"'exit_code'"'"']==0 for r in rows) else 1)
' '[["models/ggml-vocab-bert-bge.gguf"], ["models/ggml-vocab-command-r.gguf"], ["models/ggml-vocab-deepseek-coder.gguf"], ["models/ggml-vocab-deepseek-llm.gguf"], ["models/ggml-vocab-falcon.gguf"], ["models/ggml-vocab-gemma-4.gguf", "--check-decode"], ["models/ggml-vocab-gpt-2.gguf"], ["models/ggml-vocab-llama-bpe.gguf"], ["models/ggml-vocab-llama-spm.gguf"], ["models/ggml-vocab-mpt.gguf"], ["models/ggml-vocab-phi-3.gguf"], ["models/ggml-vocab-qwen2.gguf"], ["models/ggml-vocab-qwen35.gguf"], ["models/ggml-vocab-refact.gguf"], ["models/ggml-vocab-starcoder.gguf"]]'
```

</details>

Each CTest vocabulary checks encoding against its reference output. Gemma 4 also checks decoding.


| Case | Result | Command | Exit |
|---|---|---|---|
| <code>models/ggml-vocab-bert-bge.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-bert-bge.gguf</code> | 0 |
| <code>models/ggml-vocab-command-r.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-command-r.gguf</code> | 0 |
| <code>models/ggml-vocab-deepseek-coder.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-deepseek-coder.gguf</code> | 0 |
| <code>models/ggml-vocab-deepseek-llm.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-deepseek-llm.gguf</code> | 0 |
| <code>models/ggml-vocab-falcon.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-falcon.gguf</code> | 0 |
| <code>models/ggml-vocab-gemma-4.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-gemma-4.gguf --check-decode</code> | 0 |
| <code>models/ggml-vocab-gpt-2.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-gpt-2.gguf</code> | 0 |
| <code>models/ggml-vocab-llama-bpe.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-llama-bpe.gguf</code> | 0 |
| <code>models/ggml-vocab-llama-spm.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-llama-spm.gguf</code> | 0 |
| <code>models/ggml-vocab-mpt.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-mpt.gguf</code> | 0 |
| <code>models/ggml-vocab-phi-3.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-phi-3.gguf</code> | 0 |
| <code>models/ggml-vocab-qwen2.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-qwen2.gguf</code> | 0 |
| <code>models/ggml-vocab-qwen35.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-qwen35.gguf</code> | 0 |
| <code>models/ggml-vocab-refact.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-refact.gguf</code> | 0 |
| <code>models/ggml-vocab-starcoder.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-starcoder.gguf</code> | 0 |

<a id="on-49"></a>

### 49. test-tokenizer-1-bpe

**FAIL** · exit 2 · UID 2000 · <code>entry-00048.log</code>

```sh
/usr/bin/test-tokenizer-1-bpe models/ggml-vocab-gpt-2.gguf
```

The GPT-2 vocabulary failed the round trip for token 94.

<a id="on-50"></a>

### 50. test-tokenizer-1-spm

**PASS** · exit 0 · UID 2000 · <code>entry-00049.log</code>

```sh
/usr/bin/test-tokenizer-1-spm models/ggml-vocab-llama-spm.gguf
```

<a id="on-51"></a>

### 51. test-unicode

**PASS** · exit 0 · UID 2000 · <code>entry-00050.log</code>

```sh
/usr/bin/test-unicode
```


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/llama-cpp-1.2.0-1.1.nor.it20261201on.x86_64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' llama-cpp
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V llama-cpp
```

**smoke-0** · exit 0

```sh
/usr/bin/llama-cli --version
```

</details>

<a id="rocm-x86_64-off"></a>

## Tests ROCm OFF

Build-time checks · 100% tests passed out of 56.

[Build log](evidence/rocm-x86_64-off-build.log.gz) · [Run archive](evidence/rocm-x86_64-off-run.tar.gz) · [install.log](evidence/rocm-x86_64-off-install.log.gz) · [container.log](evidence/rocm-x86_64-off-container.log.gz)


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/llama-cpp-rocm-1.2.0-1.1.nor.it20261201off.x86_64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' llama-cpp-rocm
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
/usr/bin/llama-cli --version
```

</details>

<a id="rocm-x86_64-on"></a>

## Tests ROCm ON

Build-time checks · 100% tests passed out of 56.

[Build log](evidence/rocm-x86_64-on-build.log.gz) · [Run archive](evidence/rocm-x86_64-on-run.tar.gz) · [install.log](evidence/rocm-x86_64-on-install.log.gz) · [container.log](evidence/rocm-x86_64-on-container.log.gz) · [Tokenizer run](evidence/extra-tokenizer-rocm.tar.gz)

The initial vocabulary glob included four unregistered models without reference data. The tokenizer row uses the 15 registered 1.2.0 CTest commands, including the decode option. Both runs are archived.

### ROCm Installed tests · ON

50 of 51 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>test-alloc</code>](#rocm-on-1) | PASS | — | — | Allocate model buffers |
| [<code>test-arg-parser</code>](#rocm-on-2) | PASS | — | — | Parse command-line options |
| [<code>test-autorelease</code>](#rocm-on-3) | PASS | — | — | Check automatic resource release |
| [<code>test-backend-allreduce</code>](#rocm-on-4) | PASS | — | — | Reduce data across backends |
| [<code>test-backend-ops</code>](#rocm-on-5) | PASS | — | — | Execute backend operations |
| [<code>test-backend-sampler</code>](#rocm-on-6) | PASS | — | — | Sample through the backend |
| [<code>test-backend-sched</code>](#rocm-on-7) | PASS | — | — | Schedule backend operations |
| [<code>test-backend-tensor</code>](#rocm-on-8) | PASS | — | — | Manipulate backend tensors |
| [<code>test-batch-alloc</code>](#rocm-on-9) | PASS | 62 | 62 passed | Allocate batches |
| [<code>test-chat</code>](#rocm-on-10) | PASS | — | — | Format chat messages |
| [<code>test-chat-analysis</code>](#rocm-on-11) | PASS | — | — | Analyze chat templates |
| [<code>test-chat-auto-parser</code>](#rocm-on-12) | PASS | 112 | 112 passed | Parse chat output automatically |
| [<code>test-chat-peg-parser</code>](#rocm-on-13) | PASS | 42 | 42 passed | Parse chat output with a grammar |
| [<code>test-chat-template</code>](#rocm-on-14) | PASS | — | — | Apply a chat template |
| [<code>test-export-graph-ops</code>](#rocm-on-15) | FAIL | — | — | Export model graph operations |
| [<code>test-fp8</code>](#rocm-on-16) | PASS | 1 | 1 passed | Check FP8 conversion with floating-point input |
| [<code>test-fusion</code>](#rocm-on-17) | BLOCKED | — | — | Compare fused operators with a device baseline |
| [<code>test-gbnf-validator</code>](#rocm-on-18) | PASS | — | — | Validate a JSON sample against GBNF |
| [<code>test-gguf</code>](#rocm-on-19) | PASS | — | — | Read and write GGUF model data |
| [<code>test-grammar-integration</code>](#rocm-on-20) | PASS | — | — | Integrate grammar constraints with generation |
| [<code>test-grammar-parser</code>](#rocm-on-21) | PASS | — | — | Parse grammar definitions |
| [<code>test-jinja</code>](#rocm-on-22) | FAIL | 571 | 563 passed, 2 failed, 6 skipped | Render and validate Jinja templates |
| [<code>test-json-schema</code>](#rocm-on-23) | PASS | 64 | 64 passed | Check JSON Schema handling |
| [<code>test-json-schema-to-grammar</code>](#rocm-on-24) | PASS | — | — | Convert schemas to grammars |
| [<code>test-kv-cache</code>](#rocm-on-25) | PASS | — | — | Exercise the attention key and value cache |
| [<code>test-llama-archs</code>](#rocm-on-26) | PASS | — | — | Generate model fixtures for supported architectures |
| [<code>test-llama-context</code>](#rocm-on-27) | PASS | 19 | 12 passed, 7 skipped | Exercise inference contexts |
| [<code>test-llama-grammar</code>](#rocm-on-28) | PASS | — | — | Match tokens against a grammar |
| [<code>test-llama-mmap</code>](#rocm-on-29) | PASS | 6 | 6 passed | Map model files into memory |
| [<code>test-log</code>](#rocm-on-30) | PASS | — | — | Check logging behavior |
| [<code>test-model-load-cancel</code>](#rocm-on-31) | PASS | — | — | Cancel model loading |
| [<code>test-model-resolution</code>](#rocm-on-32) | PASS | — | — | Resolve model references |
| [<code>test-moe-cache-ops</code>](#rocm-on-33) | PASS | — | — | Check expert cache operations |
| [<code>test-mtmd-c-api</code>](#rocm-on-34) | PASS | — | — | Use the multimodal C API |
| [<code>test-mtmd-impl</code>](#rocm-on-35) | FAIL | 30 | 28 passed, 2 failed | Check image and audio preprocessing |
| [<code>test-mtmd-model</code>](#rocm-on-36) | PASS | — | — | Exercise multimodal models |
| [<code>test-opt</code>](#rocm-on-37) | PASS | — | — | Exercise optimization routines |
| [<code>test-peg-parser</code>](#rocm-on-38) | PASS | 217 | 217 passed | Check grammar parsing |
| [<code>test-quant-type-selection</code>](#rocm-on-39) | PASS | — | — | Select a tensor quantization type |
| [<code>test-quantize-target</code>](#rocm-on-40) | PASS | 21 | 21 passed | Check quantization targets |
| [<code>test-reasoning-budget</code>](#rocm-on-41) | PASS | — | — | Apply reasoning limits |
| [<code>test-sampling</code>](#rocm-on-42) | PASS | — | — | Select tokens from a distribution |
| [<code>test-server-component</code>](#rocm-on-43) | PASS | 72 | 72 passed | Exercise server components |
| [<code>test-sleep</code>](#rocm-on-44) | PASS | — | — | Check sleep timing |
| [<code>test-speculative-rejection-sampling</code>](#rocm-on-45) | PASS | — | — | Check rejection sampling with a target model |
| [<code>test-thread-safety</code>](#rocm-on-46) | PASS | — | — | Exercise concurrent access |
| [<code>test-tiled-mulmat</code>](#rocm-on-47) | PASS | — | — | Check tiled matrix multiplication |
| [<code>test-tokenizer-0</code>](#rocm-on-48) | PASS | 15 | 15 passed | Compare tokenization with reference outputs |
| [<code>test-tokenizer-1-bpe</code>](#rocm-on-49) | FAIL | — | — | Check BPE token round trips |
| [<code>test-tokenizer-1-spm</code>](#rocm-on-50) | PASS | — | — | Check SentencePiece token round trips |
| [<code>test-unicode</code>](#rocm-on-51) | PASS | — | — | Exercise Unicode handling |

Cases share the command and process exit shown above them unless listed individually.

<a id="rocm-on-1"></a>

### 1. test-alloc

**PASS** · exit 0 · UID 2000 · <code>entry-00000.log</code>

```sh
/usr/bin/test-alloc
```

<a id="rocm-on-2"></a>

### 2. test-arg-parser

**PASS** · exit 0 · UID 2000 · <code>entry-00001.log</code>

```sh
/usr/bin/test-arg-parser
```

<a id="rocm-on-3"></a>

### 3. test-autorelease

**PASS** · exit 0 · UID 2000 · <code>entry-00002.log</code>

```sh
/usr/bin/test-autorelease
```

<a id="rocm-on-4"></a>

### 4. test-backend-allreduce

**PASS** · exit 0 · UID 2000 · <code>entry-00003.log</code>

```sh
/usr/bin/test-backend-allreduce
```

<a id="rocm-on-5"></a>

### 5. test-backend-ops

**PASS** · exit 0 · UID 2000 · <code>entry-00004.log</code>

```sh
/usr/bin/test-backend-ops
```

<a id="rocm-on-6"></a>

### 6. test-backend-sampler

**PASS** · exit 0 · UID 2000 · <code>entry-00005.log</code>

```sh
/usr/bin/test-backend-sampler
```

<a id="rocm-on-7"></a>

### 7. test-backend-sched

**PASS** · exit 0 · UID 2000 · <code>entry-00006.log</code>

```sh
/usr/bin/test-backend-sched
```

<a id="rocm-on-8"></a>

### 8. test-backend-tensor

**PASS** · exit 0 · UID 2000 · <code>entry-00007.log</code>

```sh
/usr/bin/test-backend-tensor
```

<a id="rocm-on-9"></a>

### 9. test-batch-alloc

**PASS** · exit 0 · 62 unit test results · 62 passed · UID 2000 · <code>entry-00008.log</code>

```sh
/usr/bin/test-batch-alloc
```

Runner totals · 62 tests, 412 assertions, 0 failures, 0 exceptions, 0 skipped.


Case results · [1–62](cases/x86_64-rocm-on-9-1.md)

<a id="rocm-on-10"></a>

### 10. test-chat

**PASS** · exit 0 · UID 2000 · <code>entry-00009.log</code>

```sh
/usr/bin/test-chat
```

<a id="rocm-on-11"></a>

### 11. test-chat-analysis

**PASS** · exit 0 · UID 2000 · <code>entry-00010.log</code>

```sh
/usr/bin/test-chat-analysis
```

<a id="rocm-on-12"></a>

### 12. test-chat-auto-parser

**PASS** · exit 0 · 112 unit test results · 112 passed · UID 2000 · <code>entry-00011.log</code>

```sh
/usr/bin/test-chat-auto-parser
```

Runner totals · 112 tests, 527 assertions, 0 failures, 0 exceptions, 0 skipped.


Case results · [1–112](cases/x86_64-rocm-on-12-1.md)

<a id="rocm-on-13"></a>

### 13. test-chat-peg-parser

**PASS** · exit 0 · 42 unit test results · 42 passed · UID 2000 · <code>entry-00012.log</code>

```sh
/usr/bin/test-chat-peg-parser
```

Runner totals · 42 tests, 215 assertions, 0 failures, 0 exceptions, 0 skipped.


| Case | Result |
|---|---|
| <code>content with reasoning (no generation_prompt) (4 assertion(s))</code> | PASS |
| <code>content without reasoning (no generation_prompt) (4 assertion(s))</code> | PASS |
| <code>content with reasoning_format = none (tags appear in content) (4 assertion(s))</code> | PASS |
| <code>content with reasoning generation_prompt (4 assertion(s))</code> | PASS |
| <code>content with reasoning generation_prompt and reasoning_format = none (4 assertion(s))</code> | PASS |
| <code>content with closed reasoning generation_prompt (empty reasoning discarded) (4 assertion(s))</code> | PASS |
| <code>tools with reasoning generation_prompt (6 assertion(s))</code> | PASS |
| <code>parallel tools with reasoning generation_prompt (12 assertion(s))</code> | PASS |
| <code>response_format with reasoning generation_prompt (4 assertion(s))</code> | PASS |
| <code>native (46 assertion(s))</code> | PASS |
| <code>incremental parsing (39 assertion(s))</code> | PASS |
| <code>qwen3 coder (39 assertion(s))</code> | PASS |
| <code>tool call parsing (6 assertion(s))</code> | PASS |
| <code>incremental parsing (43 assertion(s))</code> | PASS |
| <code>qwen3 non-coder (49 assertion(s))</code> | PASS |
| <code>current_parse</code> | PASS |
| <code>[bench] current_parse_benchmark complete (n=100 avg=29us rate=34411/s)</code> | PASS |
| <code>[bench] current_parse_benchmark incremental (n=20 avg=2317us rate=431/s)</code> | PASS |
| <code>comparison</code> | PASS |
| <code>parse long tool name (4 assertion(s))</code> | PASS |
| <code>incremental parse long tool name (38 assertion(s))</code> | PASS |
| <code>parse short tool name (4 assertion(s))</code> | PASS |
| <code>prefix tool names (46 assertion(s))</code> | PASS |
| <code>basic tag extraction (3 assertion(s))</code> | PASS |
| <code>duplicate tags overwrite (2 assertion(s))</code> | PASS |
| <code>no tags extracted (2 assertion(s))</code> | PASS |
| <code>structured extraction (3 assertion(s))</code> | PASS |
| <code>partial parse (3 assertion(s))</code> | PASS |
| <code>find in the middle (1 assertion(s))</code> | PASS |
| <code>fail find in the middle (1 assertion(s))</code> | PASS |
| <code>find function tag with name (3 assertion(s))</code> | PASS |
| <code>tagged peg parser (18 assertion(s))</code> | PASS |
| <code>accepts every ordering (6 assertion(s))</code> | PASS |
| <code>single element (2 assertion(s))</code> | PASS |
| <code>grammar left-factorizes shared tails (1 assertion(s))</code> | PASS |
| <code>grammar emits one rule per remaining subset (1 assertion(s))</code> | PASS |
| <code>grammar emits no rules for a single element (1 assertion(s))</code> | PASS |
| <code>grammar falls back to the given order when too large (1 assertion(s))</code> | PASS |
| <code>permute (12 assertion(s))</code> | PASS |
| <code>replaced in reasoning and content (3 assertion(s))</code> | PASS |
| <code>partial input keeps trailing incomplete sequence out (2 assertion(s))</code> | PASS |
| <code>invalid utf8 (5 assertion(s))</code> | PASS |

<a id="rocm-on-14"></a>

### 14. test-chat-template

**PASS** · exit 0 · UID 2000 · <code>entry-00013.log</code>

```sh
/usr/bin/test-chat-template
```

<a id="rocm-on-15"></a>

### 15. test-export-graph-ops

**FAIL** · exit 1 · UID 2000 · <code>entry-00014.log</code>

```sh
/usr/bin/test-export-graph-ops -m /bundle/stories15M-q4_0.gguf -t 2
```

The process reported no loaded backends and failed before graph export.

<a id="rocm-on-16"></a>

### 16. test-fp8

**PASS** · exit 0 · 1 model results · 1 passed · UID 2000 · <code>entry-00015.log</code>

```sh
/usr/bin/test-fp8 -m /tmp/tester/test-models/llama-dense.gguf
```


| Case | Result |
|---|---|
| <code>llama-dense.gguf</code> | PASS |

<a id="rocm-on-17"></a>

### 17. test-fusion

**BLOCKED** · not run

Installed path · <code>/usr/bin/test-fusion</code>

Fusion regression checking requires a trusted device-specific baseline CSV; generating it from the binary under test cannot establish a regression result.

<a id="rocm-on-18"></a>

### 18. test-gbnf-validator

**PASS** · exit 0 · UID 2000 · <code>entry-00017.log</code>

```sh
/usr/bin/test-gbnf-validator grammars/json.gbnf /tmp/tester/grammar-input.json
```

<a id="rocm-on-19"></a>

### 19. test-gguf

**PASS** · exit 0 · UID 2000 · <code>entry-00018.log</code>

```sh
/usr/bin/test-gguf
```

<a id="rocm-on-20"></a>

### 20. test-grammar-integration

**PASS** · exit 0 · UID 2000 · <code>entry-00019.log</code>

```sh
/usr/bin/test-grammar-integration
```

<a id="rocm-on-21"></a>

### 21. test-grammar-parser

**PASS** · exit 0 · UID 2000 · <code>entry-00020.log</code>

```sh
/usr/bin/test-grammar-parser
```

<a id="rocm-on-22"></a>

### 22. test-jinja

**FAIL** · exit 1 · 571 unit test results · 563 passed, 2 failed, 6 skipped · UID 2000 · <code>entry-00021.log</code>

```sh
/usr/bin/test-jinja
```

Two TTS cases try to open the ZONOS3 and Music3 templates under the original OBS build directory.

Runner totals · 571 tests, 1751 assertions, 2 failures, 0 exceptions, 6 skipped.


Case results · [1–571 (2 failed)](cases/x86_64-rocm-on-22-1.md)

<a id="rocm-on-23"></a>

### 23. test-json-schema

**PASS** · exit 0 · 64 unit test results · 64 passed · UID 2000 · <code>entry-00022.log</code>

```sh
/usr/bin/test-json-schema
```

Runner totals · 64 tests, 206 assertions, 0 failures, 0 exceptions, 0 skipped.


Case results · [1–64](cases/x86_64-rocm-on-23-1.md)

<a id="rocm-on-24"></a>

### 24. test-json-schema-to-grammar

**PASS** · exit 0 · UID 2000 · <code>entry-00023.log</code>

```sh
/usr/bin/test-json-schema-to-grammar
```

<a id="rocm-on-25"></a>

### 25. test-kv-cache

**PASS** · exit 0 · UID 2000 · <code>entry-00024.log</code>

```sh
/usr/bin/test-kv-cache
```

<a id="rocm-on-26"></a>

### 26. test-llama-archs

**PASS** · exit 0 · <code>generate-upstream-dummy-models.log</code>

```sh
/usr/bin/test-llama-archs -o /tmp/tester/test-models
```

<a id="rocm-on-27"></a>

### 27. test-llama-context

**PASS** · exit 0 · 19 context results · 12 passed, 7 skipped · UID 2000 · <code>entry-00026.log</code>

```sh
/usr/bin/test-llama-context -m /bundle/stories15M-q4_0.gguf
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>baseline</code> | PASS |
| <code>seq_rm</code> | PASS |
| <code>state_load</code> | PASS |
| <code>cp_h</code> | PASS |
| <code>cp_d</code> | PASS |
| <code>cp_h_s</code> | PASS |
| <code>cp_d_s</code> | PASS |
| <code>rt</code> | PASS |
| <code>ps</code> | PASS |
| <code>rf</code> | PASS |
| <code>rot · no supported quantized KV cache type combination</code> | SKIP |
| <code>frag</code> | PASS |
| <code>noalloc</code> | PASS |
| <code>comp_padding · requires DeepSeek V4 or V4.1</code> | SKIP |
| <code>rollback · not a recurrent model</code> | SKIP |
| <code>rollback_bound · not a recurrent model</code> | SKIP |
| <code>replay · not a recurrent model</code> | SKIP |
| <code>shared · not a recurrent model</code> | SKIP |
| <code>clear · not a recurrent model</code> | SKIP |

<a id="rocm-on-28"></a>

### 28. test-llama-grammar

**PASS** · exit 0 · UID 2000 · <code>entry-00027.log</code>

```sh
/usr/bin/test-llama-grammar
```

<a id="rocm-on-29"></a>

### 29. test-llama-mmap

**PASS** · exit 0 · 6 unit test results · 6 passed · UID 2000 · <code>entry-00028.log</code>

```sh
/usr/bin/test-llama-mmap
```

Runner totals · 6 tests, 489 assertions, 0 failures, 0 exceptions, 0 skipped.


| Case | Result |
|---|---|
| <code>test_pattern (2 assertion(s))</code> | PASS |
| <code>write_test_file</code> | PASS |
| <code>llama_file.buffered (238 assertion(s))</code> | PASS |
| <code>llama_file.direct (238 assertion(s))</code> | PASS |
| <code>llama_file.direct_fallback (6 assertion(s))</code> | PASS |
| <code>llama_mmap (5 assertion(s))</code> | PASS |

<a id="rocm-on-30"></a>

### 30. test-log

**PASS** · exit 0 · UID 2000 · <code>entry-00029.log</code>

```sh
/usr/bin/test-log
```

<a id="rocm-on-31"></a>

### 31. test-model-load-cancel

**PASS** · exit 0 · UID 2000 · <code>entry-00030.log</code>

```sh
/usr/bin/test-model-load-cancel
```

<a id="rocm-on-32"></a>

### 32. test-model-resolution

**PASS** · exit 0 · UID 2000 · <code>entry-00031.log</code>

```sh
/usr/bin/test-model-resolution
```

<a id="rocm-on-33"></a>

### 33. test-moe-cache-ops

**PASS** · exit 0 · UID 2000 · <code>entry-00032.log</code>

```sh
/usr/bin/test-moe-cache-ops
```

<a id="rocm-on-34"></a>

### 34. test-mtmd-c-api

**PASS** · exit 0 · UID 2000 · <code>entry-00033.log</code>

```sh
/usr/bin/test-mtmd-c-api
```

<a id="rocm-on-35"></a>

### 35. test-mtmd-impl

**FAIL** · exit 1 · 30 unit test results · 28 passed, 2 failed · UID 2000 · <code>entry-00034.log</code>

```sh
/usr/bin/test-mtmd-impl
```

The JPEG and Kokoro cases look for their input files under the original OBS build directory.

Runner totals · 30 tests, 872 assertions, 2 failures, 0 exceptions, 0 skipped.


| Case | Result |
|---|---|
| <code>test_image_preprocessor_longest_edge (8 assertion(s))</code> | PASS |
| <code>test_image_preprocessor_dyn_size (10 assertion(s))</code> | PASS |
| <code>test_image_preprocessor_qwen3vl_video (18 assertion(s))</code> | PASS |
| <code>test_image_preprocessor_lfm3vl_input_max_pixels (8 assertion(s))</code> | PASS |
| <code>test_image_preprocessor_lfm2 (14 assertion(s))</code> | PASS |
| <code>test_image_preprocessor_lfm2_torch_resize (4 assertion(s))</code> | PASS |
| <code>test_image_preprocessor_inkling2v (38 assertion(s))</code> | PASS |
| <code>test_temporal_merge_grouping (24 assertion(s))</code> | PASS |
| <code>test_decoder_pos_minicpmv4_7 (362 assertion(s))</code> | PASS |
| <code>test_video_config (20 assertion(s))</code> | PASS |
| <code>test_video_sequence_qwen3vl (12 assertion(s))</code> | PASS |
| <code>test_video_sequence_lfm3_omni (2 assertion(s))</code> | PASS |
| <code>test_video_sequence_sample_by_index (6 assertion(s))</code> | PASS |
| <code>test_helper_image_formats (66 assertion(s))</code> | PASS |
| <code>test_helper_image_jpeg (1 of 1 assertion(s) failed)</code> | FAIL |
| <code>test_helper_image_malformed (2 assertion(s))</code> | PASS |
| <code>test_audio_resample_sinc (16 assertion(s))</code> | PASS |
| <code>test_audio_preprocessor_whisper_chunks (72 assertion(s))</code> | PASS |
| <code>test_audio_preprocessor_qwen3a_tail (30 assertion(s))</code> | PASS |
| <code>test_audio_embd_pad_rows (7 assertion(s))</code> | PASS |
| <code>test_audio_preprocessor_conformer (18 assertion(s))</code> | PASS |
| <code>test_audio_preprocessor_threads (6 assertion(s))</code> | PASS |
| <code>test_audio_log_mel_precision (2 assertion(s))</code> | PASS |
| <code>test_audio_log_mel_blocks (3 assertion(s))</code> | PASS |
| <code>test_audio_fft (36 assertion(s))</code> | PASS |
| <code>test_helper_resampler (19 assertion(s))</code> | PASS |
| <code>test_kokoro_tts_template (1 of 1 assertion(s) failed)</code> | FAIL |
| <code>test_fish_dac_chunks (55 assertion(s))</code> | PASS |
| <code>test_kokoro_istft (2 assertion(s))</code> | PASS |
| <code>test_qwen3a_tokens_for_frames (10 assertion(s))</code> | PASS |

<a id="rocm-on-36"></a>

### 36. test-mtmd-model

**PASS** · exit 0 · UID 2000 · <code>entry-00035.log</code>

```sh
/usr/bin/test-mtmd-model
```

<a id="rocm-on-37"></a>

### 37. test-opt

**PASS** · exit 0 · UID 2000 · <code>entry-00036.log</code>

```sh
/usr/bin/test-opt
```

<a id="rocm-on-38"></a>

### 38. test-peg-parser

**PASS** · exit 0 · 217 unit test results · 217 passed · UID 2000 · <code>entry-00037.log</code>

```sh
/usr/bin/test-peg-parser
```

Runner totals · 217 tests, 284 assertions, 0 failures, 0 exceptions, 0 skipped.


Case results · [1–217](cases/x86_64-rocm-on-38-1.md)

<a id="rocm-on-39"></a>

### 39. test-quant-type-selection

**PASS** · exit 0 · UID 2000 · <code>entry-00038.log</code>

```sh
/usr/bin/test-quant-type-selection
```

<a id="rocm-on-40"></a>

### 40. test-quantize-target

**PASS** · exit 0 · 21 unit test results · 21 passed · UID 2000 · <code>entry-00039.log</code>

```sh
/usr/bin/test-quantize-target
```

Runner totals · 21 tests, 137 assertions, 0 failures, 0 exceptions, 0 skipped.


| Case | Result |
|---|---|
| <code>target_bpw (2 assertion(s))</code> | PASS |
| <code>target_size (2 assertion(s))</code> | PASS |
| <code>state_checkpoint (6 assertion(s))</code> | PASS |
| <code>excluded_type (9 assertion(s))</code> | PASS |
| <code>unknown_type (6 assertion(s))</code> | PASS |
| <code>zero_candidates (5 assertion(s))</code> | PASS |
| <code>truncated (5 assertion(s))</code> | PASS |
| <code>missing_dir (4 assertion(s))</code> | PASS |
| <code>unreadable_file (5 assertion(s))</code> | PASS |
| <code>directory_path (4 assertion(s))</code> | PASS |
| <code>save_error (3 assertion(s))</code> | PASS |
| <code>imatrix_swap (5 assertion(s))</code> | PASS |
| <code>imatrix_parts (9 assertion(s))</code> | PASS |
| <code>imatrix_order (3 assertion(s))</code> | PASS |
| <code>pruned_layer (9 assertion(s))</code> | PASS |
| <code>stats_order (3 assertion(s))</code> | PASS |
| <code>stats_missing (14 assertion(s))</code> | PASS |
| <code>abort_callback (14 assertion(s))</code> | PASS |
| <code>interrupt_first_call (3 assertion(s))</code> | PASS |
| <code>signal_handlers (6 assertion(s))</code> | PASS |
| <code>type_flags (20 assertion(s))</code> | PASS |

<a id="rocm-on-41"></a>

### 41. test-reasoning-budget

**PASS** · exit 0 · UID 2000 · <code>entry-00040.log</code>

```sh
/usr/bin/test-reasoning-budget
```

<a id="rocm-on-42"></a>

### 42. test-sampling

**PASS** · exit 0 · UID 2000 · <code>entry-00041.log</code>

```sh
/usr/bin/test-sampling
```

<a id="rocm-on-43"></a>

### 43. test-server-component

**PASS** · exit 0 · 72 unit test results · 72 passed · UID 2000 · <code>entry-00042.log</code>

```sh
/usr/bin/test-server-component
```

Runner totals · 72 tests, 361 assertions, 0 failures, 0 exceptions, 0 skipped.


Case results · [1–72](cases/x86_64-rocm-on-43-1.md)

<a id="rocm-on-44"></a>

### 44. test-sleep

**PASS** · exit 0 · UID 2000 · <code>entry-00043.log</code>

```sh
/usr/bin/test-sleep
```

<a id="rocm-on-45"></a>

### 45. test-speculative-rejection-sampling

**PASS** · exit 0 · UID 2000 · <code>entry-00044.log</code>

```sh
/usr/bin/test-speculative-rejection-sampling -m /tmp/tester/spec-target/llama-dense.gguf
```

<a id="rocm-on-46"></a>

### 46. test-thread-safety

**PASS** · exit 0 · UID 2000 · <code>entry-00045.log</code>

```sh
/usr/bin/test-thread-safety -m /bundle/stories15M-q4_0.gguf -t 2 -ngl 0 -p 'The meaning of life is' -n 128 -c 256 -ub 32 -np 4
```

<a id="rocm-on-47"></a>

### 47. test-tiled-mulmat

**PASS** · exit 0 · UID 2000 · <code>entry-00046.log</code>

```sh
/usr/bin/test-tiled-mulmat
```

<a id="rocm-on-48"></a>

### 48. test-tokenizer-0

**PASS** · exit 0 · 15 vocabulary results · 15 passed · UID 2000 · <code>extra-tokenizer-rocm/entry-00000.log</code>

<details>
<summary>Wrapper invocation</summary>

```sh
python3 -c 'import json,subprocess,sys,pathlib
rows=[]
for args in json.loads(sys.argv[1]):
 command=['"'"'/usr/bin/test-tokenizer-0'"'"',*args]
 print('"'"'COMMAND'"'"',json.dumps(command),flush=True)
 child=subprocess.run(command)
 row={'"'"'command'"'"':command,'"'"'exit_code'"'"':child.returncode}
 rows.append(row)
 print('"'"'RESULT'"'"',json.dumps(row),flush=True)
pathlib.Path('"'"'/tmp/tester/tokenizer-case-results.json'"'"').write_text(json.dumps(rows,indent=2)+'"'"'\n'"'"')
sys.exit(0 if all(r['"'"'exit_code'"'"']==0 for r in rows) else 1)
' '[["models/ggml-vocab-bert-bge.gguf"], ["models/ggml-vocab-command-r.gguf"], ["models/ggml-vocab-deepseek-coder.gguf"], ["models/ggml-vocab-deepseek-llm.gguf"], ["models/ggml-vocab-falcon.gguf"], ["models/ggml-vocab-gemma-4.gguf", "--check-decode"], ["models/ggml-vocab-gpt-2.gguf"], ["models/ggml-vocab-llama-bpe.gguf"], ["models/ggml-vocab-llama-spm.gguf"], ["models/ggml-vocab-mpt.gguf"], ["models/ggml-vocab-phi-3.gguf"], ["models/ggml-vocab-qwen2.gguf"], ["models/ggml-vocab-qwen35.gguf"], ["models/ggml-vocab-refact.gguf"], ["models/ggml-vocab-starcoder.gguf"]]'
```

</details>

Each CTest vocabulary checks encoding against its reference output. Gemma 4 also checks decoding.


| Case | Result | Command | Exit |
|---|---|---|---|
| <code>models/ggml-vocab-bert-bge.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-bert-bge.gguf</code> | 0 |
| <code>models/ggml-vocab-command-r.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-command-r.gguf</code> | 0 |
| <code>models/ggml-vocab-deepseek-coder.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-deepseek-coder.gguf</code> | 0 |
| <code>models/ggml-vocab-deepseek-llm.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-deepseek-llm.gguf</code> | 0 |
| <code>models/ggml-vocab-falcon.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-falcon.gguf</code> | 0 |
| <code>models/ggml-vocab-gemma-4.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-gemma-4.gguf --check-decode</code> | 0 |
| <code>models/ggml-vocab-gpt-2.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-gpt-2.gguf</code> | 0 |
| <code>models/ggml-vocab-llama-bpe.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-llama-bpe.gguf</code> | 0 |
| <code>models/ggml-vocab-llama-spm.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-llama-spm.gguf</code> | 0 |
| <code>models/ggml-vocab-mpt.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-mpt.gguf</code> | 0 |
| <code>models/ggml-vocab-phi-3.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-phi-3.gguf</code> | 0 |
| <code>models/ggml-vocab-qwen2.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-qwen2.gguf</code> | 0 |
| <code>models/ggml-vocab-qwen35.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-qwen35.gguf</code> | 0 |
| <code>models/ggml-vocab-refact.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-refact.gguf</code> | 0 |
| <code>models/ggml-vocab-starcoder.gguf</code> | PASS | <code>/usr/bin/test-tokenizer-0 models/ggml-vocab-starcoder.gguf</code> | 0 |

<a id="rocm-on-49"></a>

### 49. test-tokenizer-1-bpe

**FAIL** · exit 2 · UID 2000 · <code>entry-00048.log</code>

```sh
/usr/bin/test-tokenizer-1-bpe models/ggml-vocab-gpt-2.gguf
```

The GPT-2 vocabulary failed the round trip for token 94.

<a id="rocm-on-50"></a>

### 50. test-tokenizer-1-spm

**PASS** · exit 0 · UID 2000 · <code>entry-00049.log</code>

```sh
/usr/bin/test-tokenizer-1-spm models/ggml-vocab-llama-spm.gguf
```

<a id="rocm-on-51"></a>

### 51. test-unicode

**PASS** · exit 0 · UID 2000 · <code>entry-00050.log</code>

```sh
/usr/bin/test-unicode
```


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/llama-cpp-rocm-1.2.0-1.1.nor.it20261201on.x86_64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' llama-cpp-rocm
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V llama-cpp-rocm
```

**smoke-0** · exit 0

```sh
/usr/bin/llama-cli --version
```

</details>


<a id="x86_64-rocm-off"></a><a id="x86_64-rocm-on"></a>

[Earlier command references](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/llama-cpp/x86_64-commands-and-output.md). These historical records are excluded from the current counts.
