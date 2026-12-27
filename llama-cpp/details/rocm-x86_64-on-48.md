# llama-cpp · x86_64 · ROCm ON

<a id="rocm-on-48"></a>

## 48. test-tokenizer-0 · 15 passed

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

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/rocm-x86_64-on-48.log.gz)

```text
COMMAND ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-bert-bge.gguf"]
main : reading vocab from: 'models/ggml-vocab-bert-bge.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 20 key-value pairs and 0 tensors from models/ggml-vocab-bert-bge.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = bert
llama_model_loader: - kv   1:                               general.name str              = bert-bge
llama_model_loader: - kv   2:                           bert.block_count u32              = 12
llama_model_loader: - kv   3:                        bert.context_length u32              = 512
llama_model_loader: - kv   4:                      bert.embedding_length u32              = 384
llama_model_loader: - kv   5:                   bert.feed_forward_length u32              = 1536
llama_model_loader: - kv   6:                  bert.attention.head_count u32              = 12
llama_model_loader: - kv   7:          bert.attention.layer_norm_epsilon f32              = 0.000000
llama_model_loader: - kv   8:                          general.file_type u32              = 1
llama_model_loader: - kv   9:                      bert.attention.causal bool             = false
llama_model_loader: - kv  10:            tokenizer.ggml.token_type_count u32              = 2
llama_model_loader: - kv  11:                       tokenizer.ggml.model str              = bert
llama_model_loader: - kv  12:                         tokenizer.ggml.pre str              = bert-bge
llama_model_loader: - kv  13:                      tokenizer.ggml.tokens arr[str,30522]   = ["[PAD]", "[unused0]", "[unused1]", "...
llama_model_loader: - kv  14:                  tokenizer.ggml.token_type arr[i32,30522]   = [3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  15:            tokenizer.ggml.unknown_token_id u32              = 100
llama_model_loader: - kv  16:          tokenizer.ggml.seperator_token_id u32              = 102
llama_model_loader: - kv  17:            tokenizer.ggml.padding_token_id u32              = 0
llama_model_loader: - kv  18:                tokenizer.ggml.cls_token_id u32              = 101
llama_model_loader: - kv  19:               tokenizer.ggml.mask_token_id u32              = 103
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 3
load: 0 unused tokens
load: control token:    103 '[MASK]' is not marked as EOG
load: control token:    102 '[SEP]' is not marked as EOG
load: control token:    101 '[CLS]' is not marked as EOG
load: control token:    100 '[UNK]' is not marked as EOG
load: printing all EOG tokens:
load:   - 0 ('[PAD]')
load: special tokens cache size = 5
load: token to piece cache size = 0.2032 MB
print_info: arch                  = bert
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = WPM
print_info: n_vocab               = 30522
print_info: n_merges              = 0

[... output omitted ...]


src: '
 ='
res: '
 ='
tok: 222 299 

src: ' '
res: ' '
tok: 244 

src: '  '
res: '  '
tok: 280 

src: '   '
res: '   '
tok: 283 

src: '    Hello'
res: '    Hello'
tok: 283 12009 

src: '    Hello
    Hello'
res: '    Hello
    Hello'
tok: 283 12009 303 12009 

src: '   Hello'
res: '   Hello'
tok: 280 12009 

src: '  Hello'
res: '  Hello'
tok: 244 12009 

src: ' ('
res: ' ('
tok: 327 

src: ' Hello'
res: ' Hello'
tok: 12009 

src: ' Hello World'
res: ' Hello World'
tok: 12009 10914 

src: ' Hello World!'
res: ' Hello World!'
tok: 12009 10914 38 

src: ' Hello world'
res: ' Hello world'
tok: 12009 5810 

src: ' Hello, world!'
res: ' Hello, world!'
tok: 12009 49 5810 38 

src: ' discards'
res: ' discards'
tok: 1236 12266 

src: ' this is 🦙.cpp'
res: ' this is 🦙.cpp'
tok: 477 458 5954 137 271 51 3779 

src: '!!!!!!'
res: '!!!!!!'
tok: 9221 3226 

src: '' era'
res: '' era'
tok: 44 34719 

src: '3'
res: '3'
tok: 56 

src: '33'
res: '33'
tok: 56 56 

src: '333'
res: '333'
tok: 56 56 56 

src: '3333'
res: '3333'
tok: 56 56 56 56 

src: '33333'
res: '33333'
tok: 56 56 56 56 56 

src: '333333'
res: '333333'
tok: 56 56 56 56 56 56 

src: '3333333'
res: '3333333'
tok: 56 56 56 56 56 56 56 

src: '33333333'
res: '33333333'
tok: 56 56 56 56 56 56 56 56 

src: '333333333'
res: '333333333'
tok: 56 56 56 56 56 56 56 56 56 

src: 'Cửa Việt'
res: 'Cửa Việt'
tok: 72 34269 102 33245 17234 121 

src: 'Hello'
res: 'Hello'
tok: 8302 

src: 'Hello World'
res: 'Hello World'
tok: 8302 10914 

src: 'Hello world'
res: 'Hello world'
tok: 8302 5810 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 8302 49 5810 38 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 8302 49 553 44 483 38 4998 904 863 18445 247 1037 4995 13379 2924 9515 17823 54 56 54 57 54 58 54 11904 47892 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 4850 244 57 244 162 159 17722 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 124 53 57 61 244 60 121 1726 12568 10240 1519 8290 

src: 'Äpfel'
res: 'Äpfel'
tok: 163 250 7146 361 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 39916 8389 1059 9504 40216 13858 2073 8983 12571 1539 10721 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 14566 246 14566 152 14566 265 30428 257 14566 261 30428 248 14566 268 14566 153 14566 277 30428 247 14566 277 14566 133 14566 152 14566 251 14566 247 14566 273 14566 251 30428 247 14566 255 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 3822 272 246 327 4434 46 18445 152 46030 45022 142 13878 327 12585 19884 33773 40920 751 46 41839 327 2605 22716 708 1421 2840 4387 2421 46 

Tests passed
RESULT {"command": ["/usr/bin/test-tokenizer-0", "models/ggml-vocab-starcoder.gguf"], "exit_code": 0}
```

</details>

Vocabulary results

**`models/ggml-vocab-bert-bge.gguf` · PASS**

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-bert-bge.gguf
```

<details>
<summary>Command output · exit 0</summary>

````````text
main : reading vocab from: 'models/ggml-vocab-bert-bge.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 20 key-value pairs and 0 tensors from models/ggml-vocab-bert-bge.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = bert
llama_model_loader: - kv   1:                               general.name str              = bert-bge
llama_model_loader: - kv   2:                           bert.block_count u32              = 12
llama_model_loader: - kv   3:                        bert.context_length u32              = 512
llama_model_loader: - kv   4:                      bert.embedding_length u32              = 384
llama_model_loader: - kv   5:                   bert.feed_forward_length u32              = 1536
llama_model_loader: - kv   6:                  bert.attention.head_count u32              = 12
llama_model_loader: - kv   7:          bert.attention.layer_norm_epsilon f32              = 0.000000
llama_model_loader: - kv   8:                          general.file_type u32              = 1
llama_model_loader: - kv   9:                      bert.attention.causal bool             = false
llama_model_loader: - kv  10:            tokenizer.ggml.token_type_count u32              = 2
llama_model_loader: - kv  11:                       tokenizer.ggml.model str              = bert
llama_model_loader: - kv  12:                         tokenizer.ggml.pre str              = bert-bge
llama_model_loader: - kv  13:                      tokenizer.ggml.tokens arr[str,30522]   = ["[PAD]", "[unused0]", "[unused1]", "...
llama_model_loader: - kv  14:                  tokenizer.ggml.token_type arr[i32,30522]   = [3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  15:            tokenizer.ggml.unknown_token_id u32              = 100
llama_model_loader: - kv  16:          tokenizer.ggml.seperator_token_id u32              = 102
llama_model_loader: - kv  17:            tokenizer.ggml.padding_token_id u32              = 0
llama_model_loader: - kv  18:                tokenizer.ggml.cls_token_id u32              = 101
llama_model_loader: - kv  19:               tokenizer.ggml.mask_token_id u32              = 103
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 3
load: 0 unused tokens
load: control token:    103 '[MASK]' is not marked as EOG
load: control token:    102 '[SEP]' is not marked as EOG
load: control token:    101 '[CLS]' is not marked as EOG
load: control token:    100 '[UNK]' is not marked as EOG
load: printing all EOG tokens:
load:   - 0 ('[PAD]')
load: special tokens cache size = 5
load: token to piece cache size = 0.2032 MB
print_info: arch                  = bert
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = WPM
print_info: n_vocab               = 30522
print_info: n_merges              = 0
print_info: BOS token             = 101 '[CLS]'
print_info: UNK token             = 100 '[UNK]'
print_info: SEP token             = 102 '[SEP]'
print_info: PAD token             = 0 '[PAD]'
print_info: MASK token            = 103 '[MASK]'
print_info: LF token              = 0 '[PAD]'
print_info: FIM PAD token         = 0 '[PAD]'
print_info: EOG token             = 0 '[PAD]'
print_info: max token length      = 21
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

src: ''
res: ''
tok: 

src: '	'
res: ''
tok: 

src: '	
'
res: ''
tok: 

src: '
'
res: ''
tok: 

src: '

'
res: ''
tok: 

src: '


'
res: ''
tok: 

src: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
res: '[UNK] ( normal )[UNK] ( multiple emojis concatenated )[UNK][UNK] 3 33 333 3333 33333 333333 3333333 33333333 3. 3 3.. 3 3... 3[UNK]? 我[UNK][UNK] apple[UNK][UNK] 1314151 天 ～ - - - - - - = = = = = = = нещо на български'''''' ` ` ` ` ` ` ` " " " "......!!!!!!?????? i've been'told he's there,'re you sure?'m not sure i'll make it,'d you like some tea? we've a'll'
tok: 100 1006 3671 1007 100 1006 3674 7861 29147 2483 9530 16280 23854 1007 100 100 1017 3943 21211 21211 2509 21211 22394 21211 22394 2509 21211 22394 22394 21211 22394 22394 2509 1017 1012 1017 1017 1012 1012 1017 1017 1012 1012 1012 1017 100 1029 1855 100 100 6207 100 100 14677 23632 22203 1811 1995 1011 1011 1011 1011 1011 1011 1027 1027 1027 1027 1027 1027 1027 1192 15290 29754 14150 1192 10260 1181 29755 29436 29741 10260 16856 29747 23925 10325 1005 1005 1005 1005 1005 1005 1036 1036 1036 1036 1036 1036 1036 1000 1000 1000 1000 1012 1012 1012 1012 1012 1012 999 999 999 999 999 999 1029 1029 1029 1029 1029 1029 1045 1005 2310 2042 1005 2409 2002 1005 1055 2045 1010 1005 2128 2017 2469 1029 1005 1049 2025 2469 1045 1005 2222 2191 2009 1010 1005 1040 2017 2066 2070 5572 1029 2057 1005 2310 1037 1005 2222 

src: '
 ='
res: ' ='
tok: 1027 

src: ' '
res: ''
tok: 

src: '  '
res: ''
tok: 

src: '   '
res: ''
tok: 

src: '    Hello'
res: ' hello'
tok: 7592 

src: '    Hello
    Hello'
res: ' hello hello'
tok: 7592 7592 

src: '   Hello'
res: ' hello'
tok: 7592 

src: '  Hello'
res: ' hello'
tok: 7592 

src: ' ('
res: ' ('
tok: 1006 

src: ' Hello'
res: ' hello'
tok: 7592 

src: ' Hello World'
res: ' hello world'
tok: 7592 2088 

src: ' Hello World!'
res: ' hello world!'
tok: 7592 2088 999 

src: ' Hello world'
res: ' hello world'
tok: 7592 2088 

src: ' Hello, world!'
res: ' hello, world!'
tok: 7592 1010 2088 999 

src: ' discards'
res: ' discards'
tok: 5860 18117 

src: ' this is 🦙.cpp'
res: ' this is[UNK]. cpp'
tok: 2023 2003 100 1012 18133 2361 

src: '!!!!!!'
res: '!!!!!!'
tok: 999 999 999 999 999 999 

src: '' era'
res: ''era'
tok: 1005 3690 

src: '3'
res: ' 3'
tok: 1017 

src: '33'
res: ' 33'
tok: 3943 

src: '333'
res: ' 333'
tok: 21211 

src: '3333'
res: ' 3333'
tok: 21211 2509 

src: '33333'
res: ' 33333'
tok: 21211 22394 

src: '333333'
res: ' 333333'
tok: 21211 22394 2509 

src: '3333333'
res: ' 3333333'
tok: 21211 22394 22394 

src: '33333333'
res: ' 33333333'
tok: 21211 22394 22394 2509 

src: '333333333'
res: ' 333333333'
tok: 21211 22394 22394 22394 

src: 'Cửa Việt'
res: ' cua viet'
tok: 12731 2050 19710 

src: 'Hello'
res: ' hello'
tok: 7592 

src: 'Hello World'
res: ' hello world'
tok: 7592 2088 

src: 'Hello world'
res: ' hello world'
tok: 7592 2088 

src: 'Hello, world!'
res: ' hello, world!'
tok: 7592 1010 2088 999 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: ' hello, y'all! how are you[UNK]? 我[UNK][UNK] apple[UNK][UNK] 1314151 天 ～'
tok: 7592 1010 1061 1005 2035 999 2129 2024 2017 100 1029 1855 100 100 6207 100 100 14677 23632 22203 1811 1995 

src: 'ied 4 ½ months'
res: ' ied 4 ½ months'
tok: 29464 2094 1018 1092 2706 

src: 'w048 7tuijk dsdfhu'
res: ' w048 7tuijk dsdfhu'
tok: 1059 2692 18139 1021 8525 28418 2243 16233 20952 6979 

src: 'Äpfel'
res: ' apfel'
tok: 9706 7959 2140 

src: 'нещо на Български'
res: ' нещо на български'
tok: 1192 15290 29754 14150 1192 10260 1181 29755 29436 29741 10260 16856 29747 23925 10325 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: '[UNK]'
tok: 100 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '[UNK] ( normal )[UNK] ( multiple emojis concatenated )[UNK] ( only emoji that has its own token )'
tok: 100 1006 3671 1007 100 1006 3674 7861 29147 2483 9530 16280 23854 1007 100 1006 2069 7861 29147 2072 2008 2038 2049 2219 19204 1007 

Tests passed
````````

</details>

