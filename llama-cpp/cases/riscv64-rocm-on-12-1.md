# test-chat-auto-parser · 1–112

[Back to the test item](../riscv64-commands-and-output.md#rocm-on-12)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/bin/test-chat-auto-parser
```

112 passed.

| Case | Result |
|---|---|
| <code>calculate_diff_split basic (12 assertion(s))</code> | PASS |
| <code>calculate_diff_split identical (16 assertion(s))</code> | PASS |
| <code>calculate_diff_split common prefix (12 assertion(s))</code> | PASS |
| <code>calculate_diff_split common suffix (12 assertion(s))</code> | PASS |
| <code>calculate_diff_split common both (16 assertion(s))</code> | PASS |
| <code>calculate_diff_split empty cases (20 assertion(s))</code> | PASS |
| <code>calculate_diff_split no common (12 assertion(s))</code> | PASS |
| <code>calculate_diff_split single char (16 assertion(s))</code> | PASS |
| <code>calculate_diff_split overlaps (20 assertion(s))</code> | PASS |
| <code>calculate_diff_split tag boundaries (31 assertion(s))</code> | PASS |
| <code>calculate_diff_split generation prompt (6 assertion(s))</code> | PASS |
| <code>diff_split (173 assertion(s))</code> | PASS |
| <code>until_common_prefix basic (6 assertion(s))</code> | PASS |
| <code>common_prefix (6 assertion(s))</code> | PASS |
| <code>after_common_suffix basic (7 assertion(s))</code> | PASS |
| <code>common_suffix (7 assertion(s))</code> | PASS |
| <code>compare_variants basic (2 assertion(s))</code> | PASS |
| <code>compare_variants messages modifier (3 assertion(s))</code> | PASS |
| <code>compare_variants tools modifier (3 assertion(s))</code> | PASS |
| <code>compare_variants both modifiers (3 assertion(s))</code> | PASS |
| <code>compare_variants template failure (1 assertion(s))</code> | PASS |
| <code>compare_variants identity (5 assertion(s))</code> | PASS |
| <code>compare_variants (17 assertion(s))</code> | PASS |
| <code>single_square_marker (6 assertion(s))</code> | PASS |
| <code>single_diagonal_marker (6 assertion(s))</code> | PASS |
| <code>paired_markers (6 assertion(s))</code> | PASS |
| <code>double_different_markers (8 assertion(s))</code> | PASS |
| <code>in_between (12 assertion(s))</code> | PASS |
| <code>segments (38 assertion(s))</code> | PASS |
| <code>Seed-OSS tool presence (14 assertion(s))</code> | PASS |
| <code>Seed-OSS call count (14 assertion(s))</code> | PASS |
| <code>Seed-OSS function names (5 assertion(s))</code> | PASS |
| <code>Seed-OSS argument count (8 assertion(s))</code> | PASS |
| <code>Seed-OSS args presence (10 assertion(s))</code> | PASS |
| <code>Seed-OSS tool with reasoning (10 assertion(s))</code> | PASS |
| <code>seed_oss_diffs (61 assertion(s))</code> | PASS |
| <code>Cohere reasoning detection (7 assertion(s))</code> | PASS |
| <code>cohere (7 assertion(s))</code> | PASS |
| <code>Nemotron reasoning detection (7 assertion(s))</code> | PASS |
| <code>Nemotron tool format (14 assertion(s))</code> | PASS |
| <code>nemotron (21 assertion(s))</code> | PASS |
| <code>Laguna reasoning detection (4 assertion(s))</code> | PASS |
| <code>Laguna tool format (2 assertion(s))</code> | PASS |
| <code>Laguna stop string (2 assertion(s))</code> | PASS |
| <code>laguna (8 assertion(s))</code> | PASS |
| <code>Laguna-S(v8) reasoning detection (4 assertion(s))</code> | PASS |
| <code>Laguna-S(v8) tool format (2 assertion(s))</code> | PASS |
| <code>Laguna-S(v8) preserve reasoning (2 assertion(s))</code> | PASS |
| <code>laguna-s (8 assertion(s))</code> | PASS |
| <code>Laguna-XS.2(v5) reasoning detection (4 assertion(s))</code> | PASS |
| <code>Laguna-XS.2(v5) tool format (2 assertion(s))</code> | PASS |
| <code>laguna-xs2 (6 assertion(s))</code> | PASS |
| <code>SmolLM3 reasoning detection (9 assertion(s))</code> | PASS |
| <code>smollm3 (9 assertion(s))</code> | PASS |
| <code>OpenAI format (5 assertion(s))</code> | PASS |
| <code>Cohere format (5 assertion(s))</code> | PASS |
| <code>function-as-key format (5 assertion(s))</code> | PASS |
| <code>standard_json_tools (15 assertion(s))</code> | PASS |
| <code>basic single to double quotes (1 assertion(s))</code> | PASS |
| <code>escaped single quote inside single-quoted string (1 assertion(s))</code> | PASS |
| <code>double quote inside single-quoted string (1 assertion(s))</code> | PASS |
| <code>nested backslash escapes (1 assertion(s))</code> | PASS |
| <code>newline escapes (1 assertion(s))</code> | PASS |
| <code>mixed quotes (1 assertion(s))</code> | PASS |
| <code>embedded quotes - the test case (5 assertion(s))</code> | PASS |
| <code>normalize_quotes_to_json (11 assertion(s))</code> | PASS |
| <code>tagged_args_embedded_quotes (8 assertion(s))</code> | PASS |
| <code>bailing_v3 (3 assertion(s))</code> | PASS |
| <code>Bielik-11B-v3.0-Instruct.jinja (3 assertion(s))</code> | PASS |
| <code>HuggingFaceTB-SmolLM3-3B.jinja (3 assertion(s))</code> | PASS |
| <code>MiMo-VL.jinja (3 assertion(s))</code> | PASS |
| <code>NousResearch-Hermes-2-Pro-Llama-3-8B-tool_use.jinja (3 assertion(s))</code> | PASS |
| <code>NousResearch-Hermes-3-Llama-3.1-8B-tool_use.jinja (3 assertion(s))</code> | PASS |
| <code>NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja (3 assertion(s))</code> | PASS |
| <code>Qwen3.5-4B.jinja (3 assertion(s))</code> | PASS |
| <code>Qwen3-Coder.jinja (3 assertion(s))</code> | PASS |
| <code>Qwen-Qwen2.5-7B-Instruct.jinja (3 assertion(s))</code> | PASS |
| <code>Qwen-Qwen3-0.6B.jinja (3 assertion(s))</code> | PASS |
| <code>Qwen-QwQ-32B.jinja (3 assertion(s))</code> | PASS |
| <code>StepFun3.5-Flash.jinja (3 assertion(s))</code> | PASS |
| <code>deepseek-ai-DeepSeek-R1-Distill-Llama-8B.jinja (3 assertion(s))</code> | PASS |
| <code>deepseek-ai-DeepSeek-R1-Distill-Qwen-32B.jinja (3 assertion(s))</code> | PASS |
| <code>deepseek-ai-DeepSeek-V3.1.jinja (3 assertion(s))</code> | PASS |
| <code>llama-cpp-deepseek-r1.jinja (3 assertion(s))</code> | PASS |
| <code>meetkai-functionary-medium-v3.1.jinja (3 assertion(s))</code> | PASS |
| <code>meta-llama-Llama-3.1-8B-Instruct.jinja (3 assertion(s))</code> | PASS |
| <code>meta-llama-Llama-3.2-3B-Instruct.jinja (3 assertion(s))</code> | PASS |
| <code>meta-llama-Llama-3.3-70B-Instruct.jinja (3 assertion(s))</code> | PASS |
| <code>fireworks-ai-llama-3-firefunction-v2.jinja (3 assertion(s))</code> | PASS |
| <code>microsoft-Phi-3.5-mini-instruct.jinja (3 assertion(s))</code> | PASS |
| <code>GLM-4.6.jinja (3 assertion(s))</code> | PASS |
| <code>unsloth-Apriel-1.5.jinja (3 assertion(s))</code> | PASS |
| <code>GLM-4.7-Flash.jinja (3 assertion(s))</code> | PASS |
| <code>google-gemma-2-2b-it.jinja (3 assertion(s))</code> | PASS |
| <code>ibm-granite-granite-3.3-2B-Instruct.jinja (3 assertion(s))</code> | PASS |
| <code>ibm-granite-granite-4.0.jinja (3 assertion(s))</code> | PASS |
| <code>CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja (3 assertion(s))</code> | PASS |
| <code>CohereForAI-c4ai-command-r-plus-tool_use.jinja (3 assertion(s))</code> | PASS |
| <code>mistralai-Mistral-Nemo-Instruct-2407.jinja (3 assertion(s))</code> | PASS |
| <code>Mistral-Small-3.2-24B-Instruct-2506.jinja (3 assertion(s))</code> | PASS |
| <code>Apertus-8B-Instruct.jinja (3 assertion(s))</code> | PASS |
| <code>swiss-ai-Apertus-v1.5.jinja (3 assertion(s))</code> | PASS |
| <code>Apriel-1.6-15b-Thinker-fixed.jinja (3 assertion(s))</code> | PASS |
| <code>ByteDance-Seed-OSS.jinja (3 assertion(s))</code> | PASS |
| <code>GigaChat3.1-10B-A1.8B.jinja (3 assertion(s))</code> | PASS |
| <code>MiniMax-M2.jinja (3 assertion(s))</code> | PASS |
| <code>tencent-Hy3.jinja (3 assertion(s))</code> | PASS |
| <code>NVIDIA-Nemotron-Nano-v2.jinja (3 assertion(s))</code> | PASS |
| <code>Reka-Edge.jinja (3 assertion(s))</code> | PASS |
| <code>llama-cpp-rwkv-world.jinja (3 assertion(s))</code> | PASS |
| <code>upstage-Solar-Open-100B.jinja (3 assertion(s))</code> | PASS |
| <code>role_markers_all_templates (129 assertion(s))</code> | PASS |
