# llama-cpp · riscv64 · ROCm ON

<a id="rocm-on-10"></a>

## 10. test-chat · PASS

Format chat messages.

```sh
/usr/bin/test-chat
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](../output/rocm-riscv64-on-10.log.gz)

````text
srv  server_chat_: unsupported Responses tool type 'web_search' skipped
srv  server_chat_: unsupported Responses tool type 'image_generation' skipped
srv  server_chat_: unsupported Responses tool type 'mcp' skipped
srv  server_chat_: unsupported Responses tool type 'namespace' skipped
srv  server_chat_: unsupported Responses tool type 'web_search' skipped
srv  server_chat_: unsupported Responses tool type 'image_generation' skipped
srv  server_chat_: unsupported Responses tool type 'mcp' skipped
srv  server_chat_: unsupported Responses tool type 'namespace' skipped
Test 1 passed: developer role changed to system
render_message_to_json: Neither string content nor typed content is supported by the template. This is unexpected and may lead to issues.
TranslateGemma: source_lang_code not set in chat_template_kwargs, defaulting to en-GB
TranslateGemma: target_lang_code not set in chat_template_kwargs, defaulting to en-GB
render_message_to_json: Neither string content nor typed content is supported by the template. This is unexpected and may lead to issues.
render_message_to_json: Neither string content nor typed content is supported by the template. This is unexpected and may lead to issues.
render_message_to_json: Neither string content nor typed content is supported by the template. This is unexpected and may lead to issues.
common_chat_peg_parse: unparsed peg-native output: {"unknown":{"arg1":1}}]<|tools_suffix|>
common_chat_peg_parse: unparsed peg-native output: {"special_function" {"arg1":1}}]<|tools_suffix|>
common_chat_peg_parse: unparsed peg-native output: {"special_function":{"arg1":1},"special_function":{"arg1":2}}]<|tools_suffix|>

\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
I'm
thinking
</think>

Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
I'm
thinking
</think>

Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
I'm
thinking
</think>

<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>
<tool_call>
<function=special_function_with_opt>
<parameter=arg1>
1
</parameter>
<parameter=arg2>
2
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
<tool_call>
<function=python>
<parameter=code>
def hello():
    print("Hello, world!")

hello()
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
<tool_call>
<function=edit>
<parameter=filename>
foo.c
</parameter>
<parameter=oldString>
#iclunde
</parameter>
<parameter=newString>
#include
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
<tool_call>
<function=edit>
<parameter=filename>
foo.c
</parameter>
<parameter=oldString>
#iclunde
</parameter>
<parameter=newString>
#include

</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
<tool_call>
<function=python>
<parameter=code>
    print("Hello, world!")
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
I need to output the invoice details in JSON
</think>

{"amount": 123.45, "date": "2025-12-03"}


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
I need to output the invoice details in JSON
</think>

{"amount": 123.45, "date": "2025-12-03"}


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
<tool_call>
<function=run_in_terminal>
<parameter=command>
pwd
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
Need to inspect the current directory.
<tool_call>
<function=run_in_terminal>
<parameter=command>
pwd
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
<tool_call>
<function=empty_args>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
<tool_call>
<function=empty_args_no_props>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
<think>

</think>

<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
</think>

<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
</think>

<tool_call>
<function=run_in_terminal>
<parameter=command>
pwd
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
</think>

Let me inspect the current directory.
<tool_call>
<function=run_in_terminal>
<parameter=command>
pwd
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
</think>

Let me inspect the current directory.
<tool_call>
<function=run_in_terminal>
<parameter=command>
pwd
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
I should inspect the directory.
</think>

Let me inspect it now.
<tool_call>
<function=run_in_terminal>
<parameter=command>
pwd
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
 thinking
</think>

Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
I need to run a terminal command.
</think>

<tool_call>
<function=run_in_terminal>
<parameter=command>
pwd
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
I need to run a terminal command.
</think>

Let me inspect the current directory.
<tool_call>
<function=run_in_terminal>
<parameter=command>
pwd
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3.5-4B.jinja, tokenized]\x1b[0m
</think>

<tool_call>
<function=run_in_terminal>
<parameter=command>
pwd
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen4-35B-A3B.jinja, tokenized]\x1b[0m
I'm
thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Qwen4-35B-A3B.jinja, tokenized]\x1b[0m
I'm
thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Qwen4-35B-A3B.jinja, tokenized]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Qwen4-35B-A3B.jinja, tokenized]\x1b[0m
I'm
thinking</think><tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen4-35B-A3B.jinja, tokenized]\x1b[0m
<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call><tool_call>
<function=special_function_with_opt>
<parameter=arg1>
1
</parameter>
<parameter=arg2>
2
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen4-35B-A3B.jinja, tokenized]\x1b[0m
<tool_call>
<function=edit>
<parameter=filename>
foo.cpp
</parameter>
<parameter=newString>
</parameter>
<parameter=oldString>
foo
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen4-35B-A3B.jinja, tokenized]\x1b[0m
<tool_call>
<function=edit>
<parameter=filename>
foo.cpp
</parameter>
<parameter=newString>

</parameter>
<parameter=oldString>
foo
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen4-35B-A3B.jinja, tokenized]\x1b[0m
I need to output the invoice details in JSON</think>{"amount": 123.45, "date": "2025-12-03"}


\x1b[38;5;126m[models/templates/mistralai-Ministral-3-14B-Reasoning-2512.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/mistralai-Ministral-3-14B-Reasoning-2512.jinja]\x1b[0m
[THINK]I'm
thinking[/THINK]Hello, world!
What's up?


\x1b[38;5;126m[models/templates/mistralai-Ministral-3-14B-Reasoning-2512.jinja]\x1b[0m
[THINK]I'm
thinking[/THINK]Hello, world!
What's up?


\x1b[38;5;126m[models/templates/mistralai-Ministral-3-14B-Reasoning-2512.jinja]\x1b[0m
[TOOL_CALLS]special_function[ARGS]{"arg1":1}


\x1b[38;5;126m[models/templates/mistralai-Ministral-3-14B-Reasoning-2512.jinja]\x1b[0m
[THINK]I'm
thinking[/THINK][TOOL_CALLS]special_function[ARGS]{"arg1":1}


\x1b[38;5;126m[models/templates/mistralai-Ministral-3-14B-Reasoning-2512.jinja]\x1b[0m
[THINK]I'm
thinking[TOOL_CALLS]special_function[ARGS]{"arg1":1}


\x1b[38;5;126m[models/templates/mistralai-Ministral-3-14B-Reasoning-2512.jinja]\x1b[0m
[TOOL_CALLS]special_function[ARGS]{"arg1": 1}[TOOL_CALLS]special_function_with_opt[ARGS]{"arg1": 1, "arg2": 2}


\x1b[38;5;126m[models/templates/mistralai-Ministral-3-14B-Reasoning-2512.jinja]\x1b[0m
[THINK]I need to output the invoice details in JSON[/THINK]```json
{"amount": 123.45, "date": "2025-12-03"}
```


\x1b[38;5;126m[models/templates/mistralai-Ministral-3-14B-Reasoning-2512.jinja]\x1b[0m
[THINK]I need to output the invoice details in JSON[/THINK]```json
{"amount": 123.45, "date": "2025-12-03"}
```


\x1b[38;5;126m[models/templates/mistralai-Ministral-3-14B-Reasoning-2512.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/mistralai-Ministral-3-14B-Reasoning-2512.jinja]\x1b[0m
 thinking[/THINK]Hello, world!
What's up?


\x1b[38;5;126m[models/templates/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja, tokenized]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja, tokenized]\x1b[0m
I'm
thinking
</think>
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja, tokenized]\x1b[0m
I'm
thinking
</think>
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja, tokenized]\x1b[0m
<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>



\x1b[38;5;126m[models/templates/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja, tokenized]\x1b[0m
I'm
thinking
</think>
<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>



\x1b[38;5;126m[models/templates/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja, tokenized]\x1b[0m
<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>
<tool_call>
<function=special_function_with_opt>
<parameter=arg1>
1
</parameter>
<parameter=arg2>
2
</parameter>
</function>
</tool_call>



\x1b[38;5;126m[models/templates/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja, tokenized]\x1b[0m
<tool_call>
<function=python>
<parameter=code>
def hello():
    print("Hello, world!")

hello()
</parameter>
</function>
</tool_call>



\x1b[38;5;126m[models/templates/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja, tokenized]\x1b[0m
I need to output the invoice details in JSON
</think>
{"amount": 123.45, "date": "2025-12-03"}


\x1b[38;5;126m[models/templates/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja, tokenized]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16.jinja, tokenized]\x1b[0m
 thinking
</think>
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja]\x1b[0m
<|START_RESPONSE|>Hello, world!
What's up?<|END_RESPONSE|>


\x1b[38;5;126m[models/templates/CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja]\x1b[0m
<|START_THINKING|>I'm
thinking<|END_THINKING|><|START_RESPONSE|>Hello, world!
What's up?<|END_RESPONSE|>


\x1b[38;5;126m[models/templates/CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja]\x1b[0m
<|START_THINKING|>I'm
thinking<|END_THINKING|><|START_RESPONSE|>Hello, world!
What's up?<|END_RESPONSE|>


\x1b[38;5;126m[models/templates/CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja]\x1b[0m
<|START_THINKING|>I'm
thinking<|END_THINKING|><|START_ACTION|>[
    {"tool_call_id": "0", "tool_name": "special_function", "parameters": {"arg1": 1}}
]<|END_ACTION|>


\x1b[38;5;126m[models/templates/CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja]\x1b[0m
<|START_THINKING|>I'm
thinking<|END_THINKING|><|START_ACTION|>[
    {"tool_call_id": "0", "tool_name": "special_function", 


\x1b[38;5;126m[models/templates/CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja]\x1b[0m
<|START_THINKING|><|END_THINKING|><|START_ACTION|>[
    {"tool_call_id": "0", "tool_name": "special_function", "parameters": {"arg1": 1}}
]<|END_ACTION|>


\x1b[38;5;126m[models/templates/Cohere2MoE.jinja]\x1b[0m
I'm
thinking<|END_THINKING|><|START_TEXT|>Hello, world!
What's up?<|END_TEXT|>


\x1b[38;5;126m[models/templates/Cohere2MoE.jinja]\x1b[0m
I'm
thinking<|END_THINKING|><|START_TEXT|>Hello, world!
What's up?<|END_TEXT|>


\x1b[38;5;126m[models/templates/Cohere2MoE.jinja]\x1b[0m
<|END_THINKING|><|START_TEXT|>Hello, world!
What's up?<|END_TEXT|>


\x1b[38;5;126m[models/templates/Cohere2MoE.jinja]\x1b[0m
I need to output the invoice details in JSON<|END_THINKING|><|START_TEXT|>{"amount": 123.45, "date": "2025-12-03"}<|END_TEXT|>


\x1b[38;5;126m[models/templates/Cohere2MoE.jinja]\x1b[0m
I'm
thinking<|END_THINKING|><|START_ACTION|>[
    {"tool_call_id": "0", "tool_name": "special_function", "parameters": {"arg1": 1}}
]<|END_ACTION|>


\x1b[38;5;126m[models/templates/Cohere2MoE.jinja]\x1b[0m
<|END_THINKING|><|START_ACTION|>[
    {"tool_call_id": "0", "tool_name": "special_function", "parameters": {"arg1": 1}}
]<|END_ACTION|>


\x1b[38;5;126m[models/templates/Cohere2MoE.jinja]\x1b[0m
<|END_THINKING|><|START_ACTION|>[
    {"tool_call_id": "0", "tool_name": "todo_list", "parameters": {"todos": ["buy milk", "walk dog"]}}
]<|END_ACTION|>


\x1b[38;5;126m[models/templates/Cohere2MoE.jinja]\x1b[0m
I'm
thinking<|END_THINKING|><|START_ACTION|>[
    {"tool_call_id": "0", "tool_name": "special_function", "parameters": {"arg1": 1}},
    {"tool_call_id": "1", "tool_name": "python", "parameters": {"code": "print('hey')"}}
]<|END_ACTION|>


\x1b[38;5;126m[models/templates/Cohere2MoE.jinja]\x1b[0m
I'm
thinking<|END_THINKING|><|START_TEXT|>Hello, world!
What's up?<|END_TEXT|>


\x1b[38;5;126m[models/templates/Cohere2MoE.jinja]\x1b[0m
I'm
thinking<|END_THINKING|><|START_ACTION|>[
    {"tool_call_id": "0", "tool_name": "special_function", 


\x1b[38;5;126m[models/templates/google-gemma-2-2b-it.jinja]\x1b[0m
Hello, world!


\x1b[38;5;126m[models/templates/google-gemma-2-2b-it.jinja]\x1b[0m
Line 1
Line 2
Line 3


\x1b[38;5;126m[models/templates/google-gemma-2-2b-it.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
Hello, world!


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|channel>thought
I'm
thinking<channel|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|channel>thought<channel|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|channel>thought
I'm
thinking<channel|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:get_time{city:<|"|>London<|"|>}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:get_time{city:<|"|>San Francisco<|"|>}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:empty_args{}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
Hello, world!
What's up?<|tool_call>call:get_time{city:<|"|>Paris<|"|>}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:get_time{city:<|"|>Paris<|"|>}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|channel>thought
I'm
thinking<channel|><|tool_call>call:get_time{city:<|"|>Paris<|"|>}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|channel>thought
I'm
thinking<|tool_call>call:get_time{city:<|"|>Paris<|"|>}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:get_time{city:<|"|>London<|"|>}<tool_call|><|tool_call>call:get_weather{city:<|"|>Paris<|"|>}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:special_function{arg1:42}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:special_function{arg1:-7}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:amount{orig:3.14}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:toggle{enabled:true}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:toggle{enabled:false}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:set_nullable{value:null}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:todo_list{todos:[<|"|>buy milk<|"|>,<|"|>walk dog<|"|>]}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:set_config{config:{theme:<|"|>dark<|"|>,count:3}}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:todo_list{todos:[]}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:set_config{config:{}}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:amount{orig:1.5e10}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:shape{edits:[{newText:<|"|>b<|"|>,oldText:<|"|>a<|"|>}],path:<|"|>f.c<|"|>}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:shape{count:3,edits:[],headers:{<|"|>accept:lang<|"|>:<|"|>en<|"|>,'content-type':<|"|>text<|"|>},mode:<|"|>fast<|"|>,options:{b:1,a:[true]},path:<|"|>f<|"|>}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|tool_call>call:shape{edits:[],headers:{"content-type":<|"|>text<|"|>},path:<|"|>f<|"|>}<tool_call|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|channel>thought
<channel|>Hello, world!
What's up?<channel|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|channel>thought
<channel|>Hello, world!
What's up?<|channel>thought
<channel|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|channel>thought
<channel|>Hello, world!
What's up?<|channel>thought
<channel|><channel|>


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
<|channel><|channel>thought
<channel|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/google-gemma-4-31B-it.jinja, tokenized]\x1b[0m
 thinking<channel|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Qwen-QwQ-32B.jinja]\x1b[0m
Let me think about this...
</think>
The answer is 42.


\x1b[38;5;126m[models/templates/Qwen-QwQ-32B.jinja]\x1b[0m
</think>Hello, world!


\x1b[38;5;126m[models/templates/Qwen-QwQ-32B.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/Qwen-QwQ-32B.jinja]\x1b[0m
 thinking
</think>
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/NousResearch-Hermes-2-Pro-Llama-3-8B-tool_use.jinja]\x1b[0m
<tool_call>
{"name": "special_function", "arguments": {"arg1": 1}}</tool_call>


\x1b[38;5;126m[models/templates/NousResearch-Hermes-2-Pro-Llama-3-8B-tool_use.jinja]\x1b[0m
Hello, world!
What's up?<tool_call>
{"name": "special_function", "arguments": {"arg1": 1}}</tool_call>


\x1b[38;5;126m[models/templates/NousResearch-Hermes-2-Pro-Llama-3-8B-tool_use.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/google-gemma-2-2b-it.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/ibm-granite-granite-3.3-2B-Instruct.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/ibm-granite-granite-3.3-2B-Instruct.jinja]\x1b[0m
<think>I'm
thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/ibm-granite-granite-3.3-2B-Instruct.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/ibm-granite-granite-3.3-2B-Instruct.jinja]\x1b[0m
 thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/ibm-granite-granite-4.0.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/ibm-granite-granite-4.0.jinja]\x1b[0m
<tool_call>
{"name": "special_function", "arguments": {"arg1": 1}}
</tool_call>


\x1b[38;5;126m[models/templates/ibm-granite-granite-4.0.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/ibm-granite-granite-4.1.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/ibm-granite-granite-4.1.jinja]\x1b[0m
<tool_call>
{"name": "special_function", "arguments": {"arg1": 1}}
</tool_call>


\x1b[38;5;126m[models/templates/ByteDance-Seed-OSS.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/ByteDance-Seed-OSS.jinja]\x1b[0m
<seed:think>I'm thinking about the answer</seed:think>
Hello, world!


\x1b[38;5;126m[models/templates/ByteDance-Seed-OSS.jinja]\x1b[0m
<seed:tool_call>
<function=special_function>
<parameter=arg1>1</parameter>
</function>
</seed:tool_call>


\x1b[38;5;126m[models/templates/ByteDance-Seed-OSS.jinja]\x1b[0m
<seed:tool_call>
<function=special_function>
<parameter=arg1>1</parameter>
</function>
</seed:tool_call>
<seed:tool_call>
<function=special_function_with_opt>
<parameter=arg1>1</parameter>
<parameter=arg2>2</parameter>
</function>
</seed:tool_call>


\x1b[38;5;126m[models/templates/ByteDance-Seed-OSS.jinja]\x1b[0m
<seed:tool_call>
<function=todo_list>
<parameter=todos>[{"item": "Check stuff", "selected": false}, {"item": "Prepare stuff", "selected": true}]</parameter>
</function>
</seed:tool_call>


\x1b[38;5;126m[models/templates/ByteDance-Seed-OSS.jinja]\x1b[0m
<seed:tool_call>
<function=edit>
<parameter=filename>foo.cpp</parameter>
<parameter=oldString>def foo(arg = "14"):
    return arg + "bar"
</parameter>
<parameter=newString>def foo(arg = "15"):
    pass
</parameter>
</function>
</seed:tool_call>


\x1b[38;5;126m[models/templates/ByteDance-Seed-OSS.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/ByteDance-Seed-OSS.jinja]\x1b[0m
 thinking</seed:think>
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
Let me call it.
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>
<tool_call>
<function=special_function_with_opt>
<parameter=arg1>
1
</parameter>
<parameter=arg2>
2
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>
<tool_call>
<function=special_function_with_opt>
<parameter=arg1>
1
</parameter>
<parameter=arg2>
2
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=python>
<parameter=code>
def hello():
    print("Hello, world!")

hello()
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=python>
<parameter=code>
格
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=html>
<parameter=markup>
<html>
 <head>
  <title>Hello!</title>
 </head>
</html>
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=todo_list>
<parameter=todos>
[{"item": "Check stuff", "selected": false}, {"item": "Prepare stuff", "selected": true}]
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=edit>
<parameter=newString>
#include
</parameter>
<parameter=filename>
foo.c
</parameter>
<parameter=oldString>
#iclunde
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=tool_2req_4opt>
<parameter=req2>
42
</parameter>
<parameter=req1>
hello
</parameter>
<parameter=opt2>
200
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=tool_2req_4opt>
<parameter=req1>
hello
</parameter>
<parameter=req2>
42
</parameter>
<parameter=opt4>
100
</parameter>
<parameter=opt2>
200
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=tool_2req_5opt>
<parameter=req1>
world
</parameter>
<parameter=req2>
7
</parameter>
<parameter=opt5>
last
</parameter>
<parameter=opt3>
middle
</parameter>
<parameter=opt1>
first
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=tool_2req_5opt>
<parameter=req1>
test
</parameter>
<parameter=req2>
99
</parameter>
<parameter=opt3>
c
</parameter>
<parameter=opt1>
a
</parameter>
<parameter=opt5>
e
</parameter>
<parameter=opt4>
4
</parameter>
<parameter=opt2>
2
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=set_nullable_str>
<parameter=name>
hello world
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=set_nullable_str_nf>
<parameter=name>
hello world
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=set_nullable_int>
<parameter=count>
42
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=set_nullable_str>
<parameter=name>
null
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=set_union>
<parameter=value>
{"a": 1}
</parameter>
<parameter=amount>
2 dollars
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=set_union>
<parameter=value>
{not valid json
</parameter>
<parameter=amount>
42
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
<tool_call>
<function=set_unit>
<parameter=unit>
celsius
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/Qwen3-Coder.jinja, tokenized]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/KRAFTON-Raon-1-mini-preview.jinja]\x1b[0m
I'm
thinking
</think>

Hello, world!
What's up?


\x1b[38;5;126m[models/templates/KRAFTON-Raon-1-mini-preview.jinja]\x1b[0m
I'm
thinking
</think>

Hello, world!
What's up?


\x1b[38;5;126m[models/templates/KRAFTON-Raon-1-mini-preview.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/KRAFTON-Raon-1-mini-preview.jinja]\x1b[0m
<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/KRAFTON-Raon-1-mini-preview.jinja]\x1b[0m
I'm
thinking
</think>

<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/KRAFTON-Raon-1-mini-preview.jinja]\x1b[0m
<tool_call>
<function=tool_2req_4opt>
<parameter=req1>
hello
</parameter>
<parameter=req2>
42
</parameter>
<parameter=opt4>
100
</parameter>
<parameter=opt1>
world
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/KRAFTON-Raon-1-mini-preview.jinja]\x1b[0m
<tool_call>
<function=toggle>
<parameter=enabled>
true
</parameter>
</function>
</tool_call>
<tool_call>
<function=set_config>
<parameter=config>
{"mode": "fast", "level": 2}
</parameter>
</function>
</tool_call>
<tool_call>
<function=todo_list>
<parameter=todos>
[{"item": "Check stuff", "selected": false}]
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/KRAFTON-Raon-1-mini-preview.jinja]\x1b[0m
<tool_call>
<function=edit>
<parameter=filename>
2024.c
</parameter>
<parameter=oldString>
1
</parameter>
<parameter=newString>
2
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/KRAFTON-Raon-1-mini-preview.jinja]\x1b[0m
<tool_call>
<function=set_nullable_str>
<parameter=name>
null
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/KRAFTON-Raon-1-mini-preview.jinja]\x1b[0m
<tool_call>
<function=set_nullable_str>
<parameter=name>
hello world
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/KRAFTON-Raon-1-mini-preview.jinja]\x1b[0m
<tool_call>
<function=set_nullable_int>
<parameter=count>
null
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/KRAFTON-Raon-1-mini-preview.jinja]\x1b[0m
<tool_call>
<function=set_nullable_int>
<parameter=count>
42
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/KRAFTON-Raon-1-mini-preview.jinja]\x1b[0m
I'm
thinking
</think>

Hello, world!
What's up?

<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/KRAFTON-Raon-1-mini-preview.jinja]\x1b[0m
<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>
<tool_call>
<function=special_function_with_opt>
<parameter=arg1>
1
</parameter>
<parameter=arg2>
2
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.1.jinja]\x1b[0m
<｜tool▁calls▁begin｜><｜tool▁call▁begin｜>get_time<｜tool▁sep｜>{"city": "XYZCITY"}<｜tool▁call▁end｜><｜tool▁calls▁end｜>

Template supports tool calls but does not natively describe tools. The fallback behaviour used may produce bad results, inspect prompt w/ --verbose & consider overriding the template.

\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.1.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.1.jinja]\x1b[0m
 thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.1.jinja]\x1b[0m
REASONING</think><｜tool▁calls▁begin｜><｜tool▁call▁begin｜>get_time<｜tool▁sep｜>{"city": "Tokyo"}<｜tool▁call▁end｜><｜tool▁calls▁end｜>

Template supports tool calls but does not natively describe tools. The fallback behaviour used may produce bad results, inspect prompt w/ --verbose & consider overriding the template.

\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.1.jinja]\x1b[0m
REASONING</think>CONTENT<｜tool▁calls▁begin｜><｜tool▁call▁begin｜>get_time<｜tool▁sep｜>{"city": "Paris"}<｜tool▁call▁end｜><｜tool▁call▁begin｜>get_weather<｜tool▁sep｜>{"city": "Paris"}<｜tool▁call▁end｜><｜tool▁calls▁end｜>

Template supports tool calls but does not natively describe tools. The fallback behaviour used may produce bad results, inspect prompt w/ --verbose & consider overriding the template.

\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.1.jinja]\x1b[0m
REASONING</think>
CONTENT


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.1.jinja]\x1b[0m
CONTENT


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.2.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.2.jinja]\x1b[0m
I'm
thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.2.jinja]\x1b[0m
Let me check the time</think>

<｜DSML｜function_calls>
<｜DSML｜invoke name="get_time">
<｜DSML｜parameter name="city" string="true">Tokyo</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜function_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.2.jinja]\x1b[0m
<｜DSML｜function_calls>
<｜DSML｜invoke name="special_function">
<｜DSML｜parameter name="arg1" string="false">1</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜function_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.2.jinja]\x1b[0m
Calling both</think>

<｜DSML｜function_calls>
<｜DSML｜invoke name="get_time">
<｜DSML｜parameter name="city" string="true">Paris</｜DSML｜parameter>
</｜DSML｜invoke>
<｜DSML｜invoke name="get_weather">
<｜DSML｜parameter name="city" string="true">Paris</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜function_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.2.jinja]\x1b[0m
Thinking about it</think>Let me call the function.

<｜DSML｜function_calls>
<｜DSML｜invoke name="special_function">
<｜DSML｜parameter name="arg1" string="false">1</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜function_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.2.jinja]\x1b[0m
Test negative</think>

<｜DSML｜function_calls>
<｜DSML｜invoke name="magic_int">
<｜DSML｜parameter name="ref" string="false">-14</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜function_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.2.jinja]\x1b[0m
Test decimal</think>

<｜DSML｜function_calls>
<｜DSML｜invoke name="amount">
<｜DSML｜parameter name="orig" string="false">3.14</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜function_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.2.jinja]\x1b[0m
Test boolean</think>

<｜DSML｜function_calls>
<｜DSML｜invoke name="toggle">
<｜DSML｜parameter name="enabled" string="false">true</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜function_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.2.jinja]\x1b[0m
Test array</think>

<｜DSML｜function_calls>
<｜DSML｜invoke name="todo_list">
<｜DSML｜parameter name="todos" string="false">["buy milk","walk dog"]</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜function_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.2.jinja]\x1b[0m
Test object</think>

<｜DSML｜function_calls>
<｜DSML｜invoke name="set_config">
<｜DSML｜parameter name="config" string="false">{"theme":"dark","level":2}</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜function_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.2.jinja]\x1b[0m
</think>

<｜DSML｜function_calls>
<｜DSML｜invoke name="get_time">
<｜DSML｜parameter name="city" string="true">XYZCITY</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜function_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.2.jinja]\x1b[0m
Multi-arg call</think>

<｜DSML｜function_calls>
<｜DSML｜invoke name="magic_int">
<｜DSML｜parameter name="ref" string="false">42</｜DSML｜parameter>
<｜DSML｜parameter name="name" string="true">foo bar</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜function_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.2.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V3.2.jinja]\x1b[0m
 thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V4.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V4.jinja]\x1b[0m
```json
{"amount": 123.45, "date": "2025-12-03"}
```


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V4.jinja]\x1b[0m
I'm
thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V4.jinja]\x1b[0m
Let me check the time</think>

<｜DSML｜tool_calls>
<｜DSML｜invoke name="get_time">
<｜DSML｜parameter name="city" string="true">Tokyo</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜tool_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V4.jinja]\x1b[0m
<｜DSML｜tool_calls>
<｜DSML｜invoke name="special_function">
<｜DSML｜parameter name="arg1" string="false">1</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜tool_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V4.jinja]\x1b[0m
Calling both</think>

<｜DSML｜tool_calls>
<｜DSML｜invoke name="get_time">
<｜DSML｜parameter name="city" string="true">Paris</｜DSML｜parameter>
</｜DSML｜invoke>
<｜DSML｜invoke name="get_weather">
<｜DSML｜parameter name="city" string="true">Paris</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜tool_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V4.jinja]\x1b[0m
Thinking about it</think>Let me call the function.

<｜DSML｜tool_calls>
<｜DSML｜invoke name="special_function">
<｜DSML｜parameter name="arg1" string="false">1</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜tool_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V4.jinja]\x1b[0m
Multi-arg call</think>

<｜DSML｜tool_calls>
<｜DSML｜invoke name="magic_int">
<｜DSML｜parameter name="ref" string="false">42</｜DSML｜parameter>
<｜DSML｜parameter name="name" string="true">foo bar</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜tool_calls>


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V4.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V4.jinja]\x1b[0m
 thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V4.jinja]\x1b[0m
Let me check the time

<｜DSML｜tool_calls>
<｜DSML｜invoke name="get_time">
<｜DSML｜parameter name="city" string="true">Tokyo</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜tool_calls>


\x1b[38;5;126m[deepseek-v4.1-min]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[deepseek-v4.1-min]\x1b[0m
I'm
thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[deepseek-v4.1-min]\x1b[0m
Let me check the time</think>

<｜DSML｜ calls>
<｜DSML｜ invoke name="get_time">
<｜DSML｜ parameter name="city" string="true">Tokyo</｜DSML｜ parameter>
</｜DSML｜ invoke>
</｜DSML｜ calls>

Template supports tool calls but does not natively describe tools. The fallback behaviour used may produce bad results, inspect prompt w/ --verbose & consider overriding the template.

\x1b[38;5;126m[deepseek-v4.1-min]\x1b[0m
<｜DSML｜ calls>
<｜DSML｜ invoke name="special_function">
<｜DSML｜ parameter name="arg1" string="false">1</｜DSML｜ parameter>
</｜DSML｜ invoke>
</｜DSML｜ calls>

Template supports tool calls but does not natively describe tools. The fallback behaviour used may produce bad results, inspect prompt w/ --verbose & consider overriding the template.

\x1b[38;5;126m[deepseek-v4.1-min]\x1b[0m
Calling both</think>

<｜DSML｜ calls>
<｜DSML｜ invoke name="get_time">
<｜DSML｜ parameter name="city" string="true">Paris</｜DSML｜ parameter>
</｜DSML｜ invoke>
<｜DSML｜ invoke name="get_weather">
<｜DSML｜ parameter name="city" string="true">Paris</｜DSML｜ parameter>
</｜DSML｜ invoke>
</｜DSML｜ calls>

Template supports tool calls but does not natively describe tools. The fallback behaviour used may produce bad results, inspect prompt w/ --verbose & consider overriding the template.

\x1b[38;5;126m[deepseek-v4.1-min]\x1b[0m
world!
What's up?


\x1b[38;5;126m[deepseek-v4.1-min]\x1b[0m
 thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[deepseek-v4.1-min]\x1b[0m
Let me check the time

<｜DSML｜ calls>
<｜DSML｜ invoke name="get_time">
<｜DSML｜ parameter name="city" string="true">Tokyo</｜DSML｜ parameter>
</｜DSML｜ invoke>
</｜DSML｜ calls>

Template supports tool calls but does not natively describe tools. The fallback behaviour used may produce bad results, inspect prompt w/ --verbose & consider overriding the template.

\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-V4-Flash-0731.jinja]\x1b[0m


<｜DSML｜tool_calls>
<｜DSML｜invoke name="special_function">
<｜DSML｜parameter name="arg1" string="false">1</｜DSML｜parameter>
</｜DSML｜invoke>
</｜DSML｜tool_calls>


\x1b[38;5;126m[models/templates/GLM-4.6.jinja]\x1b[0m
<tool_call>special_function
<arg_key>arg1</arg_key>
<arg_value>1</arg_value>
</tool_call>


\x1b[38;5;126m[models/templates/GLM-4.7-Flash.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/GLM-4.7-Flash.jinja]\x1b[0m
I'm
thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/GLM-4.7-Flash.jinja]\x1b[0m
<tool_call>special_function<arg_key>arg1</arg_key><arg_value>1</arg_value></tool_call>


\x1b[38;5;126m[models/templates/GLM-4.7-Flash.jinja]\x1b[0m
I'm
thinking</think><tool_call>special_function<arg_key>arg1</arg_key><arg_value>1</arg_value></tool_call>


\x1b[38;5;126m[models/templates/GLM-4.7-Flash.jinja]\x1b[0m
<tool_call>special_function<arg_key>arg1</arg_key><arg_value>1</arg_value></tool_call><tool_call>special_function_with_opt<arg_key>arg1</arg_key><arg_value>1</arg_value><arg_key>arg2</arg_key><arg_value>2</arg_value></tool_call>


\x1b[38;5;126m[models/templates/GLM-4.7-Flash.jinja]\x1b[0m
Let me read the diff content.</think><tool_call>read_file_diff_md</tool_call>


\x1b[38;5;126m[models/templates/GLM-4.7-Flash.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/GLM-4.7-Flash.jinja]\x1b[0m
 thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Spark2.5.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Spark2.5.jinja]\x1b[0m
I'm
thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Spark2.5.jinja]\x1b[0m
<tool_call>special_function<arg_key>arg1</arg_key><arg_value>1</arg_value></tool_call>


\x1b[38;5;126m[models/templates/Spark2.5.jinja]\x1b[0m
I'm
thinking</think><tool_call>special_function<arg_key>arg1</arg_key><arg_value>1</arg_value></tool_call>


\x1b[38;5;126m[models/templates/Spark2.5.jinja]\x1b[0m
<tool_call>special_function<arg_key>arg1</arg_key><arg_value>1</arg_value></tool_call><tool_call>special_function_with_opt<arg_key>arg1</arg_key><arg_value>1</arg_value><arg_key>arg2</arg_key><arg_value>2</arg_value></tool_call>


\x1b[38;5;126m[models/templates/Spark2.5.jinja]\x1b[0m
Preparing updates.<tool_call>magic_int<arg_key>ref</arg_key><arg_value>42</arg_value><arg_key>name</arg_key><arg_value>上海</arg_value></tool_call><tool_call>amount<arg_key>orig</arg_key><arg_value>2.5</arg_value></tool_call><tool_call>toggle<arg_key>enabled</arg_key><arg_value>true</arg_value></tool_call><tool_call>set_config<arg_key>config</arg_key><arg_value>{"source": "spark", "options": {"strict": true}}</arg_value></tool_call><tool_call>nested_args<arg_key>tags</arg_key><arg_value>["alpha", "测试"]</arg_value><arg_key>entries</arg_key><arg_value>[{"id": 1, "label": "first"}, {"id": 2, "label": "第二"}]</arg_value></tool_call><tool_call>empty_args</tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
I need to check the time first.
<tool_call>get_time
<arg_key>city</arg_key>
<arg_value>Paris</arg_value>
</tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
Let me check the time.
</think>
Checking it now.
<tool_call>get_time
<arg_key>city</arg_key>
<arg_value>Paris</arg_value>
</tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
<tool_call>get_time
<arg_key>city</arg_key>
<arg_value>Paris</arg_value>
</tool_call>
The time has been checked.


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
</think>
<tool_call>get_time
<arg_key>city</arg_key>
<arg_value>Paris</arg_value>
</tool_call>
<tool_call>get_time
<arg_key>city</arg_key>
<arg_value>Paris</arg_value>
</tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
check this
</think>
<tool_call>tool_2req_4opt
<arg_key>req1</arg_key>
<arg_value>contains </think> and <tool_call> strings</arg_value>
<arg_key>req2</arg_key>
<arg_value>1</arg_value>
</tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
I need to check the time first.
<tool_call>get_time
<arg_key>city</arg_key>
<arg_value>Paris</arg_value>
</tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
Here is the answer.
No think block at all.


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
<tool_call>get_time
<arg_key>city</arg_key>
<arg_value>Paris</arg_value>
</tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
Here is the answer.<|role_end|>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
<tool_call>get_time
<arg_key>city</arg_key>
<arg_value>Paris</arg_value>
</tool_call><|role_end|>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
</think>
<tool_call>get_time<arg_key>city</arg_key><arg_value>Paris</arg_value></tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
</think>
<tool_call>tool_2req_4opt
<arg_key>req2</arg_key>
<arg_value>7</arg_value>
<arg_key>req1</arg_key>
<arg_value>hello</arg_value>
</tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
</think>
<tool_call>tool_2req_4opt
<arg_key>req1</arg_key>
<arg_value>hello</arg_value>
<arg_key>req2</arg_key>
<arg_value>7</arg_value>
<arg_key>opt1</arg_key>
<arg_value>extra</arg_value>
</tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
</think>
<tool_call>magic_int
<arg_key>ref</arg_key>
<arg_value>42</arg_value>
</tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
</think>
<tool_call>set_nullable_str
<arg_key>name</arg_key>
<arg_value>null</arg_value>
</tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
</think>
<tool_call>set_nullable_str
<arg_key>name</arg_key>
<arg_value>hello world</arg_value>
</tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
</think>
<tool_call>set_nullable_str
<arg_key>name</arg_key>
<arg_value>123 Main St</arg_value>
</tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
</think>
<tool_call>set_union
<arg_key>value</arg_key>
<arg_value>{"a": 1}</arg_value>
<arg_key>amount</arg_key>
<arg_value>7</arg_value>
</tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
</think>
<tool_call>set_union
<arg_key>value</arg_key>
<arg_value>plain text</arg_value>
<arg_key>amount</arg_key>
<arg_value>1abc</arg_value>
</tool_call>


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
I need to output the invoice details in JSON
</think>
{"amount": 123.45, "date": "2025-12-03"}


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
{"amount": 123.45, "date": "2025-12-03"}


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
Hello, world!


\x1b[38;5;126m[models/templates/inclusionai-ling-3.0-flash.jinja]\x1b[0m
 more</think>Hello, world!


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
I'm
thinking</ifm|think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
I'm
thinking


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
I'm
thinking</ifm|think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
I'm
thinking</ifm|think><ifm|tool_calls>
<ifm|tool_call>special_function
<ifm|arg_key>arg1</ifm|arg_key>
<ifm|arg_value>1</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
I'm
thinking</ifm|think><ifm|tool_calls>
<ifm|tool_call>special_function
<ifm|arg_key>arg1</ifm|arg_key>
<ifm|arg_type>integer</ifm|arg_type>
<ifm|arg_value>1</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
I'm
thinking</ifm|think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
I'm
thinking</ifm|think><ifm|tool_calls>
<ifm|tool_call>special_function
<ifm|arg_key>arg1</ifm|arg_key>
<ifm|arg_value>1</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
I'm
thinking<ifm|tool_calls>
<ifm|tool_call>special_function
<ifm|arg_key>arg1</ifm|arg_key>
<ifm|arg_value>1</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
I'm
thinking<ifm|tool_calls>
<ifm|tool_call>special_function
<ifm|arg_key>arg1</ifm|arg_key>
<ifm|arg_value>1</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
I'm
thinking</ifm|think><ifm|tool_calls>
<ifm|tool_call>{"name": "special_function", "arguments": {"arg1": 1}}</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
</ifm|think><ifm|tool_calls>
<ifm|tool_call>empty_args
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
</ifm|think><ifm|tool_calls>
<ifm|tool_call>get_time
<ifm|arg_key>city</ifm|arg_key>
<ifm|arg_value>Paris</ifm|arg_value>
</ifm|tool_call>
<ifm|tool_call>get_time
<ifm|arg_key>city</ifm|arg_key>
<ifm|arg_value>Rome</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
</ifm|think><ifm|tool_calls>
<ifm|tool_call>tool_2req_4opt
<ifm|arg_key>req2</ifm|arg_key>
<ifm|arg_value>7</ifm|arg_value>
<ifm|arg_key>req1</ifm|arg_key>
<ifm|arg_value>hello</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
</ifm|think><ifm|tool_calls>
<ifm|tool_call>set_union
<ifm|arg_key>value</ifm|arg_key>
<ifm|arg_value>true</ifm|arg_value>
<ifm|arg_key>amount</ifm|arg_key>
<ifm|arg_value>42</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
</ifm|think><ifm|tool_calls>
<ifm|tool_call>set_union
<ifm|arg_key>value</ifm|arg_key>
<ifm|arg_value>42</ifm|arg_value>
<ifm|arg_key>amount</ifm|arg_key>
<ifm|arg_value>42</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
</ifm|think><ifm|tool_calls>
<ifm|tool_call>set_union
<ifm|arg_key>value</ifm|arg_key>
<ifm|arg_value>null</ifm|arg_value>
<ifm|arg_key>amount</ifm|arg_key>
<ifm|arg_value>42</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
</ifm|think><ifm|tool_calls>
<ifm|tool_call>set_union
<ifm|arg_key>value</ifm|arg_key>
<ifm|arg_value>[]</ifm|arg_value>
<ifm|arg_key>amount</ifm|arg_key>
<ifm|arg_value>42</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
</ifm|think><ifm|tool_calls>
<ifm|tool_call>set_union
<ifm|arg_key>value</ifm|arg_key>
<ifm|arg_value>"quoted"</ifm|arg_value>
<ifm|arg_key>amount</ifm|arg_key>
<ifm|arg_value>42</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
</ifm|think><ifm|tool_calls>
<ifm|tool_call>set_union
<ifm|arg_key>value</ifm|arg_key>
<ifm|arg_value>{not valid json</ifm|arg_value>
<ifm|arg_key>amount</ifm|arg_key>
<ifm|arg_value>42</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
</ifm|think><ifm|tool_calls>
<ifm|tool_call>set_union
<ifm|arg_key>value</ifm|arg_key>
<ifm|arg_value>{"a": 1}</ifm|arg_value>
<ifm|arg_key>amount</ifm|arg_key>
<ifm|arg_value>2 dollars</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
I'm
thinking</ifm|think><ifm|tool_calls>
<ifm|tool_call>special_function
<ifm|arg_key>arg1</ifm|arg_key>
<ifm|arg_value>1</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
I'm
thinking</ifm|think><ifm|tool_calls>
<ifm|tool_call>special_function
<ifm|arg_key>arg1</ifm|arg_key>
<ifm|arg_value>1</ifm|arg_value>
</ifm|tool_call>
</ifm|tool_calls>


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
I'm
thinking</ifm|think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
Let me calculate.</ifm|think>{"answer":42}


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
Let me calculate.</ifm|think>{"answer":42}


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
42}


\x1b[38;5;126m[models/templates/IFM-K2-Horizon.jinja]\x1b[0m
 thinking</ifm|think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Kimi-K3.jinja]\x1b[0m
<|open|>response<|sep|>Hello, world!
What's up?<|close|>response<|sep|><|close|>message<|sep|>


\x1b[38;5;126m[models/templates/Kimi-K3.jinja]\x1b[0m
I'm thinking about this<|close|>think<|sep|><|open|>response<|sep|>Hello, world!
What's up?<|close|>response<|sep|><|close|>message<|sep|>


\x1b[38;5;126m[models/templates/Kimi-K3.jinja]\x1b[0m
<|open|>response<|sep|>Use the response tag, then message the handler.<|close|>response<|sep|><|close|>message<|sep|>


\x1b[38;5;126m[models/templates/Kimi-K3.jinja]\x1b[0m
I was still thinking when the budget ran out


\x1b[38;5;126m[models/templates/Kimi-K3.jinja]\x1b[0m
<|open|>response<|sep|><|close|>response<|sep|><|open|>tools<|sep|><|open|>call tool="special_function" index="1"<|sep|><|open|>argument key="arg1" type="number"<|sep|>1<|close|>argument<|sep|><|close|>call<|sep|><|close|>tools<|sep|><|close|>message<|sep|>


\x1b[38;5;126m[models/templates/Kimi-K3.jinja]\x1b[0m
I should call it<|close|>think<|sep|><|open|>response<|sep|>On it.<|close|>response<|sep|><|open|>tools<|sep|><|open|>call tool="special_function" index="1"<|sep|><|open|>argument key="arg1" type="number"<|sep|>1<|close|>argument<|sep|><|close|>call<|sep|><|close|>tools<|sep|><|close|>message<|sep|>


\x1b[38;5;126m[models/templates/Kimi-K3.jinja]\x1b[0m
<|open|>response<|sep|><|close|>response<|sep|><|open|>tools<|sep|><|open|>call tool="special_function_with_opt" index="1"<|sep|><|open|>argument key="arg1" type="number"<|sep|>1<|close|>argument<|sep|><|open|>argument key="arg2" type="number"<|sep|>2<|close|>argument<|sep|><|close|>call<|sep|><|close|>tools<|sep|><|close|>message<|sep|>


\x1b[38;5;126m[models/templates/Kimi-K3.jinja]\x1b[0m
<|open|>response<|sep|><|close|>response<|sep|><|open|>tools<|sep|><|open|>call tool="special_function" index="1"<|sep|><|open|>argument key="arg1" type="number"<|sep|>1<|close|>argument<|sep|><|close|>call<|sep|><|open|>call tool="special_function_with_opt" index="2"<|sep|><|open|>argument key="arg1" type="number"<|sep|>1<|close|>argument<|sep|><|open|>argument key="arg2" type="number"<|sep|>2<|close|>argument<|sep|><|close|>call<|sep|><|close|>tools<|sep|><|close|>message<|sep|>


\x1b[38;5;126m[models/templates/Kimi-K3.jinja]\x1b[0m
<|open|>response<|sep|><|close|>response<|sep|><|open|>tools<|sep|><|open|>call tool="python" index="1"<|sep|><|open|>argument key="code" type="string"<|sep|>print('hey')<|close|>argument<|sep|><|close|>call<|sep|><|close|>tools<|sep|><|close|>message<|sep|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling.jinja, tokenized]\x1b[0m
<|content_text|>Hello, world!
What's up?<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling.jinja, tokenized]\x1b[0m
<|content_thinking|>I'm thinking<|end_message|><|message_model|><|content_text|>Hello, world!
What's up?<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling.jinja, tokenized]\x1b[0m
<|content_thinking|>I'm thinking<|end_message|><|message_model|><|content_text|>Hello, world!
What's up?<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling.jinja, tokenized]\x1b[0m
<|content_thinking|>I was still thinking


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling.jinja, tokenized]\x1b[0m
<|content_thinking|>I'm thinking<|end_message|><|message_model|><|content_text|>Hello, wor


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling.jinja, tokenized]\x1b[0m
special_function<|content_invoke_tool_json|>{"name":"special_function","args":{"arg1":1}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling.jinja, tokenized]\x1b[0m
<|content_thinking|>I should call it<|end_message|><|message_model|><|content_text|>On it.<|end_message|><|message_model|>special_function<|content_invoke_tool_json|>{"name":"special_function","args":{"arg1":1}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling.jinja, tokenized]\x1b[0m
<|content_thinking|>No tool needed<|end_message|><|message_model|><|content_text|>Hello, world!
What's up?<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling.jinja, tokenized]\x1b[0m
special_function<|content_invoke_tool_json|>{"name":"special_function","args":{"arg1":1}}<|end_message|><|message_model|>special_function_with_opt<|content_invoke_tool_json|>{"name":"special_function_with_opt","args":{"arg1":1,"arg2":2}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling.jinja, tokenized]\x1b[0m
<|content_thinking|>I should call it<|end_message|><|message_model|>special_function<|content_invoke_tool_json|>{"name":"special_function","args":{"arg1":1}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling.jinja, tokenized]\x1b[0m
<|content_invoke_tool_json|>{"name":"special_function","args":{"arg1":1}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling.jinja, tokenized]\x1b[0m
<|content_invoke_tool_json|>{"name":"special_function","args":{"arg1":1}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling.jinja, tokenized]\x1b[0m
unknown_tool<|content_invoke_tool_json|>{"name": "unknown_tool", "args": {"arg1": 1}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling.jinja, tokenized]\x1b[0m
special<|content_invoke_tool_json|>{"name":"special_function","args":{"arg1":1}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling.jinja, tokenized]\x1b[0m
<|content_thinking|>I'm thinking<|end_message|><|message_model|><|content_text|>{"amount": 123.45}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling-2-Small.jinja, tokenized]\x1b[0m
<|message_model|><|content_text|>Hello, world!
What's up?<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling-2-Small.jinja, tokenized]\x1b[0m
<|message_model|><|content_thinking|>I'm thinking<|end_message|><|message_model|><|content_text|>Hello, world!
What's up?<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling-2-Small.jinja, tokenized]\x1b[0m
<|message_model|><|content_thinking|>I'm thinking<|end_message|><|message_model|><|content_text|>Hello, world!
What's up?<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling-2-Small.jinja, tokenized]\x1b[0m
<|message_model|><|content_thinking|>I was still thinking


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling-2-Small.jinja, tokenized]\x1b[0m
<|message_model|><|content_thinking|>I'm thinking<|end_message|><|message_model|><|content_text|>Hello, wor


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling-2-Small.jinja, tokenized]\x1b[0m
<|message_model|>special_function<|content_invoke_tool_json|>{"name":"special_function","args":{"arg1":1}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling-2-Small.jinja, tokenized]\x1b[0m
<|message_model|><|content_thinking|>I should call it<|end_message|><|message_model|><|content_text|>On it.<|end_message|><|message_model|>special_function<|content_invoke_tool_json|>{"name":"special_function","args":{"arg1":1}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling-2-Small.jinja, tokenized]\x1b[0m
<|message_model|><|content_thinking|>No tool needed<|end_message|><|message_model|><|content_text|>Hello, world!
What's up?<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling-2-Small.jinja, tokenized]\x1b[0m
<|message_model|>special_function<|content_invoke_tool_json|>{"name":"special_function","args":{"arg1":1}}<|end_message|><|message_model|>special_function_with_opt<|content_invoke_tool_json|>{"name":"special_function_with_opt","args":{"arg1":1,"arg2":2}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling-2-Small.jinja, tokenized]\x1b[0m
<|message_model|><|content_thinking|>I should call it<|end_message|><|message_model|>special_function<|content_invoke_tool_json|>{"name":"special_function","args":{"arg1":1}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling-2-Small.jinja, tokenized]\x1b[0m
<|message_model|><|content_invoke_tool_json|>{"name":"special_function","args":{"arg1":1}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling-2-Small.jinja, tokenized]\x1b[0m
<|message_model|><|content_invoke_tool_json|>{"name":"special_function","args":{"arg1":1}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling-2-Small.jinja, tokenized]\x1b[0m
<|message_model|>unknown_tool<|content_invoke_tool_json|>{"name": "unknown_tool", "args": {"arg1": 1}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling-2-Small.jinja, tokenized]\x1b[0m
<|message_model|>special<|content_invoke_tool_json|>{"name":"special_function","args":{"arg1":1}}<|end_message|>


\x1b[38;5;126m[models/templates/thinkingmachines-Inkling-2-Small.jinja, tokenized]\x1b[0m
<|message_model|><|content_thinking|>I'm thinking<|end_message|><|message_model|><|content_text|>{"amount": 123.45}<|end_message|>


\x1b[38;5;126m[models/templates/Kimi-K2-Thinking.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Kimi-K2-Thinking.jinja]\x1b[0m
<|tool_calls_section_begin|><|tool_call_begin|>functions.special_function:0<|tool_call_argument_begin|>{"arg1": 1}<|tool_call_end|><|tool_calls_section_end|>


\x1b[38;5;126m[models/templates/Kimi-K2-Thinking.jinja]\x1b[0m
<think>I'm thinking about this</think><|tool_calls_section_begin|><|tool_call_begin|>functions.special_function:0<|tool_call_argument_begin|>{"arg1": 1}<|tool_call_end|><|tool_calls_section_end|>


\x1b[38;5;126m[models/templates/Kimi-K2-Thinking.jinja]\x1b[0m
Hello, world!
What's up?<|tool_calls_section_begin|><|tool_call_begin|>functions.special_function:0<|tool_call_argument_begin|>{"arg1": 1}<|tool_call_end|><|tool_calls_section_end|>


\x1b[38;5;126m[models/templates/Kimi-K2-Thinking.jinja]\x1b[0m
<|tool_calls_section_begin|><|tool_call_begin|>functions.special_function:0<|tool_call_argument_begin|>{"arg1": 1}<|tool_call_end|><|tool_call_begin|>functions.special_function_with_opt:1<|tool_call_argument_begin|>{"arg1": 1, "arg2": 2}<|tool_call_end|><|tool_calls_section_end|>


\x1b[38;5;126m[models/templates/Kimi-K2-Thinking.jinja]\x1b[0m
<think>I need to call two functions</think><|tool_calls_section_begin|><|tool_call_begin|>functions.special_function:0<|tool_call_argument_begin|>{"arg1": 1}<|tool_call_end|><|tool_call_begin|>functions.python:1<|tool_call_argument_begin|>{"code": "print('hey')"}<|tool_call_end|><|tool_calls_section_end|>


\x1b[38;5;126m[models/templates/Kimi-K2-Thinking.jinja]\x1b[0m
<|tool_calls_section_begin|><|tool_call_begin|>functions.python:0<|tool_call_argument_begin|>{"code": "def hello():\n    print(\"Hello, world!\")\n\nhello()"}<|tool_call_end|><|tool_calls_section_end|>


\x1b[38;5;126m[models/templates/Kimi-K2-Thinking.jinja]\x1b[0m
<|tool_calls_section_begin|><|tool_call_begin|>functions.empty_args:0<|tool_call_argument_begin|>{}<|tool_call_end|><|tool_calls_section_end|>


\x1b[38;5;126m[models/templates/Kimi-K2-Thinking.jinja]\x1b[0m
<|tool_calls_section_begin|><|tool_call_begin|>functions.special_function:0<|tool_call_argument_begin|>{"arg1": 


\x1b[38;5;126m[models/templates/Kimi-K2-Thinking.jinja]\x1b[0m
<|tool_calls_section_begin|><|tool_call_begin|>functions.special_function:0<|tool_call_argument_begin|>{"arg1": 1}<|tool_call_end|><|tool_call_begin|>functions.python:1<|tool_call_argument_begin|>{"code": "print(1)"}<|tool_call_end|><|tool_call_begin|>functions.html:2<|tool_call_argument_begin|>{"markup": "<p>test</p>"}<|tool_call_end|><|tool_calls_section_end|>


\x1b[38;5;126m[models/templates/Kimi-K2-Thinking.jinja]\x1b[0m
<think>I need to call two functions<|tool_calls_section_begin|><|tool_call_begin|>functions.special_function:0<|tool_call_argument_begin|>{"arg1": 1}<|tool_call_end|><|tool_call_begin|>functions.python:1<|tool_call_argument_begin|>{"code": "print('hey')"}<|tool_call_end|><|tool_calls_section_end|>


\x1b[38;5;126m[models/templates/Kimi-K2-Thinking.jinja]\x1b[0m
<think>I need to call two functions<|tool_call_begin|>functions.special_function:0<|tool_call_argument_begin|>{"arg1": 1}<|tool_call_begin|>functions.python:1<|tool_call_argument_begin|>{"code": "print('hey')"}


\x1b[38;5;126m[models/templates/Kimi-K2-Thinking.jinja]\x1b[0m
<|tool_call_begin|>functions.execute_command:0<|tool_call_argument_begin|>{"command": "ls -lah", "cwd": "/home/user/development/exllamav3", "timeout": 10}


\x1b[38;5;126m[models/templates/Kimi-K2-Thinking.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/Kimi-K2-Thinking.jinja]\x1b[0m
 thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/moonshotai-Kimi-K2.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/moonshotai-Kimi-K2.jinja]\x1b[0m
<|tool_calls_section_begin|><|tool_call_begin|>functions.special_function:0<|tool_call_argument_begin|>{"arg1": 1}<|tool_call_end|><|tool_calls_section_end|>


\x1b[38;5;126m[models/templates/Kimi-K2-Instruct.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Kimi-K2-Instruct.jinja]\x1b[0m
<|tool_calls_section_begin|><|tool_call_begin|>functions.special_function:0<|tool_call_argument_begin|>{"arg1": 1}<|tool_call_end|><|tool_calls_section_end|>


\x1b[38;5;126m[models/templates/moonshotai-Kimi-K2.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/moonshotai-Kimi-K2.jinja]\x1b[0m
 thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=1)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[get_time(city="XYZCITY")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[toggle(enabled=True)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[set_nullable(value=None)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[set_config(config={"enabled": True, "count": 3})]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[set_config(config={"enabled": true, "note": null})]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[Calendar.create_event(title="demo", participants=["Alice", "Bob"], metadata={"priority": "high", "reminder": true})]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
Use this format: [link text](url). Example: [Wikipedia](https://www.wikipedia.org).


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[python(code="def hello():\n    print('hey')")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[python(code='a
b')]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[python(code="First line\nSecond line\tindented")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[python(code="print(\"hi\")")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
Let me check the time.<|tool_call_start|>[get_time(city="Paris")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=1), special_function_with_opt(arg1=1, arg2=2)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[empty_args()]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[reseat_sim_card()]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[set_sim_lock(mode='pin', force=True)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=1)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=1)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[get_time(city="XYZCITY")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[toggle(enabled=True)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[set_nullable(value=None)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[set_config(config={"enabled": True, "count": 3})]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[set_config(config={"enabled": true, "note": null})]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[Calendar.create_event(title="demo", participants=["Alice", "Bob"], metadata={"priority": "high", "reminder": true})]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
Use this format: [link text](url). Example: [Wikipedia](https://www.wikipedia.org).


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[python(code="def hello():\n    print('hey')")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[python(code='a
b')]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[python(code="First line\nSecond line\tindented")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[python(code="print(\"hi\")")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
Let me check the time.<|tool_call_start|>[get_time(city="Paris")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=1), special_function_with_opt(arg1=1, arg2=2)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[empty_args()]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[reseat_sim_card()]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[set_sim_lock(mode='pin', force=True)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-Instruct.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=1)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=1)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[get_time(city="XYZCITY")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[toggle(enabled=True)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[set_nullable(value=None)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[set_config(config={"enabled": True, "count": 3})]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[set_config(config={"enabled": true, "note": null})]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[Calendar.create_event(title="demo", participants=["Alice", "Bob"], metadata={"priority": "high", "reminder": true})]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
Use this format: [link text](url). Example: [Wikipedia](https://www.wikipedia.org).


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[python(code="def hello():\n    print('hey')")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[python(code='a
b')]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[python(code="First line\nSecond line\tindented")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[python(code="print(\"hi\")")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
Let me check the time.<|tool_call_start|>[get_time(city="Paris")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=1), special_function_with_opt(arg1=1, arg2=2)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[empty_args()]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[reseat_sim_card()]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[set_sim_lock(mode='pin', force=True)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=1)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=1)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[get_time(city="XYZCITY")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[toggle(enabled=True)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[set_nullable(value=None)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[set_config(config={"enabled": True, "count": 3})]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[set_config(config={"enabled": true, "note": null})]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[Calendar.create_event(title="demo", participants=["Alice", "Bob"], metadata={"priority": "high", "reminder": true})]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
Use this format: [link text](url). Example: [Wikipedia](https://www.wikipedia.org).


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[python(code="def hello():\n    print('hey')")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[python(code='a
b')]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[python(code="First line\nSecond line\tindented")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[python(code="print(\"hi\")")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
Let me check the time.<|tool_call_start|>[get_time(city="Paris")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=1), special_function_with_opt(arg1=1, arg2=2)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[empty_args()]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[reseat_sim_card()]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[set_sim_lock(mode='pin', force=True)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-VL.jinja]\x1b[0m
<|tool_call_start|>[special_function(arg1=1)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM3.jinja, tokenized]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/LFM3.jinja, tokenized]\x1b[0m
I'm
thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/LFM3.jinja, tokenized]\x1b[0m
<tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/LFM3.jinja, tokenized]\x1b[0m
I'm
thinking</think><tool_call>
<function=special_function>
<parameter=arg1>
1
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/LFM3.jinja, tokenized]\x1b[0m
I'm
thinking</think>{"answer":42}


\x1b[38;5;126m[models/templates/LFM3.jinja, tokenized]\x1b[0m
{"answer":42}


\x1b[38;5;126m[models/templates/LFM3.jinja, tokenized]\x1b[0m
I'm
thinking</think>{"answer":42}


\x1b[38;5;126m[models/templates/LFM3.jinja, tokenized]\x1b[0m
<tool_call>
<function=buy>
<parameter=id>
blue
</parameter>
<parameter=qty>
2
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<think>I'm
thinking</think><|tool_call_start|>[special_function(arg1=1)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<think>I need to call a function</think>Let me check the time.<|tool_call_start|>[get_time(city="Paris")]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<think>Let me think about <|tool_call_start|>[special_function(arg1=1)]<|tool_call_end|> hmm</think><|tool_call_start|>[special_function(arg1=1)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<think>I'm
thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
<think>I'm
thinking</think><|tool_call_start|>[special_function(arg1=1)]<|tool_call_end|>


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/LFM2.5-8B-A1B.jinja]\x1b[0m
 thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
<tool_call>
{"name": "special_function", "arguments": {"arg1": 1}}</tool_call>


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
<tool_call>
{"name": "get_time", "arguments": {"city": "XYZCITY"}}</tool_call>


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
I'm
thinking
</think>

<tool_call>
{"name": "special_function", "arguments": {"arg1": 1}}</tool_call>


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
<tool_call>
{"name": "special_function", "arguments": {"arg1": 1}}</tool_call><tool_call>
{"name": "special_function_with_opt", "arguments": {"arg1": 1, "arg2": 2}}</tool_call>


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
I need to call a function
</think>

Let me check the time.<tool_call>
{"name": "get_time", "arguments": {"city": "XYZCITY"}}</tool_call>


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
<tool_call>
{"name": "special_function", "arguments": {"arg1":


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
<tool_call>
{"name": "empty_args", "arguments": {}}</tool_call>


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
<tool_call>
{"name": "empty_args_no_schema", "arguments": {}}</tool_call>


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
Let me think about <tool_call>
{"name": "special_function", "arguments": {"arg1": 2}}</tool_call> hmm
</think>

<tool_call>
{"name": "special_function", "arguments": {"arg1": 1}}</tool_call>


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
 thinking
</think>

Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Apertus-8B-Instruct.jinja]\x1b[0m
<|tools_prefix|>[{"special_function": {"arg1": 1}}]<|tools_suffix|>


\x1b[38;5;126m[models/templates/Apertus-8B-Instruct.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/swiss-ai-Apertus-v1.5.jinja]\x1b[0m
<|tools_prefix|>[{"special_function":{"arg1":1}}]<|tools_suffix|>


\x1b[38;5;126m[models/templates/swiss-ai-Apertus-v1.5.jinja]\x1b[0m
<|inner_prefix|>Explain <|tools_prefix|> literally.<|inner_suffix|>Done.


\x1b[38;5;126m[models/templates/swiss-ai-Apertus-v1.5.jinja]\x1b[0m
<|tools_prefix|>[{"special_function":{"arg1":1}},{"special_function_with_opt":{"arg1":2}}]<|tools_suffix|>


\x1b[38;5;126m[models/templates/swiss-ai-Apertus-v1.5.jinja]\x1b[0m
<|tools_prefix|>[{"special_function":{"arg1":1}},{"special_function_with_opt":{"arg1":2}}]<|tools_suffix|>


\x1b[38;5;126m[models/templates/swiss-ai-Apertus-v1.5.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/swiss-ai-Apertus-v1.5.jinja]\x1b[0m
<|inner_prefix|>I'm
thinking<|inner_suffix|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/swiss-ai-Apertus-v1.5.jinja]\x1b[0m
<|tools_prefix|>[{"special_function": {"arg1": 1}}]<|tools_suffix|>


\x1b[38;5;126m[models/templates/swiss-ai-Apertus-v1.5.jinja]\x1b[0m
<|tools_prefix|>[{"special_function": {"arg1": 1}}, {"python": {"code": "print(1)"}}]<|tools_suffix|>


\x1b[38;5;126m[models/templates/swiss-ai-Apertus-v1.5.jinja]\x1b[0m
Calling a tool.<|tools_prefix|>[{"special_function": {"arg1": 1}}]<|tools_suffix|>


\x1b[38;5;126m[models/templates/swiss-ai-Apertus-v1.5.jinja]\x1b[0m
<|tools_prefix|>[{"special_function": {"arg1": 1}}]


\x1b[38;5;126m[models/templates/swiss-ai-Apertus-v1.5.jinja]\x1b[0m
<|tools_prefix|>[{"special_function": {"arg1": 


\x1b[38;5;126m[models/templates/swiss-ai-Apertus-v1.5.jinja]\x1b[0m
<|inner_prefix|>Check the schema.<|inner_suffix|>{"response":"ok"}


\x1b[38;5;126m[models/templates/swiss-ai-Apertus-v1.5.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/swiss-ai-Apertus-v1.5.jinja]\x1b[0m
 thinking


\x1b[38;5;126m[models/templates/MiniMax-M2.jinja]\x1b[0m

</think>

Hello, world!
What's up?


\x1b[38;5;126m[models/templates/MiniMax-M2.jinja]\x1b[0m
I'm
thinking
</think>

Hello, world!
What's up?


\x1b[38;5;126m[models/templates/MiniMax-M2.jinja]\x1b[0m
Let's call a tool:
</think>

<minimax:tool_call>
<invoke name="empty_args">
</invoke>
</minimax:tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M2.jinja]\x1b[0m

</think>

<minimax:tool_call>
<invoke name="special_function">
<parameter name="arg1">1</parameter>
</invoke>
</minimax:tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M2.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/MiniMax-M2.jinja]\x1b[0m
 thinking
</think>

Hello, world!
What's up?


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
</mm:think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>I'm
thinking</mm:think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>Let me check the time</mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="get_time">]<]minimax[>[<city>Tokyo]<]minimax[>[</city>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
</mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="special_function">]<]minimax[>[<arg1>1]<]minimax[>[</arg1>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>Let's call a tool:</mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="empty_args">]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>Calling both</mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="get_time">]<]minimax[>[<city>Paris]<]minimax[>[</city>]<]minimax[>[</invoke>
]<]minimax[>[<invoke name="get_weather">]<]minimax[>[<city>Paris]<]minimax[>[</city>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>Thinking about it</mm:think>Let me call the function.]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="special_function">]<]minimax[>[<arg1>1]<]minimax[>[</arg1>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>Test negative</mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="magic_int">]<]minimax[>[<ref>-14]<]minimax[>[</ref>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>Test decimal</mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="amount">]<]minimax[>[<orig>3.14]<]minimax[>[</orig>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>Test boolean</mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="toggle">]<]minimax[>[<enabled>true]<]minimax[>[</enabled>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>Multi-arg call</mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="magic_int">]<]minimax[>[<ref>42]<]minimax[>[</ref>]<]minimax[>[<name>foo bar]<]minimax[>[</name>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>Nested object</mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="imaginary_number">]<]minimax[>[<number>]<]minimax[>[<real>1.5]<]minimax[>[</real>]<]minimax[>[<imaginary>-2.5]<]minimax[>[</imaginary>]<]minimax[>[</number>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>Nested arrays</mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="nested_args">]<]minimax[>[<tags>]<]minimax[>[<item>alpha]<]minimax[>[</item>]<]minimax[>[<item>beta]<]minimax[>[</item>]<]minimax[>[</tags>]<]minimax[>[<entries>]<]minimax[>[<item>]<]minimax[>[<id>1]<]minimax[>[</id>]<]minimax[>[<label>one]<]minimax[>[</label>]<]minimax[>[</item>]<]minimax[>[</entries>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>Union array</mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="union_args">]<]minimax[>[<filter>]<]minimax[>[<item>alpha]<]minimax[>[</item>]<]minimax[>[<item>beta]<]minimax[>[</item>]<]minimax[>[</filter>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>Union scalar</mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="union_args">]<]minimax[>[<limit>5]<]minimax[>[</limit>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>Union nested</mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="union_args">]<]minimax[>[<limit>]<]minimax[>[<max>10]<]minimax[>[</max>]<]minimax[>[</limit>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>Union string</mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="union_args">]<]minimax[>[<label>hi]<]minimax[>[</label>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think>Union string</mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="union_args">]<]minimax[>[<label>]<]minimax[>[<text>hi]<]minimax[>[</text>]<]minimax[>[</label>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
<mm:think></mm:think>]<]minimax[>[<tool_call>
]<]minimax[>[<invoke name="get_time">]<]minimax[>[<city>XYZCITY]<]minimax[>[</city>]<]minimax[>[</invoke>
]<]minimax[>[</tool_call>


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/MiniMax-M3.jinja]\x1b[0m
 thinking</mm:think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/NVIDIA-Nemotron-Nano-v2.jinja]\x1b[0m
I'm
thinking
</think>
<TOOLCALL>[{"name": "special_function", "arguments": {"arg1": 1}}]</TOOLCALL>


\x1b[38;5;126m[models/templates/NVIDIA-Nemotron-Nano-v2.jinja]\x1b[0m
I'm
thinking
</think>

<TOOLCALL>[{"name": "special_function", "arguments": {"arg1": 1}}]</TOOLCALL>



\x1b[38;5;126m[models/templates/NVIDIA-Nemotron-Nano-v2.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja]\x1b[0m
<|START_RESPONSE|>Hello, world!
What's up?<|END_RESPONSE|>


\x1b[38;5;126m[models/templates/CohereForAI-c4ai-command-r7b-12-2024-tool_use.jinja]\x1b[0m
<|START_THINKING|>I'm
thinking<|END_THINKING|><|START_ACTION|>[
    {"tool_call_id": "0", "tool_name": "special_function", "parameters": {"arg1": 1}}
]<|END_ACTION|>


\x1b[38;5;126m[models/templates/CohereForAI-c4ai-command-r-plus-tool_use.jinja]\x1b[0m
<|CHATBOT_TOKEN|>Hello, world!
What's up?<|END_OF_TURN_TOKEN|>


\x1b[38;5;126m[models/templates/CohereForAI-c4ai-command-r-plus-tool_use.jinja]\x1b[0m
Action:
```json
[{"tool_name": "special_function", "parameters": {"arg1": 1}}]
```


\x1b[38;5;126m[models/templates/CohereForAI-c4ai-command-r-plus-tool_use.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/mistralai-Mistral-Nemo-Instruct-2407.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/mistralai-Mistral-Nemo-Instruct-2407.jinja]\x1b[0m
[TOOL_CALLS][{"name": "special_function", "arguments": {"arg1": 1}, "id": "123456789"}]


\x1b[38;5;126m[models/templates/mistralai-Mistral-Nemo-Instruct-2407.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/meetkai-functionary-medium-v3.1.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/meetkai-functionary-medium-v3.1.jinja]\x1b[0m
<function=special_function>{"arg1": 1}</function>


\x1b[38;5;126m[models/templates/meetkai-functionary-medium-v3.1.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/meetkai-functionary-medium-v3.2.jinja]\x1b[0m
all
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/meetkai-functionary-medium-v3.2.jinja]\x1b[0m
special_function
{"arg1": 1}


\x1b[38;5;126m[models/templates/meetkai-functionary-medium-v3.2.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/fireworks-ai-llama-3-firefunction-v2.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/fireworks-ai-llama-3-firefunction-v2.jinja]\x1b[0m
 functools[{"name": "special_function", "arguments": {"arg1": 1}}]

Template supports tool calls but does not natively describe tools. The fallback behaviour used may produce bad results, inspect prompt w/ --verbose & consider overriding the template.
Template supports tool calls but does not natively describe tools. The fallback behaviour used may produce bad results, inspect prompt w/ --verbose & consider overriding the template.

\x1b[38;5;126m[models/templates/fireworks-ai-llama-3-firefunction-v2.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-R1-Distill-Llama-8B.jinja]\x1b[0m
</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-R1-Distill-Llama-8B.jinja]\x1b[0m
I'm
thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-R1-Distill-Llama-8B.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-R1-Distill-Llama-8B.jinja]\x1b[0m
 thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/llama-cpp-deepseek-r1.jinja]\x1b[0m
</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/llama-cpp-deepseek-r1.jinja]\x1b[0m
I'm
thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/llama-cpp-deepseek-r1.jinja]\x1b[0m
</think><｜tool▁calls▁begin｜><｜tool▁call▁begin｜>function<｜tool▁sep｜>special_function
```json
{"arg1": 1}```<｜tool▁call▁end｜><｜tool▁calls▁end｜>


\x1b[38;5;126m[models/templates/llama-cpp-deepseek-r1.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/llama-cpp-deepseek-r1.jinja]\x1b[0m
 thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-R1-Distill-Qwen-32B.jinja]\x1b[0m
</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-R1-Distill-Qwen-32B.jinja]\x1b[0m
I'm
thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-R1-Distill-Qwen-32B.jinja]\x1b[0m
<｜tool▁calls▁begin｜><｜tool▁call▁begin｜>function<｜tool▁sep｜>special_function
```json
{"arg1": 1}```<｜tool▁call▁end｜><｜tool▁calls▁end｜>

Template supports tool calls but does not natively describe tools. The fallback behaviour used may produce bad results, inspect prompt w/ --verbose & consider overriding the template.

\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-R1-Distill-Qwen-32B.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/deepseek-ai-DeepSeek-R1-Distill-Qwen-32B.jinja]\x1b[0m
 thinking</think>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/MiMo-VL.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/MiMo-VL.jinja]\x1b[0m
<tool_call>
{"name": "special_function", "arguments": {"arg1": 1}}
</tool_call>


\x1b[38;5;126m[models/templates/MiMo-VL.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/NousResearch-Hermes-3-Llama-3.1-8B-tool_use.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/NousResearch-Hermes-3-Llama-3.1-8B-tool_use.jinja]\x1b[0m
<tool_call>
{"name": "special_function", "arguments": {"arg1": 1}}
</tool_call>


\x1b[38;5;126m[models/templates/NousResearch-Hermes-3-Llama-3.1-8B-tool_use.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/Qwen-Qwen2.5-7B-Instruct.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Qwen-Qwen2.5-7B-Instruct.jinja]\x1b[0m
<tool_call>
{"name": "special_function", "arguments": {"arg1": 1}}
</tool_call>


\x1b[38;5;126m[models/templates/Qwen-Qwen2.5-7B-Instruct.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
I'm
thinking
</think>

Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
<tool_call>
{"name": "special_function", "arguments": {"arg1": 1}}
</tool_call>


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
Hello, world!
What's up?
<tool_call>
{"name": "special_function", "arguments": {"arg1": 1}}
</tool_call>


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
I'm
thinking
</think>

<tool_call>
{"name": "special_function", "arguments": {"arg1": 1}}
</tool_call>


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
<tool_call>
{"name": "special_function", "arguments": {"arg1": 1}}
</tool_call>
<tool_call>
{"name": "special_function_with_opt", "arguments": {"arg1": 1, "arg2": 2}}
</tool_call>


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
<tool_call>
{"name": "special_function", "arguments": {"arg


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/Reka-Edge.jinja]\x1b[0m
 thinking
</think>

Hello, world!
What's up?


\x1b[38;5;126m[models/templates/unsloth-Apriel-1.5.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/unsloth-Apriel-1.5.jinja]\x1b[0m
<tool_calls>[{"name": "special_function", "arguments": {"arg1": 1}}]</tool_calls>


\x1b[38;5;126m[models/templates/unsloth-Apriel-1.5.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/Apriel-1.6-15b-Thinker-fixed.jinja]\x1b[0m
I'm
thinking
[BEGIN FINAL RESPONSE]
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Apriel-1.6-15b-Thinker-fixed.jinja]\x1b[0m
I'm
thinking
[BEGIN FINAL RESPONSE]
<tool_calls>[{"name": "special_function", "arguments": {"arg1": 1}}]</tool_calls>


\x1b[38;5;126m[models/templates/Apriel-1.6-15b-Thinker-fixed.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/Apriel-1.6-15b-Thinker-fixed.jinja]\x1b[0m
 thinking
[BEGIN FINAL RESPONSE]
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Qwen3-ASR.jinja]\x1b[0m
language English<asr_text>And so, my fellow Americans, ask not.


\x1b[38;5;126m[models/templates/Qwen3-ASR.jinja]\x1b[0m
language None<asr_text>


\x1b[38;5;126m[models/templates/Qwen3-ASR.jinja]\x1b[0m
language English<asr_text>Hello


\x1b[38;5;126m[models/templates/Mistral-Small-3.2-24B-Instruct-2506.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/Mistral-Small-3.2-24B-Instruct-2506.jinja]\x1b[0m
[TOOL_CALLS]special_function[CALL_ID]123456789[ARGS]{"arg1": 1}


\x1b[38;5;126m[models/templates/Mistral-Small-3.2-24B-Instruct-2506.jinja]\x1b[0m
[TOOL_CALLS]special_function[CALL_ID]000000001[ARGS]{"arg1": 1}[TOOL_CALLS]special_function_with_opt[CALL_ID]000000002[ARGS]{"arg1": 1, "arg2": 2}


\x1b[38;5;126m[models/templates/Mistral-Small-3.2-24B-Instruct-2506.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/unsloth-mistral-Devstral-Small-2507.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/unsloth-mistral-Devstral-Small-2507.jinja]\x1b[0m
[TOOL_CALLS]special_function[ARGS]{"arg1": 1}


\x1b[38;5;126m[models/templates/unsloth-mistral-Devstral-Small-2507.jinja]\x1b[0m
Hello, world!
What's up?[TOOL_CALLS]special_function[ARGS]{"arg1": 1}


\x1b[38;5;126m[models/templates/meta-llama-Llama-3.1-8B-Instruct.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/meta-llama-Llama-3.1-8B-Instruct.jinja]\x1b[0m
```json
"42"
```


\x1b[38;5;126m[models/templates/meta-llama-Llama-3.1-8B-Instruct.jinja]\x1b[0m
"42"



\x1b[38;5;126m[models/templates/meta-llama-Llama-3.1-8B-Instruct.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/meta-llama-Llama-3.2-3B-Instruct.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/meta-llama-Llama-3.2-3B-Instruct.jinja]\x1b[0m
{"name": "special_function", "parameters": {"arg1": 1}}


\x1b[38;5;126m[models/templates/meta-llama-Llama-3.2-3B-Instruct.jinja]\x1b[0m
{"name":"special_function","parameters":{"arg1":1}}


\x1b[38;5;126m[models/templates/meta-llama-Llama-3.2-3B-Instruct.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/meta-llama-Llama-3.3-70B-Instruct.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/meta-llama-Llama-3.3-70B-Instruct.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/muse-glimmer.jinja, tokenized]\x1b[0m
 to=user<|message|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/muse-glimmer.jinja, tokenized]\x1b[0m
 to=special_function<|message|><atem:function_calls>
<atem:invoke name="special_function">
<atem:parameter name="arg1">1</atem:parameter>
</atem:invoke>
</atem:function_calls>


\x1b[38;5;126m[models/templates/muse-glimmer.jinja, tokenized]\x1b[0m
 to=special_function<|message|><atem:function_calls>
<atem:invoke name="special_function">
<atem:parameter name="arg1">1</atem:parameter>
</atem:invoke>
</atem:function_calls><|eom|><|start|>assistant to=special_function_with_opt<|message|><atem:function_calls>
<atem:invoke name="special_function_with_opt">
<atem:parameter name="arg1">1</atem:parameter>
<atem:parameter name="arg2">2</atem:parameter>
</atem:invoke>
</atem:function_calls>


\x1b[38;5;126m[models/templates/muse-glimmer.jinja, tokenized]\x1b[0m
 to=self<|message|>I'm
thinking<|eom|><|start|>assistant to=special_function<|message|><atem:function_calls>
<atem:invoke name="special_function">
<atem:parameter name="arg1">1</atem:parameter>
</atem:invoke>
</atem:function_calls>


\x1b[38;5;126m[models/templates/muse-glimmer.jinja, tokenized]\x1b[0m
 to=user<|message|>Hello, world!
What's up?<|eom|><|start|>assistant to=special_function<|message|><atem:function_calls>
<atem:invoke name="special_function">
<atem:parameter name="arg1">1</atem:parameter>
</atem:invoke>
</atem:function_calls>


\x1b[38;5;126m[models/templates/muse-glimmer.jinja, tokenized]\x1b[0m
 to=user<|message|>You invoke it like this:
<atem:function_calls>
<atem:invoke name="special_function">
<atem:parameter name="arg1">1</atem:parameter>
</atem:invoke>
</atem:function_calls>


\x1b[38;5;126m[models/templates/muse-glimmer.jinja, tokenized]\x1b[0m
 to=user<|message|>{"amount": 123.45, "date": "2025-12-03"}


\x1b[38;5;126m[models/templates/muse-glimmer.jinja, tokenized]\x1b[0m
 to=self<|message|>I need to output the invoice details in JSON<|eom|><|start|>assistant to=user<|message|>{"amount": 123.45, "date": "2025-12-03"}


\x1b[38;5;126m[models/templates/muse-glimmer.jinja, tokenized]\x1b[0m
 to=self<|message|>I could use <atem:function_calls>
<atem:invoke name="special_function">
<atem:parameter name="arg1">1</atem:parameter>
</atem:invoke>
</atem:function_calls> here<|eom|><|start|>assistant to=user<|message|>Hello!


\x1b[38;5;126m[models/templates/OVHaiLLM-Olala-v1.0-mini.jinja, tokenized]\x1b[0m
I'm
thinking<|channel_end|><|channel_start|>final<|content|>Hello, world!
What's up?<|channel_end|>


\x1b[38;5;126m[models/templates/OVHaiLLM-Olala-v1.0-mini.jinja, tokenized]\x1b[0m
I'm
thinking<|channel_end|><|channel_start|>final<|content|>Hello, world!
What's up?<|channel_end|>


\x1b[38;5;126m[models/templates/OVHaiLLM-Olala-v1.0-mini.jinja, tokenized]\x1b[0m
I'm
thinking<|channel_end|><|channel_start|>final<|content|><|channel_end|><|channel_start|>tools<|content|><toolcalls><call id="call_0"><name>special_function</name><arguments>{"arg1": 1}</arguments></call></toolcalls><|channel_end|>


\x1b[38;5;126m[models/templates/OVHaiLLM-Olala-v1.0-mini.jinja, tokenized]\x1b[0m
<|channel_end|><|channel_start|>tools<|content|><toolcalls>
    <call id="call_1">
        <name>special_function</name>
        <arguments>{"arg1": 1}</arguments>
    </call>
    <call id="call_2">
        <name>special_function_with_opt</name>
        <arguments>{"arg1": 1, "arg2": 2}</arguments>
    </call>
</toolcalls><|channel_end|>


\x1b[38;5;126m[models/templates/OVHaiLLM-Olala-v1.0-mini.jinja, tokenized]\x1b[0m
<|channel_end|><|channel_start|>final<|content|>Call it like <toolcalls></toolcalls><|channel_end|>


\x1b[38;5;126m[models/templates/OVHaiLLM-Olala-v1.0-mini.jinja, tokenized]\x1b[0m
I need JSON<|channel_end|><|channel_start|>final<|content|>{"amount": 123.45, "date": "2025-12-03"}<|channel_end|>


\x1b[38;5;126m[models/templates/muse-spark.jinja]\x1b[0m
 to=user<|message|>Hello, world!
What's up?<|eot|>


\x1b[38;5;126m[models/templates/muse-spark.jinja]\x1b[0m
 to=commentary<|message|>Hello, world!
What's up?<|eom|><|start|>assistant to=user<|message|>Done!<|eot|>


\x1b[38;5;126m[models/templates/muse-spark.jinja]\x1b[0m
 to=commentary<|message|>Let me look that up.<|eom|><|start|>assistant to=special_function<|message|><atem:function_calls>
<atem:invoke name="special_function">
<atem:parameter name="arg1">1</atem:parameter>
</atem:invoke>
</atem:function_calls>


\x1b[38;5;126m[models/templates/muse-spark.jinja]\x1b[0m
 to=self<|message|>Thinking.<|eom|><|start|>assistant to=commentary<|message|>Working on it.<|eom|><|start|>assistant to=user<|message|>Hello!<|eot|>


\x1b[38;5;126m[models/templates/muse-spark.jinja]\x1b[0m
 to=user<|message|>{"amount": 123.45, "date": "2025-12-03"}


\x1b[38;5;126m[models/templates/muse-spark.jinja]\x1b[0m
 to=self<|message|>I need to output the invoice details in JSON<|eom|><|start|>assistant to=user<|message|>{"amount": 123.45, "date": "2025-12-03"}


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>final<|message|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>final code<|message|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>final <|constrain|>json<|message|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>commentary<|message|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>analysis<|message|>I'm
thinking<|end|><|start|>assistant<|channel|>final<|message|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>analysis<|message|>I'm
thinking<|end|><|start|>assistant<|channel|>final<|message|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>analysis<|message|>I'm
thinking


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
 to=functions.special_function<|channel|>analysis<|message|>{"arg1": 1}


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
 to=functions.special_function_with_opt<|channel|>analysis<|message|>{"arg1": 1}


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>commentary to=functions.special_function_with_opt<|message|>{"arg1": 1}


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>analysis<|message|>I'm
thinking<|end|><|start|>assistant to=functions.special_function<|channel|>analysis<|message|>{"arg1": 1}


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
 to=functions.todo_list<|channel|>analysis<|message|>{"todos": ["buy milk"]}


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>analysis to=functions.special_function<|message|>{"arg1": 1}


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
 to=functions.special_function<|channel|>analysis <|constrain|>json<|message|>{"arg1": 1}


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>commentary to=functions.special_function<|message|>{"arg1": 1}


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>analysis<|message|>I'm
thinking<|end|><|start|>assistant to=functions.special_function<|channel|>analysis<|message|>{"arg1": 1}


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>analysis<|message|>Thinking about edit...<|end|><|start|>assistant<|channel|>commentary to=functions.edit <|constrain|>json<|message|>{"oldString": "if (part < railCount - 1) {", "newString": "if (part < 4) {", "replaceAll": false}


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>analysis<|message|>I need to output the invoice details in JSON<|end|><|start|>assistant<|channel|>final <|constrain|>json<|message|>{"amount": 123.45, "date": "2025-12-03"}


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>analysis<|message|>I will execute python to say hello<|end|><|start|>assistant to=container.exec<|channel|>commentary<|message|>python3 -c 'print("hello")'


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>analysis<|message|>I will execute python to say hello<|end|><|start|>assistant<|channel|>commentary to=python <|constrain|>code<|message|>print("hello")


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>commentary to=assistant<|channel|>analysis<|message|>I'm
thinking<|end|><|start|>assistant<|channel|>final<|message|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
<|channel|>analysis<|message|>I'm
thinking<|end|><|start|>assistant<|channel|>commentary to=assistant<|channel|>final<|message|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/openai-gpt-oss-120b.jinja, tokenized]\x1b[0m
 thinking<|end|><|start|>assistant<|channel|>final<|message|>Hello, world!
What's up?


\x1b[38;5;126m[models/templates/llm-jp-llm-jp-4.1-8b-thinking.jinja]\x1b[0m
<|channel|> final<|message|> Hello, world!
What's up?


\x1b[38;5;126m[models/templates/llm-jp-llm-jp-4.1-8b-thinking.jinja]\x1b[0m
<|channel|> final<|message|>  padded


\x1b[38;5;126m[models/templates/llm-jp-llm-jp-4.1-8b-thinking.jinja]\x1b[0m
<|channel|> analysis<|message|> I'm
thinking<|end|><|start|> assistant<|channel|> final<|message|> Hello, world!
What's up?


\x1b[38;5;126m[models/templates/llm-jp-llm-jp-4.1-8b-thinking.jinja]\x1b[0m
<|channel|> analysis<|message|> I'm
thinking


\x1b[38;5;126m[models/templates/llm-jp-llm-jp-4.1-8b-thinking.jinja]\x1b[0m
<|channel|> analysis<|message|> I'm
thinking<|end|><|start|> assistant to=functions.special_function<|channel|> commentary <|constrain|>  json<|message|> {"arg1": 1}


\x1b[38;5;126m[models/templates/llm-jp-llm-jp-4.1-8b-thinking.jinja]\x1b[0m
<|channel|> commentary to=functions.special_function<|message|> {"arg1": 1}


\x1b[38;5;126m[models/templates/llm-jp-llm-jp-4.1-8b-thinking.jinja]\x1b[0m
<|channel|> analysis<|message|> I'm
thinking<|end|><|start|> assistant to=functions.special_function<|channel|> commentary <|constrain|>  json<|message|> {"arg1": 1}<|end|><|start|> assistant to=functions.special_function<|channel|> commentary <|constrain|>  json<|message|> {"arg1": 2}


\x1b[38;5;126m[models/templates/llm-jp-llm-jp-4.1-8b-thinking.jinja]\x1b[0m
<|channel|> analysis<|message|> I need to output the invoice details in JSON<|end|><|start|> assistant<|channel|> final <|constrain|>  json<|message|> {"amount": 123.45, "date": "2025-12-03"}


\x1b[38;5;126m[models/templates/StepFun3.5-Flash.jinja, tokenized]\x1b[0m
I was thinking
</think>
Now I'm not.


\x1b[38;5;126m[models/templates/StepFun3.5-Flash.jinja, tokenized]\x1b[0m
Let me call the magic tool
</think>
<tool_call>
<function=magic>
<parameter=name>
fooBar
</parameter>
<parameter=ref>
5123123
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/StepFun3.5-Flash.jinja, tokenized]\x1b[0m
Let me call the special function
</think>
<tool_call>
<function=special_function>
<parameter=arg1>
42555916
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/StepFun3.5-Flash.jinja, tokenized]\x1b[0m
Let me call the special function with opt
</think>
<tool_call>
<function=special_function_with_opt>
<parameter=arg1>
42555916
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/StepFun3.5-Flash.jinja, tokenized]\x1b[0m
Let me call the magic_int function
</think>
<tool_call>
<function=magic_int>
<parameter=ref>
42555916
</parameter>
<parameter=name>
baz
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/StepFun3.5-Flash.jinja, tokenized]\x1b[0m
Call string_param with empty text
</think>
<tool_call>
<function=string_param>
<parameter=text>

</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/StepFun3.5-Flash.jinja, tokenized]\x1b[0m
Test simple quoted unquoted
</think>
<tool_call>
<function=quoted_unquoted>
<parameter=quoted>
"foo"
</parameter>
<parameter=unquoted>
foo
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/StepFun3.5-Flash.jinja, tokenized]\x1b[0m
Test complex quoted unquoted
</think>
<tool_call>
<function=quoted_unquoted>
<parameter=quoted>
"printf(\"foo\");"
</parameter>
<parameter=unquoted>
printf("foo");
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/StepFun3.5-Flash.jinja, tokenized]\x1b[0m
Test negative number
</think>
<tool_call>
<function=magic_int>
<parameter=ref>
-14
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/StepFun3.5-Flash.jinja, tokenized]\x1b[0m
Test decimal number
</think>
<tool_call>
<function=amount>
<parameter=orig>
3.14
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/StepFun3.5-Flash.jinja, tokenized]\x1b[0m
Test imaginary number
</think>
<tool_call>
<function=imaginary_number>
<parameter=number>
{ "real": 3.14, "imaginary": 2.71 }
</parameter>
</function>
</tool_call>


\x1b[38;5;126m[models/templates/StepFun3.5-Flash.jinja, tokenized]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/StepFun3.5-Flash.jinja, tokenized]\x1b[0m
 thinking
</think>
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/GigaChat3-10B-A1.8B.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/GigaChat3-10B-A1.8B.jinja]\x1b[0m
<|message_sep|>

function call<|role_sep|>
{"name": "special_function", "arguments": {"arg1": 1}}


\x1b[38;5;126m[models/templates/GigaChat3-10B-A1.8B.jinja]\x1b[0m
Hello, world!
What's up?<|message_sep|>

function call<|role_sep|>
{"name": "special_function", "arguments": {"arg1": 1}}


\x1b[38;5;126m[models/templates/GigaChat3-10B-A1.8B.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/GigaChat3.1-10B-A1.8B.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/GigaChat3.1-10B-A1.8B.jinja]\x1b[0m
<|function_call|>{"name": "special_function", "arguments": {"arg1": 1}}


\x1b[38;5;126m[models/templates/GigaChat3.1-10B-A1.8B.jinja]\x1b[0m
Hello, world!
What's up?<|function_call|>{"name": "special_function", "arguments": {"arg1": 1}}


\x1b[38;5;126m[models/templates/GigaChat3.1-10B-A1.8B.jinja]\x1b[0m
world!
What's up?


\x1b[38;5;126m[models/templates/google-translategemma-4b-it.jinja]\x1b[0m
Hello, world!
What's up?

render_message_to_json: Neither string content nor typed content is supported by the template. This is unexpected and may lead to issues.
TranslateGemma: source_lang_code not set in chat_template_kwargs, defaulting to en-GB
TranslateGemma: target_lang_code not set in chat_template_kwargs, defaulting to en-GB

\x1b[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja]\x1b[0m
Hello, world!
What's up?


\x1b[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja]\x1b[0m
<function name="python"><param name="code">print('Hello, World!')</param></function>


\x1b[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja]\x1b[0m
<function name="empty_args"></function>


\x1b[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja]\x1b[0m
<function name="python"><param name="code">print('x')</param></function>


\x1b[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja]\x1b[0m
<function name="html"><param name="markup"><![CDATA[<a href="/x">hi</a> </param>]]></param></function>


\x1b[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja]\x1b[0m
I'm thinking</think><function name="python"><param name="code">print('hey')</param></function>


\x1b[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja]\x1b[0m
<function name="python"><param name="code">print('x')</param></function>
<function name="python"><param name="code">print('y')</param></function>


\x1b[38;5;126m[models/templates/openbmb-MiniCPM5-1B.jinja]\x1b[0m
 thinking</think>Hello, world!
What's up?


[chat] All tests passed!
````

</details>