**`models/ggml-vocab-command-r.gguf` · PASS**

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-command-r.gguf
```

<details>
<summary>Command output · exit 0</summary>

````````text
main : reading vocab from: 'models/ggml-vocab-command-r.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 27 key-value pairs and 0 tensors from models/ggml-vocab-command-r.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = command-r
llama_model_loader: - kv   1:                               general.name str              = command-r
llama_model_loader: - kv   2:                      command-r.block_count u32              = 40
llama_model_loader: - kv   3:                   command-r.context_length u32              = 131072
llama_model_loader: - kv   4:                 command-r.embedding_length u32              = 8192
llama_model_loader: - kv   5:              command-r.feed_forward_length u32              = 22528
llama_model_loader: - kv   6:             command-r.attention.head_count u32              = 64
llama_model_loader: - kv   7:          command-r.attention.head_count_kv u32              = 64
llama_model_loader: - kv   8:                   command-r.rope.freq_base f32              = 8000000.000000
llama_model_loader: - kv   9:     command-r.attention.layer_norm_epsilon f32              = 0.000010
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                      command-r.logit_scale f32              = 0.062500
llama_model_loader: - kv  12:                command-r.rope.scaling.type str              = none
llama_model_loader: - kv  13:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  14:                         tokenizer.ggml.pre str              = command-r
llama_model_loader: - kv  15:                      tokenizer.ggml.tokens arr[str,256000]  = ["<PAD>", "<UNK>", "<CLS>", "<SEP>", ...
llama_model_loader: - kv  16:                  tokenizer.ggml.token_type arr[i32,256000]  = [3, 3, 3, 3, 3, 3, 3, 3, 1, 1, 1, 1, ...
llama_model_loader: - kv  17:                      tokenizer.ggml.merges arr[str,253333]  = ["Ġ Ġ", "Ġ t", "e r", "i n", "Ġ a...
llama_model_loader: - kv  18:                tokenizer.ggml.bos_token_id u32              = 5
llama_model_loader: - kv  19:                tokenizer.ggml.eos_token_id u32              = 255001
llama_model_loader: - kv  20:            tokenizer.ggml.padding_token_id u32              = 0
llama_model_loader: - kv  21:               tokenizer.ggml.add_bos_token bool             = true
llama_model_loader: - kv  22:               tokenizer.ggml.add_eos_token bool             = false
llama_model_loader: - kv  23:           tokenizer.chat_template.tool_use str              = {{ bos_token }}{% if messages[0]['rol...
llama_model_loader: - kv  24:                tokenizer.chat_template.rag str              = {{ bos_token }}{% if messages[0]['rol...
llama_model_loader: - kv  25:                   tokenizer.chat_templates arr[str,2]       = ["tool_use", "rag"]
llama_model_loader: - kv  26:                    tokenizer.chat_template str              = {{ bos_token }}{% if messages[0]['rol...
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 2
load: 0 unused tokens
load: control token: 255001 '<|END_OF_TURN_TOKEN|>' is not marked as EOG
load: control token:      7 '<EOP_TOKEN>' is not marked as EOG
load: control token:      6 '<EOS_TOKEN>' is not marked as EOG
load: control token:      5 '<BOS_TOKEN>' is not marked as EOG
load: control token:      4 '<MASK_TOKEN>' is not marked as EOG
load: control token:      3 '<SEP>' is not marked as EOG
load: control token:      2 '<CLS>' is not marked as EOG
load: control token:      1 '<UNK>' is not marked as EOG
load: special_eos_id is not in special_eog_ids - the tokenizer config may be incorrect
load: printing all EOG tokens:
load:   - 0 ('<PAD>')
load:   - 255001 ('<|END_OF_TURN_TOKEN|>')
load: special tokens cache size = 1008
load: token to piece cache size = 1.8528 MB
print_info: arch                  = command-r
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = BPE
print_info: n_vocab               = 256000
print_info: n_merges              = 253333
print_info: BOS token             = 5 '<BOS_TOKEN>'
print_info: EOS token             = 255001 '<|END_OF_TURN_TOKEN|>'
print_info: PAD token             = 0 '<PAD>'
print_info: LF token              = 206 'Ċ'
print_info: FIM PAD token         = 0 '<PAD>'
print_info: EOG token             = 0 '<PAD>'
print_info: EOG token             = 255001 '<|END_OF_TURN_TOKEN|>'
print_info: max token length      = 1024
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

src: ''
res: ''
tok: 

src: '	'
res: '	'
tok: 205 

src: '	
'
res: '	
'
tok: 34777 

src: '
'
res: '
'
tok: 206 

src: '

'
res: '

'
tok: 2126 

src: '


'
res: '


'
tok: 11516 

src: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
res: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
tok: 127731 51628 205 57788 18494 97469 126134 206 2226 256 230 1737 18258 16 80503 122 35927 2226 242 112 57462 1737 54457 223165 106230 2096 16 48389 11254 107 255 2226 107 255 228 26 228 26 26 228 26 26 26 228 26 26 26 26 228 26 26 26 26 26 228 26 26 26 26 26 26 228 26 26 26 26 26 26 26 228 26 26 26 26 26 26 26 26 228 26 21 26 228 26 2271 26 228 26 3834 26 182018 230 174833 38111 249 86325 241 38111 245 86325 232 38111 252 38111 123 38111 261 165 24629 38111 261 38111 103 174833 38111 235 188568 231 5691 12081 13336 2648 29325 14315 24 26 24 27 24 28 24 5123 18372 8391 158343 3512 40071 2196 3236 8750 1764 37097 41168 29721 32797 25646 3802 4975 4975 116167 57178 10251 154048 27292 1767 5125 2632 2155 91 2378 1919 1914 2782 19 2155 3354 1933 5470 38 2155 52 2068 5470 1767 4961 3059 1894 19 2155 43 1933 3026 2725 23186 38 2930 14 20676 1671 14 83 51 

src: '
 ='
res: '
 ='
tok: 206 1857 

src: ' '
res: ' '
tok: 228 

src: '  '
res: '  '
tok: 1667 

src: '   '
res: '   '
tok: 1742 

src: '    Hello'
res: '    Hello'
tok: 1742 46609 

src: '    Hello
    Hello'
res: '    Hello
    Hello'
tok: 1742 46609 1856 46609 

src: '   Hello'
res: '   Hello'
tok: 1667 46609 

src: '  Hello'
res: '  Hello'
tok: 228 46609 

src: ' ('
res: ' ('
tok: 1737 

src: ' Hello'
res: ' Hello'
tok: 46609 

src: ' Hello World'
res: ' Hello World'
tok: 46609 3930 

src: ' Hello World!'
res: ' Hello World!'
tok: 46609 3930 8 

src: ' Hello world'
res: ' Hello world'
tok: 46609 3845 

src: ' Hello, world!'
res: ' Hello, world!'
tok: 46609 19 3845 8 

src: ' discards'
res: ' discards'
tok: 3642 4388 

src: ' this is 🦙.cpp'
res: ' this is 🦙.cpp'
tok: 2075 1801 11254 107 255 21 19317 

src: '!!!!!!'
res: '!!!!!!'
tok: 57178 10251 

src: '' era'
res: '' era'
tok: 14 4515 

src: '3'
res: '3'
tok: 26 

src: '33'
res: '33'
tok: 26 26 

src: '333'
res: '333'
tok: 26 26 26 

src: '3333'
res: '3333'
tok: 26 26 26 26 

src: '33333'
res: '33333'
tok: 26 26 26 26 26 

src: '333333'
res: '333333'
tok: 26 26 26 26 26 26 

src: '3333333'
res: '3333333'
tok: 26 26 26 26 26 26 26 

src: '33333333'
res: '33333333'
tok: 26 26 26 26 26 26 26 26 

src: '333333333'
res: '333333333'
tok: 26 26 26 26 26 26 26 26 26 

src: 'Cửa Việt'
res: 'Cửa Việt'
tok: 42 30719 12584 

src: 'Hello'
res: 'Hello'
tok: 28339 

src: 'Hello World'
res: 'Hello World'
tok: 28339 3930 

src: 'Hello world'
res: 'Hello world'
tok: 28339 3845 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 28339 19 3845 8 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
tok: 28339 19 1770 14 1954 8 4070 1955 1933 80503 231 5691 12081 13336 2648 29325 14315 24 26 24 27 24 28 24 5123 18372 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 2536 228 27 228 22957 6983 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 94 23 27 31 228 30 21213 20752 39267 6405 9980 

src: 'Äpfel'
res: 'Äpfel'
tok: 90711 87 20910 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 4929 40071 2196 3236 8750 1764 37097 41168 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 38111 230 174833 38111 249 86325 241 38111 245 86325 232 38111 252 38111 123 38111 261 165 24629 38111 261 38111 103 174833 38111 235 38111 231 38111 257 38111 235 165 24629 38111 239 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 2226 256 230 1737 18258 16 80503 122 35927 2226 242 112 57462 1737 54457 223165 106230 2096 16 48389 1737 10203 109160 1875 2222 2517 3342 12523 16 

Tests passed
````````

</details>

**`models/ggml-vocab-deepseek-coder.gguf` · PASS**

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-deepseek-coder.gguf
```

<details>
<summary>Command output · exit 0</summary>

