# llama-cpp · riscv64 · ROCm ON

<a id="rocm-on-38"></a>

## 38. test-peg-parser · 217 passed

Check grammar parsing.

```sh
/usr/bin/test-peg-parser
```

<details>
<summary>Command output · exit 0</summary>

```text
basic
  chars
    escape_sequence_newline
    escape_sequence_newline (1 assertion(s))                                    [PASS]
    escape_sequence_tab
    escape_sequence_tab (1 assertion(s))                                        [PASS]
    escape_sequence_backslash
    escape_sequence_backslash (1 assertion(s))                                  [PASS]
    escape_sequence_space_fail
    escape_sequence_space_fail (1 assertion(s))                                 [PASS]
    escaped_dash_a
    escaped_dash_a (1 assertion(s))                                             [PASS]
    escaped_dash_literal
    escaped_dash_literal (1 assertion(s))                                       [PASS]
    escaped_dash_z
    escaped_dash_z (1 assertion(s))                                             [PASS]
    escaped_dash_b_fail
    escaped_dash_b_fail (1 assertion(s))                                        [PASS]
  chars (8 assertion(s))                                                        [PASS]
  optional
    optional_present
    optional_present (2 assertion(s))                                           [PASS]
    optional_absent
    optional_absent (2 assertion(s))                                            [PASS]
    partial_match_need_more
    partial_match_need_more (1 assertion(s))                                    [PASS]
  optional (5 assertion(s))                                                     [PASS]
  partial parsing
    literal_success
    literal_success (1 assertion(s))                                            [PASS]
    char_class_lowercase_success
    char_class_lowercase_success (1 assertion(s))                               [PASS]
    char_class_uppercase_fail
    char_class_uppercase_fail (1 assertion(s))                                  [PASS]
    char_class_with_dash_lowercase
    char_class_with_dash_lowercase (1 assertion(s))                             [PASS]
    char_class_with_dash_literal_dash
    char_class_with_dash_literal_dash (1 assertion(s))                          [PASS]
    char_class_with_dash_uppercase_fail
    char_class_with_dash_uppercase_fail (1 assertion(s))                        [PASS]
    sequence_partial_match_1
    sequence_partial_match_1 (1 assertion(s))                                   [PASS]
    sequence_partial_match_2
    sequence_partial_match_2 (1 assertion(s))                                   [PASS]
    sequence_partial_match_3
    sequence_partial_match_3 (1 assertion(s))                                   [PASS]
    sequence_full_match
    sequence_full_match (1 assertion(s))                                        [PASS]
    sequence_no_match
    sequence_no_match (1 assertion(s))                                          [PASS]
    choices_partial_match_1
    choices_partial_match_1 (1 assertion(s))                                    [PASS]
    choices_partial_match_2
    choices_partial_match_2 (1 assertion(s))                                    [PASS]
    choices_full_match_1
    choices_full_match_1 (1 assertion(s))                                       [PASS]
    choices_full_match_2
    choices_full_match_2 (1 assertion(s))                                       [PASS]
    choices_no_match
    choices_no_match (1 assertion(s))                                           [PASS]
    zero_or_more_partial_match_1
    zero_or_more_partial_match_1 (1 assertion(s))                               [PASS]
    zero_or_more_partial_match_2
    zero_or_more_partial_match_2 (1 assertion(s))                               [PASS]
    zero_or_more_full_match
    zero_or_more_full_match (1 assertion(s))                                    [PASS]
    one_or_more_partial_match_1
    one_or_more_partial_match_1 (1 assertion(s))                                [PASS]
    one_or_more_partial_match_2
    one_or_more_partial_match_2 (1 assertion(s))                                [PASS]
    one_or_more_full_match
    one_or_more_full_match (1 assertion(s))                                     [PASS]
    one_or_more_no_match
    one_or_more_no_match (1 assertion(s))                                       [PASS]
  partial parsing (23 assertion(s))                                             [PASS]
  through
    consumes the delimiter and its rest
    consumes the delimiter and its rest (3 assertion(s))                        [PASS]
    picks the branch of the delimiter found
    picks the branch of the delimiter found (2 assertion(s))                    [PASS]
    waits for the rest of a partial delimiter
    waits for the rest of a partial delimiter (1 assertion(s))                  [PASS]
    optional may end before a delimiter
    optional may end before a delimiter (2 assertion(s))                        [PASS]
    fails when content stops off a delimiter
    fails when content stops off a delimiter (1 assertion(s))                   [PASS]
  through (9 assertion(s))                                                      [PASS]
  recursive rules
    simple_number
    simple_number (1 assertion(s))                                              [PASS]
    simple_list
    simple_list (1 assertion(s))                                                [PASS]
    nested_list
    nested_list (1 assertion(s))                                                [PASS]
    deeply_nested_list
    deeply_nested_list (1 assertion(s))                                         [PASS]
    need_more_input_match
    need_more_input_match (1 assertion(s))                                      [PASS]
    no_match
    no_match (1 assertion(s))                                                   [PASS]
    marker
    marker (2 assertion(s))                                                     [PASS]
  recursive rules (8 assertion(s))                                              [PASS]
basic (53 assertion(s))                                                         [PASS]
unicode
  any
    case 0: Hello
    case 0: Hello (2 assertion(s))                                              [PASS]
    case 1: Caf\xc3\xa9
    case 1: Caf\xc3\xa9 (2 assertion(s))                                        [PASS]
    case 2: \xe4\xbd\xa0\xe5\xa5\xbd
    case 2: \xe4\xbd\xa0\xe5\xa5\xbd (2 assertion(s))                           [PASS]
    case 3: \xf0\x9f\x9a\x80
    case 3: \xf0\x9f\x9a\x80 (2 assertion(s))                                   [PASS]
    case 4: Caf\xc3
    case 4: Caf\xc3 (2 assertion(s))                                            [PASS]
    case 5: \xe4\xbd
    case 5: \xe4\xbd (2 assertion(s))                                           [PASS]
    case 6: \xf0\x9f\x9a
    case 6: \xf0\x9f\x9a (2 assertion(s))                                       [PASS]
    case 7: \xff\xfe
    case 7: \xff\xfe (1 assertion(s))                                           [PASS]
    case 8: Hello\x80World
    case 8: Hello\x80World (1 assertion(s))                                     [PASS]
    case 9: \xc3(
    case 9: \xc3( (1 assertion(s))                                              [PASS]
  any (17 assertion(s))                                                         [PASS]
  char classes
    unicode range U+4E00-U+9FFF (CJK)
      case 0: \xe4\xb8\x80
      case 0: \xe4\xb8\x80 (2 assertion(s))                                     [PASS]
      case 1: \xe4\xbd\xa0
      case 1: \xe4\xbd\xa0 (2 assertion(s))                                     [PASS]
      case 2: \xe5\xa5\xbd
      case 2: \xe5\xa5\xbd (2 assertion(s))                                     [PASS]
      case 3: \xe9\xbf\xbf
      case 3: \xe9\xbf\xbf (2 assertion(s))                                     [PASS]
      case 4: a
      case 4: a (1 assertion(s))                                                [PASS]
      case 5: \xe4\xb7\xbf
      case 5: \xe4\xb7\xbf (1 assertion(s))                                     [PASS]
      case 6: \xea\x80\x80
      case 6: \xea\x80\x80 (1 assertion(s))                                     [PASS]
      case 7: \xe4\xb8
      case 7: \xe4\xb8 (2 assertion(s))                                         [PASS]
      case 8: \xe5\xa5
      case 8: \xe5\xa5 (2 assertion(s))                                         [PASS]
    unicode range U+4E00-U+9FFF (CJK) (15 assertion(s))                         [PASS]
    unicode range U+1F600-U+1F64F (emoticons)
      case 0: \xf0\x9f\x98\x80
      case 0: \xf0\x9f\x98\x80 (2 assertion(s))                                 [PASS]
      case 1: \xf0\x9f\x98\x81
      case 1: \xf0\x9f\x98\x81 (2 assertion(s))                                 [PASS]
      case 2: \xf0\x9f\x99\x8f
      case 2: \xf0\x9f\x99\x8f (2 assertion(s))                                 [PASS]
      case 3: \xf0\x9f\x97\xbf
      case 3: \xf0\x9f\x97\xbf (1 assertion(s))                                 [PASS]
      case 4: \xf0\x9f\x99\x90
      case 4: \xf0\x9f\x99\x90 (1 assertion(s))                                 [PASS]
      case 5: \xf0\x9f\x9a\x80
      case 5: \xf0\x9f\x9a\x80 (1 assertion(s))                                 [PASS]
      case 6: \xf0\x9f\x98
      case 6: \xf0\x9f\x98 (2 assertion(s))                                     [PASS]
      case 7: \xf0\x9f
      case 7: \xf0\x9f (2 assertion(s))                                         [PASS]
    unicode range U+1F600-U+1F64F (emoticons) (13 assertion(s))                 [PASS]
    mixed unicode ranges
      case 0: \xe4\xb8\x80
      case 0: \xe4\xb8\x80 (2 assertion(s))                                     [PASS]
      case 1: \xe4\xbd\xa0
      case 1: \xe4\xbd\xa0 (2 assertion(s))                                     [PASS]
      case 2: \xf0\x9f\x98\x80
      case 2: \xf0\x9f\x98\x80 (2 assertion(s))                                 [PASS]
      case 3: 5
      case 3: 5 (2 assertion(s))                                                [PASS]
      case 4: a
      case 4: a (1 assertion(s))                                                [PASS]
      case 5: \xf0\x9f\x9a\x80
      case 5: \xf0\x9f\x9a\x80 (1 assertion(s))                                 [PASS]
      case 6: \xe4\xb8
      case 6: \xe4\xb8 (2 assertion(s))                                         [PASS]
      case 7: \xf0\x9f\x98
      case 7: \xf0\x9f\x98 (2 assertion(s))                                     [PASS]
    mixed unicode ranges (14 assertion(s))                                      [PASS]
  char classes (42 assertion(s))                                                [PASS]
  until parser
    ASCII delimiter with Unicode content
      case 0: \xe4\xbd\xa0\xe5\xa5\xbd</tag>
      case 0: \xe4\xbd\xa0\xe5\xa5\xbd</tag> (2 assertion(s))                   [PASS]
      case 1: \xf0\x9f\x98\x80</tag>
      case 1: \xf0\x9f\x98\x80</tag> (2 assertion(s))                           [PASS]
      case 2: Hello \xe4\xb8\x96\xe7\x95\x8c!</tag>
      case 2: Hello \xe4\xb8\x96\xe7\x95\x8c!</tag> (2 assertion(s))            [PASS]
    ASCII delimiter with Unicode content (6 assertion(s))                       [PASS]
    incomplete UTF-8 at end
      case 0: content\xf0\x9f\x98
      case 0: content\xf0\x9f\x98 (2 assertion(s))                              [PASS]
      case 1: hello\xe4\xb8
      case 1: hello\xe4\xb8 (2 assertion(s))                                    [PASS]
      case 2: \xe4\xbd\xa0\xe5\xa5\xbd
      case 2: \xe4\xbd\xa0\xe5\xa5\xbd (2 assertion(s))                         [PASS]
    incomplete UTF-8 at end (6 assertion(s))                                    [PASS]
    malformed UTF-8
      case 0: Hello\xff\xfe</tag>
      case 0: Hello\xff\xfe</tag> (3 assertion(s))                              [PASS]
      case 1: Hello\x80World</tag>
      case 1: Hello\x80World</tag> (3 assertion(s))                             [PASS]
      case 2: \xc3(</tag>
      case 2: \xc3(</tag> (3 assertion(s))                                      [PASS]
      case 3: \xe4\xb8A</tag>
      case 3: \xe4\xb8A</tag> (3 assertion(s))                                  [PASS]
      case 4: \xe4\xb8</tag>
      case 4: \xe4\xb8</tag> (3 assertion(s))                                   [PASS]
      case 5: Hello\xe4\xb8
      case 5: Hello\xe4\xb8 (3 assertion(s))                                    [PASS]
      case 6: \xe4\xbd\xa0\xff\xe5\xa5\xbd</tag>
      case 6: \xe4\xbd\xa0\xff\xe5\xa5\xbd</tag> (3 assertion(s))               [PASS]
    malformed UTF-8 (21 assertion(s))                                           [PASS]
    malformed UTF-8 rescanned by backtracking
    malformed UTF-8 rescanned by backtracking (3 assertion(s))                  [PASS]
  until parser (36 assertion(s))                                                [PASS]
  json_string parser
    valid UTF-8 characters
      case 0: Hello World"
      case 0: Hello World" (2 assertion(s))                                     [PASS]
      case 1: Caf\xc3\xa9"
      case 1: Caf\xc3\xa9" (2 assertion(s))                                     [PASS]
      case 2: \xe4\xbd\xa0\xe5\xa5\xbd"
      case 2: \xe4\xbd\xa0\xe5\xa5\xbd" (2 assertion(s))                        [PASS]
      case 3: \xf0\x9f\x98\x80"
      case 3: \xf0\x9f\x98\x80" (2 assertion(s))                                [PASS]
      case 4: Hello \xe4\xb8\x96\xe7\x95\x8c!"
      case 4: Hello \xe4\xb8\x96\xe7\x95\x8c!" (2 assertion(s))                 [PASS]
    valid UTF-8 characters (10 assertion(s))                                    [PASS]
    incomplete UTF-8
      case 0: Caf\xc3
      case 0: Caf\xc3 (2 assertion(s))                                          [PASS]
      case 1: Hello\xe4\xb8
      case 1: Hello\xe4\xb8 (2 assertion(s))                                    [PASS]
      case 2: Text\xf0\x9f\x98
      case 2: Text\xf0\x9f\x98 (2 assertion(s))                                 [PASS]
      case 3: \xe4\xbd
      case 3: \xe4\xbd (2 assertion(s))                                         [PASS]
    incomplete UTF-8 (8 assertion(s))                                           [PASS]
    malformed UTF-8
      case 0: Hello\xff\xfe
      case 0: Hello\xff\xfe (1 assertion(s))                                    [PASS]
      case 1: Hello\x80World
      case 1: Hello\x80World (1 assertion(s))                                   [PASS]
      case 2: \xc3(
      case 2: \xc3( (1 assertion(s))                                            [PASS]
    malformed UTF-8 (3 assertion(s))                                            [PASS]
    escape sequences with UTF-8
      case 0: Hello\u0041"
      case 0: Hello\u0041" (2 assertion(s))                                     [PASS]
      case 1: \xe4\xbd\xa0\n\xe5\xa5\xbd"
      case 1: \xe4\xbd\xa0\n\xe5\xa5\xbd" (2 assertion(s))                      [PASS]
      case 2: \xe4\xbd\xa0\"\xe5\xa5\xbd"
      case 2: \xe4\xbd\xa0\"\xe5\xa5\xbd" (2 assertion(s))                      [PASS]
    escape sequences with UTF-8 (6 assertion(s))                                [PASS]
  json_string parser (27 assertion(s))                                          [PASS]
unicode (122 assertion(s))                                                      [PASS]
json
  simple JSON object parsing
  simple JSON object parsing (2 assertion(s))                                   [PASS]
  JSON array with mixed types
  JSON array with mixed types (2 assertion(s))                                  [PASS]
  nested JSON with objects and arrays
  nested JSON with objects and arrays (2 assertion(s))                          [PASS]
  need_more_input() parsing - incomplete object
  need_more_input() parsing - incomplete object (1 assertion(s))                [PASS]
  need_more_input() parsing - incomplete array
  need_more_input() parsing - incomplete array (1 assertion(s))                 [PASS]
  need_more_input() parsing - incomplete nested structure
  need_more_input() parsing - incomplete nested structure (1 assertion(s))      [PASS]
  need_more_input() parsing - incomplete escape sequence
    {"text": "hello\
    {"text": "hello\ (2 assertion(s))                                           [PASS]
    {"text": "hello\u
    {"text": "hello\u (2 assertion(s))                                          [PASS]
    {"text": "hello\u00
    {"text": "hello\u00 (2 assertion(s))                                        [PASS]
  need_more_input() parsing - incomplete escape sequence (6 assertion(s))       [PASS]
  object member
    success
    success (1 assertion(s))                                                    [PASS]
    partial
    partial (1 assertion(s))                                                    [PASS]
    failed
    failed (1 assertion(s))                                                     [PASS]
  object member (3 assertion(s))                                                [PASS]
  deep JSON
  deep JSON (3 assertion(s))                                                    [PASS]
json (21 assertion(s))                                                          [PASS]
gbnf
  literal grammar generation
  literal grammar generation (1 assertion(s))                                   [PASS]
  char class grammar
  char class grammar (1 assertion(s))                                           [PASS]
  sequence grammar
  sequence grammar (1 assertion(s))                                             [PASS]
  choice grammar
  choice grammar (1 assertion(s))                                               [PASS]
  one_or_more grammar
  one_or_more grammar (1 assertion(s))                                          [PASS]
  zero_or_more grammar
  zero_or_more grammar (1 assertion(s))                                         [PASS]
  optional grammar
  optional grammar (1 assertion(s))                                             [PASS]
  until grammar
  until grammar (1 assertion(s))                                                [PASS]
  until grammar overlapping delimiter
  until grammar overlapping delimiter (1 assertion(s))                          [PASS]
  until grammar unicode delimiter
  until grammar unicode delimiter (1 assertion(s))                              [PASS]
  until grammar multiple delimiters
  until grammar multiple delimiters (1 assertion(s))                            [PASS]
  through grammar
  through grammar (1 assertion(s))                                              [PASS]
  through grammar terminates at first delimiter
  through grammar terminates at first delimiter (1 assertion(s))                [PASS]
  through grammar multiple delimiters
  through grammar multiple delimiters (1 assertion(s))                          [PASS]
  until grammar with parser delimiters
  until grammar with parser delimiters (1 assertion(s))                         [PASS]
  delimiters see through tags and atomics
  delimiters see through tags and atomics (1 assertion(s))                      [PASS]
  delimiters expand a choice in a sequence
  delimiters expand a choice in a sequence (1 assertion(s))                     [PASS]
  delimiters reject anything but sequences, choices, literals, and tokens
  delimiters reject anything but sequences, choices, literals, and tokens (1 assertion(s)) [PASS]
  through branches reject a shared delimiter
  through branches reject a shared delimiter (1 assertion(s))                   [PASS]
  through grammar branches continue with their rest
  through grammar branches continue with their rest (1 assertion(s))            [PASS]
  through grammar optional may end before a delimiter
  through grammar optional may end before a delimiter (1 assertion(s))          [PASS]
  trigger rules emit their start and rest when not lazy
  trigger rules emit their start and rest when not lazy (1 assertion(s))        [PASS]
  trigger rules make the lazy grammar scan for their starts
  trigger rules make the lazy grammar scan for their starts (1 assertion(s))    [PASS]
  scanning grammar lets other named tokens through
  scanning grammar lets other named tokens through (1 assertion(s))             [PASS]
  token sets
  token sets (1 assertion(s))                                                   [PASS]
  through grammar suffix delimiter offers both rests
  through grammar suffix delimiter offers both rests (1 assertion(s))           [PASS]
  complex expressions with parentheses
  complex expressions with parentheses (1 assertion(s))                         [PASS]
  rule references
  rule references (1 assertion(s))                                              [PASS]
  escaping in literals
  escaping in literals (1 assertion(s))                                         [PASS]
  operator<< (whitespace insertion)
  operator<< (whitespace insertion) (1 assertion(s))                            [PASS]
  emit only reachable rules
  emit only reachable rules (1 assertion(s))                                    [PASS]
  tagged choice inside sequence gets parenthesized
  tagged choice inside sequence gets parenthesized (1 assertion(s))             [PASS]
  tagged sequence inside choice gets parenthesized
  tagged sequence inside choice gets parenthesized (1 assertion(s))             [PASS]
  atomic choice inside repetition gets parenthesized
  atomic choice inside repetition gets parenthesized (1 assertion(s))           [PASS]
  silent parser emits nothing in gbnf
  silent parser emits nothing in gbnf (1 assertion(s))                          [PASS]
  silent choice inside sequence emits nothing
  silent choice inside sequence emits nothing (1 assertion(s))                  [PASS]
  silent wrapped in tag emits nothing
  silent wrapped in tag emits nothing (1 assertion(s))                          [PASS]
  gbnf parser emits custom grammar
  gbnf parser emits custom grammar (1 assertion(s))                             [PASS]
  nested transparent wrappers get parenthesized
  nested transparent wrappers get parenthesized (1 assertion(s))                [PASS]
  emit only trigger rules (and references)
  emit only trigger rules (and references) (2 assertion(s))                     [PASS]
gbnf (41 assertion(s))                                                          [PASS]
python-dict
  simple Python dict object parsing
  simple Python dict object parsing (2 assertion(s))                            [PASS]
  Python array with mixed types
  Python array with mixed types (2 assertion(s))                                [PASS]
  nested Python dict with objects and arrays
  nested Python dict with objects and arrays (2 assertion(s))                   [PASS]
  Python dict with escaped single quotes
  Python dict with escaped single quotes (2 assertion(s))                       [PASS]
  Python dict with double quotes inside single quotes
  Python dict with double quotes inside single quotes (2 assertion(s))          [PASS]
  complex Python dict example from requirements
  complex Python dict example from requirements (2 assertion(s))                [PASS]
  need_more_input() parsing - incomplete object
  need_more_input() parsing - incomplete object (1 assertion(s))                [PASS]
  need_more_input() parsing - incomplete single-quoted string
  need_more_input() parsing - incomplete single-quoted string (1 assertion(s))  [PASS]
  unicode in Python dict strings
  unicode in Python dict strings (2 assertion(s))                               [PASS]
  Python dict with unicode escapes
  Python dict with unicode escapes (2 assertion(s))                             [PASS]
  Python parser accepts double-quoted strings
  Python parser accepts double-quoted strings (2 assertion(s))                  [PASS]
  Python parser with mixed quote styles
  Python parser with mixed quote styles (2 assertion(s))                        [PASS]
  Python True/False/None
    True
    True (2 assertion(s))                                                       [PASS]
    False
    False (2 assertion(s))                                                      [PASS]
    None
    None (2 assertion(s))                                                       [PASS]
    rejects JSON-style true/false/null
    rejects JSON-style true/false/null (3 assertion(s))                         [PASS]
  Python True/False/None (9 assertion(s))                                       [PASS]
  single-quoted string content parser
    simple string
    simple string (2 assertion(s))                                              [PASS]
    string with escaped single quote
    string with escaped single quote (2 assertion(s))                           [PASS]
    string with double quotes
    string with double quotes (2 assertion(s))                                  [PASS]
    incomplete string
    incomplete string (1 assertion(s))                                          [PASS]
  single-quoted string content parser (7 assertion(s))                          [PASS]
  json() parser with flexible json-string rule
    json() rejects single quotes by default
    json() rejects single quotes by default (1 assertion(s))                    [PASS]
    json() accepts single quotes with pre-registered flexible json-string rule
    json() accepts single quotes with pre-registered flexible json-string rule (2 assertion(s)) [PASS]
    json() still accepts double quotes with flexible json-string rule
    json() still accepts double quotes with flexible json-string rule (2 assertion(s)) [PASS]
    json() accepts mixed quote styles with flexible json-string rule
    json() accepts mixed quote styles with flexible json-string rule (2 assertion(s)) [PASS]
    complex nested structure with flexible json-string rule
    complex nested structure with flexible json-string rule (2 assertion(s))    [PASS]
  json() parser with flexible json-string rule (9 assertion(s))                 [PASS]
python-dict (47 assertion(s))                                                   [PASS]

tests      : 217
assertions : 284
failures   : 0
exceptions : 0
skipped    : 0
```

