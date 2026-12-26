# test-peg-parser · 1–217

[Back to the test item](../riscv64-commands-and-output.md#rocm-on-38)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/bin/test-peg-parser
```

217 passed.

| Case | Result |
|---|---|
| <code>escape_sequence_newline (1 assertion(s))</code> | PASS |
| <code>escape_sequence_tab (1 assertion(s))</code> | PASS |
| <code>escape_sequence_backslash (1 assertion(s))</code> | PASS |
| <code>escape_sequence_space_fail (1 assertion(s))</code> | PASS |
| <code>escaped_dash_a (1 assertion(s))</code> | PASS |
| <code>escaped_dash_literal (1 assertion(s))</code> | PASS |
| <code>escaped_dash_z (1 assertion(s))</code> | PASS |
| <code>escaped_dash_b_fail (1 assertion(s))</code> | PASS |
| <code>chars (8 assertion(s))</code> | PASS |
| <code>optional_present (2 assertion(s))</code> | PASS |
| <code>optional_absent (2 assertion(s))</code> | PASS |
| <code>partial_match_need_more (1 assertion(s))</code> | PASS |
| <code>optional (5 assertion(s))</code> | PASS |
| <code>literal_success (1 assertion(s))</code> | PASS |
| <code>char_class_lowercase_success (1 assertion(s))</code> | PASS |
| <code>char_class_uppercase_fail (1 assertion(s))</code> | PASS |
| <code>char_class_with_dash_lowercase (1 assertion(s))</code> | PASS |
| <code>char_class_with_dash_literal_dash (1 assertion(s))</code> | PASS |
| <code>char_class_with_dash_uppercase_fail (1 assertion(s))</code> | PASS |
| <code>sequence_partial_match_1 (1 assertion(s))</code> | PASS |
| <code>sequence_partial_match_2 (1 assertion(s))</code> | PASS |
| <code>sequence_partial_match_3 (1 assertion(s))</code> | PASS |
| <code>sequence_full_match (1 assertion(s))</code> | PASS |
| <code>sequence_no_match (1 assertion(s))</code> | PASS |
| <code>choices_partial_match_1 (1 assertion(s))</code> | PASS |
| <code>choices_partial_match_2 (1 assertion(s))</code> | PASS |
| <code>choices_full_match_1 (1 assertion(s))</code> | PASS |
| <code>choices_full_match_2 (1 assertion(s))</code> | PASS |
| <code>choices_no_match (1 assertion(s))</code> | PASS |
| <code>zero_or_more_partial_match_1 (1 assertion(s))</code> | PASS |
| <code>zero_or_more_partial_match_2 (1 assertion(s))</code> | PASS |
| <code>zero_or_more_full_match (1 assertion(s))</code> | PASS |
| <code>one_or_more_partial_match_1 (1 assertion(s))</code> | PASS |
| <code>one_or_more_partial_match_2 (1 assertion(s))</code> | PASS |
| <code>one_or_more_full_match (1 assertion(s))</code> | PASS |
| <code>one_or_more_no_match (1 assertion(s))</code> | PASS |
| <code>partial parsing (23 assertion(s))</code> | PASS |
| <code>consumes the delimiter and its rest (3 assertion(s))</code> | PASS |
| <code>picks the branch of the delimiter found (2 assertion(s))</code> | PASS |
| <code>waits for the rest of a partial delimiter (1 assertion(s))</code> | PASS |
| <code>optional may end before a delimiter (2 assertion(s))</code> | PASS |
| <code>fails when content stops off a delimiter (1 assertion(s))</code> | PASS |
| <code>through (9 assertion(s))</code> | PASS |
| <code>simple_number (1 assertion(s))</code> | PASS |
| <code>simple_list (1 assertion(s))</code> | PASS |
| <code>nested_list (1 assertion(s))</code> | PASS |
| <code>deeply_nested_list (1 assertion(s))</code> | PASS |
| <code>need_more_input_match (1 assertion(s))</code> | PASS |
| <code>no_match (1 assertion(s))</code> | PASS |
| <code>marker (2 assertion(s))</code> | PASS |
| <code>recursive rules (8 assertion(s))</code> | PASS |
| <code>basic (53 assertion(s))</code> | PASS |
| <code>case 0: Hello (2 assertion(s))</code> | PASS |
| <code>case 1: Caf\xc3\xa9 (2 assertion(s))</code> | PASS |
| <code>case 2: \xe4\xbd\xa0\xe5\xa5\xbd (2 assertion(s))</code> | PASS |
| <code>case 3: \xf0\x9f\x9a\x80 (2 assertion(s))</code> | PASS |
| <code>case 4: Caf\xc3 (2 assertion(s))</code> | PASS |
| <code>case 5: \xe4\xbd (2 assertion(s))</code> | PASS |
| <code>case 6: \xf0\x9f\x9a (2 assertion(s))</code> | PASS |
| <code>case 7: \xff\xfe (1 assertion(s))</code> | PASS |
| <code>case 8: Hello\x80World (1 assertion(s))</code> | PASS |
| <code>case 9: \xc3( (1 assertion(s))</code> | PASS |
| <code>any (17 assertion(s))</code> | PASS |
| <code>case 0: \xe4\xb8\x80 (2 assertion(s))</code> | PASS |
| <code>case 1: \xe4\xbd\xa0 (2 assertion(s))</code> | PASS |
| <code>case 2: \xe5\xa5\xbd (2 assertion(s))</code> | PASS |
| <code>case 3: \xe9\xbf\xbf (2 assertion(s))</code> | PASS |
| <code>case 4: a (1 assertion(s))</code> | PASS |
| <code>case 5: \xe4\xb7\xbf (1 assertion(s))</code> | PASS |
| <code>case 6: \xea\x80\x80 (1 assertion(s))</code> | PASS |
| <code>case 7: \xe4\xb8 (2 assertion(s))</code> | PASS |
| <code>case 8: \xe5\xa5 (2 assertion(s))</code> | PASS |
| <code>unicode range U+4E00-U+9FFF (CJK) (15 assertion(s))</code> | PASS |
| <code>case 0: \xf0\x9f\x98\x80 (2 assertion(s))</code> | PASS |
| <code>case 1: \xf0\x9f\x98\x81 (2 assertion(s))</code> | PASS |
| <code>case 2: \xf0\x9f\x99\x8f (2 assertion(s))</code> | PASS |
| <code>case 3: \xf0\x9f\x97\xbf (1 assertion(s))</code> | PASS |
| <code>case 4: \xf0\x9f\x99\x90 (1 assertion(s))</code> | PASS |
| <code>case 5: \xf0\x9f\x9a\x80 (1 assertion(s))</code> | PASS |
| <code>case 6: \xf0\x9f\x98 (2 assertion(s))</code> | PASS |
| <code>case 7: \xf0\x9f (2 assertion(s))</code> | PASS |
| <code>unicode range U+1F600-U+1F64F (emoticons) (13 assertion(s))</code> | PASS |
| <code>case 0: \xe4\xb8\x80 (2 assertion(s))</code> | PASS |
| <code>case 1: \xe4\xbd\xa0 (2 assertion(s))</code> | PASS |
| <code>case 2: \xf0\x9f\x98\x80 (2 assertion(s))</code> | PASS |
| <code>case 3: 5 (2 assertion(s))</code> | PASS |
| <code>case 4: a (1 assertion(s))</code> | PASS |
| <code>case 5: \xf0\x9f\x9a\x80 (1 assertion(s))</code> | PASS |
| <code>case 6: \xe4\xb8 (2 assertion(s))</code> | PASS |
| <code>case 7: \xf0\x9f\x98 (2 assertion(s))</code> | PASS |
| <code>mixed unicode ranges (14 assertion(s))</code> | PASS |
| <code>char classes (42 assertion(s))</code> | PASS |
| <code>case 0: \xe4\xbd\xa0\xe5\xa5\xbd&lt;/tag&gt; (2 assertion(s))</code> | PASS |
| <code>case 1: \xf0\x9f\x98\x80&lt;/tag&gt; (2 assertion(s))</code> | PASS |
| <code>case 2: Hello \xe4\xb8\x96\xe7\x95\x8c!&lt;/tag&gt; (2 assertion(s))</code> | PASS |
| <code>ASCII delimiter with Unicode content (6 assertion(s))</code> | PASS |
| <code>case 0: content\xf0\x9f\x98 (2 assertion(s))</code> | PASS |
| <code>case 1: hello\xe4\xb8 (2 assertion(s))</code> | PASS |
| <code>case 2: \xe4\xbd\xa0\xe5\xa5\xbd (2 assertion(s))</code> | PASS |
| <code>incomplete UTF-8 at end (6 assertion(s))</code> | PASS |
| <code>case 0: Hello\xff\xfe&lt;/tag&gt; (3 assertion(s))</code> | PASS |
| <code>case 1: Hello\x80World&lt;/tag&gt; (3 assertion(s))</code> | PASS |
| <code>case 2: \xc3(&lt;/tag&gt; (3 assertion(s))</code> | PASS |
| <code>case 3: \xe4\xb8A&lt;/tag&gt; (3 assertion(s))</code> | PASS |
| <code>case 4: \xe4\xb8&lt;/tag&gt; (3 assertion(s))</code> | PASS |
| <code>case 5: Hello\xe4\xb8 (3 assertion(s))</code> | PASS |
| <code>case 6: \xe4\xbd\xa0\xff\xe5\xa5\xbd&lt;/tag&gt; (3 assertion(s))</code> | PASS |
| <code>malformed UTF-8 (21 assertion(s))</code> | PASS |
| <code>malformed UTF-8 rescanned by backtracking (3 assertion(s))</code> | PASS |
| <code>until parser (36 assertion(s))</code> | PASS |
| <code>case 0: Hello World" (2 assertion(s))</code> | PASS |
| <code>case 1: Caf\xc3\xa9" (2 assertion(s))</code> | PASS |
| <code>case 2: \xe4\xbd\xa0\xe5\xa5\xbd" (2 assertion(s))</code> | PASS |
| <code>case 3: \xf0\x9f\x98\x80" (2 assertion(s))</code> | PASS |
| <code>case 4: Hello \xe4\xb8\x96\xe7\x95\x8c!" (2 assertion(s))</code> | PASS |
| <code>valid UTF-8 characters (10 assertion(s))</code> | PASS |
| <code>case 0: Caf\xc3 (2 assertion(s))</code> | PASS |
| <code>case 1: Hello\xe4\xb8 (2 assertion(s))</code> | PASS |
| <code>case 2: Text\xf0\x9f\x98 (2 assertion(s))</code> | PASS |
| <code>case 3: \xe4\xbd (2 assertion(s))</code> | PASS |
| <code>incomplete UTF-8 (8 assertion(s))</code> | PASS |
| <code>case 0: Hello\xff\xfe (1 assertion(s))</code> | PASS |
| <code>case 1: Hello\x80World (1 assertion(s))</code> | PASS |
| <code>case 2: \xc3( (1 assertion(s))</code> | PASS |
| <code>malformed UTF-8 (3 assertion(s))</code> | PASS |
| <code>case 0: Hello\u0041" (2 assertion(s))</code> | PASS |
| <code>case 1: \xe4\xbd\xa0\n\xe5\xa5\xbd" (2 assertion(s))</code> | PASS |
| <code>case 2: \xe4\xbd\xa0\"\xe5\xa5\xbd" (2 assertion(s))</code> | PASS |
| <code>escape sequences with UTF-8 (6 assertion(s))</code> | PASS |
| <code>json_string parser (27 assertion(s))</code> | PASS |
| <code>unicode (122 assertion(s))</code> | PASS |
| <code>simple JSON object parsing (2 assertion(s))</code> | PASS |
| <code>JSON array with mixed types (2 assertion(s))</code> | PASS |
| <code>nested JSON with objects and arrays (2 assertion(s))</code> | PASS |
| <code>need_more_input() parsing - incomplete object (1 assertion(s))</code> | PASS |
| <code>need_more_input() parsing - incomplete array (1 assertion(s))</code> | PASS |
| <code>need_more_input() parsing - incomplete nested structure (1 assertion(s))</code> | PASS |
| <code>{"text": "hello\ (2 assertion(s))</code> | PASS |
| <code>{"text": "hello\u (2 assertion(s))</code> | PASS |
| <code>{"text": "hello\u00 (2 assertion(s))</code> | PASS |
| <code>need_more_input() parsing - incomplete escape sequence (6 assertion(s))</code> | PASS |
| <code>success (1 assertion(s))</code> | PASS |
| <code>partial (1 assertion(s))</code> | PASS |
| <code>failed (1 assertion(s))</code> | PASS |
| <code>object member (3 assertion(s))</code> | PASS |
| <code>deep JSON (3 assertion(s))</code> | PASS |
| <code>json (21 assertion(s))</code> | PASS |
| <code>literal grammar generation (1 assertion(s))</code> | PASS |
| <code>char class grammar (1 assertion(s))</code> | PASS |
| <code>sequence grammar (1 assertion(s))</code> | PASS |
| <code>choice grammar (1 assertion(s))</code> | PASS |
| <code>one_or_more grammar (1 assertion(s))</code> | PASS |
| <code>zero_or_more grammar (1 assertion(s))</code> | PASS |
| <code>optional grammar (1 assertion(s))</code> | PASS |
| <code>until grammar (1 assertion(s))</code> | PASS |
| <code>until grammar overlapping delimiter (1 assertion(s))</code> | PASS |
| <code>until grammar unicode delimiter (1 assertion(s))</code> | PASS |
| <code>until grammar multiple delimiters (1 assertion(s))</code> | PASS |
| <code>through grammar (1 assertion(s))</code> | PASS |
| <code>through grammar terminates at first delimiter (1 assertion(s))</code> | PASS |
| <code>through grammar multiple delimiters (1 assertion(s))</code> | PASS |
| <code>until grammar with parser delimiters (1 assertion(s))</code> | PASS |
| <code>delimiters see through tags and atomics (1 assertion(s))</code> | PASS |
| <code>delimiters expand a choice in a sequence (1 assertion(s))</code> | PASS |
| <code>delimiters reject anything but sequences, choices, literals, and tokens (1 assertion(s))</code> | PASS |
| <code>through branches reject a shared delimiter (1 assertion(s))</code> | PASS |
| <code>through grammar branches continue with their rest (1 assertion(s))</code> | PASS |
| <code>through grammar optional may end before a delimiter (1 assertion(s))</code> | PASS |
| <code>trigger rules emit their start and rest when not lazy (1 assertion(s))</code> | PASS |
| <code>trigger rules make the lazy grammar scan for their starts (1 assertion(s))</code> | PASS |
| <code>scanning grammar lets other named tokens through (1 assertion(s))</code> | PASS |
| <code>token sets (1 assertion(s))</code> | PASS |
| <code>through grammar suffix delimiter offers both rests (1 assertion(s))</code> | PASS |
| <code>complex expressions with parentheses (1 assertion(s))</code> | PASS |
| <code>rule references (1 assertion(s))</code> | PASS |
| <code>escaping in literals (1 assertion(s))</code> | PASS |
| <code>operator&lt;&lt; (whitespace insertion) (1 assertion(s))</code> | PASS |
| <code>emit only reachable rules (1 assertion(s))</code> | PASS |
| <code>tagged choice inside sequence gets parenthesized (1 assertion(s))</code> | PASS |
| <code>tagged sequence inside choice gets parenthesized (1 assertion(s))</code> | PASS |
| <code>atomic choice inside repetition gets parenthesized (1 assertion(s))</code> | PASS |
| <code>silent parser emits nothing in gbnf (1 assertion(s))</code> | PASS |
| <code>silent choice inside sequence emits nothing (1 assertion(s))</code> | PASS |
| <code>silent wrapped in tag emits nothing (1 assertion(s))</code> | PASS |
| <code>gbnf parser emits custom grammar (1 assertion(s))</code> | PASS |
| <code>nested transparent wrappers get parenthesized (1 assertion(s))</code> | PASS |
| <code>emit only trigger rules (and references) (2 assertion(s))</code> | PASS |
| <code>gbnf (41 assertion(s))</code> | PASS |
| <code>simple Python dict object parsing (2 assertion(s))</code> | PASS |
| <code>Python array with mixed types (2 assertion(s))</code> | PASS |
| <code>nested Python dict with objects and arrays (2 assertion(s))</code> | PASS |
| <code>Python dict with escaped single quotes (2 assertion(s))</code> | PASS |
| <code>Python dict with double quotes inside single quotes (2 assertion(s))</code> | PASS |
| <code>complex Python dict example from requirements (2 assertion(s))</code> | PASS |
| <code>need_more_input() parsing - incomplete object (1 assertion(s))</code> | PASS |
| <code>need_more_input() parsing - incomplete single-quoted string (1 assertion(s))</code> | PASS |
| <code>unicode in Python dict strings (2 assertion(s))</code> | PASS |
| <code>Python dict with unicode escapes (2 assertion(s))</code> | PASS |
| <code>Python parser accepts double-quoted strings (2 assertion(s))</code> | PASS |
| <code>Python parser with mixed quote styles (2 assertion(s))</code> | PASS |
| <code>True (2 assertion(s))</code> | PASS |
| <code>False (2 assertion(s))</code> | PASS |
| <code>None (2 assertion(s))</code> | PASS |
| <code>rejects JSON-style true/false/null (3 assertion(s))</code> | PASS |
| <code>Python True/False/None (9 assertion(s))</code> | PASS |
| <code>simple string (2 assertion(s))</code> | PASS |
| <code>string with escaped single quote (2 assertion(s))</code> | PASS |
| <code>string with double quotes (2 assertion(s))</code> | PASS |
| <code>incomplete string (1 assertion(s))</code> | PASS |
| <code>single-quoted string content parser (7 assertion(s))</code> | PASS |
| <code>json() rejects single quotes by default (1 assertion(s))</code> | PASS |
| <code>json() accepts single quotes with pre-registered flexible json-string rule (2 assertion(s))</code> | PASS |
| <code>json() still accepts double quotes with flexible json-string rule (2 assertion(s))</code> | PASS |
| <code>json() accepts mixed quote styles with flexible json-string rule (2 assertion(s))</code> | PASS |
| <code>complex nested structure with flexible json-string rule (2 assertion(s))</code> | PASS |
| <code>json() parser with flexible json-string rule (9 assertion(s))</code> | PASS |
| <code>python-dict (47 assertion(s))</code> | PASS |