````````text
main : reading vocab from: 'models/ggml-vocab-deepseek-coder.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 25 key-value pairs and 0 tensors from models/ggml-vocab-deepseek-coder.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = llama
llama_model_loader: - kv   1:                               general.name str              = deepseek-coder
llama_model_loader: - kv   2:                          llama.block_count u32              = 32
llama_model_loader: - kv   3:                       llama.context_length u32              = 16384
llama_model_loader: - kv   4:                     llama.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  llama.feed_forward_length u32              = 11008
llama_model_loader: - kv   6:                 llama.attention.head_count u32              = 32
llama_model_loader: - kv   7:              llama.attention.head_count_kv u32              = 32
llama_model_loader: - kv   8:                       llama.rope.freq_base f32              = 100000.000000
llama_model_loader: - kv   9:     llama.attention.layer_norm_rms_epsilon f32              = 0.000001
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                           llama.vocab_size u32              = 32256
llama_model_loader: - kv  12:                 llama.rope.dimension_count u32              = 128
llama_model_loader: - kv  13:                    llama.rope.scaling.type str              = linear
llama_model_loader: - kv  14:                  llama.rope.scaling.factor f32              = 4.000000
llama_model_loader: - kv  15:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  16:                         tokenizer.ggml.pre str              = deepseek-coder
llama_model_loader: - kv  17:                      tokenizer.ggml.tokens arr[str,32256]   = ["!", "\"", "#", "$", "%", "&", "'", ...
llama_model_loader: - kv  18:                  tokenizer.ggml.token_type arr[i32,32256]   = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  19:                      tokenizer.ggml.merges arr[str,31757]   = ["Ġ Ġ", "Ġ t", "Ġ a", "i n", "h e...
llama_model_loader: - kv  20:                tokenizer.ggml.bos_token_id u32              = 32013
llama_model_loader: - kv  21:                tokenizer.ggml.eos_token_id u32              = 32014
llama_model_loader: - kv  22:            tokenizer.ggml.padding_token_id u32              = 32014
llama_model_loader: - kv  23:               tokenizer.ggml.add_bos_token bool             = true
llama_model_loader: - kv  24:               tokenizer.ggml.add_eos_token bool             = false
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 2
load: control-looking token:  32015 '<｜fim▁hole｜>' was not control-type; this is probably a bug in the model. its type will be overridden
load: control-looking token:  32017 '<｜fim▁end｜>' was not control-type; this is probably a bug in the model. its type will be overridden
load: control-looking token:  32016 '<｜fim▁begin｜>' was not control-type; this is probably a bug in the model. its type will be overridden
load: 0 unused tokens
load: control token:  32015 '<｜fim▁hole｜>' is not marked as EOG
load: control token:  32013 '<｜begin▁of▁sentence｜>' is not marked as EOG
load: control token:  32017 '<｜fim▁end｜>' is not marked as EOG
load: control token:  32016 '<｜fim▁begin｜>' is not marked as EOG
load: printing all EOG tokens:
load:   - 32014 ('<｜end▁of▁sentence｜>')
load: special tokens cache size = 256
load: token to piece cache size = 0.1787 MB
print_info: arch                  = llama
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = BPE
print_info: n_vocab               = 32256
print_info: n_merges              = 31757
print_info: BOS token             = 32013 '<｜begin▁of▁sentence｜>'
print_info: EOS token             = 32014 '<｜end▁of▁sentence｜>'
print_info: EOT token             = 32014 '<｜end▁of▁sentence｜>'
print_info: PAD token             = 32014 '<｜end▁of▁sentence｜>'
print_info: LF token              = 185 'Ċ'
print_info: FIM PRE token         = 32016 '<｜fim▁begin｜>'
print_info: FIM SUF token         = 32015 '<｜fim▁hole｜>'
print_info: FIM MID token         = 32017 '<｜fim▁end｜>'
print_info: EOG token             = 32014 '<｜end▁of▁sentence｜>'
print_info: max token length      = 128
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

src: ''
res: ''
tok: 

src: '	'
res: '	'
tok: 184 

src: '	
'
res: '	
'
tok: 184 185 

src: '
'
res: '
'
tok: 185 

src: '

'
res: '

'
tok: 185 185 

src: '


'
res: '


'
tok: 185 185 185 

src: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
res: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
tok: 185 207 185 185 207 185 185 185 207 12405 459 22758 185 243 185 315 185 251 185 730 185 10047 235 209 334 8760 8 12394 233 114 350 222 10047 221 104 169 116 224 334 4684 3909 992 24330 262 29651 612 8 207 156 237 214 12394 99 234 10047 99 234 207 18 207 18 18 207 18 18 18 207 18 18 18 18 207 18 18 18 18 18 207 18 18 18 18 18 18 207 18 18 18 18 18 18 18 207 18 18 18 18 18 18 18 18 207 18 13 18 207 18 524 18 207 18 1202 18 207 155 239 209 155 239 114 155 239 228 155 240 220 155 239 224 155 240 211 155 239 231 155 239 115 155 239 240 155 240 210 155 239 240 155 239 95 155 239 114 155 239 214 10047 233 210 3015 19100 608 9413 2668 16 18 16 19 16 20 16 1393 169 121 239 18155 374 17194 28 2861 6478 616 2251 14994 31269 4191 6 4686 4686 10252 3358 3358 3409 524 15330 3023 15031 5668 303 6 312 798 651 83 839 362 6 82 741 11 651 1369 340 2037 30 651 44 441 2037 303 6 642 1098 359 11 651 35 340 833 738 10860 30 998 6 10709 245 6 75 43 

src: '
 ='
res: '
 ='
tok: 185 405 

src: ' '
res: ' '
tok: 207 

src: '  '
res: '  '
tok: 243 

src: '   '
res: '   '
tok: 315 

src: '    Hello'
res: '    Hello'
tok: 315 414 9489 

src: '    Hello
    Hello'
res: '    Hello
    Hello'
tok: 315 414 9489 185 315 414 9489 

src: '   Hello'
res: '   Hello'
tok: 243 414 9489 

src: '  Hello'
res: '  Hello'
tok: 207 414 9489 

src: ' ('
res: ' ('
tok: 334 

src: ' Hello'
res: ' Hello'
tok: 414 9489 

src: ' Hello World'
res: ' Hello World'
tok: 414 9489 5414 

src: ' Hello World!'
res: ' Hello World!'
tok: 414 9489 5414 0 

src: ' Hello world'
res: ' Hello world'
tok: 414 9489 1835 

src: ' Hello, world!'
res: ' Hello, world!'
tok: 414 9489 11 1835 0 

src: ' discards'
res: ' discards'
tok: 1607 2539 

src: ' this is 🦙.cpp'
res: ' this is 🦙.cpp'
tok: 437 317 12394 99 234 13 14789 

src: '!!!!!!'
res: '!!!!!!'
tok: 15330 3023 

src: '' era'
res: '' era'
tok: 6 2895 

src: '3'
res: '3'
tok: 18 

src: '33'
res: '33'
tok: 18 18 

src: '333'
res: '333'
tok: 18 18 18 

src: '3333'
res: '3333'
tok: 18 18 18 18 

src: '33333'
res: '33333'
tok: 18 18 18 18 18 

src: '333333'
res: '333333'
tok: 18 18 18 18 18 18 

src: '3333333'
res: '3333333'
tok: 18 18 18 18 18 18 18 

src: '33333333'
res: '33333333'
tok: 18 18 18 18 18 18 18 18 

src: '333333333'
res: '333333333'
tok: 18 18 18 18 18 18 18 18 18 

src: 'Cửa Việt'
res: 'Cửa Việt'
tok: 34 155 119 242 64 24297 155 119 216 83 

src: 'Hello'
res: 'Hello'
tok: 17535 

src: 'Hello World'
res: 'Hello World'
tok: 17535 5414 

src: 'Hello world'
res: 'Hello world'
tok: 17535 1835 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 17535 11 1835 0 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
tok: 17535 11 320 6 435 0 1717 417 340 12394 233 210 3015 19100 608 9413 2668 16 18 16 19 16 20 16 1393 169 121 239 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 1050 207 19 207 19192 4217 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 86 15 19 23 207 22 83 3963 27659 26078 3934 14072 

src: 'Äpfel'
res: 'Äpfel'
tok: 125 213 26862 282 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 1593 6478 616 2251 14994 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 155 239 209 155 239 114 155 239 228 155 240 220 155 239 224 155 240 211 155 239 231 155 239 115 155 239 240 155 240 210 155 239 240 155 239 95 155 239 114 155 239 214 155 239 210 155 239 236 155 239 214 155 240 210 155 239 218 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 10047 235 209 334 8760 8 12394 233 114 350 222 10047 221 104 169 116 224 334 4684 3909 992 24330 262 29651 612 8 207 156 237 214 334 5950 992 78 12896 344 638 891 1372 10736 8 

Tests passed
````````

</details>

**`models/ggml-vocab-deepseek-llm.gguf` · PASS**

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-deepseek-llm.gguf
```

<details>
<summary>Command output · exit 0</summary>

````````text
main : reading vocab from: 'models/ggml-vocab-deepseek-llm.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 23 key-value pairs and 0 tensors from models/ggml-vocab-deepseek-llm.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = llama
llama_model_loader: - kv   1:                               general.name str              = deepseek-llm
llama_model_loader: - kv   2:                          llama.block_count u32              = 30
llama_model_loader: - kv   3:                       llama.context_length u32              = 4096
llama_model_loader: - kv   4:                     llama.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  llama.feed_forward_length u32              = 11008
llama_model_loader: - kv   6:                 llama.attention.head_count u32              = 32
llama_model_loader: - kv   7:              llama.attention.head_count_kv u32              = 32
llama_model_loader: - kv   8:                       llama.rope.freq_base f32              = 10000.000000
llama_model_loader: - kv   9:     llama.attention.layer_norm_rms_epsilon f32              = 0.000001
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                           llama.vocab_size u32              = 102400
llama_model_loader: - kv  12:                 llama.rope.dimension_count u32              = 128
llama_model_loader: - kv  13:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  14:                         tokenizer.ggml.pre str              = deepseek-llm
llama_model_loader: - kv  15:                      tokenizer.ggml.tokens arr[str,102400]  = ["!", "\"", "#", "$", "%", "&", "'", ...
llama_model_loader: - kv  16:                  tokenizer.ggml.token_type arr[i32,102400]  = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  17:                      tokenizer.ggml.merges arr[str,99757]   = ["Ġ Ġ", "Ġ t", "Ġ a", "i n", "h e...
llama_model_loader: - kv  18:                tokenizer.ggml.bos_token_id u32              = 100000
llama_model_loader: - kv  19:                tokenizer.ggml.eos_token_id u32              = 100001
llama_model_loader: - kv  20:            tokenizer.ggml.padding_token_id u32              = 100001
llama_model_loader: - kv  21:               tokenizer.ggml.add_bos_token bool             = true
llama_model_loader: - kv  22:               tokenizer.ggml.add_eos_token bool             = false
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 2
load: 0 unused tokens
load: control token: 100000 '<｜begin▁of▁sentence｜>' is not marked as EOG
load: printing all EOG tokens:
load:   - 100001 ('<｜end▁of▁sentence｜>')
load: special tokens cache size = 2400
load: token to piece cache size = 0.6658 MB
print_info: arch                  = llama
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = BPE
print_info: n_vocab               = 102400
print_info: n_merges              = 99757
print_info: BOS token             = 100000 '<｜begin▁of▁sentence｜>'
print_info: EOS token             = 100001 '<｜end▁of▁sentence｜>'
print_info: EOT token             = 100001 '<｜end▁of▁sentence｜>'
print_info: PAD token             = 100001 '<｜end▁of▁sentence｜>'
print_info: LF token              = 185 'Ċ'
print_info: EOG token             = 100001 '<｜end▁of▁sentence｜>'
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

src: ''
res: ''
tok: 

src: '	'
res: '	'
tok: 184 

src: '	
'
res: '	
'
tok: 184 185 

src: '
'
res: '
'
tok: 185 

src: '

'
res: '

'
tok: 185 185 

src: '


'
res: '


'
tok: 185 185 185 

src: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
res: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
tok: 185 207 185 185 207 185 185 185 207 11969 486 22504 185 243 185 300 185 251 185 663 185 10044 95300 334 8754 8 33701 114 350 222 10044 221 104 46713 334 34732 996 24250 262 80923 8 207 37103 214 12356 99 234 10044 99 234 207 18 207 18 18 207 18 18 18 207 18 18 18 18 207 18 18 18 18 18 207 18 18 18 18 18 18 207 18 18 18 18 18 18 18 207 18 18 18 18 18 18 18 18 207 18 13 18 207 18 526 18 207 18 1204 18 207 71374 209 71374 114 71374 228 155 240 220 71374 224 155 240 211 71374 231 71374 115 71374 240 155 240 210 71374 240 71374 95 71374 114 71374 214 71899 210 3025 19017 612 9407 2681 16 18 16 19 16 20 16 1398 68940 239 78827 55170 76659 620 91754 31116 36804 4885 4885 10897 4390 4390 41047 15278 3033 14986 5675 304 6 313 803 655 33326 362 6 82 745 11 655 1374 340 2049 30 655 44 441 2049 304 6 647 1099 359 11 655 35 340 837 742 10842 30 1003 6 10699 245 6 75 43 

src: '
 ='
res: '
 ='
tok: 185 403 

src: ' '
res: ' '
tok: 207 

src: '  '
res: '  '
tok: 243 

src: '   '
res: '   '
tok: 300 

src: '    Hello'
res: '    Hello'
tok: 300 37727 

src: '    Hello
    Hello'
res: '    Hello
    Hello'
tok: 300 37727 185 300 37727 

src: '   Hello'
res: '   Hello'
tok: 243 37727 

src: '  Hello'
res: '  Hello'
tok: 207 37727 

src: ' ('
res: ' ('
tok: 334 

src: ' Hello'
res: ' Hello'
tok: 37727 

src: ' Hello World'
res: ' Hello World'
tok: 37727 5427 

src: ' Hello World!'
res: ' Hello World!'
tok: 37727 5427 0 

src: ' Hello world'
res: ' Hello world'
tok: 37727 1843 

src: ' Hello, world!'
res: ' Hello, world!'
tok: 37727 11 1843 0 

src: ' discards'
res: ' discards'
tok: 1763 2550 

src: ' this is 🦙.cpp'
res: ' this is 🦙.cpp'
tok: 437 317 12356 99 234 13 14743 

src: '!!!!!!'
res: '!!!!!!'
tok: 15278 3033 

src: '' era'
res: '' era'
tok: 6 2906 

src: '3'
res: '3'
tok: 18 

src: '33'
res: '33'
tok: 18 18 

src: '333'
res: '333'
tok: 18 18 18 

src: '3333'
res: '3333'
tok: 18 18 18 18 

src: '33333'
res: '33333'
tok: 18 18 18 18 18 

src: '333333'
res: '333333'
tok: 18 18 18 18 18 18 

src: '3333333'
res: '3333333'
tok: 18 18 18 18 18 18 18 

src: '33333333'
res: '33333333'
tok: 18 18 18 18 18 18 18 18 

src: '333333333'
res: '333333333'
tok: 18 18 18 18 18 18 18 18 18 

src: 'Cửa Việt'
res: 'Cửa Việt'
tok: 34 32555 242 64 23708 32555 216 83 

src: 'Hello'
res: 'Hello'
tok: 17464 

src: 'Hello World'
res: 'Hello World'
tok: 17464 5427 

src: 'Hello world'
res: 'Hello world'
tok: 17464 1843 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 17464 11 1843 0 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
tok: 17464 11 320 6 436 0 1724 418 340 33701 210 3025 19017 612 9407 2681 16 18 16 19 16 20 16 1398 68940 239 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 1052 207 19 207 19109 4223 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 86 15 19 23 207 22 83 3970 27519 26016 3944 14025 

src: 'Äpfel'
res: 'Äpfel'
tok: 82077 26723 282 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 1603 6476 620 91754 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 71374 209 71374 114 71374 228 155 240 220 71374 224 155 240 211 71374 231 71374 115 71374 240 155 240 210 71374 240 71374 95 71374 114 71374 214 71374 210 71374 236 71374 214 155 240 210 71374 218 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 10044 95300 334 8754 8 33701 114 350 222 10044 221 104 46713 334 34732 996 24250 262 80923 8 207 37103 214 334 5956 89213 344 643 895 1377 10728 8 

Tests passed
````````

</details>

**`models/ggml-vocab-falcon.gguf` · PASS**

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-falcon.gguf
```

<details>
<summary>Command output · exit 0</summary>

````````text
main : reading vocab from: 'models/ggml-vocab-falcon.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 18 key-value pairs and 0 tensors from models/ggml-vocab-falcon.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = falcon
llama_model_loader: - kv   1:                               general.name str              = Falcon
llama_model_loader: - kv   2:                      falcon.context_length u32              = 2048
llama_model_loader: - kv   3:                  falcon.tensor_data_layout str              = jploski
llama_model_loader: - kv   4:                    falcon.embedding_length u32              = 4544
llama_model_loader: - kv   5:                 falcon.feed_forward_length u32              = 18176
llama_model_loader: - kv   6:                         falcon.block_count u32              = 32
llama_model_loader: - kv   7:                falcon.attention.head_count u32              = 71
llama_model_loader: - kv   8:             falcon.attention.head_count_kv u32              = 1
llama_model_loader: - kv   9:        falcon.attention.layer_norm_epsilon f32              = 0.000010
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  12:                         tokenizer.ggml.pre str              = falcon
llama_model_loader: - kv  13:                      tokenizer.ggml.tokens arr[str,65024]   = [">>TITLE<<", ">>ABSTRACT<<", ">>INTR...
llama_model_loader: - kv  14:                  tokenizer.ggml.token_type arr[i32,65024]   = [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, ...
llama_model_loader: - kv  15:                      tokenizer.ggml.merges arr[str,64784]   = ["Ġ t", "Ġ a", "i n", "h e", "r e",...
llama_model_loader: - kv  16:                tokenizer.ggml.eos_token_id u32              = 11
llama_model_loader: - kv  17:                tokenizer.ggml.bos_token_id u32              = 11
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 2
load: 0 unused tokens
load: control token:     10 '>>MIDDLE<<' is not marked as EOG
load: control token:      9 '>>SUFFIX<<' is not marked as EOG
load: control token:      8 '>>PREFIX<<' is not marked as EOG
load: control token:      7 '>>DOMAIN<<' is not marked as EOG
load: control token:      6 '>>QUESTION<<' is not marked as EOG
load: control token:      5 '>>ANSWER<<' is not marked as EOG
load: control token:      4 '>>COMMENT<<' is not marked as EOG
load: control token:      3 '>>SUMMARY<<' is not marked as EOG
load: control token:      2 '>>INTRODUCTION<<' is not marked as EOG
load: control token:      1 '>>ABSTRACT<<' is not marked as EOG
load: control token:      0 '>>TITLE<<' is not marked as EOG
load: printing all EOG tokens:
load:   - 11 ('<|endoftext|>')
load: special tokens cache size = 12
load: token to piece cache size = 0.3884 MB
print_info: arch                  = falcon
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = BPE
print_info: n_vocab               = 65024
print_info: n_merges              = 64784
print_info: BOS token             = 11 '<|endoftext|>'
print_info: EOS token             = 11 '<|endoftext|>'
print_info: EOT token             = 11 '<|endoftext|>'
print_info: LF token              = 193 'Ċ'
print_info: EOG token             = 11 '<|endoftext|>'
print_info: max token length      = 130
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

src: ''
res: ''
tok: 

src: '	'
res: '	'
tok: 192 

src: '	
'
res: '	
'
tok: 19125 

src: '
'
res: '
'
tok: 193 

src: '

'
res: '

'
tok: 1001 

src: '


'
res: '


'
tok: 11331 

src: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
res: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
tok: 1212 4824 1001 1212 192 204 663 49453 2069 742 561 1501 193 2571 232 206 204 19 11003 20 8196 126 283 219 48778 116 13392 204 19 51831 732 63209 1741 7955 522 20 22438 211 3346 111 231 2571 111 231 204 30 204 3138 204 22287 204 22287 30 204 22287 3138 204 22287 22287 204 22287 22287 30 204 22287 22287 3138 204 30 25 30 204 30 513 30 204 30 951 30 27171 236 206 38154 126 38154 225 167 237 217 38154 221 167 237 208 38154 228 38154 127 38154 237 167 237 207 38154 237 38154 107 38154 126 38154 211 20589 207 204 42 50087 123 2727 20300 32022 133 234 17419 30137 28 7858 181 133 236 204 37057 2228 10666 5052 133 6207 151 215 150 134 5052 133 6279 5052 223 151 216 49679 123 53110 47043 7795 204 7544 7544 7544 8543 8543 17593 3513 3513 12844 51520 17664 4247 295 18 298 650 204 18 95 693 332 18 94 629 23 204 18 1553 299 1310 42 204 18 56 416 1310 295 18 567 717 334 23 204 18 47 299 606 596 6696 42 703 18 16139 241 18 87 55 

src: '
 ='
res: '
 ='
tok: 1212 40 

src: ' '
res: ' '
tok: 204 

src: '  '
res: '  '
tok: 258 

src: '   '
res: '   '
tok: 466 

src: '    Hello'
res: '    Hello'
tok: 466 23090 

src: '    Hello
    Hello'
res: '    Hello
    Hello'
tok: 466 23090 742 23090 

src: '   Hello'
res: '   Hello'
tok: 258 23090 

src: '  Hello'
res: '  Hello'
tok: 204 23090 

src: ' ('
res: ' ('
tok: 204 19 

src: ' Hello'
res: ' Hello'
tok: 23090 

src: ' Hello World'
res: ' Hello World'
tok: 23090 2889 

src: ' Hello World!'
res: ' Hello World!'
tok: 23090 2889 12 

src: ' Hello world'
res: ' Hello world'
tok: 23090 1079 

src: ' Hello, world!'
res: ' Hello, world!'
tok: 23090 23 1079 12 

src: ' discards'
res: ' discards'
tok: 1080 1502 

src: ' this is 🦙.cpp'
res: ' this is 🦙.cpp'
tok: 414 304 3346 111 231 25 29247 

src: '!!!!!!'
res: '!!!!!!'
tok: 51520 

src: '' era'
res: '' era'
tok: 18 4932 

src: '3'
res: '3'
tok: 30 

src: '33'
res: '33'
tok: 3138 

src: '333'
res: '333'
tok: 22287 

src: '3333'
res: '3333'
tok: 22287 30 

src: '33333'
res: '33333'
tok: 22287 3138 

src: '333333'
res: '333333'
tok: 22287 22287 

src: '3333333'
res: '3333333'
tok: 22287 22287 30 

src: '33333333'
res: '33333333'
tok: 22287 22287 3138 

src: '333333333'
res: '333333333'
tok: 22287 22287 22287 

src: 'Cửa Việt'
res: 'Cửa Việt'
tok: 46 19768 239 76 9634 19768 213 95 

src: 'Hello'
res: 'Hello'
tok: 9856 

src: 'Hello World'
res: 'Hello World'
tok: 9856 2889 

src: 'Hello world'
res: 'Hello world'
tok: 9856 1079 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 9856 23 1079 12 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 9856 23 291 18 436 12 1265 362 299 8196 207 204 42 50087 123 2727 20300 32022 133 234 17419 30137 28 7858 181 133 236 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 878 204 31 3068 133 2137 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 98 55866 204 34 16682 7149 36190 6869 11481 

src: 'Äpfel'
res: 'Äpfel'
tok: 34502 18614 286 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 150 133 6207 151 215 150 134 5052 133 6279 5052 223 151 216 49679 123 53110 47043 7795 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 38154 206 38154 126 38154 225 167 237 217 38154 221 167 237 208 38154 228 38154 127 38154 237 167 237 207 38154 237 38154 107 38154 126 38154 211 38154 207 38154 233 38154 211 167 237 207 38154 215 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 2571 232 206 204 19 11003 20 8196 126 283 219 48778 116 13392 204 19 51831 732 63209 1741 7955 522 20 22438 211 204 19 7927 53360 325 504 701 946 10930 20 

Tests passed
````````

</details>

**`models/ggml-vocab-gemma-4.gguf` · PASS**

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-gemma-4.gguf --check-decode
```

<details>
<summary>Command output · exit 0</summary>

````````text
main : reading vocab from: 'models/ggml-vocab-gemma-4.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 42 key-value pairs and 0 tensors from models/ggml-vocab-gemma-4.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = gemma4
llama_model_loader: - kv   1:                               general.type str              = model
llama_model_loader: - kv   2:                               general.name str              = 47b6801b24d15ff9bcd8c96dfaea0be9ed3a0301
llama_model_loader: - kv   3:                           general.finetune str              = 47b6801b24d15ff9bcd8c96dfaea0be9ed3a0301
llama_model_loader: - kv   4:                         gemma4.block_count u32              = 30
llama_model_loader: - kv   5:                      gemma4.context_length u32              = 262144
llama_model_loader: - kv   6:                    gemma4.embedding_length u32              = 2816
llama_model_loader: - kv   7:                 gemma4.feed_forward_length u32              = 2112
llama_model_loader: - kv   8:                gemma4.attention.head_count u32              = 16
llama_model_loader: - kv   9:             gemma4.attention.head_count_kv arr[i32,30]      = [8, 8, 8, 8, 8, 2, 8, 8, 8, 8, 8, 2, ...
llama_model_loader: - kv  10:                      gemma4.rope.freq_base f32              = 1000000.000000
llama_model_loader: - kv  11:                  gemma4.rope.freq_base_swa f32              = 10000.000000
llama_model_loader: - kv  12:    gemma4.attention.layer_norm_rms_epsilon f32              = 0.000001
llama_model_loader: - kv  13:                        gemma4.expert_count u32              = 128
llama_model_loader: - kv  14:                   gemma4.expert_used_count u32              = 8
llama_model_loader: - kv  15:                gemma4.attention.key_length u32              = 512
llama_model_loader: - kv  16:              gemma4.attention.value_length u32              = 512
llama_model_loader: - kv  17:                          general.file_type u32              = 1
llama_model_loader: - kv  18:             gemma4.final_logit_softcapping f32              = 30.000000
llama_model_loader: - kv  19:            gemma4.attention.sliding_window u32              = 1024
llama_model_loader: - kv  20:          gemma4.attention.shared_kv_layers u32              = 0
llama_model_loader: - kv  21:    gemma4.embedding_length_per_layer_input u32              = 0
llama_model_loader: - kv  22:    gemma4.attention.sliding_window_pattern arr[bool,30]     = [true, true, true, true, true, false,...
llama_model_loader: - kv  23:            gemma4.attention.key_length_swa u32              = 256
llama_model_loader: - kv  24:          gemma4.attention.value_length_swa u32              = 256
llama_model_loader: - kv  25:          gemma4.expert_feed_forward_length u32              = 704
llama_model_loader: - kv  26:                gemma4.rope.dimension_count u32              = 512
llama_model_loader: - kv  27:            gemma4.rope.dimension_count_swa u32              = 256
llama_model_loader: - kv  28:               general.quantization_version u32              = 2
llama_model_loader: - kv  29:                       tokenizer.ggml.model str              = gemma4
llama_model_loader: - kv  30:                      tokenizer.ggml.tokens arr[str,262144]  = ["<pad>", "<eos>", "<bos>", "<unk>", ...
llama_model_loader: - kv  31:                      tokenizer.ggml.scores arr[f32,262144]  = [-1000.000000, -1000.000000, -1000.00...
llama_model_loader: - kv  32:                  tokenizer.ggml.token_type arr[i32,262144]  = [3, 3, 3, 3, 3, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  33:                      tokenizer.ggml.merges arr[str,514906]  = ["\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n \n", ...
llama_model_loader: - kv  34:                tokenizer.ggml.bos_token_id u32              = 2
llama_model_loader: - kv  35:                tokenizer.ggml.eos_token_id u32              = 1
llama_model_loader: - kv  36:            tokenizer.ggml.unknown_token_id u32              = 3
llama_model_loader: - kv  37:            tokenizer.ggml.padding_token_id u32              = 0
llama_model_loader: - kv  38:               tokenizer.ggml.mask_token_id u32              = 4
llama_model_loader: - kv  39:                    tokenizer.chat_template str              = {%- macro format_parameters(propertie...
llama_model_loader: - kv  40:            tokenizer.ggml.add_space_prefix bool             = false
llama_model_loader: - kv  41:               tokenizer.ggml.add_bos_token bool             = true
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 2
load: 0 unused tokens
load: control token: 258884 '<|video|>' is not marked as EOG
load: control token: 256000 '<|audio>' is not marked as EOG
load: control token: 258881 '<|audio|>' is not marked as EOG
load: control token: 258880 '<|image|>' is not marked as EOG
load: control token: 255999 '<|image>' is not marked as EOG
load: control token: 258883 '<audio|>' is not marked as EOG
load: control token: 258882 '<image|>' is not marked as EOG
load: control-looking token:    212 '</s>' was not control-type; this is probably a bug in the model. its type will be overridden
load: control token:    105 '<|turn>' is not marked as EOG
load: control token:     98 '<|think|>' is not marked as EOG
load: control-looking token:     50 '<|tool_response>' was not control-type; this is probably a bug in the model. its type will be overridden
load: control token:     47 '<tool|>' is not marked as EOG
load: control token:     46 '<|tool>' is not marked as EOG
load: control token:      4 '<mask>' is not marked as EOG
load: control token:      3 '<unk>' is not marked as EOG
load: control token:      2 '<bos>' is not marked as EOG
load: control token:      0 '<pad>' is not marked as EOG
load: printing all EOG tokens:
load:   - 1 ('<eos>')
load:   - 50 ('<|tool_response>')
load:   - 106 ('<turn|>')
load:   - 212 ('</s>')
load: '</s>' is a normal token here, removing it from EOG list
load: special tokens cache size = 24
load: token to piece cache size = 1.9445 MB
print_info: arch                  = gemma4
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = BPE
print_info: n_vocab               = 262144
print_info: n_merges              = 514906
print_info: BOS token             = 2 '<bos>'
print_info: EOS token             = 1 '<eos>'
print_info: UNK token             = 3 '<unk>'
print_info: PAD token             = 0 '<pad>'
print_info: MASK token            = 4 '<mask>'
print_info: LF token              = 107 '
'
print_info: EOG token             = 1 '<eos>'
print_info: EOG token             = 50 '<|tool_response>'
print_info: EOG token             = 106 '<turn|>'
print_info: max token length      = 93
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

src: ''
res: ''
tok: 

src: '	'
res: '	'
tok: 255968 

src: '	
'
res: '	
'
tok: 255968 107 

src: '
'
res: '
'
tok: 107 

src: '

'
res: '

'
tok: 108 

src: '


'
res: '


'
tok: 109 

src: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
res: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
tok: 107 236743 108 236743 109 236743 255968 236743 255969 236743 255968 107 138 107 139 107 140 107 141 107 242015 568 7382 236768 236743 247717 237243 248989 238178 568 43819 111730 150567 236768 113452 236743 478 397 404 391 478 397 404 391 236743 236800 236743 236800 236800 236743 236800 236800 236800 236743 236800 236800 236800 236800 236743 236800 236800 236800 236800 236800 236743 236800 236800 236800 236800 236800 236800 236743 236800 236800 236800 236800 236800 236800 236800 236743 236800 236800 236800 236800 236800 236800 236800 236800 236743 236800 236761 236800 236743 236800 856 236800 236743 236800 1390 236800 90986 92814 63031 219876 66212 241702 2360 62133 237075 17641 11700 236770 236800 236770 236812 236770 236810 236770 237471 238352 80448 120697 210119 1333 4632 165543 3830 9451 159561 2629 2629 2717 84491 19938 123947 38950 10371 564 236789 560 1010 756 151812 668 236789 236751 993 236764 756 1357 611 2889 236881 756 236792 711 2889 564 236789 859 1386 625 236764 756 236796 611 1133 1070 11115 236881 1191 236789 32541 496 236789 95635 

src: '
 ='
res: '
 ='
tok: 107 578 

src: ' '
res: ' '
tok: 236743 

src: '  '
res: '  '
tok: 138 

src: '   '
res: '   '
tok: 139 

src: '    Hello'
res: '    Hello'
tok: 140 9259 

src: '    Hello
    Hello'
res: '    Hello
    Hello'
tok: 140 9259 107 140 9259 

src: '   Hello'
res: '   Hello'
tok: 139 9259 

src: '  Hello'
res: '  Hello'
tok: 138 9259 

src: ' ('
res: ' ('
tok: 568 

src: ' Hello'
res: ' Hello'
tok: 26352 

src: ' Hello World'
res: ' Hello World'
tok: 26352 4109 

src: ' Hello World!'
res: ' Hello World!'
tok: 26352 4109 236888 

src: ' Hello world'
res: ' Hello world'
tok: 26352 1902 

src: ' Hello, world!'
res: ' Hello, world!'
tok: 26352 236764 1902 236888 

src: ' discards'
res: ' discards'
tok: 2243 2206 

src: ' this is 🦙.cpp'
res: ' this is 🦙.cpp'
tok: 672 563 236743 478 397 404 391 236761 12362 

src: '!!!!!!'
res: '!!!!!!'
tok: 123947 

src: '' era'
res: '' era'
tok: 236789 6933 

src: '3'
res: '3'
tok: 236800 

src: '33'
res: '33'
tok: 236800 236800 

src: '333'
res: '333'
tok: 236800 236800 236800 

src: '3333'
res: '3333'
tok: 236800 236800 236800 236800 

src: '33333'
res: '33333'
tok: 236800 236800 236800 236800 236800 

src: '333333'
res: '333333'
tok: 236800 236800 236800 236800 236800 236800 

src: '3333333'
res: '3333333'
tok: 236800 236800 236800 236800 236800 236800 236800 

src: '33333333'
res: '33333333'
tok: 236800 236800 236800 236800 236800 236800 236800 236800 

src: '333333333'
res: '333333333'
tok: 236800 236800 236800 236800 236800 236800 236800 236800 236800 

src: 'Cửa Việt'
res: 'Cửa Việt'
tok: 236780 29719 33154 

src: 'Hello'
res: 'Hello'
tok: 9259 

src: 'Hello World'
res: 'Hello World'
tok: 9259 4109 

src: 'Hello world'
res: 'Hello world'
tok: 9259 1902 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 9259 236764 1902 236888 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
tok: 9259 236764 570 236789 712 236888 2088 659 611 170124 2360 62133 237075 17641 11700 236770 236800 236770 236812 236770 236810 236770 237471 238352 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 1178 236743 236812 47041 3794 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 236765 236771 236812 236828 236743 236832 11372 12065 31806 3405 9360 

src: 'Äpfel'
res: 'Äpfel'
tok: 239122 22744 535 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 1337 12515 1333 4632 165543 3830 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 234889 63031 219876 66212 239077 237907 144494 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 242015 568 7382 236768 236743 247717 237243 248989 238178 568 43819 111730 150567 236768 113452 568 8960 64334 600 815 1061 1852 8369 236768 

Tests passed
````````

</details>

**`models/ggml-vocab-gpt-2.gguf` · PASS**

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-gpt-2.gguf
```

<details>
<summary>Command output · exit 0</summary>

````````text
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

src: ''
res: ''
tok: 

src: '	'
res: '	'
tok: 197 

src: '	
'
res: '	
'
tok: 197 198 

src: '
'
res: '
'
tok: 198 

src: '

'
res: '

'
tok: 628 

src: '


'
res: '


'
tok: 628 198 

src: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
res: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
tok: 198 220 628 220 628 198 220 197 220 197 197 220 197 198 220 220 198 220 220 220 198 220 220 220 220 198 220 220 220 220 220 198 8582 248 222 357 11265 8 30325 114 447 235 8582 234 104 37929 357 48101 795 13210 271 1673 36686 515 8 14519 227 12520 99 247 8582 99 247 513 4747 23460 513 20370 23460 2091 23460 20370 23460 24840 23460 2091 20370 513 13 18 513 492 18 513 986 18 28053 252 222 157 252 114 157 252 241 157 253 233 157 252 237 157 253 224 157 252 244 157 252 115 157 252 253 157 253 223 157 252 253 157 252 95 157 252 114 157 252 227 47249 223 5633 22755 239 46349 111 28839 101 18040 32432 98 43291 1485 1415 24309 25465 171 121 252 40103 1421 18604 12466 121 16843 141 231 15166 12466 121 16142 12466 239 141 232 30143 140 111 16142 21169 21727 31583 18849 705 39115 6 33153 15506 63 15931 15931 16317 13896 3228 9805 3548 314 1053 587 705 44040 339 338 612 11 705 2200 345 1654 30 705 44 407 1654 314 1183 787 340 11 705 35 345 588 617 8887 30 775 6 26979 257 6 75 43 

src: '
 ='
res: '
 ='
tok: 198 796 

src: ' '
res: ' '
tok: 220 

src: '  '
res: '  '
tok: 220 220 

src: '   '
res: '   '
tok: 220 220 220 

src: '    Hello'
res: '    Hello'
tok: 220 220 220 18435 

src: '    Hello
    Hello'
res: '    Hello
    Hello'
tok: 220 220 220 18435 198 220 220 220 18435 

src: '   Hello'
res: '   Hello'
tok: 220 220 18435 

src: '  Hello'
res: '  Hello'
tok: 220 18435 

src: ' ('
res: ' ('
tok: 357 

src: ' Hello'
res: ' Hello'
tok: 18435 

src: ' Hello World'
res: ' Hello World'
tok: 18435 2159 

src: ' Hello World!'
res: ' Hello World!'
tok: 18435 2159 0 

src: ' Hello world'
res: ' Hello world'
tok: 18435 995 

src: ' Hello, world!'
res: ' Hello, world!'
tok: 18435 11 995 0 

src: ' discards'
res: ' discards'
tok: 1221 1371 

src: ' this is 🦙.cpp'
res: ' this is 🦙.cpp'
tok: 428 318 12520 99 247 13 20322 

src: '!!!!!!'
res: '!!!!!!'
tok: 13896 3228 

src: '' era'
res: '' era'
tok: 6 6980 

src: '3'
res: '3'
tok: 18 

src: '33'
res: '33'
tok: 2091 

src: '333'
res: '333'
tok: 20370 

src: '3333'
res: '3333'
tok: 24840 

src: '33333'
res: '33333'
tok: 2091 20370 

src: '333333'
res: '333333'
tok: 24840 2091 

src: '3333333'
res: '3333333'
tok: 24840 20370 

src: '33333333'
res: '33333333'
tok: 24840 24840 

src: '333333333'
res: '333333333'
tok: 24840 2091 20370 

src: 'Cửa Việt'
res: 'Cửa Việt'
tok: 34 157 119 255 64 16049 157 119 229 83 

src: 'Hello'
res: 'Hello'
tok: 15496 

src: 'Hello World'
res: 'Hello World'
tok: 15496 2159 

src: 'Hello world'
res: 'Hello world'
tok: 15496 995 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 15496 11 995 0 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 15496 11 331 6 439 0 1374 389 345 30325 223 5633 22755 239 46349 111 28839 101 18040 32432 98 43291 1485 1415 24309 25465 171 121 252 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 798 604 25208 1933 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 86 47202 767 28047 45961 288 82 7568 13415 

src: 'Äpfel'
res: 'Äpfel'
tok: 127 226 79 69 417 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 22177 16843 141 231 15166 12466 121 16142 12466 239 141 232 30143 140 111 16142 21169 21727 31583 18849 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 157 252 222 157 252 114 157 252 241 157 253 233 157 252 237 157 253 224 157 252 244 157 252 115 157 252 253 157 253 223 157 252 253 157 252 95 157 252 114 157 252 227 157 252 223 157 252 249 157 252 227 157 253 223 157 252 231 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 8582 248 222 357 11265 8 30325 114 447 235 8582 234 104 37929 357 48101 795 13210 271 1673 36686 515 8 14519 227 357 8807 44805 326 468 663 898 11241 8 

Tests passed
````````

</details>

**`models/ggml-vocab-llama-bpe.gguf` · PASS**

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-llama-bpe.gguf
```

<details>
<summary>Command output · exit 0</summary>

````````text
main : reading vocab from: 'models/ggml-vocab-llama-bpe.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 20 key-value pairs and 0 tensors from models/ggml-vocab-llama-bpe.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = llama
llama_model_loader: - kv   1:                               general.name str              = llama-bpe
llama_model_loader: - kv   2:                          llama.block_count u32              = 32
llama_model_loader: - kv   3:                       llama.context_length u32              = 8192
llama_model_loader: - kv   4:                     llama.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  llama.feed_forward_length u32              = 14336
llama_model_loader: - kv   6:                 llama.attention.head_count u32              = 32
llama_model_loader: - kv   7:              llama.attention.head_count_kv u32              = 8
llama_model_loader: - kv   8:                       llama.rope.freq_base f32              = 500000.000000
llama_model_loader: - kv   9:     llama.attention.layer_norm_rms_epsilon f32              = 0.000010
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                           llama.vocab_size u32              = 128256
llama_model_loader: - kv  12:                 llama.rope.dimension_count u32              = 128
llama_model_loader: - kv  13:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  14:                         tokenizer.ggml.pre str              = llama-bpe
llama_model_loader: - kv  15:                      tokenizer.ggml.tokens arr[str,128256]  = ["!", "\"", "#", "$", "%", "&", "'", ...
llama_model_loader: - kv  16:                  tokenizer.ggml.token_type arr[i32,128256]  = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  17:                      tokenizer.ggml.merges arr[str,280147]  = ["Ġ Ġ", "Ġ ĠĠĠ", "ĠĠ ĠĠ", "...
llama_model_loader: - kv  18:                tokenizer.ggml.bos_token_id u32              = 128000
llama_model_loader: - kv  19:                tokenizer.ggml.eos_token_id u32              = 128001
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 2
load: 0 unused tokens
load: control token: 128254 '<|reserved_special_token_249|>' is not marked as EOG
load: control token: 128252 '<|reserved_special_token_247|>' is not marked as EOG
load: control token: 128246 '<|reserved_special_token_241|>' is not marked as EOG
load: control token: 128244 '<|reserved_special_token_239|>' is not marked as EOG
load: control token: 128235 '<|reserved_special_token_230|>' is not marked as EOG
load: control token: 128231 '<|reserved_special_token_226|>' is not marked as EOG
load: control token: 128229 '<|reserved_special_token_224|>' is not marked as EOG
load: control token: 128228 '<|reserved_special_token_223|>' is not marked as EOG
load: control token: 128226 '<|reserved_special_token_221|>' is not marked as EOG
load: control token: 128224 '<|reserved_special_token_219|>' is not marked as EOG
load: control token: 128223 '<|reserved_special_token_218|>' is not marked as EOG
load: control token: 128221 '<|reserved_special_token_216|>' is not marked as EOG
load: control token: 128219 '<|reserved_special_token_214|>' is not marked as EOG
load: control token: 128216 '<|reserved_special_token_211|>' is not marked as EOG
load: control token: 128214 '<|reserved_special_token_209|>' is not marked as EOG
load: control token: 128213 '<|reserved_special_token_208|>' is not marked as EOG
load: control token: 128205 '<|reserved_special_token_200|>' is not marked as EOG
load: control token: 128204 '<|reserved_special_token_199|>' is not marked as EOG
load: control token: 128203 '<|reserved_special_token_198|>' is not marked as EOG
load: control token: 128202 '<|reserved_special_token_197|>' is not marked as EOG
load: control token: 128200 '<|reserved_special_token_195|>' is not marked as EOG
load: control token: 128199 '<|reserved_special_token_194|>' is not marked as EOG
load: control token: 128197 '<|reserved_special_token_192|>' is not marked as EOG
load: control token: 128196 '<|reserved_special_token_191|>' is not marked as EOG
load: control token: 128195 '<|reserved_special_token_190|>' is not marked as EOG
load: control token: 128194 '<|reserved_special_token_189|>' is not marked as EOG
load: control token: 128193 '<|reserved_special_token_188|>' is not marked as EOG
load: control token: 128192 '<|reserved_special_token_187|>' is not marked as EOG
load: control token: 128191 '<|reserved_special_token_186|>' is not marked as EOG
load: control token: 128189 '<|reserved_special_token_184|>' is not marked as EOG
load: control token: 128186 '<|reserved_special_token_181|>' is not marked as EOG
load: control token: 128185 '<|reserved_special_token_180|>' is not marked as EOG
load: control token: 128184 '<|reserved_special_token_179|>' is not marked as EOG
load: control token: 128181 '<|reserved_special_token_176|>' is not marked as EOG
load: control token: 128177 '<|reserved_special_token_172|>' is not marked as EOG
load: control token: 128173 '<|reserved_special_token_168|>' is not marked as EOG
load: control token: 128169 '<|reserved_special_token_164|>' is not marked as EOG
load: control token: 128162 '<|reserved_special_token_157|>' is not marked as EOG
load: control token: 128161 '<|reserved_special_token_156|>' is not marked as EOG
load: control token: 128155 '<|reserved_special_token_150|>' is not marked as EOG
load: control token: 128153 '<|reserved_special_token_148|>' is not marked as EOG
load: control token: 128141 '<|reserved_special_token_136|>' is not marked as EOG
load: control token: 128140 '<|reserved_special_token_135|>' is not marked as EOG
load: control token: 128135 '<|reserved_special_token_130|>' is not marked as EOG
load: control token: 128132 '<|reserved_special_token_127|>' is not marked as EOG
load: control token: 128131 '<|reserved_special_token_126|>' is not marked as EOG
load: control token: 128130 '<|reserved_special_token_125|>' is not marked as EOG
load: control token: 128120 '<|reserved_special_token_115|>' is not marked as EOG
load: control token: 128118 '<|reserved_special_token_113|>' is not marked as EOG
load: control token: 128114 '<|reserved_special_token_109|>' is not marked as EOG
load: control token: 128109 '<|reserved_special_token_104|>' is not marked as EOG
load: control token: 128106 '<|reserved_special_token_101|>' is not marked as EOG
load: control token: 128105 '<|reserved_special_token_100|>' is not marked as EOG
load: control token: 128104 '<|reserved_special_token_99|>' is not marked as EOG
load: control token: 128101 '<|reserved_special_token_96|>' is not marked as EOG
load: control token: 128100 '<|reserved_special_token_95|>' is not marked as EOG
load: control token: 128097 '<|reserved_special_token_92|>' is not marked as EOG
load: control token: 128094 '<|reserved_special_token_89|>' is not marked as EOG
load: control token: 128093 '<|reserved_special_token_88|>' is not marked as EOG
load: control token: 128092 '<|reserved_special_token_87|>' is not marked as EOG
load: control token: 128091 '<|reserved_special_token_86|>' is not marked as EOG
load: control token: 128090 '<|reserved_special_token_85|>' is not marked as EOG
load: control token: 128088 '<|reserved_special_token_83|>' is not marked as EOG
load: control token: 128087 '<|reserved_special_token_82|>' is not marked as EOG
load: control token: 128086 '<|reserved_special_token_81|>' is not marked as EOG
load: control token: 128082 '<|reserved_special_token_77|>' is not marked as EOG
load: control token: 128081 '<|reserved_special_token_76|>' is not marked as EOG
load: control token: 128079 '<|reserved_special_token_74|>' is not marked as EOG
load: control token: 128077 '<|reserved_special_token_72|>' is not marked as EOG
load: control token: 128075 '<|reserved_special_token_70|>' is not marked as EOG
load: control token: 128074 '<|reserved_special_token_69|>' is not marked as EOG
load: control token: 128071 '<|reserved_special_token_66|>' is not marked as EOG
load: control token: 128070 '<|reserved_special_token_65|>' is not marked as EOG
load: control token: 128068 '<|reserved_special_token_63|>' is not marked as EOG
load: control token: 128064 '<|reserved_special_token_59|>' is not marked as EOG
load: control token: 128062 '<|reserved_special_token_57|>' is not marked as EOG
load: control token: 128059 '<|reserved_special_token_54|>' is not marked as EOG
load: control token: 128056 '<|reserved_special_token_51|>' is not marked as EOG
load: control token: 128054 '<|reserved_special_token_49|>' is not marked as EOG
load: control token: 128049 '<|reserved_special_token_44|>' is not marked as EOG
load: control token: 128047 '<|reserved_special_token_42|>' is not marked as EOG
load: control token: 128046 '<|reserved_special_token_41|>' is not marked as EOG
load: control token: 128045 '<|reserved_special_token_40|>' is not marked as EOG
load: control token: 128043 '<|reserved_special_token_38|>' is not marked as EOG
load: control token: 128042 '<|reserved_special_token_37|>' is not marked as EOG
load: control token: 128041 '<|reserved_special_token_36|>' is not marked as EOG
load: control token: 128040 '<|reserved_special_token_35|>' is not marked as EOG
load: control token: 128039 '<|reserved_special_token_34|>' is not marked as EOG
load: control token: 128038 '<|reserved_special_token_33|>' is not marked as EOG
load: control token: 128036 '<|reserved_special_token_31|>' is not marked as EOG
load: control token: 128034 '<|reserved_special_token_29|>' is not marked as EOG
load: control token: 128033 '<|reserved_special_token_28|>' is not marked as EOG
load: control token: 128030 '<|reserved_special_token_25|>' is not marked as EOG
load: control token: 128029 '<|reserved_special_token_24|>' is not marked as EOG
load: control token: 128028 '<|reserved_special_token_23|>' is not marked as EOG
load: control token: 128026 '<|reserved_special_token_21|>' is not marked as EOG
load: control token: 128025 '<|reserved_special_token_20|>' is not marked as EOG
load: control token: 128015 '<|reserved_special_token_10|>' is not marked as EOG
load: control token: 128005 '<|reserved_special_token_3|>' is not marked as EOG
load: control token: 128170 '<|reserved_special_token_165|>' is not marked as EOG
load: control token: 128107 '<|reserved_special_token_102|>' is not marked as EOG
load: control token: 128110 '<|reserved_special_token_105|>' is not marked as EOG
load: control token: 128225 '<|reserved_special_token_220|>' is not marked as EOG
load: control token: 128010 '<|reserved_special_token_5|>' is not marked as EOG
load: control token: 128188 '<|reserved_special_token_183|>' is not marked as EOG
load: control token: 128190 '<|reserved_special_token_185|>' is not marked as EOG
load: control token: 128139 '<|reserved_special_token_134|>' is not marked as EOG
load: control token: 128069 '<|reserved_special_token_64|>' is not marked as EOG
load: control token: 128108 '<|reserved_special_token_103|>' is not marked as EOG
load: control token: 128044 '<|reserved_special_token_39|>' is not marked as EOG
load: control token: 128176 '<|reserved_special_token_171|>' is not marked as EOG
load: control token: 128182 '<|reserved_special_token_177|>' is not marked as EOG
load: control token: 128159 '<|reserved_special_token_154|>' is not marked as EOG
load: control token: 128212 '<|reserved_special_token_207|>' is not marked as EOG
load: control token: 128058 '<|reserved_special_token_53|>' is not marked as EOG
load: control token: 128168 '<|reserved_special_token_163|>' is not marked as EOG
load: control token: 128166 '<|reserved_special_token_161|>' is not marked as EOG
load: control token: 128145 '<|reserved_special_token_140|>' is not marked as EOG
load: control token: 128215 '<|reserved_special_token_210|>' is not marked as EOG
load: control token: 128144 '<|reserved_special_token_139|>' is not marked as EOG
load: control token: 128147 '<|reserved_special_token_142|>' is not marked as EOG
load: control token: 128243 '<|reserved_special_token_238|>' is not marked as EOG
load: control token: 128006 '<|start_header_id|>' is not marked as EOG
load: control token: 128250 '<|reserved_special_token_245|>' is not marked as EOG
load: control token: 128013 '<|reserved_special_token_8|>' is not marked as EOG
load: control token: 128065 '<|reserved_special_token_60|>' is not marked as EOG
load: control token: 128236 '<|reserved_special_token_231|>' is not marked as EOG
load: control token: 128151 '<|reserved_special_token_146|>' is not marked as EOG
load: control token: 128073 '<|reserved_special_token_68|>' is not marked as EOG
load: control token: 128234 '<|reserved_special_token_229|>' is not marked as EOG
load: control token: 128000 '<|begin_of_text|>' is not marked as EOG
load: control token: 128220 '<|reserved_special_token_215|>' is not marked as EOG
load: control token: 128255 '<|reserved_special_token_250|>' is not marked as EOG
load: control token: 128230 '<|reserved_special_token_225|>' is not marked as EOG
load: control token: 128233 '<|reserved_special_token_228|>' is not marked as EOG
load: control token: 128017 '<|reserved_special_token_12|>' is not marked as EOG
load: control token: 128149 '<|reserved_special_token_144|>' is not marked as EOG
load: control token: 128180 '<|reserved_special_token_175|>' is not marked as EOG
load: control token: 128051 '<|reserved_special_token_46|>' is not marked as EOG
load: control token: 128143 '<|reserved_special_token_138|>' is not marked as EOG
load: control token: 128007 '<|end_header_id|>' is not marked as EOG
load: control token: 128165 '<|reserved_special_token_160|>' is not marked as EOG
load: control token: 128174 '<|reserved_special_token_169|>' is not marked as EOG
load: control token: 128020 '<|reserved_special_token_15|>' is not marked as EOG
load: control token: 128238 '<|reserved_special_token_233|>' is not marked as EOG
load: control token: 128210 '<|reserved_special_token_205|>' is not marked as EOG
load: control token: 128023 '<|reserved_special_token_18|>' is not marked as EOG
load: control token: 128125 '<|reserved_special_token_120|>' is not marked as EOG
load: control token: 128218 '<|reserved_special_token_213|>' is not marked as EOG
load: control token: 128175 '<|reserved_special_token_170|>' is not marked as EOG
load: control token: 128163 '<|reserved_special_token_158|>' is not marked as EOG
load: control token: 128027 '<|reserved_special_token_22|>' is not marked as EOG
load: control token: 128063 '<|reserved_special_token_58|>' is not marked as EOG
load: control token: 128119 '<|reserved_special_token_114|>' is not marked as EOG
load: control token: 128003 '<|reserved_special_token_1|>' is not marked as EOG
load: control token: 128035 '<|reserved_special_token_30|>' is not marked as EOG
load: control token: 128116 '<|reserved_special_token_111|>' is not marked as EOG
load: control token: 128121 '<|reserved_special_token_116|>' is not marked as EOG
load: control token: 128157 '<|reserved_special_token_152|>' is not marked as EOG
load: control token: 128247 '<|reserved_special_token_242|>' is not marked as EOG
load: control token: 128021 '<|reserved_special_token_16|>' is not marked as EOG
load: control token: 128187 '<|reserved_special_token_182|>' is not marked as EOG
load: control token: 128080 '<|reserved_special_token_75|>' is not marked as EOG
load: control token: 128124 '<|reserved_special_token_119|>' is not marked as EOG
load: control token: 128011 '<|reserved_special_token_6|>' is not marked as EOG
load: control token: 128167 '<|reserved_special_token_162|>' is not marked as EOG
load: control token: 128115 '<|reserved_special_token_110|>' is not marked as EOG
load: control token: 128008 '<|reserved_special_token_4|>' is not marked as EOG
load: control token: 128240 '<|reserved_special_token_235|>' is not marked as EOG
load: control token: 128239 '<|reserved_special_token_234|>' is not marked as EOG
load: control token: 128253 '<|reserved_special_token_248|>' is not marked as EOG
load: control token: 128127 '<|reserved_special_token_122|>' is not marked as EOG
load: control token: 128117 '<|reserved_special_token_112|>' is not marked as EOG
load: control token: 128241 '<|reserved_special_token_236|>' is not marked as EOG
load: control token: 128067 '<|reserved_special_token_62|>' is not marked as EOG
load: control token: 128060 '<|reserved_special_token_55|>' is not marked as EOG
load: control token: 128136 '<|reserved_special_token_131|>' is not marked as EOG
load: control token: 128245 '<|reserved_special_token_240|>' is not marked as EOG
load: control token: 128146 '<|reserved_special_token_141|>' is not marked as EOG
load: control token: 128198 '<|reserved_special_token_193|>' is not marked as EOG
load: control token: 128154 '<|reserved_special_token_149|>' is not marked as EOG
load: control token: 128014 '<|reserved_special_token_9|>' is not marked as EOG
load: control token: 128052 '<|reserved_special_token_47|>' is not marked as EOG
load: control token: 128142 '<|reserved_special_token_137|>' is not marked as EOG
load: control token: 128019 '<|reserved_special_token_14|>' is not marked as EOG
load: control token: 128050 '<|reserved_special_token_45|>' is not marked as EOG
load: control token: 128164 '<|reserved_special_token_159|>' is not marked as EOG
load: control token: 128018 '<|reserved_special_token_13|>' is not marked as EOG
load: control token: 128111 '<|reserved_special_token_106|>' is not marked as EOG
load: control token: 128016 '<|reserved_special_token_11|>' is not marked as EOG
load: control token: 128128 '<|reserved_special_token_123|>' is not marked as EOG
load: control token: 128217 '<|reserved_special_token_212|>' is not marked as EOG
load: control token: 128126 '<|reserved_special_token_121|>' is not marked as EOG
load: control token: 128004 '<|reserved_special_token_2|>' is not marked as EOG
load: control token: 128152 '<|reserved_special_token_147|>' is not marked as EOG
load: control token: 128133 '<|reserved_special_token_128|>' is not marked as EOG
load: control token: 128012 '<|reserved_special_token_7|>' is not marked as EOG
load: control token: 128178 '<|reserved_special_token_173|>' is not marked as EOG
load: control token: 128096 '<|reserved_special_token_91|>' is not marked as EOG
load: control token: 128113 '<|reserved_special_token_108|>' is not marked as EOG
load: control token: 128022 '<|reserved_special_token_17|>' is not marked as EOG
load: control token: 128172 '<|reserved_special_token_167|>' is not marked as EOG
load: control token: 128076 '<|reserved_special_token_71|>' is not marked as EOG
load: control token: 128002 '<|reserved_special_token_0|>' is not marked as EOG
load: control token: 128242 '<|reserved_special_token_237|>' is not marked as EOG
load: control token: 128083 '<|reserved_special_token_78|>' is not marked as EOG
load: control token: 128237 '<|reserved_special_token_232|>' is not marked as EOG
load: control token: 128129 '<|reserved_special_token_124|>' is not marked as EOG
load: control token: 128138 '<|reserved_special_token_133|>' is not marked as EOG
load: control token: 128122 '<|reserved_special_token_117|>' is not marked as EOG
load: control token: 128207 '<|reserved_special_token_202|>' is not marked as EOG
load: control token: 128085 '<|reserved_special_token_80|>' is not marked as EOG
load: control token: 128098 '<|reserved_special_token_93|>' is not marked as EOG
load: control token: 128103 '<|reserved_special_token_98|>' is not marked as EOG
load: control token: 128134 '<|reserved_special_token_129|>' is not marked as EOG
load: control token: 128061 '<|reserved_special_token_56|>' is not marked as EOG
load: control token: 128066 '<|reserved_special_token_61|>' is not marked as EOG
load: control token: 128095 '<|reserved_special_token_90|>' is not marked as EOG
load: control token: 128072 '<|reserved_special_token_67|>' is not marked as EOG
load: control token: 128156 '<|reserved_special_token_151|>' is not marked as EOG
load: control token: 128201 '<|reserved_special_token_196|>' is not marked as EOG
load: control token: 128222 '<|reserved_special_token_217|>' is not marked as EOG
load: control token: 128211 '<|reserved_special_token_206|>' is not marked as EOG
load: control token: 128089 '<|reserved_special_token_84|>' is not marked as EOG
load: control token: 128251 '<|reserved_special_token_246|>' is not marked as EOG
load: control token: 128179 '<|reserved_special_token_174|>' is not marked as EOG
load: control token: 128048 '<|reserved_special_token_43|>' is not marked as EOG
load: control token: 128150 '<|reserved_special_token_145|>' is not marked as EOG
load: control token: 128232 '<|reserved_special_token_227|>' is not marked as EOG
load: control token: 128208 '<|reserved_special_token_203|>' is not marked as EOG
load: control token: 128053 '<|reserved_special_token_48|>' is not marked as EOG
load: control token: 128084 '<|reserved_special_token_79|>' is not marked as EOG
load: control token: 128055 '<|reserved_special_token_50|>' is not marked as EOG
load: control token: 128183 '<|reserved_special_token_178|>' is not marked as EOG
load: control token: 128099 '<|reserved_special_token_94|>' is not marked as EOG
load: control token: 128102 '<|reserved_special_token_97|>' is not marked as EOG
load: control token: 128248 '<|reserved_special_token_243|>' is not marked as EOG
load: control token: 128227 '<|reserved_special_token_222|>' is not marked as EOG
load: control token: 128123 '<|reserved_special_token_118|>' is not marked as EOG
load: control token: 128158 '<|reserved_special_token_153|>' is not marked as EOG
load: control token: 128249 '<|reserved_special_token_244|>' is not marked as EOG
load: control token: 128031 '<|reserved_special_token_26|>' is not marked as EOG
load: control token: 128112 '<|reserved_special_token_107|>' is not marked as EOG
load: control token: 128137 '<|reserved_special_token_132|>' is not marked as EOG
load: control token: 128209 '<|reserved_special_token_204|>' is not marked as EOG
load: control token: 128037 '<|reserved_special_token_32|>' is not marked as EOG
load: control token: 128206 '<|reserved_special_token_201|>' is not marked as EOG
load: control token: 128032 '<|reserved_special_token_27|>' is not marked as EOG
load: control token: 128148 '<|reserved_special_token_143|>' is not marked as EOG
load: control token: 128057 '<|reserved_special_token_52|>' is not marked as EOG
load: control token: 128160 '<|reserved_special_token_155|>' is not marked as EOG
load: control token: 128024 '<|reserved_special_token_19|>' is not marked as EOG
load: control token: 128078 '<|reserved_special_token_73|>' is not marked as EOG
load: control token: 128171 '<|reserved_special_token_166|>' is not marked as EOG
load: printing all EOG tokens:
load:   - 128001 ('<|end_of_text|>')
load:   - 128009 ('<|eot_id|>')
load: special tokens cache size = 256
load: token to piece cache size = 0.8000 MB
print_info: arch                  = llama
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = BPE
print_info: n_vocab               = 128256
print_info: n_merges              = 280147
print_info: BOS token             = 128000 '<|begin_of_text|>'
print_info: EOS token             = 128001 '<|end_of_text|>'
print_info: EOT token             = 128001 '<|end_of_text|>'
print_info: LF token              = 198 'Ċ'
print_info: EOG token             = 128001 '<|end_of_text|>'
print_info: EOG token             = 128009 '<|eot_id|>'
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

src: ''
res: ''
tok: 

src: '	'
res: '	'
tok: 197 

src: '	
'
res: '	
'
tok: 1602 

src: '
'
res: '
'
tok: 198 

src: '

'
res: '

'
tok: 271 

src: '


'
res: '


'
tok: 1432 

src: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
res: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
tok: 198 4815 15073 66597 8004 1602 2355 79772 11187 9468 248 222 320 8416 8 27623 114 102470 9468 234 104 31643 320 36773 100166 98634 8 26602 227 11410 99 247 9468 99 247 220 18 220 1644 220 8765 220 8765 18 220 8765 1644 220 8765 8765 220 8765 8765 18 220 8765 8765 1644 220 18 13 18 220 18 497 18 220 18 1131 18 220 21549 222 98629 241 45358 233 21549 237 45358 224 21549 244 21549 115 21549 253 45358 223 21549 253 21549 95 98629 227 76460 223 949 37046 101067 19000 23182 102301 9263 18136 16 36827 21909 56560 54337 19175 102118 13373 64571 34694 3114 112203 80112 3436 106451 14196 14196 74694 3089 3089 29249 17523 3001 27708 7801 358 3077 1027 364 83 820 568 596 1070 11 364 793 499 2771 30 364 44 539 2771 358 3358 1304 433 11 364 35 499 1093 1063 15600 30 1226 6 43712 264 64966 43 

src: '
 ='
res: '
 ='
tok: 198 284 

src: ' '
res: ' '
tok: 220 

src: '  '
res: '  '
tok: 256 

src: '   '
res: '   '
tok: 262 

src: '    Hello'
res: '    Hello'
tok: 262 22691 

src: '    Hello
    Hello'
res: '    Hello
    Hello'
tok: 262 22691 198 262 22691 

src: '   Hello'
res: '   Hello'
tok: 256 22691 

src: '  Hello'
res: '  Hello'
tok: 220 22691 

src: ' ('
res: ' ('
tok: 320 

src: ' Hello'
res: ' Hello'
tok: 22691 

src: ' Hello World'
res: ' Hello World'
tok: 22691 4435 

src: ' Hello World!'
res: ' Hello World!'
tok: 22691 4435 0 

src: ' Hello world'
res: ' Hello world'
tok: 22691 1917 

src: ' Hello, world!'
res: ' Hello, world!'
tok: 22691 11 1917 0 

src: ' discards'
res: ' discards'
tok: 2624 2402 

src: ' this is 🦙.cpp'
res: ' this is 🦙.cpp'
tok: 420 374 11410 99 247 13 11055 

src: '!!!!!!'
res: '!!!!!!'
tok: 17523 3001 

src: '' era'
res: '' era'
tok: 6 11639 

src: '3'
res: '3'
tok: 18 

src: '33'
res: '33'
tok: 1644 

src: '333'
res: '333'
tok: 8765 

src: '3333'
res: '3333'
tok: 8765 18 

src: '33333'
res: '33333'
tok: 8765 1644 

src: '333333'
res: '333333'
tok: 8765 8765 

src: '3333333'
res: '3333333'
tok: 8765 8765 18 

src: '33333333'
res: '33333333'
tok: 8765 8765 1644 

src: '333333333'
res: '333333333'
tok: 8765 8765 8765 

src: 'Cửa Việt'
res: 'Cửa Việt'
tok: 34 91163 101798 

src: 'Hello'
res: 'Hello'
tok: 9906 

src: 'Hello World'
res: 'Hello World'
tok: 9906 4435 

src: 'Hello world'
res: 'Hello world'
tok: 9906 1917 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 9906 11 1917 0 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 9906 11 379 65948 0 2650 527 499 27623 223 949 37046 101067 19000 23182 102301 9263 18136 16 36827 21909 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 1142 220 19 220 27154 4038 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 86 23904 220 22 83 2005 42908 11729 3013 17156 

src: 'Äpfel'
res: 'Äpfel'
tok: 88075 16276 301 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 79862 102118 13373 64571 34694 3114 112203 80112 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 21549 222 98629 241 45358 233 21549 237 45358 224 21549 244 21549 115 21549 253 45358 223 21549 253 21549 95 98629 227 21549 223 21549 249 21549 227 45358 223 21549 231 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 9468 248 222 320 8416 8 27623 114 102470 9468 234 104 31643 320 36773 100166 98634 8 26602 227 320 3323 43465 430 706 1202 1866 4037 8 

Tests passed
````````

</details>

**`models/ggml-vocab-llama-spm.gguf` · PASS**

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-llama-spm.gguf
```

<details>
<summary>Command output · exit 0</summary>

````````text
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

src: ''
res: ''
tok: 

src: '	'
res: '	'
tok: 29871 12 

src: '	
'
res: '	
'
tok: 29871 12 13 

src: '
'
res: '
'
tok: 29871 13 

src: '

'
res: '

'
tok: 29871 13 13 

src: '


'
res: '


'
tok: 29871 13 13 13 

src: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
res: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
tok: 29871 13 29871 13 13 29871 13 13 13 29871 12 29871 12 12 29871 12 13 259 13 1678 13 268 13 418 13 243 162 157 131 313 8945 29897 29871 243 162 155 185 30722 243 162 143 174 30598 313 20787 953 3848 275 16125 630 29897 29871 31681 29871 243 162 169 156 243 162 169 156 29871 29941 29871 29941 29941 29871 29941 29941 29941 29871 29941 29941 29941 29941 29871 29941 29941 29941 29941 29941 29871 29941 29941 29941 29941 29941 29941 29871 29941 29941 29941 29941 29941 29941 29941 29871 29941 29941 29941 29941 29941 29941 29941 29941 29871 29941 29889 29941 29871 29941 636 29941 29871 29941 856 29941 29871 31849 31324 31934 228 162 142 228 161 146 228 162 133 228 161 153 228 161 186 31708 228 162 132 31708 228 161 165 31324 228 161 136 243 162 155 132 1577 30672 31522 30505 11548 31041 30732 29896 29941 29896 29946 29896 29945 29896 30408 30739 448 23648 2751 25512 1538 4851 665 1386 29713 1305 14550 4907 11120 16159 16159 16159 15945 15945 3045 636 6824 6824 6824 8773 8773 8773 306 29915 345 1063 525 29873 1025 540 29915 29879 727 29892 525 1525 366 1854 29973 525 29924 451 1854 306 29915 645 1207 372 29892 525 29928 366 763 777 23429 29973 1334 29915 29963 29872 263 29915 29880 29931 

src: '
 ='
res: '
 ='
tok: 29871 13 353 

src: ' '
res: ' '
tok: 259 

src: '  '
res: '  '
tok: 1678 

src: '   '
res: '   '
tok: 268 

src: '    Hello'
res: '    Hello'
tok: 268 15043 

src: '    Hello
    Hello'
res: '    Hello
    Hello'
tok: 268 15043 13 1678 15043 

src: '   Hello'
res: '   Hello'
tok: 1678 15043 

src: '  Hello'
res: '  Hello'
tok: 259 15043 

src: ' ('
res: ' ('
tok: 29871 313 

src: ' Hello'
res: ' Hello'
tok: 29871 15043 

src: ' Hello World'
res: ' Hello World'
tok: 29871 15043 2787 

src: ' Hello World!'
res: ' Hello World!'
tok: 29871 15043 2787 29991 

src: ' Hello world'
res: ' Hello world'
tok: 29871 15043 3186 

src: ' Hello, world!'
res: ' Hello, world!'
tok: 29871 15043 29892 3186 29991 

src: ' discards'
res: ' discards'
tok: 29871 2313 3163 

src: ' this is 🦙.cpp'
res: ' this is 🦙.cpp'
tok: 29871 445 338 29871 243 162 169 156 29889 8223 

src: '!!!!!!'
res: '!!!!!!'
tok: 1738 6824 21004 

src: '' era'
res: '' era'
tok: 525 3152 

src: '3'
res: '3'
tok: 29871 29941 

src: '33'
res: '33'
tok: 29871 29941 29941 

src: '333'
res: '333'
tok: 29871 29941 29941 29941 

src: '3333'
res: '3333'
tok: 29871 29941 29941 29941 29941 

src: '33333'
res: '33333'
tok: 29871 29941 29941 29941 29941 29941 

src: '333333'
res: '333333'
tok: 29871 29941 29941 29941 29941 29941 29941 

src: '3333333'
res: '3333333'
tok: 29871 29941 29941 29941 29941 29941 29941 29941 

src: '33333333'
res: '33333333'
tok: 29871 29941 29941 29941 29941 29941 29941 29941 29941 

src: '333333333'
res: '333333333'
tok: 29871 29941 29941 29941 29941 29941 29941 29941 29941 29941 

src: 'Cửa Việt'
res: 'Cửa Việt'
tok: 315 228 190 176 29874 10630 30529 29873 

src: 'Hello'
res: 'Hello'
tok: 15043 

src: 'Hello World'
res: 'Hello World'
tok: 15043 2787 

src: 'Hello world'
res: 'Hello world'
tok: 15043 3186 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 15043 29892 3186 29991 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
tok: 15043 29892 343 29915 497 29991 1128 526 366 29871 243 162 155 132 1577 30672 31522 30505 11548 31041 30732 29896 29941 29896 29946 29896 29945 29896 30408 30739 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 474 287 29871 29946 29871 30226 7378 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 281 29900 29946 29947 29871 29955 9161 13535 18031 2176 6905 

src: 'Äpfel'
res: 'Äpfel'
tok: 11585 7810 295 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 1538 4851 665 1386 29713 1305 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 29871 31849 31324 31934 228 162 142 228 161 146 228 162 133 228 161 153 228 161 186 31708 228 162 132 31708 228 161 165 31324 228 161 136 228 161 132 228 161 158 228 161 136 228 162 132 228 161 140 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 29871 243 162 157 131 313 8945 29897 29871 243 162 155 185 30722 243 162 143 174 30598 313 20787 953 3848 275 16125 630 29897 29871 31681 313 6194 953 29877 2397 393 756 967 1914 5993 29897 

Tests passed
````````

</details>

**`models/ggml-vocab-mpt.gguf` · PASS**

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-mpt.gguf
```

<details>
<summary>Command output · exit 0</summary>

````````text
main : reading vocab from: 'models/ggml-vocab-mpt.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 17 key-value pairs and 0 tensors from models/ggml-vocab-mpt.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = mpt
llama_model_loader: - kv   1:                               general.name str              = mpt
llama_model_loader: - kv   2:                         mpt.context_length u32              = 2048
llama_model_loader: - kv   3:                       mpt.embedding_length u32              = 4096
llama_model_loader: - kv   4:                            mpt.block_count u32              = 32
llama_model_loader: - kv   5:                    mpt.feed_forward_length u32              = 16384
llama_model_loader: - kv   6:                   mpt.attention.head_count u32              = 32
llama_model_loader: - kv   7:           mpt.attention.layer_norm_epsilon f32              = 0.000010
llama_model_loader: - kv   8:               mpt.attention.max_alibi_bias f32              = 8.000000
llama_model_loader: - kv   9:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  10:                         tokenizer.ggml.pre str              = mpt
llama_model_loader: - kv  11:                      tokenizer.ggml.tokens arr[str,50432]   = ["<|endoftext|>", "<|padding|>", "!",...
llama_model_loader: - kv  12:                  tokenizer.ggml.token_type arr[i32,50432]   = [3, 3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  13:                      tokenizer.ggml.merges arr[str,50009]   = ["Ġ Ġ", "Ġ t", "Ġ a", "h e", "i n...
llama_model_loader: - kv  14:                tokenizer.ggml.bos_token_id u32              = 0
llama_model_loader: - kv  15:                tokenizer.ggml.eos_token_id u32              = 0
llama_model_loader: - kv  16:            tokenizer.ggml.unknown_token_id u32              = 0
print_info: file format = GGUF V3 (latest)
print_info: file type   = (guessed) all F32
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 2
load: 0 unused tokens
load: control token:      1 '<|padding|>' is not marked as EOG
load: printing all EOG tokens:
load:   - 0 ('<|endoftext|>')
load: special tokens cache size = 180
load: token to piece cache size = 0.2999 MB
print_info: arch                  = mpt
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = BPE
print_info: n_vocab               = 50432
print_info: n_merges              = 50009
print_info: BOS token             = 0 '<|endoftext|>'
print_info: EOS token             = 0 '<|endoftext|>'
print_info: EOT token             = 0 '<|endoftext|>'
print_info: UNK token             = 0 '<|endoftext|>'
print_info: LF token              = 187 'Ċ'
print_info: EOG token             = 0 '<|endoftext|>'
print_info: max token length      = 1024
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

src: ''
res: ''
tok: 

src: '	'
res: '	'
tok: 186 

src: '	
'
res: '	
'
tok: 186 187 

src: '
'
res: '
'
tok: 187 

src: '

'
res: '

'
tok: 535 

src: '


'
res: '


'
tok: 2756 

src: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
res: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
tok: 586 1744 33525 186 209 623 28910 187 50276 187 50275 187 50274 187 50273 187 14931 237 211 313 6320 10 49042 116 325 224 14931 223 106 171 118 226 313 34263 802 13511 261 32147 456 10 3384 239 216 22692 101 236 14931 101 236 495 5922 30057 495 20084 495 26409 30057 20084 495 26409 1610 495 26409 20084 495 15 20 495 537 20 495 1051 20 209 18081 211 18081 116 18081 230 39936 222 18081 226 39936 213 18081 233 18081 117 18081 242 39936 212 18081 242 18081 97 18081 116 18081 216 14931 235 212 3736 15367 41197 13610 19934 41869 21275 1012 1047 18795 40120 20422 241 16081 6877 12880 11514 1068 8713 38177 13396 3415 9925 12559 10453 1389 42011 35033 34842 11202 9739 9739 33021 18963 4672 25561 8220 309 1849 644 686 42618 344 434 627 13 686 1848 368 2119 32 686 46 417 2119 309 1833 1056 352 13 686 37 368 751 690 10331 32 844 8 31516 247 8 77 45 

src: '
 ='
res: '
 ='
tok: 187 426 

src: ' '
res: ' '
tok: 209 

src: '  '
res: '  '
tok: 50276 

src: '   '
res: '   '
tok: 50275 

src: '    Hello'
res: '    Hello'
tok: 50274 12092 

src: '    Hello
    Hello'
res: '    Hello
    Hello'
tok: 50274 12092 187 50274 12092 

src: '   Hello'
res: '   Hello'
tok: 50275 12092 

src: '  Hello'
res: '  Hello'
tok: 50276 12092 

src: ' ('
res: ' ('
tok: 313 

src: ' Hello'
res: ' Hello'
tok: 24387 

src: ' Hello World'
res: ' Hello World'
tok: 24387 3645 

src: ' Hello World!'
res: ' Hello World!'
tok: 24387 3645 2 

src: ' Hello world'
res: ' Hello world'
tok: 24387 1533 

src: ' Hello, world!'
res: ' Hello, world!'
tok: 24387 13 1533 2 

src: ' discards'
res: ' discards'
tok: 1262 2196 

src: ' this is 🦙.cpp'
res: ' this is 🦙.cpp'
tok: 436 310 22692 101 236 15 14161 

src: '!!!!!!'
res: '!!!!!!'
tok: 18963 4672 

src: '' era'
res: '' era'
tok: 8 8685 

src: '3'
res: '3'
tok: 20 

src: '33'
res: '33'
tok: 1610 

src: '333'
res: '333'
tok: 20084 

src: '3333'
res: '3333'
tok: 26409 

src: '33333'
res: '33333'
tok: 1610 20084 

src: '333333'
res: '333333'
tok: 26409 1610 

src: '3333333'
res: '3333333'
tok: 26409 20084 

src: '33333333'
res: '33333333'
tok: 26409 26409 

src: '333333333'
res: '333333333'
tok: 26409 1610 20084 

src: 'Cửa Việt'
res: 'Cửa Việt'
tok: 36 6829 244 66 17721 35177 85 

src: 'Hello'
res: 'Hello'
tok: 12092 

src: 'Hello World'
res: 'Hello World'
tok: 12092 3645 

src: 'Hello world'
res: 'Hello world'
tok: 12092 1533 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 12092 13 1533 2 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 12092 13 340 8 455 2 1359 403 368 49042 212 3736 15367 41197 13610 19934 41869 21275 1012 1047 18795 40120 20422 241 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 728 577 24142 2607 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 88 27244 818 16853 16392 20505 4989 11917 

src: 'Äpfel'
res: 'Äpfel'
tok: 37515 18569 293 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 32520 11514 1068 8713 38177 13396 3415 9925 12559 10453 1389 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 18081 211 18081 116 18081 230 39936 222 18081 226 39936 213 18081 233 18081 117 18081 242 39936 212 18081 242 18081 97 18081 116 18081 216 18081 212 18081 238 18081 216 39936 212 18081 220 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 14931 237 211 313 6320 10 49042 116 325 224 14931 223 106 171 118 226 313 34263 802 13511 261 32147 456 10 3384 239 216 313 7483 802 80 8020 326 556 697 1211 10669 10 

Tests passed
````````

</details>

**`models/ggml-vocab-phi-3.gguf` · PASS**

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-phi-3.gguf
```

<details>
<summary>Command output · exit 0</summary>

````````text
main : reading vocab from: 'models/ggml-vocab-phi-3.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 26 key-value pairs and 0 tensors from models/ggml-vocab-phi-3.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = phi3
llama_model_loader: - kv   1:                               general.name str              = Phi3
llama_model_loader: - kv   2:                        phi3.context_length u32              = 4096
llama_model_loader: - kv   3:  phi3.rope.scaling.original_context_length u32              = 4096
llama_model_loader: - kv   4:                      phi3.embedding_length u32              = 3072
llama_model_loader: - kv   5:                   phi3.feed_forward_length u32              = 8192
llama_model_loader: - kv   6:                           phi3.block_count u32              = 32
llama_model_loader: - kv   7:                  phi3.attention.head_count u32              = 32
llama_model_loader: - kv   8:               phi3.attention.head_count_kv u32              = 32
llama_model_loader: - kv   9:      phi3.attention.layer_norm_rms_epsilon f32              = 0.000010
llama_model_loader: - kv  10:                  phi3.rope.dimension_count u32              = 96
llama_model_loader: - kv  11:                        phi3.rope.freq_base f32              = 10000.000000
llama_model_loader: - kv  12:                          general.file_type u32              = 1
llama_model_loader: - kv  13:                       tokenizer.ggml.model str              = llama
llama_model_loader: - kv  14:                         tokenizer.ggml.pre str              = default
llama_model_loader: - kv  15:                      tokenizer.ggml.tokens arr[str,32064]   = ["<unk>", "<s>", "</s>", "<0x00>", "<...
llama_model_loader: - kv  16:                      tokenizer.ggml.scores arr[f32,32064]   = [-1000.000000, -1000.000000, -1000.00...
llama_model_loader: - kv  17:                  tokenizer.ggml.token_type arr[i32,32064]   = [3, 3, 4, 6, 6, 6, 6, 6, 6, 6, 6, 6, ...
llama_model_loader: - kv  18:                tokenizer.ggml.bos_token_id u32              = 1
llama_model_loader: - kv  19:                tokenizer.ggml.eos_token_id u32              = 32000
llama_model_loader: - kv  20:            tokenizer.ggml.unknown_token_id u32              = 0
llama_model_loader: - kv  21:            tokenizer.ggml.padding_token_id u32              = 32000
llama_model_loader: - kv  22:               tokenizer.ggml.add_bos_token bool             = true
llama_model_loader: - kv  23:               tokenizer.ggml.add_eos_token bool             = false
llama_model_loader: - kv  24:                    tokenizer.chat_template str              = {{ bos_token }}{% for message in mess...
llama_model_loader: - kv  25:               general.quantization_version u32              = 2
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 1
load: 0 unused tokens
load: control token:  32010 '<|user|>' is not marked as EOG
load: control token:  32006 '<|system|>' is not marked as EOG
load: control token:  32003 '<|placeholder2|>' is not marked as EOG
load: control token:  32002 '<|placeholder1|>' is not marked as EOG
load: control token:  32001 '<|assistant|>' is not marked as EOG
load: control token:  32005 '<|placeholder4|>' is not marked as EOG
load: control token:  32004 '<|placeholder3|>' is not marked as EOG
load: control token:  32008 '<|placeholder5|>' is not marked as EOG
load: control token:  32009 '<|placeholder6|>' is not marked as EOG
load: control-looking token:      2 '</s>' was not control-type; this is probably a bug in the model. its type will be overridden
load: control token:      1 '<s>' is not marked as EOG
load: control token:      0 '<unk>' is not marked as EOG
load: printing all EOG tokens:
load:   - 2 ('</s>')
load:   - 32000 ('<|endoftext|>')
load:   - 32007 ('<|end|>')
load: special tokens cache size = 67
load: token to piece cache size = 0.1690 MB
print_info: arch                  = phi3
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = SPM
print_info: n_vocab               = 32064
print_info: n_merges              = 0
print_info: BOS token             = 1 '<s>'
print_info: EOS token             = 32000 '<|endoftext|>'
print_info: EOT token             = 32007 '<|end|>'
print_info: UNK token             = 0 '<unk>'
print_info: PAD token             = 32000 '<|endoftext|>'
print_info: LF token              = 13 '<0x0A>'
print_info: EOG token             = 2 '</s>'
print_info: EOG token             = 32000 '<|endoftext|>'
print_info: EOG token             = 32007 '<|end|>'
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

src: ''
res: ''
tok: 

src: '	'
res: '	'
tok: 29871 12 

src: '	
'
res: '	
'
tok: 29871 12 13 

src: '
'
res: '
'
tok: 29871 13 

src: '

'
res: '

'
tok: 29871 13 13 

src: '


'
res: '


'
tok: 29871 13 13 13 

src: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
res: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
tok: 29871 13 29871 13 13 29871 13 13 13 29871 12 29871 12 12 29871 12 13 259 13 1678 13 268 13 418 13 243 162 157 131 313 8945 29897 29871 243 162 155 185 30722 243 162 143 174 30598 313 20787 953 3848 275 16125 630 29897 29871 31681 29871 243 162 169 156 243 162 169 156 29871 29941 29871 29941 29941 29871 29941 29941 29941 29871 29941 29941 29941 29941 29871 29941 29941 29941 29941 29941 29871 29941 29941 29941 29941 29941 29941 29871 29941 29941 29941 29941 29941 29941 29941 29871 29941 29941 29941 29941 29941 29941 29941 29941 29871 29941 29889 29941 29871 29941 636 29941 29871 29941 856 29941 29871 31849 31324 31934 228 162 142 228 161 146 228 162 133 228 161 153 228 161 186 31708 228 162 132 31708 228 161 165 31324 228 161 136 243 162 155 132 1577 30672 31522 30505 11548 31041 30732 29896 29941 29896 29946 29896 29945 29896 30408 30739 448 23648 2751 25512 1538 4851 665 1386 29713 1305 14550 4907 11120 16159 16159 16159 15945 15945 3045 636 6824 6824 6824 8773 8773 8773 306 29915 345 1063 525 29873 1025 540 29915 29879 727 29892 525 1525 366 1854 29973 525 29924 451 1854 306 29915 645 1207 372 29892 525 29928 366 763 777 23429 29973 1334 29915 29963 29872 263 29915 29880 29931 

src: '
 ='
res: '
 ='
tok: 29871 13 353 

src: ' '
res: ' '
tok: 259 

src: '  '
res: '  '
tok: 1678 

src: '   '
res: '   '
tok: 268 

src: '    Hello'
res: '    Hello'
tok: 268 15043 

src: '    Hello
    Hello'
res: '    Hello
    Hello'
tok: 268 15043 13 1678 15043 

src: '   Hello'
res: '   Hello'
tok: 1678 15043 

src: '  Hello'
res: '  Hello'
tok: 259 15043 

src: ' ('
res: ' ('
tok: 29871 313 

src: ' Hello'
res: ' Hello'
tok: 29871 15043 

src: ' Hello World'
res: ' Hello World'
tok: 29871 15043 2787 

src: ' Hello World!'
res: ' Hello World!'
tok: 29871 15043 2787 29991 

src: ' Hello world'
res: ' Hello world'
tok: 29871 15043 3186 

src: ' Hello, world!'
res: ' Hello, world!'
tok: 29871 15043 29892 3186 29991 

src: ' discards'
res: ' discards'
tok: 29871 2313 3163 

src: ' this is 🦙.cpp'
res: ' this is 🦙.cpp'
tok: 29871 445 338 29871 243 162 169 156 29889 8223 

src: '!!!!!!'
res: '!!!!!!'
tok: 1738 6824 21004 

src: '' era'
res: '' era'
tok: 525 3152 

src: '3'
res: '3'
tok: 29871 29941 

src: '33'
res: '33'
tok: 29871 29941 29941 

src: '333'
res: '333'
tok: 29871 29941 29941 29941 

src: '3333'
res: '3333'
tok: 29871 29941 29941 29941 29941 

src: '33333'
res: '33333'
tok: 29871 29941 29941 29941 29941 29941 

src: '333333'
res: '333333'
tok: 29871 29941 29941 29941 29941 29941 29941 

src: '3333333'
res: '3333333'
tok: 29871 29941 29941 29941 29941 29941 29941 29941 

src: '33333333'
res: '33333333'
tok: 29871 29941 29941 29941 29941 29941 29941 29941 29941 

src: '333333333'
res: '333333333'
tok: 29871 29941 29941 29941 29941 29941 29941 29941 29941 29941 

src: 'Cửa Việt'
res: 'Cửa Việt'
tok: 315 228 190 176 29874 10630 30529 29873 

src: 'Hello'
res: 'Hello'
tok: 15043 

src: 'Hello World'
res: 'Hello World'
tok: 15043 2787 

src: 'Hello world'
res: 'Hello world'
tok: 15043 3186 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 15043 29892 3186 29991 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
tok: 15043 29892 343 29915 497 29991 1128 526 366 29871 243 162 155 132 1577 30672 31522 30505 11548 31041 30732 29896 29941 29896 29946 29896 29945 29896 30408 30739 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 474 287 29871 29946 29871 30226 7378 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 281 29900 29946 29947 29871 29955 9161 13535 18031 2176 6905 

src: 'Äpfel'
res: 'Äpfel'
tok: 11585 7810 295 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 1538 4851 665 1386 29713 1305 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 29871 31849 31324 31934 228 162 142 228 161 146 228 162 133 228 161 153 228 161 186 31708 228 162 132 31708 228 161 165 31324 228 161 136 228 161 132 228 161 158 228 161 136 228 162 132 228 161 140 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 29871 243 162 157 131 313 8945 29897 29871 243 162 155 185 30722 243 162 143 174 30598 313 20787 953 3848 275 16125 630 29897 29871 31681 313 6194 953 29877 2397 393 756 967 1914 5993 29897 

Tests passed
````````

</details>

**`models/ggml-vocab-qwen2.gguf` · PASS**

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-qwen2.gguf
```

<details>
<summary>Command output · exit 0</summary>

````````text
main : reading vocab from: 'models/ggml-vocab-qwen2.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 20 key-value pairs and 0 tensors from models/ggml-vocab-qwen2.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = qwen2
llama_model_loader: - kv   1:                               general.name str              = qwen2
llama_model_loader: - kv   2:                          qwen2.block_count u32              = 32
llama_model_loader: - kv   3:                       qwen2.context_length u32              = 32768
llama_model_loader: - kv   4:                     qwen2.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  qwen2.feed_forward_length u32              = 11008
llama_model_loader: - kv   6:                 qwen2.attention.head_count u32              = 32
llama_model_loader: - kv   7:              qwen2.attention.head_count_kv u32              = 32
llama_model_loader: - kv   8:                       qwen2.rope.freq_base f32              = 1000000.000000
llama_model_loader: - kv   9:     qwen2.attention.layer_norm_rms_epsilon f32              = 0.000001
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  12:                         tokenizer.ggml.pre str              = qwen2
llama_model_loader: - kv  13:                      tokenizer.ggml.tokens arr[str,151936]  = ["!", "\"", "#", "$", "%", "&", "'", ...
llama_model_loader: - kv  14:                  tokenizer.ggml.token_type arr[i32,151936]  = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  15:                      tokenizer.ggml.merges arr[str,151387]  = ["Ġ Ġ", "ĠĠ ĠĠ", "i n", "Ġ t",...
llama_model_loader: - kv  16:                tokenizer.ggml.eos_token_id u32              = 151643
llama_model_loader: - kv  17:            tokenizer.ggml.padding_token_id u32              = 151643
llama_model_loader: - kv  18:                tokenizer.ggml.bos_token_id u32              = 151643
llama_model_loader: - kv  19:                    tokenizer.chat_template str              = {% for message in messages %}{% if lo...
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 2
load: 0 unused tokens
load: control token: 151644 '<|im_start|>' is not marked as EOG
load: control-looking token: 128247 '</s>' was not control-type; this is probably a bug in the model. its type will be overridden
load: printing all EOG tokens:
load:   - 128247 ('</s>')
load:   - 151643 ('<|endoftext|>')
load:   - 151645 ('<|im_end|>')
load: special tokens cache size = 294
load: token to piece cache size = 0.9338 MB
print_info: arch                  = qwen2
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = BPE
print_info: n_vocab               = 151936
print_info: n_merges              = 151387
print_info: BOS token             = 151643 '<|endoftext|>'
print_info: EOS token             = 151643 '<|endoftext|>'
print_info: EOT token             = 151645 '<|im_end|>'
print_info: PAD token             = 151643 '<|endoftext|>'
print_info: LF token              = 198 'Ċ'
print_info: EOG token             = 128247 '</s>'
print_info: EOG token             = 151643 '<|endoftext|>'
print_info: EOG token             = 151645 '<|im_end|>'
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

src: ''
res: ''
tok: 

src: '	'
res: '	'
tok: 197 

src: '	
'
res: '	
'
tok: 1572 

src: '
'
res: '
'
tok: 198 

src: '

'
res: '

'
tok: 271 

src: '


'
res: '


'
tok: 1406 

src: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
res: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
tok: 198 4710 14731 65497 7847 1572 2303 78672 10947 145836 320 8252 8 26525 114 378 235 149921 30543 320 35673 99066 97534 8 25521 227 11162 99 247 149955 220 18 220 18 18 220 18 18 18 220 18 18 18 18 220 18 18 18 18 18 220 18 18 18 18 18 18 220 18 18 18 18 18 18 18 220 18 18 18 18 18 18 18 18 220 18 13 18 220 18 496 18 220 18 1112 18 220 146394 97529 241 44258 233 146568 44258 224 147603 20879 115 146280 44258 223 146280 147272 97529 227 144534 937 104100 18493 22377 99257 16 18 16 19 16 20 16 35727 21216 55460 53237 18658 14144 1456 13073 63471 33594 3038 133178 79012 3355 4605 4605 13874 13874 73594 3014 3014 28149 17085 2928 26610 7646 358 3003 1012 364 83 813 566 594 1052 11 364 787 498 2704 30 364 44 537 2704 358 3278 1281 432 11 364 35 498 1075 1045 15243 30 1205 6 42612 264 63866 43 

src: '
 ='
res: '
 ='
tok: 198 284 

src: ' '
res: ' '
tok: 220 

src: '  '
res: '  '
tok: 256 

src: '   '
res: '   '
tok: 262 

src: '    Hello'
res: '    Hello'
tok: 262 21927 

src: '    Hello
    Hello'
res: '    Hello
    Hello'
tok: 262 21927 198 262 21927 

src: '   Hello'
res: '   Hello'
tok: 256 21927 

src: '  Hello'
res: '  Hello'
tok: 220 21927 

src: ' ('
res: ' ('
tok: 320 

src: ' Hello'
res: ' Hello'
tok: 21927 

src: ' Hello World'
res: ' Hello World'
tok: 21927 4337 

src: ' Hello World!'
res: ' Hello World!'
tok: 21927 4337 0 

src: ' Hello world'
res: ' Hello world'
tok: 21927 1879 

src: ' Hello, world!'
res: ' Hello, world!'
tok: 21927 11 1879 0 

src: ' discards'
res: ' discards'
tok: 2560 2347 

src: ' this is 🦙.cpp'
res: ' this is 🦙.cpp'
tok: 419 374 11162 99 247 13 10821 

src: '!!!!!!'
res: '!!!!!!'
tok: 17085 2928 

src: '' era'
res: '' era'
tok: 6 11385 

src: '3'
res: '3'
tok: 18 

src: '33'
res: '33'
tok: 18 18 

src: '333'
res: '333'
tok: 18 18 18 

src: '3333'
res: '3333'
tok: 18 18 18 18 

src: '33333'
res: '33333'
tok: 18 18 18 18 18 

src: '333333'
res: '333333'
tok: 18 18 18 18 18 18 

src: '3333333'
res: '3333333'
tok: 18 18 18 18 18 18 18 

src: '33333333'
res: '33333333'
tok: 18 18 18 18 18 18 18 18 

src: '333333333'
res: '333333333'
tok: 18 18 18 18 18 18 18 18 18 

src: 'Cửa Việt'
res: 'Cửa Việt'
tok: 34 90063 128324 

src: 'Hello'
res: 'Hello'
tok: 9707 

src: 'Hello World'
res: 'Hello World'
tok: 9707 4337 

src: 'Hello world'
res: 'Hello world'
tok: 9707 1879 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 9707 11 1879 0 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
tok: 9707 11 379 64848 0 2585 525 498 26525 223 937 104100 18493 22377 99257 16 18 16 19 16 20 16 35727 21216 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 1122 220 19 220 26062 3951 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 86 15 19 23 220 22 83 1963 41808 11472 2940 16739 

src: 'Äpfel'
res: 'Äpfel'
tok: 86975 15897 301 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 78762 14144 1456 13073 63471 33594 3038 133178 79012 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 146394 97529 241 44258 233 146568 44258 224 147603 20879 115 146280 44258 223 146280 147272 97529 227 147805 148301 147270 44258 223 146848 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 145836 320 8252 8 26525 114 378 235 149921 30543 320 35673 99066 97534 8 25521 227 320 3243 42365 429 702 1181 1828 3950 8 

Tests passed
````````

</details>

**`models/ggml-vocab-qwen35.gguf` · PASS**

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-qwen35.gguf
```

<details>
<summary>Command output · exit 0</summary>

````````text
main : reading vocab from: 'models/ggml-vocab-qwen35.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 20 key-value pairs and 0 tensors from models/ggml-vocab-qwen35.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = qwen2
llama_model_loader: - kv   1:                               general.name str              = qwen2
llama_model_loader: - kv   2:                          qwen2.block_count u32              = 32
llama_model_loader: - kv   3:                       qwen2.context_length u32              = 32768
llama_model_loader: - kv   4:                     qwen2.embedding_length u32              = 4096
llama_model_loader: - kv   5:                  qwen2.feed_forward_length u32              = 11008
llama_model_loader: - kv   6:                 qwen2.attention.head_count u32              = 32
llama_model_loader: - kv   7:              qwen2.attention.head_count_kv u32              = 32
llama_model_loader: - kv   8:                       qwen2.rope.freq_base f32              = 1000000.000000
llama_model_loader: - kv   9:     qwen2.attention.layer_norm_rms_epsilon f32              = 0.000001
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  12:                         tokenizer.ggml.pre str              = qwen35
llama_model_loader: - kv  13:                      tokenizer.ggml.tokens arr[str,151936]  = ["!", "\"", "#", "$", "%", "&", "'", ...
llama_model_loader: - kv  14:                  tokenizer.ggml.token_type arr[i32,151936]  = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, ...
llama_model_loader: - kv  15:                      tokenizer.ggml.merges arr[str,151387]  = ["Ġ Ġ", "ĠĠ ĠĠ", "i n", "Ġ t",...
llama_model_loader: - kv  16:                tokenizer.ggml.eos_token_id u32              = 151643
llama_model_loader: - kv  17:            tokenizer.ggml.padding_token_id u32              = 151643
llama_model_loader: - kv  18:                tokenizer.ggml.bos_token_id u32              = 151643
llama_model_loader: - kv  19:                    tokenizer.chat_template str              = {% for message in messages %}{% if lo...
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 2
load: 0 unused tokens
load: control token: 151644 '<|im_start|>' is not marked as EOG
load: control-looking token: 128247 '</s>' was not control-type; this is probably a bug in the model. its type will be overridden
load: printing all EOG tokens:
load:   - 128247 ('</s>')
load:   - 151643 ('<|endoftext|>')
load:   - 151645 ('<|im_end|>')
load: special tokens cache size = 294
load: token to piece cache size = 0.9338 MB
print_info: arch                  = qwen2
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = BPE
print_info: n_vocab               = 151936
print_info: n_merges              = 151387
print_info: BOS token             = 151643 '<|endoftext|>'
print_info: EOS token             = 151643 '<|endoftext|>'
print_info: EOT token             = 151645 '<|im_end|>'
print_info: PAD token             = 151643 '<|endoftext|>'
print_info: LF token              = 198 'Ċ'
print_info: EOG token             = 128247 '</s>'
print_info: EOG token             = 151643 '<|endoftext|>'
print_info: EOG token             = 151645 '<|im_end|>'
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

src: ''
res: ''
tok: 

src: '	'
res: '	'
tok: 197 

src: '	
'
res: '	
'
tok: 1572 

src: '
'
res: '
'
tok: 198 

src: '

'
res: '

'
tok: 271 

src: '


'
res: '


'
tok: 1406 

src: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
res: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
tok: 198 4710 14731 65497 7847 1572 2303 78672 10947 145836 320 8252 8 26525 114 378 235 149921 30543 320 35673 99066 97534 8 25521 227 11162 99 247 149955 220 18 220 18 18 220 18 18 18 220 18 18 18 18 220 18 18 18 18 18 220 18 18 18 18 18 18 220 18 18 18 18 18 18 18 220 18 18 18 18 18 18 18 18 220 18 13 18 220 18 496 18 220 18 1112 18 220 146394 97529 241 44258 233 146568 44258 224 147603 20879 115 146280 44258 223 146280 147272 97529 227 144534 937 104100 18493 22377 99257 16 18 16 19 16 20 16 35727 21216 55460 53237 18658 14144 1456 13073 63471 33594 3038 133178 79012 3355 4605 4605 13874 13874 73594 3014 3014 28149 17085 2928 26610 7646 358 3003 1012 364 83 813 566 594 1052 11 364 787 498 2704 30 364 44 537 2704 358 3278 1281 432 11 364 35 498 1075 1045 15243 30 1205 6 42612 264 63866 43 

src: '
 ='
res: '
 ='
tok: 198 284 

src: ' '
res: ' '
tok: 220 

src: '  '
res: '  '
tok: 256 

src: '   '
res: '   '
tok: 262 

src: '    Hello'
res: '    Hello'
tok: 262 21927 

src: '    Hello
    Hello'
res: '    Hello
    Hello'
tok: 262 21927 198 262 21927 

src: '   Hello'
res: '   Hello'
tok: 256 21927 

src: '  Hello'
res: '  Hello'
tok: 220 21927 

src: ' ('
res: ' ('
tok: 320 

src: ' Hello'
res: ' Hello'
tok: 21927 

src: ' Hello World'
res: ' Hello World'
tok: 21927 4337 

src: ' Hello World!'
res: ' Hello World!'
tok: 21927 4337 0 

src: ' Hello world'
res: ' Hello world'
tok: 21927 1879 

src: ' Hello, world!'
res: ' Hello, world!'
tok: 21927 11 1879 0 

src: ' discards'
res: ' discards'
tok: 2560 2347 

src: ' this is 🦙.cpp'
res: ' this is 🦙.cpp'
tok: 419 374 11162 99 247 13 10821 

src: '!!!!!!'
res: '!!!!!!'
tok: 17085 2928 

src: '' era'
res: '' era'
tok: 6 11385 

src: '3'
res: '3'
tok: 18 

src: '33'
res: '33'
tok: 18 18 

src: '333'
res: '333'
tok: 18 18 18 

src: '3333'
res: '3333'
tok: 18 18 18 18 

src: '33333'
res: '33333'
tok: 18 18 18 18 18 

src: '333333'
res: '333333'
tok: 18 18 18 18 18 18 

src: '3333333'
res: '3333333'
tok: 18 18 18 18 18 18 18 

src: '33333333'
res: '33333333'
tok: 18 18 18 18 18 18 18 18 

src: '333333333'
res: '333333333'
tok: 18 18 18 18 18 18 18 18 18 

src: 'Cửa Việt'
res: 'Cửa Việt'
tok: 34 90063 128324 

src: 'Hello'
res: 'Hello'
tok: 9707 

src: 'Hello World'
res: 'Hello World'
tok: 9707 4337 

src: 'Hello world'
res: 'Hello world'
tok: 9707 1879 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 9707 11 1879 0 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
tok: 9707 11 379 64848 0 2585 525 498 26525 223 937 104100 18493 22377 99257 16 18 16 19 16 20 16 35727 21216 

src: 'Vieết Nam'
res: 'Vieết Nam'
tok: 53 645 51580 29974 

src: 'àààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààà'
res: 'àààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààààà'
tok: 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 64 96549 

src: 'é'
res: 'é'
tok: 68 53839 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 1122 220 19 220 26062 3951 

src: 'résumé'
res: 'résumé'
tok: 265 53839 31323 53839 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 86 15 19 23 220 22 83 1963 41808 11472 2940 16739 

src: 'Äpfel'
res: 'Äpfel'
tok: 86975 15897 301 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 78762 14144 1456 13073 63471 33594 3038 133178 79012 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 146394 97529 241 44258 233 146568 44258 224 147603 20879 115 146280 44258 223 146280 147272 97529 227 147805 148301 147270 44258 223 146848 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 145836 320 8252 8 26525 114 378 235 149921 30543 320 35673 99066 97534 8 25521 227 320 3243 42365 429 702 1181 1828 3950 8 

Tests passed
````````

</details>

**`models/ggml-vocab-refact.gguf` · PASS**

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-refact.gguf
```

<details>
<summary>Command output · exit 0</summary>

````````text
main : reading vocab from: 'models/ggml-vocab-refact.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 18 key-value pairs and 0 tensors from models/ggml-vocab-refact.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = refact
llama_model_loader: - kv   1:                               general.name str              = Refact
llama_model_loader: - kv   2:                      refact.context_length u32              = 4096
llama_model_loader: - kv   3:                    refact.embedding_length u32              = 2048
llama_model_loader: - kv   4:                 refact.feed_forward_length u32              = 5632
llama_model_loader: - kv   5:                         refact.block_count u32              = 32
llama_model_loader: - kv   6:                refact.attention.head_count u32              = 32
llama_model_loader: - kv   7:             refact.attention.head_count_kv u32              = 1
llama_model_loader: - kv   8:    refact.attention.layer_norm_rms_epsilon f32              = 0.000010
llama_model_loader: - kv   9:                          general.file_type u32              = 1
llama_model_loader: - kv  10:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  11:                         tokenizer.ggml.pre str              = refact
llama_model_loader: - kv  12:                      tokenizer.ggml.tokens arr[str,49216]   = ["<|endoftext|>", "<fim_prefix>", "<f...
llama_model_loader: - kv  13:                  tokenizer.ggml.token_type arr[i32,49216]   = [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, ...
llama_model_loader: - kv  14:                      tokenizer.ggml.merges arr[str,48891]   = ["Ġ Ġ", "ĠĠ ĠĠ", "ĠĠĠĠ ĠĠ...
llama_model_loader: - kv  15:                tokenizer.ggml.bos_token_id u32              = 0
llama_model_loader: - kv  16:                tokenizer.ggml.eos_token_id u32              = 0
llama_model_loader: - kv  17:            tokenizer.ggml.unknown_token_id u32              = 0
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 2
load: 0 unused tokens
load: control token:     17 '<commit_after>' is not marked as EOG
load: control token:     16 '<commit_msg>' is not marked as EOG
load: control token:     15 '<commit_before>' is not marked as EOG
load: control token:     14 '<empty_output>' is not marked as EOG
load: control token:     13 '<jupyter_output>' is not marked as EOG
load: control token:     12 '<jupyter_code>' is not marked as EOG
load: control token:     11 '<jupyter_text>' is not marked as EOG
load: control token:     10 '<jupyter_start>' is not marked as EOG
load: control token:      9 '<issue_closed>' is not marked as EOG
load: control token:      8 '<issue_comment>' is not marked as EOG
load: control token:      7 '<issue_start>' is not marked as EOG
load: control token:      6 '<gh_stars>' is not marked as EOG
load: control token:      5 '<filename>' is not marked as EOG
load: control token:      3 '<fim_suffix>' is not marked as EOG
load: control token:      2 '<fim_middle>' is not marked as EOG
load: control token:      1 '<fim_prefix>' is not marked as EOG
load: printing all EOG tokens:
load:   - 0 ('<|endoftext|>')
load:   - 4 ('<fim_pad>')
load:   - 18 ('<reponame>')
load: special tokens cache size = 83
load: token to piece cache size = 0.2832 MB
print_info: arch                  = refact
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = BPE
print_info: n_vocab               = 49216
print_info: n_merges              = 48891
print_info: BOS token             = 0 '<|endoftext|>'
print_info: EOS token             = 0 '<|endoftext|>'
print_info: EOT token             = 0 '<|endoftext|>'
print_info: UNK token             = 0 '<|endoftext|>'
print_info: LF token              = 203 'Ċ'
print_info: FIM PRE token         = 1 '<fim_prefix>'
print_info: FIM SUF token         = 3 '<fim_suffix>'
print_info: FIM MID token         = 2 '<fim_middle>'
print_info: FIM PAD token         = 4 '<fim_pad>'
print_info: FIM REP token         = 18 '<reponame>'
print_info: EOG token             = 0 '<|endoftext|>'
print_info: EOG token             = 4 '<fim_pad>'
print_info: EOG token             = 18 '<reponame>'
print_info: max token length      = 512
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

src: ''
res: ''
tok: 

src: '	'
res: '	'
tok: 202 

src: '	
'
res: '	
'
tok: 15773 

src: '
'
res: '
'
tok: 203 

src: '

'
res: '

'
tok: 478 

src: '


'
res: '


'
tok: 2831 

src: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
res: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
tok: 334 719 8878 202 10885 4222 16104 28570 203 3807 253 227 308 4382 27 18458 133 46113 44967 123 13868 308 12565 19775 33071 40824 733 27 41889 5945 118 252 3807 118 252 225 37 225 37 37 225 37 37 37 225 37 37 37 37 225 37 37 37 37 37 225 37 37 37 37 37 37 225 37 37 37 37 37 37 37 225 37 37 37 37 37 37 37 37 225 37 32 37 225 37 497 37 225 37 1179 37 225 14574 227 14574 133 14574 246 30457 238 14574 242 30457 229 14574 249 14574 134 14574 258 30457 228 14574 258 14574 114 14574 133 14574 232 36628 228 1018 4982 13368 2909 9513 17827 35 37 35 38 35 39 35 11873 47838 20921 16623 13028 8372 1039 9446 40242 13852 2053 8949 12531 1520 10700 5881 9592 13299 914 31753 31359 9163 3202 35472 10397 439 4763 2583 330 102 1455 938 1182 2017 30 330 613 844 3654 49 330 63 646 3654 439 4621 1930 561 30 330 54 844 2124 1629 35993 49 2688 25 7709 312 25 94 62 

src: '
 ='
res: '
 ='
tok: 203 280 

src: ' '
res: ' '
tok: 225 

src: '  '
res: '  '
tok: 261 

src: '   '
res: '   '
tok: 264 

src: '    Hello'
res: '    Hello'
tok: 264 12000 

src: '    Hello
    Hello'
res: '    Hello
    Hello'
tok: 264 12000 284 12000 

src: '   Hello'
res: '   Hello'
tok: 261 12000 

src: '  Hello'
res: '  Hello'
tok: 225 12000 

src: ' ('
res: ' ('
tok: 308 

src: ' Hello'
res: ' Hello'
tok: 12000 

src: ' Hello World'
res: ' Hello World'
tok: 12000 10896 

src: ' Hello World!'
res: ' Hello World!'
tok: 12000 10896 19 

src: ' Hello world'
res: ' Hello world'
tok: 12000 5788 

src: ' Hello, world!'
res: ' Hello, world!'
tok: 12000 30 5788 19 

src: ' discards'
res: ' discards'
tok: 1214 12258 

src: ' this is 🦙.cpp'
res: ' this is 🦙.cpp'
tok: 458 438 5945 118 252 32 3766 

src: '!!!!!!'
res: '!!!!!!'
tok: 9163 3202 

src: '' era'
res: '' era'
tok: 25 34666 

src: '3'
res: '3'
tok: 37 

src: '33'
res: '33'
tok: 37 37 

src: '333'
res: '333'
tok: 37 37 37 

src: '3333'
res: '3333'
tok: 37 37 37 37 

src: '33333'
res: '33333'
tok: 37 37 37 37 37 

src: '333333'
res: '333333'
tok: 37 37 37 37 37 37 

src: '3333333'
res: '3333333'
tok: 37 37 37 37 37 37 37 

src: '33333333'
res: '33333333'
tok: 37 37 37 37 37 37 37 37 

src: '333333333'
res: '333333333'
tok: 37 37 37 37 37 37 37 37 37 

src: 'Cửa Việt'
res: 'Cửa Việt'
tok: 53 33934 83 33217 17102 102 

src: 'Hello'
res: 'Hello'
tok: 8279 

src: 'Hello World'
res: 'Hello World'
tok: 8279 10896 

src: 'Hello world'
res: 'Hello world'
tok: 8279 5788 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 8279 30 5788 19 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 8279 30 533 25 464 19 4971 884 844 18458 228 1018 4982 13368 2909 9513 17827 35 37 35 38 35 39 35 11873 47838 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 4833 225 38 225 143 140 17723 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 105 34 38 42 225 41 102 1707 12530 10180 1479 8278 

src: 'Äpfel'
res: 'Äpfel'
tok: 144 231 7132 342 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 39862 8372 1039 9446 40242 13852 2053 8949 12531 1520 10700 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 14574 227 14574 133 14574 246 30457 238 14574 242 30457 229 14574 249 14574 134 14574 258 30457 228 14574 258 14574 114 14574 133 14574 232 14574 228 14574 254 14574 232 30457 228 14574 236 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 3807 253 227 308 4382 27 18458 133 46113 44967 123 13868 308 12565 19775 33071 40824 733 27 41889 308 2585 22680 688 1401 2819 4369 2404 27 

Tests passed
````````

</details>

**`models/ggml-vocab-starcoder.gguf` · PASS**

```sh
/usr/bin/test-tokenizer-0 models/ggml-vocab-starcoder.gguf
```

<details>
<summary>Command output · exit 0</summary>

````````text
main : reading vocab from: 'models/ggml-vocab-starcoder.gguf'
ggml_cuda_init: failed to initialize ROCm: no ROCm-capable device is detected
load_backend: loaded ROCm backend from /usr/lib64/ggml/libggml-hip.so
load_backend: loaded CPU backend from /usr/lib64/ggml/libggml-cpu-icelake.so
llama_model_loader: loaded meta data with 19 key-value pairs and 0 tensors from models/ggml-vocab-starcoder.gguf (version GGUF V3 (latest))
llama_model_loader: Dumping metadata keys/values. Note: KV overrides do not apply in this output.
llama_model_loader: - kv   0:                       general.architecture str              = starcoder2
llama_model_loader: - kv   1:                               general.name str              = starcoder
llama_model_loader: - kv   2:                     starcoder2.block_count u32              = 30
llama_model_loader: - kv   3:                  starcoder2.context_length u32              = 16384
llama_model_loader: - kv   4:                starcoder2.embedding_length u32              = 3072
llama_model_loader: - kv   5:             starcoder2.feed_forward_length u32              = 12288
llama_model_loader: - kv   6:            starcoder2.attention.head_count u32              = 24
llama_model_loader: - kv   7:         starcoder2.attention.head_count_kv u32              = 2
llama_model_loader: - kv   8:                  starcoder2.rope.freq_base f32              = 999999.437500
llama_model_loader: - kv   9:    starcoder2.attention.layer_norm_epsilon f32              = 0.000010
llama_model_loader: - kv  10:                          general.file_type u32              = 1
llama_model_loader: - kv  11:                       tokenizer.ggml.model str              = gpt2
llama_model_loader: - kv  12:                         tokenizer.ggml.pre str              = starcoder
llama_model_loader: - kv  13:                      tokenizer.ggml.tokens arr[str,49152]   = ["<|endoftext|>", "<fim_prefix>", "<f...
llama_model_loader: - kv  14:                  tokenizer.ggml.token_type arr[i32,49152]   = [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, ...
llama_model_loader: - kv  15:                      tokenizer.ggml.merges arr[str,48872]   = ["Ġ Ġ", "ĠĠ ĠĠ", "ĠĠĠĠ ĠĠ...
llama_model_loader: - kv  16:                tokenizer.ggml.bos_token_id u32              = 0
llama_model_loader: - kv  17:                tokenizer.ggml.eos_token_id u32              = 0
llama_model_loader: - kv  18:            tokenizer.ggml.unknown_token_id u32              = 0
print_info: file format = GGUF V3 (latest)
print_info: file type   = F16
print_info: file size   = 0.00 MiB (-nan BPW) 
init_tokenizer: initializing tokenizer for type 2
load: 0 unused tokens
load: control token:     37 '<PASSWORD>' is not marked as EOG
load: control token:     36 '<KEY>' is not marked as EOG
load: control token:     35 '<EMAIL>' is not marked as EOG
load: control token:     34 '<NAME>' is not marked as EOG
load: control token:     33 '<pr_diff_hunk_comment_line>' is not marked as EOG
load: control token:     32 '<pr_in_reply_to_comment_id>' is not marked as EOG
load: control token:     31 '<pr_in_reply_to_review_id>' is not marked as EOG
load: control token:     30 '<pr_review_comment>' is not marked as EOG
load: control token:     29 '<pr_review_state>' is not marked as EOG
load: control token:     28 '<pr_review>' is not marked as EOG
load: control token:     27 '<pr_event_id>' is not marked as EOG
load: control token:     26 '<pr_comment>' is not marked as EOG
load: control token:     25 '<pr_diff_hunk>' is not marked as EOG
load: control token:     24 '<pr_diff>' is not marked as EOG
load: control token:     23 '<pr_base_code>' is not marked as EOG
load: control token:     22 '<pr_file>' is not marked as EOG
load: control token:     21 '<pr_base>' is not marked as EOG
load: control token:     20 '<pr_is_merged>' is not marked as EOG
load: control token:     19 '<pr_status>' is not marked as EOG
load: control token:     18 '<pr>' is not marked as EOG
load: control token:     17 '<intermediate_to_code>' is not marked as EOG
load: control token:     16 '<code_to_intermediate>' is not marked as EOG
load: control token:     15 '<empty_output>' is not marked as EOG
load: control token:     14 '<jupyter_script>' is not marked as EOG
load: control token:     13 '<jupyter_output>' is not marked as EOG
load: control token:     12 '<jupyter_code>' is not marked as EOG
load: control token:     11 '<jupyter_text>' is not marked as EOG
load: control token:     10 '<jupyter_start>' is not marked as EOG
load: control token:      9 '<issue_closed>' is not marked as EOG
load: control token:      8 '<issue_comment>' is not marked as EOG
load: control token:      7 '<issue_start>' is not marked as EOG
load: control token:      6 '<file_sep>' is not marked as EOG
load: control token:      5 '<repo_name>' is not marked as EOG
load: control token:      3 '<fim_suffix>' is not marked as EOG
load: control token:      2 '<fim_middle>' is not marked as EOG
load: control token:      1 '<fim_prefix>' is not marked as EOG
load: printing all EOG tokens:
load:   - 0 ('<|endoftext|>')
load:   - 4 ('<fim_pad>')
load: special tokens cache size = 38
load: token to piece cache size = 0.2828 MB
print_info: arch                  = starcoder2
print_info: vocab_only            = 1
print_info: no_alloc              = 0
print_info: vocab type            = BPE
print_info: n_vocab               = 49152
print_info: n_merges              = 48872
print_info: BOS token             = 0 '<|endoftext|>'
print_info: EOS token             = 0 '<|endoftext|>'
print_info: EOT token             = 0 '<|endoftext|>'
print_info: UNK token             = 0 '<|endoftext|>'
print_info: LF token              = 222 'Ċ'
print_info: FIM PRE token         = 1 '<fim_prefix>'
print_info: FIM SUF token         = 3 '<fim_suffix>'
print_info: FIM MID token         = 2 '<fim_middle>'
print_info: FIM PAD token         = 4 '<fim_pad>'
print_info: EOG token             = 0 '<|endoftext|>'
print_info: EOG token             = 4 '<fim_pad>'
print_info: max token length      = 512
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

src: ''
res: ''
tok: 

src: '	'
res: '	'
tok: 221 

src: '	
'
res: '	
'
tok: 15767 

src: '
'
res: '
'
tok: 222 

src: '

'
res: '

'
tok: 499 

src: '


'
res: '


'
tok: 3067 

src: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁 ?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
res: '
 

 


 	 		 	
  
   
    
     
🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ 🦙🦙 3 33 333 3333 33333 333333 3333333 33333333 3.3 3..3 3...3 កាន់តែពិសេសអាច😁?我想在apple工作1314151天～ ------======= нещо на Български ''''''```````""""......!!!!!!?????? I've been 'told he's there, 'RE you sure? 'M not sure I'll make it, 'D you like some tea? We'Ve a'lL'
tok: 353 736 8886 221 10883 4238 16101 28540 222 3822 272 246 327 4434 46 18445 152 46030 45022 142 13878 327 12585 19884 33773 40920 751 46 41839 5954 137 271 3822 137 271 244 56 244 56 56 244 56 56 56 244 56 56 56 56 244 56 56 56 56 56 244 56 56 56 56 56 56 244 56 56 56 56 56 56 56 244 56 56 56 56 56 56 56 56 244 56 51 56 244 56 516 56 244 56 1198 56 244 14566 246 14566 152 14566 265 30428 257 14566 261 30428 248 14566 268 14566 153 14566 277 30428 247 14566 277 14566 133 14566 152 14566 251 36570 247 1037 4995 13379 2924 9515 17823 54 56 54 57 54 58 54 11904 47892 20895 16625 13047 8389 1059 9504 40216 13858 2073 8983 12571 1539 10721 5918 9643 13298 932 31723 31330 9221 3226 35426 10400 457 4783 2602 349 121 1477 957 1200 2038 49 349 632 863 3673 68 349 82 666 3673 457 4650 1949 580 49 349 73 863 2144 1649 35941 68 2726 44 7728 331 44 113 81 

src: '
 ='
res: '
 ='
tok: 222 299 

src: ' '
res: ' '
tok: 244 

src: '  '
res: '  '
tok: 280 

src: '   '
res: '   '
tok: 283 

src: '    Hello'
res: '    Hello'
tok: 283 12009 

src: '    Hello
    Hello'
res: '    Hello
    Hello'
tok: 283 12009 303 12009 

src: '   Hello'
res: '   Hello'
tok: 280 12009 

src: '  Hello'
res: '  Hello'
tok: 244 12009 

src: ' ('
res: ' ('
tok: 327 

src: ' Hello'
res: ' Hello'
tok: 12009 

src: ' Hello World'
res: ' Hello World'
tok: 12009 10914 

src: ' Hello World!'
res: ' Hello World!'
tok: 12009 10914 38 

src: ' Hello world'
res: ' Hello world'
tok: 12009 5810 

src: ' Hello, world!'
res: ' Hello, world!'
tok: 12009 49 5810 38 

src: ' discards'
res: ' discards'
tok: 1236 12266 

src: ' this is 🦙.cpp'
res: ' this is 🦙.cpp'
tok: 477 458 5954 137 271 51 3779 

src: '!!!!!!'
res: '!!!!!!'
tok: 9221 3226 

src: '' era'
res: '' era'
tok: 44 34719 

src: '3'
res: '3'
tok: 56 

src: '33'
res: '33'
tok: 56 56 

src: '333'
res: '333'
tok: 56 56 56 

src: '3333'
res: '3333'
tok: 56 56 56 56 

src: '33333'
res: '33333'
tok: 56 56 56 56 56 

src: '333333'
res: '333333'
tok: 56 56 56 56 56 56 

src: '3333333'
res: '3333333'
tok: 56 56 56 56 56 56 56 

src: '33333333'
res: '33333333'
tok: 56 56 56 56 56 56 56 56 

src: '333333333'
res: '333333333'
tok: 56 56 56 56 56 56 56 56 56 

src: 'Cửa Việt'
res: 'Cửa Việt'
tok: 72 34269 102 33245 17234 121 

src: 'Hello'
res: 'Hello'
tok: 8302 

src: 'Hello World'
res: 'Hello World'
tok: 8302 10914 

src: 'Hello world'
res: 'Hello world'
tok: 8302 5810 

src: 'Hello, world!'
res: 'Hello, world!'
tok: 8302 49 5810 38 

src: 'Hello, y'all! How are you 😁 ?我想在apple工作1314151天～'
res: 'Hello, y'all! How are you 😁?我想在apple工作1314151天～'
tok: 8302 49 553 44 483 38 4998 904 863 18445 247 1037 4995 13379 2924 9515 17823 54 56 54 57 54 58 54 11904 47892 

src: 'ied 4 ½ months'
res: 'ied 4 ½ months'
tok: 4850 244 57 244 162 159 17722 

src: 'w048 7tuijk dsdfhu'
res: 'w048 7tuijk dsdfhu'
tok: 124 53 57 61 244 60 121 1726 12568 10240 1519 8290 

src: 'Äpfel'
res: 'Äpfel'
tok: 163 250 7146 361 

src: 'нещо на Български'
res: 'нещо на Български'
tok: 39916 8389 1059 9504 40216 13858 2073 8983 12571 1539 10721 

src: 'កាន់តែពិសេសអាចខលចេញ'
res: 'កាន់តែពិសេសអាចខលចេញ'
tok: 14566 246 14566 152 14566 265 30428 257 14566 261 30428 248 14566 268 14566 153 14566 277 30428 247 14566 277 14566 133 14566 152 14566 251 14566 247 14566 273 14566 251 30428 247 14566 255 

src: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
res: '🚀 (normal) 😶‍🌫️ (multiple emojis concatenated) ✅ (only emoji that has its own token)'
tok: 3822 272 246 327 4434 46 18445 152 46030 45022 142 13878 327 12585 19884 33773 40920 751 46 41839 327 2605 22716 708 1421 2840 4387 2421 46 

Tests passed
````````

</details>