</details>

| Case | Result |
|---|---|
| `escape_sequence_newline (1 assertion(s))` | PASS |
| `escape_sequence_tab (1 assertion(s))` | PASS |
| `escape_sequence_backslash (1 assertion(s))` | PASS |
| `escape_sequence_space_fail (1 assertion(s))` | PASS |
| `escaped_dash_a (1 assertion(s))` | PASS |
| `escaped_dash_literal (1 assertion(s))` | PASS |
| `escaped_dash_z (1 assertion(s))` | PASS |
| `escaped_dash_b_fail (1 assertion(s))` | PASS |
| `chars (8 assertion(s))` | PASS |
| `optional_present (2 assertion(s))` | PASS |
| `optional_absent (2 assertion(s))` | PASS |
| `partial_match_need_more (1 assertion(s))` | PASS |
| `optional (5 assertion(s))` | PASS |
| `literal_success (1 assertion(s))` | PASS |
| `char_class_lowercase_success (1 assertion(s))` | PASS |
| `char_class_uppercase_fail (1 assertion(s))` | PASS |
| `char_class_with_dash_lowercase (1 assertion(s))` | PASS |
| `char_class_with_dash_literal_dash (1 assertion(s))` | PASS |
| `char_class_with_dash_uppercase_fail (1 assertion(s))` | PASS |
| `sequence_partial_match_1 (1 assertion(s))` | PASS |
| `sequence_partial_match_2 (1 assertion(s))` | PASS |
| `sequence_partial_match_3 (1 assertion(s))` | PASS |
| `sequence_full_match (1 assertion(s))` | PASS |
| `sequence_no_match (1 assertion(s))` | PASS |
| `choices_partial_match_1 (1 assertion(s))` | PASS |
| `choices_partial_match_2 (1 assertion(s))` | PASS |
| `choices_full_match_1 (1 assertion(s))` | PASS |
| `choices_full_match_2 (1 assertion(s))` | PASS |
| `choices_no_match (1 assertion(s))` | PASS |
| `zero_or_more_partial_match_1 (1 assertion(s))` | PASS |
| `zero_or_more_partial_match_2 (1 assertion(s))` | PASS |
| `zero_or_more_full_match (1 assertion(s))` | PASS |
| `one_or_more_partial_match_1 (1 assertion(s))` | PASS |
| `one_or_more_partial_match_2 (1 assertion(s))` | PASS |
| `one_or_more_full_match (1 assertion(s))` | PASS |
| `one_or_more_no_match (1 assertion(s))` | PASS |
| `partial parsing (23 assertion(s))` | PASS |
| `consumes the delimiter and its rest (3 assertion(s))` | PASS |
| `picks the branch of the delimiter found (2 assertion(s))` | PASS |
| `waits for the rest of a partial delimiter (1 assertion(s))` | PASS |
| `optional may end before a delimiter (2 assertion(s))` | PASS |
| `fails when content stops off a delimiter (1 assertion(s))` | PASS |
| `through (9 assertion(s))` | PASS |
| `simple_number (1 assertion(s))` | PASS |
| `simple_list (1 assertion(s))` | PASS |
| `nested_list (1 assertion(s))` | PASS |
| `deeply_nested_list (1 assertion(s))` | PASS |
| `need_more_input_match (1 assertion(s))` | PASS |
| `no_match (1 assertion(s))` | PASS |
| `marker (2 assertion(s))` | PASS |
| `recursive rules (8 assertion(s))` | PASS |
| `basic (53 assertion(s))` | PASS |
| `case 0: Hello (2 assertion(s))` | PASS |
| `case 1: Caf\xc3\xa9 (2 assertion(s))` | PASS |
| `case 2: \xe4\xbd\xa0\xe5\xa5\xbd (2 assertion(s))` | PASS |
| `case 3: \xf0\x9f\x9a\x80 (2 assertion(s))` | PASS |
| `case 4: Caf\xc3 (2 assertion(s))` | PASS |
| `case 5: \xe4\xbd (2 assertion(s))` | PASS |
| `case 6: \xf0\x9f\x9a (2 assertion(s))` | PASS |
| `case 7: \xff\xfe (1 assertion(s))` | PASS |
| `case 8: Hello\x80World (1 assertion(s))` | PASS |
| `case 9: \xc3( (1 assertion(s))` | PASS |
| `any (17 assertion(s))` | PASS |
| `case 0: \xe4\xb8\x80 (2 assertion(s))` | PASS |
| `case 1: \xe4\xbd\xa0 (2 assertion(s))` | PASS |
| `case 2: \xe5\xa5\xbd (2 assertion(s))` | PASS |
| `case 3: \xe9\xbf\xbf (2 assertion(s))` | PASS |
| `case 4: a (1 assertion(s))` | PASS |
| `case 5: \xe4\xb7\xbf (1 assertion(s))` | PASS |
| `case 6: \xea\x80\x80 (1 assertion(s))` | PASS |
| `case 7: \xe4\xb8 (2 assertion(s))` | PASS |
| `case 8: \xe5\xa5 (2 assertion(s))` | PASS |
| `unicode range U+4E00-U+9FFF (CJK) (15 assertion(s))` | PASS |
| `case 0: \xf0\x9f\x98\x80 (2 assertion(s))` | PASS |
| `case 1: \xf0\x9f\x98\x81 (2 assertion(s))` | PASS |
| `case 2: \xf0\x9f\x99\x8f (2 assertion(s))` | PASS |
| `case 3: \xf0\x9f\x97\xbf (1 assertion(s))` | PASS |
| `case 4: \xf0\x9f\x99\x90 (1 assertion(s))` | PASS |
| `case 5: \xf0\x9f\x9a\x80 (1 assertion(s))` | PASS |
| `case 6: \xf0\x9f\x98 (2 assertion(s))` | PASS |
| `case 7: \xf0\x9f (2 assertion(s))` | PASS |
| `unicode range U+1F600-U+1F64F (emoticons) (13 assertion(s))` | PASS |
| `case 0: \xe4\xb8\x80 (2 assertion(s))` | PASS |
| `case 1: \xe4\xbd\xa0 (2 assertion(s))` | PASS |
| `case 2: \xf0\x9f\x98\x80 (2 assertion(s))` | PASS |
| `case 3: 5 (2 assertion(s))` | PASS |
| `case 4: a (1 assertion(s))` | PASS |
| `case 5: \xf0\x9f\x9a\x80 (1 assertion(s))` | PASS |
| `case 6: \xe4\xb8 (2 assertion(s))` | PASS |
| `case 7: \xf0\x9f\x98 (2 assertion(s))` | PASS |
| `mixed unicode ranges (14 assertion(s))` | PASS |
| `char classes (42 assertion(s))` | PASS |
| `case 0: \xe4\xbd\xa0\xe5\xa5\xbd</tag> (2 assertion(s))` | PASS |
| `case 1: \xf0\x9f\x98\x80</tag> (2 assertion(s))` | PASS |
| `case 2: Hello \xe4\xb8\x96\xe7\x95\x8c!</tag> (2 assertion(s))` | PASS |
| `ASCII delimiter with Unicode content (6 assertion(s))` | PASS |
| `case 0: content\xf0\x9f\x98 (2 assertion(s))` | PASS |
| `case 1: hello\xe4\xb8 (2 assertion(s))` | PASS |
| `case 2: \xe4\xbd\xa0\xe5\xa5\xbd (2 assertion(s))` | PASS |
| `incomplete UTF-8 at end (6 assertion(s))` | PASS |
| `case 0: Hello\xff\xfe</tag> (3 assertion(s))` | PASS |
| `case 1: Hello\x80World</tag> (3 assertion(s))` | PASS |
| `case 2: \xc3(</tag> (3 assertion(s))` | PASS |
| `case 3: \xe4\xb8A</tag> (3 assertion(s))` | PASS |
| `case 4: \xe4\xb8</tag> (3 assertion(s))` | PASS |
| `case 5: Hello\xe4\xb8 (3 assertion(s))` | PASS |
| `case 6: \xe4\xbd\xa0\xff\xe5\xa5\xbd</tag> (3 assertion(s))` | PASS |
| `malformed UTF-8 (21 assertion(s))` | PASS |
| `malformed UTF-8 rescanned by backtracking (3 assertion(s))` | PASS |
| `until parser (36 assertion(s))` | PASS |
| `case 0: Hello World" (2 assertion(s))` | PASS |
| `case 1: Caf\xc3\xa9" (2 assertion(s))` | PASS |
| `case 2: \xe4\xbd\xa0\xe5\xa5\xbd" (2 assertion(s))` | PASS |
| `case 3: \xf0\x9f\x98\x80" (2 assertion(s))` | PASS |
| `case 4: Hello \xe4\xb8\x96\xe7\x95\x8c!" (2 assertion(s))` | PASS |
| `valid UTF-8 characters (10 assertion(s))` | PASS |
| `case 0: Caf\xc3 (2 assertion(s))` | PASS |
| `case 1: Hello\xe4\xb8 (2 assertion(s))` | PASS |
| `case 2: Text\xf0\x9f\x98 (2 assertion(s))` | PASS |
| `case 3: \xe4\xbd (2 assertion(s))` | PASS |
| `incomplete UTF-8 (8 assertion(s))` | PASS |
| `case 0: Hello\xff\xfe (1 assertion(s))` | PASS |
| `case 1: Hello\x80World (1 assertion(s))` | PASS |
| `case 2: \xc3( (1 assertion(s))` | PASS |
| `malformed UTF-8 (3 assertion(s))` | PASS |
| `case 0: Hello\u0041" (2 assertion(s))` | PASS |
| `case 1: \xe4\xbd\xa0\n\xe5\xa5\xbd" (2 assertion(s))` | PASS |
| `case 2: \xe4\xbd\xa0\"\xe5\xa5\xbd" (2 assertion(s))` | PASS |
| `escape sequences with UTF-8 (6 assertion(s))` | PASS |
| `json_string parser (27 assertion(s))` | PASS |
| `unicode (122 assertion(s))` | PASS |
| `simple JSON object parsing (2 assertion(s))` | PASS |
| `JSON array with mixed types (2 assertion(s))` | PASS |
| `nested JSON with objects and arrays (2 assertion(s))` | PASS |
| `need_more_input() parsing - incomplete object (1 assertion(s))` | PASS |
| `need_more_input() parsing - incomplete array (1 assertion(s))` | PASS |
| `need_more_input() parsing - incomplete nested structure (1 assertion(s))` | PASS |
| `{"text": "hello\ (2 assertion(s))` | PASS |
| `{"text": "hello\u (2 assertion(s))` | PASS |
| `{"text": "hello\u00 (2 assertion(s))` | PASS |
| `need_more_input() parsing - incomplete escape sequence (6 assertion(s))` | PASS |
| `success (1 assertion(s))` | PASS |
| `partial (1 assertion(s))` | PASS |
| `failed (1 assertion(s))` | PASS |
| `object member (3 assertion(s))` | PASS |
| `deep JSON (3 assertion(s))` | PASS |
| `json (21 assertion(s))` | PASS |
| `literal grammar generation (1 assertion(s))` | PASS |
| `char class grammar (1 assertion(s))` | PASS |
| `sequence grammar (1 assertion(s))` | PASS |
| `choice grammar (1 assertion(s))` | PASS |
| `one_or_more grammar (1 assertion(s))` | PASS |
| `zero_or_more grammar (1 assertion(s))` | PASS |
| `optional grammar (1 assertion(s))` | PASS |
| `until grammar (1 assertion(s))` | PASS |
| `until grammar overlapping delimiter (1 assertion(s))` | PASS |
| `until grammar unicode delimiter (1 assertion(s))` | PASS |
| `until grammar multiple delimiters (1 assertion(s))` | PASS |
| `through grammar (1 assertion(s))` | PASS |
| `through grammar terminates at first delimiter (1 assertion(s))` | PASS |
| `through grammar multiple delimiters (1 assertion(s))` | PASS |
| `until grammar with parser delimiters (1 assertion(s))` | PASS |
| `delimiters see through tags and atomics (1 assertion(s))` | PASS |
| `delimiters expand a choice in a sequence (1 assertion(s))` | PASS |
| `delimiters reject anything but sequences, choices, literals, and tokens (1 assertion(s))` | PASS |
| `through branches reject a shared delimiter (1 assertion(s))` | PASS |
| `through grammar branches continue with their rest (1 assertion(s))` | PASS |
| `through grammar optional may end before a delimiter (1 assertion(s))` | PASS |
| `trigger rules emit their start and rest when not lazy (1 assertion(s))` | PASS |
| `trigger rules make the lazy grammar scan for their starts (1 assertion(s))` | PASS |
| `scanning grammar lets other named tokens through (1 assertion(s))` | PASS |
| `token sets (1 assertion(s))` | PASS |
| `through grammar suffix delimiter offers both rests (1 assertion(s))` | PASS |
| `complex expressions with parentheses (1 assertion(s))` | PASS |
| `rule references (1 assertion(s))` | PASS |
| `escaping in literals (1 assertion(s))` | PASS |
| `operator<< (whitespace insertion) (1 assertion(s))` | PASS |
| `emit only reachable rules (1 assertion(s))` | PASS |
| `tagged choice inside sequence gets parenthesized (1 assertion(s))` | PASS |
| `tagged sequence inside choice gets parenthesized (1 assertion(s))` | PASS |
| `atomic choice inside repetition gets parenthesized (1 assertion(s))` | PASS |
| `silent parser emits nothing in gbnf (1 assertion(s))` | PASS |
| `silent choice inside sequence emits nothing (1 assertion(s))` | PASS |
| `silent wrapped in tag emits nothing (1 assertion(s))` | PASS |
| `gbnf parser emits custom grammar (1 assertion(s))` | PASS |
| `nested transparent wrappers get parenthesized (1 assertion(s))` | PASS |
| `emit only trigger rules (and references) (2 assertion(s))` | PASS |
| `gbnf (41 assertion(s))` | PASS |
| `simple Python dict object parsing (2 assertion(s))` | PASS |
| `Python array with mixed types (2 assertion(s))` | PASS |
| `nested Python dict with objects and arrays (2 assertion(s))` | PASS |
| `Python dict with escaped single quotes (2 assertion(s))` | PASS |
| `Python dict with double quotes inside single quotes (2 assertion(s))` | PASS |
| `complex Python dict example from requirements (2 assertion(s))` | PASS |
| `need_more_input() parsing - incomplete object (1 assertion(s))` | PASS |
| `need_more_input() parsing - incomplete single-quoted string (1 assertion(s))` | PASS |
| `unicode in Python dict strings (2 assertion(s))` | PASS |
| `Python dict with unicode escapes (2 assertion(s))` | PASS |
| `Python parser accepts double-quoted strings (2 assertion(s))` | PASS |
| `Python parser with mixed quote styles (2 assertion(s))` | PASS |
| `True (2 assertion(s))` | PASS |
| `False (2 assertion(s))` | PASS |
| `None (2 assertion(s))` | PASS |
| `rejects JSON-style true/false/null (3 assertion(s))` | PASS |
| `Python True/False/None (9 assertion(s))` | PASS |
| `simple string (2 assertion(s))` | PASS |
| `string with escaped single quote (2 assertion(s))` | PASS |
| `string with double quotes (2 assertion(s))` | PASS |
| `incomplete string (1 assertion(s))` | PASS |
| `single-quoted string content parser (7 assertion(s))` | PASS |
| `json() rejects single quotes by default (1 assertion(s))` | PASS |
| `json() accepts single quotes with pre-registered flexible json-string rule (2 assertion(s))` | PASS |
| `json() still accepts double quotes with flexible json-string rule (2 assertion(s))` | PASS |
| `json() accepts mixed quote styles with flexible json-string rule (2 assertion(s))` | PASS |
| `complex nested structure with flexible json-string rule (2 assertion(s))` | PASS |
| `json() parser with flexible json-string rule (9 assertion(s))` | PASS |
| `python-dict (47 assertion(s))` | PASS |
