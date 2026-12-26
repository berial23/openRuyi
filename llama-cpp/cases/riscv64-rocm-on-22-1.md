# test-jinja · 1–571

[Back to the test item](../riscv64-commands-and-output.md#rocm-on-22)

One invocation produced these results. Its exit status was <code>1</code>.

```sh
/usr/bin/test-jinja
```

563 passed, 2 failed, 6 skipped.

| Case | Result |
|---|---|
| <code>trim_blocks removes newline after tag (1 assertion(s))</code> | PASS |
| <code>lstrip_blocks removes leading whitespace (1 assertion(s))</code> | PASS |
| <code>for loop with trim_blocks (1 assertion(s))</code> | PASS |
| <code>explicit strip both (1 assertion(s))</code> | PASS |
| <code>expression whitespace control (1 assertion(s))</code> | PASS |
| <code>inline block no newline (1 assertion(s))</code> | PASS |
| <code>whitespace control (6 assertion(s))</code> | PASS |
| <code>if true (1 assertion(s))</code> | PASS |
| <code>if false (1 assertion(s))</code> | PASS |
| <code>if else (1 assertion(s))</code> | PASS |
| <code>if elif else (1 assertion(s))</code> | PASS |
| <code>nested if (1 assertion(s))</code> | PASS |
| <code>comparison operators (1 assertion(s))</code> | PASS |
| <code>chained comparison (1 assertion(s))</code> | PASS |
| <code>chained comparison short circuit (1 assertion(s))</code> | PASS |
| <code>object comparison (1 assertion(s))</code> | PASS |
| <code>array comparison (1 assertion(s))</code> | PASS |
| <code>logical and (1 assertion(s))</code> | PASS |
| <code>logical or (1 assertion(s))</code> | PASS |
| <code>logical not (1 assertion(s))</code> | PASS |
| <code>in operator (element in array) (1 assertion(s))</code> | PASS |
| <code>in operator (substring) (1 assertion(s))</code> | PASS |
| <code>in operator (object key) (1 assertion(s))</code> | PASS |
| <code>is defined (1 assertion(s))</code> | PASS |
| <code>is not defined (1 assertion(s))</code> | PASS |
| <code>is undefined falsy (1 assertion(s))</code> | PASS |
| <code>is undefined attribute falsy (1 assertion(s))</code> | PASS |
| <code>is undefined key falsy (1 assertion(s))</code> | PASS |
| <code>is empty array falsy (1 assertion(s))</code> | PASS |
| <code>is empty object falsy (1 assertion(s))</code> | PASS |
| <code>is empty string falsy (1 assertion(s))</code> | PASS |
| <code>is 0 falsy (1 assertion(s))</code> | PASS |
| <code>is 0.0 falsy (1 assertion(s))</code> | PASS |
| <code>is non-empty array truthy (1 assertion(s))</code> | PASS |
| <code>is non-empty object truthy (1 assertion(s))</code> | PASS |
| <code>is non-empty string truthy (1 assertion(s))</code> | PASS |
| <code>is 1 truthy (1 assertion(s))</code> | PASS |
| <code>is 1.0 truthy (1 assertion(s))</code> | PASS |
| <code>function is truthy (1 assertion(s))</code> | PASS |
| <code>subscript on a function is undefined (1 assertion(s))</code> | PASS |
| <code>conditionals (33 assertion(s))</code> | PASS |
| <code>simple for (1 assertion(s))</code> | PASS |
| <code>loop.index (1 assertion(s))</code> | PASS |
| <code>loop.index0 (1 assertion(s))</code> | PASS |
| <code>loop.first and loop.last (1 assertion(s))</code> | PASS |
| <code>loop.length (1 assertion(s))</code> | PASS |
| <code>for over string (1 assertion(s))</code> | PASS |
| <code>for over string with loop metadata (1 assertion(s))</code> | PASS |
| <code>for over empty string (1 assertion(s))</code> | PASS |
| <code>for over multipart string (1 assertion(s))</code> | PASS |
| <code>for over string: loop.length and loop.last (1 assertion(s))</code> | PASS |
| <code>for over string: loop.first and revindex (1 assertion(s))</code> | PASS |
| <code>for over multibyte string iterates bytes (1 assertion(s))</code> | PASS |
| <code>for over string: nested loops (1 assertion(s))</code> | PASS |
| <code>for over string with filter recomputes length (1 assertion(s))</code> | PASS |
| <code>for over dict items (1 assertion(s))</code> | PASS |
| <code>for else empty (1 assertion(s))</code> | PASS |
| <code>for undefined empty (1 assertion(s))</code> | PASS |
| <code>nested for (1 assertion(s))</code> | PASS |
| <code>loop assignments do not persist between iterations (1 assertion(s))</code> | PASS |
| <code>loop assignments shadow outer variables (1 assertion(s))</code> | PASS |
| <code>nested loop assignments do not persist between iterations (1 assertion(s))</code> | PASS |
| <code>reasoning is local to each message (1 assertion(s))</code> | PASS |
| <code>for with range (1 assertion(s))</code> | PASS |
| <code>loops (23 assertion(s))</code> | PASS |
| <code>simple variable (1 assertion(s))</code> | PASS |
| <code>none in object (1 assertion(s))</code> | PASS |
| <code>none not in object (1 assertion(s))</code> | PASS |
| <code>none in array (1 assertion(s))</code> | PASS |
| <code>dot notation (1 assertion(s))</code> | PASS |
| <code>dot notation (integer property) (1 assertion(s))</code> | PASS |
| <code>dot notation (array index) (1 assertion(s))</code> | PASS |
| <code>negative float (not dot notation) (1 assertion(s))</code> | PASS |
| <code>bracket notation (1 assertion(s))</code> | PASS |
| <code>empty computed member defaults to undefined (1 assertion(s))</code> | PASS |
| <code>empty computed member is undefined (1 assertion(s))</code> | PASS |
| <code>undefined computed member is undefined (1 assertion(s))</code> | PASS |
| <code>array access (1 assertion(s))</code> | PASS |
| <code>array negative access (1 assertion(s))</code> | PASS |
| <code>array index boundaries (1 assertion(s))</code> | PASS |
| <code>array bool access (1 assertion(s))</code> | PASS |
| <code>array non-index access (1 assertion(s))</code> | PASS |
| <code>array slice (1 assertion(s))</code> | PASS |
| <code>array slice negative variable (1 assertion(s))</code> | PASS |
| <code>array slice negative variable indent (1 assertion(s))</code> | PASS |
| <code>unary minus variable (1 assertion(s))</code> | PASS |
| <code>unary plus variable (1 assertion(s))</code> | PASS |
| <code>unary plus float (1 assertion(s))</code> | PASS |
| <code>unary minus then abs filter (1 assertion(s))</code> | PASS |
| <code>unary minus then number test (1 assertion(s))</code> | PASS |
| <code>array slice step (1 assertion(s))</code> | PASS |
| <code>tuple slice (1 assertion(s))</code> | PASS |
| <code>multipart string comparison and access (1 assertion(s))</code> | PASS |
| <code>string slice negative step (1 assertion(s))</code> | PASS |
| <code>string slice negative start and step (1 assertion(s))</code> | PASS |
| <code>string index negative (1 assertion(s))</code> | PASS |
| <code>string index negative out of range (1 assertion(s))</code> | PASS |
| <code>string index negative on multipart string (1 assertion(s))</code> | PASS |
| <code>string slice negative start, stop and step (1 assertion(s))</code> | PASS |
| <code>arithmetic (1 assertion(s))</code> | PASS |
| <code>floor division (1 assertion(s))</code> | PASS |
| <code>modulo (1 assertion(s))</code> | PASS |
| <code>float modulo (1 assertion(s))</code> | PASS |
| <code>string comparison (1 assertion(s))</code> | PASS |
| <code>unary minus after keyword (1 assertion(s))</code> | PASS |
| <code>unary minus after elif (1 assertion(s))</code> | PASS |
| <code>unary and binary sign (1 assertion(s))</code> | PASS |
| <code>binary minus after keyword attribute (1 assertion(s))</code> | PASS |
| <code>string concat ~ (1 assertion(s))</code> | PASS |
| <code>string repetition (1 assertion(s))</code> | PASS |
| <code>reversed string repetition (1 assertion(s))</code> | PASS |
| <code>ternary (1 assertion(s))</code> | PASS |
| <code>nested parentheses (1 assertion(s))</code> | PASS |
| <code>too deeply nested parentheses (1 assertion(s))</code> | PASS |
| <code>undefined hint: missing object key (attr) (1 assertion(s))</code> | PASS |
| <code>undefined hint: missing object key (subscript) (1 assertion(s))</code> | PASS |
| <code>undefined hint: unknown array attribute (1 assertion(s))</code> | PASS |
| <code>undefined hint: unknown string attribute (1 assertion(s))</code> | PASS |
| <code>undefined hint: unknown int attribute (1 assertion(s))</code> | PASS |
| <code>expressions (54 assertion(s))</code> | PASS |
| <code>simple set (1 assertion(s))</code> | PASS |
| <code>set with expression (1 assertion(s))</code> | PASS |
| <code>set list (1 assertion(s))</code> | PASS |
| <code>set dict (1 assertion(s))</code> | PASS |
| <code>set dict with mixed type keys (1 assertion(s))</code> | PASS |
| <code>print dict with mixed type keys (1 assertion(s))</code> | PASS |
| <code>print array with mixed types (1 assertion(s))</code> | PASS |
| <code>object member assignment with mixed key types (1 assertion(s))</code> | PASS |
| <code>tuple unpacking (1 assertion(s))</code> | PASS |
| <code>set statement (9 assertion(s))</code> | PASS |
| <code>upper rejects unknown keyword on 'hello' (1 assertion(s))</code> | PASS |
| <code>upper rejects extra positional argument on 'hello' (1 assertion(s))</code> | PASS |
| <code>upper rejects unknown keyword on missing (1 assertion(s))</code> | PASS |
| <code>upper rejects extra positional argument on missing (1 assertion(s))</code> | PASS |
| <code>lower rejects unknown keyword on 'hello' (1 assertion(s))</code> | PASS |
| <code>lower rejects extra positional argument on 'hello' (1 assertion(s))</code> | PASS |
| <code>lower rejects unknown keyword on missing (1 assertion(s))</code> | PASS |
| <code>lower rejects extra positional argument on missing (1 assertion(s))</code> | PASS |
| <code>title rejects unknown keyword on 'hello' (1 assertion(s))</code> | PASS |
| <code>title rejects extra positional argument on 'hello' (1 assertion(s))</code> | PASS |
| <code>title rejects unknown keyword on missing (1 assertion(s))</code> | PASS |
| <code>title rejects extra positional argument on missing (1 assertion(s))</code> | PASS |
| <code>capitalize rejects unknown keyword on 'hello' (1 assertion(s))</code> | PASS |
| <code>capitalize rejects extra positional argument on 'hello' (1 assertion(s))</code> | PASS |
| <code>capitalize rejects unknown keyword on missing (1 assertion(s))</code> | PASS |
| <code>capitalize rejects extra positional argument on missing (1 assertion(s))</code> | PASS |
| <code>string method rejects unknown keyword (1 assertion(s))</code> | PASS |
| <code>upper (1 assertion(s))</code> | PASS |
| <code>lower (1 assertion(s))</code> | PASS |
| <code>upper array (1 assertion(s))</code> | PASS |
| <code>upper dict (1 assertion(s))</code> | PASS |
| <code>capitalize (1 assertion(s))</code> | PASS |
| <code>title (1 assertion(s))</code> | PASS |
| <code>trim (1 assertion(s))</code> | PASS |
| <code>trim chars (1 assertion(s))</code> | PASS |
| <code>trim chars keyword (1 assertion(s))</code> | PASS |
| <code>trim rejects unknown keyword on 'hello' (1 assertion(s))</code> | PASS |
| <code>trim rejects extra positional argument on 'hello' (1 assertion(s))</code> | PASS |
| <code>trim rejects unknown keyword on missing (1 assertion(s))</code> | PASS |
| <code>trim rejects extra positional argument on missing (1 assertion(s))</code> | PASS |
| <code>trim and strip unicode whitespace (1 assertion(s))</code> | PASS |
| <code>trim and strip multibyte custom chars (1 assertion(s))</code> | PASS |
| <code>trim and strip with none (1 assertion(s))</code> | PASS |
| <code>strip rejects non-string non-none chars (1 assertion(s))</code> | PASS |
| <code>length string (1 assertion(s))</code> | PASS |
| <code>replace (1 assertion(s))</code> | PASS |
| <code>replace count 0 is a no-op (1 assertion(s))</code> | PASS |
| <code>replace count 0 with empty old (1 assertion(s))</code> | PASS |
| <code>replace count negative replaces all (1 assertion(s))</code> | PASS |
| <code>length (count alias) list (1 assertion(s))</code> | PASS |
| <code>first (1 assertion(s))</code> | PASS |
| <code>last (1 assertion(s))</code> | PASS |
| <code>reverse (1 assertion(s))</code> | PASS |
| <code>unique (1 assertion(s))</code> | PASS |
| <code>unique case sensitive (1 assertion(s))</code> | PASS |
| <code>unique case sensitive positional (1 assertion(s))</code> | PASS |
| <code>unique with attribute (1 assertion(s))</code> | PASS |
| <code>unique with attribute case sensitive (1 assertion(s))</code> | PASS |
| <code>unique mixed types (1 assertion(s))</code> | PASS |
| <code>unique empty (1 assertion(s))</code> | PASS |
| <code>unique length comparison (1 assertion(s))</code> | PASS |
| <code>sort (1 assertion(s))</code> | PASS |
| <code>sort reverse (1 assertion(s))</code> | PASS |
| <code>sort with attribute (1 assertion(s))</code> | PASS |
| <code>sort with numeric attribute (1 assertion(s))</code> | PASS |
| <code>sort with numeric-like attribute (1 assertion(s))</code> | PASS |
| <code>join (1 assertion(s))</code> | PASS |
| <code>join default separator (1 assertion(s))</code> | PASS |
| <code>abs (1 assertion(s))</code> | PASS |
| <code>int from string (1 assertion(s))</code> | PASS |
| <code>int from string with default (1 assertion(s))</code> | PASS |
| <code>int from string with base (1 assertion(s))</code> | PASS |
| <code>int from string beyond 32 bits (1 assertion(s))</code> | PASS |
| <code>int from string with trailing garbage (1 assertion(s))</code> | PASS |
| <code>int from string with surrounding whitespace and sign (1 assertion(s))</code> | PASS |
| <code>int from string with hex base (1 assertion(s))</code> | PASS |
| <code>int from float string (1 assertion(s))</code> | PASS |
| <code>int from string that is not a number (1 assertion(s))</code> | PASS |
| <code>int from string with base 0 and leading zero (1 assertion(s))</code> | PASS |
| <code>int from string with base 0 prefixes (1 assertion(s))</code> | PASS |
| <code>int from string with sign or space after base prefix (1 assertion(s))</code> | PASS |
| <code>int from float string at int64 min (1 assertion(s))</code> | PASS |
| <code>int from string with leading unicode whitespace (1 assertion(s))</code> | PASS |
| <code>float from string (1 assertion(s))</code> | PASS |
| <code>default with value (1 assertion(s))</code> | PASS |
| <code>default without value (1 assertion(s))</code> | PASS |
| <code>default (d alias) with falsy value (1 assertion(s))</code> | PASS |
| <code>tojson ensure_ascii=true (1 assertion(s))</code> | PASS |
| <code>tojson ensure_ascii=true nested object (1 assertion(s))</code> | PASS |
| <code>tojson ensure_ascii=true indent=2 (1 assertion(s))</code> | PASS |
| <code>tojson ensure_ascii=true preserves existing escapes (1 assertion(s))</code> | PASS |
| <code>tojson sort_keys=true (1 assertion(s))</code> | PASS |
| <code>tojson sort_keys=true nested with separators (1 assertion(s))</code> | PASS |
| <code>tojson (1 assertion(s))</code> | PASS |
| <code>tojson indent=4 (1 assertion(s))</code> | PASS |
| <code>tojson separators=(',',':') (1 assertion(s))</code> | PASS |
| <code>tojson separators=(',',': ') indent=2 (1 assertion(s))</code> | PASS |
| <code>indent (1 assertion(s))</code> | PASS |
| <code>indent first only (1 assertion(s))</code> | PASS |
| <code>indent blank lines and first line (1 assertion(s))</code> | PASS |
| <code>indent with default width (1 assertion(s))</code> | PASS |
| <code>indent with no newline (1 assertion(s))</code> | PASS |
| <code>indent with trailing newline (1 assertion(s))</code> | PASS |
| <code>indent with leading newline (1 assertion(s))</code> | PASS |
| <code>indent with leading blank lines (1 assertion(s))</code> | PASS |
| <code>indent blank with leading blank lines (1 assertion(s))</code> | PASS |
| <code>indent first with leading newline (1 assertion(s))</code> | PASS |
| <code>indent first and blank with leading blank lines (1 assertion(s))</code> | PASS |
| <code>indent with only newlines (1 assertion(s))</code> | PASS |
| <code>indent blank with only newlines (1 assertion(s))</code> | PASS |
| <code>indent first with only newlines (1 assertion(s))</code> | PASS |
| <code>indent with string (1 assertion(s))</code> | PASS |
| <code>chained filters (1 assertion(s))</code> | PASS |
| <code>int filter on integer is identity (1 assertion(s))</code> | PASS |
| <code>none to string (1 assertion(s))</code> | PASS |
| <code>tojson of a list that contains itself (1 assertion(s))</code> | PASS |
| <code>filters (106 assertion(s))</code> | PASS |
| <code>integer (1 assertion(s))</code> | PASS |
| <code>float (1 assertion(s))</code> | PASS |
| <code>string (1 assertion(s))</code> | PASS |
| <code>boolean true (1 assertion(s))</code> | PASS |
| <code>boolean false (1 assertion(s))</code> | PASS |
| <code>none (1 assertion(s))</code> | PASS |
| <code>list literal (1 assertion(s))</code> | PASS |
| <code>tuple literals and trailing commas (1 assertion(s))</code> | PASS |
| <code>single-element tuple set and unpack (1 assertion(s))</code> | PASS |
| <code>invalid lone comma tuple (1 assertion(s))</code> | PASS |
| <code>invalid double comma tuple (1 assertion(s))</code> | PASS |
| <code>empty expression block (1 assertion(s))</code> | PASS |
| <code>dict literal (1 assertion(s))</code> | PASS |
| <code>integer&#124;abs (1 assertion(s))</code> | PASS |
| <code>integer&#124;float (1 assertion(s))</code> | PASS |
| <code>integer&#124;tojson (1 assertion(s))</code> | PASS |
| <code>float&#124;abs (1 assertion(s))</code> | PASS |
| <code>float&#124;int (1 assertion(s))</code> | PASS |
| <code>float&#124;tojson (1 assertion(s))</code> | PASS |
| <code>tojson floats (1 assertion(s))</code> | PASS |
| <code>tojson floats, exponent (1 assertion(s))</code> | PASS |
| <code>tojson floats, nested with indent=2 (1 assertion(s))</code> | PASS |
| <code>float&#124;string (1 assertion(s))</code> | PASS |
| <code>float output (1 assertion(s))</code> | PASS |
| <code>nan and inf (1 assertion(s))</code> | PASS |
| <code>string&#124;tojson (1 assertion(s))</code> | PASS |
| <code>boolean&#124;int (1 assertion(s))</code> | PASS |
| <code>boolean&#124;float (1 assertion(s))</code> | PASS |
| <code>boolean&#124;tojson (1 assertion(s))</code> | PASS |
| <code>literals (29 assertion(s))</code> | PASS |
| <code>remove NUL from message content (1 assertion(s))</code> | PASS |
| <code>non-ASCII hex escape produces UTF-8 (1 assertion(s))</code> | PASS |
| <code>consume exactly two hex digits (1 assertion(s))</code> | PASS |
| <code>escaped backslashes remain literal (1 assertion(s))</code> | PASS |
| <code>reject "{{ '\\x' }}" (1 assertion(s))</code> | PASS |
| <code>reject "{{ '\\x0' }}" (1 assertion(s))</code> | PASS |
| <code>reject "{{ '\\xG1' }}" (1 assertion(s))</code> | PASS |
| <code>reject "{{ '\\x1G' }}" (1 assertion(s))</code> | PASS |
| <code>reject "{{ '\\x" (1 assertion(s))</code> | PASS |
| <code>reject "{{ '\\x0" (1 assertion(s))</code> | PASS |
| <code>hexadecimal escapes (10 assertion(s))</code> | PASS |
| <code>inline comment (1 assertion(s))</code> | PASS |
| <code>comment ignores code (1 assertion(s))</code> | PASS |
| <code>comments (2 assertion(s))</code> | PASS |
| <code>simple macro (1 assertion(s))</code> | PASS |
| <code>macro default arg (1 assertion(s))</code> | PASS |
| <code>macro kwargs input (1 assertion(s))</code> | PASS |
| <code>macro with multiple args (1 assertion(s))</code> | PASS |
| <code>macro with kwarg out-of-order input (1 assertion(s))</code> | PASS |
| <code>macro with unpacked args (1 assertion(s))</code> | PASS |
| <code>filter with unpacked args (1 assertion(s))</code> | PASS |
| <code>caller saved and called after its scope ended (1 assertion(s))</code> | PASS |
| <code>macro with caller (1 assertion(s))</code> | PASS |
| <code>macro recursion (1 assertion(s))</code> | PASS |
| <code>endless macro recursion (1 assertion(s))</code> | PASS |
| <code>macros (11 assertion(s))</code> | PASS |
| <code>namespace counter (1 assertion(s))</code> | PASS |
| <code>namespace attribute named like a dict method (1 assertion(s))</code> | PASS |
| <code>dict keeps its methods (1 assertion(s))</code> | PASS |
| <code>namespace (3 assertion(s))</code> | PASS |
| <code>is odd (1 assertion(s))</code> | PASS |
| <code>is even (1 assertion(s))</code> | PASS |
| <code>is false (1 assertion(s))</code> | PASS |
| <code>is true (1 assertion(s))</code> | PASS |
| <code>string is false (1 assertion(s))</code> | PASS |
| <code>is divisibleby (1 assertion(s))</code> | PASS |
| <code>is divisibleby -1 with INT64_MIN (1 assertion(s))</code> | PASS |
| <code>is divisibleby zero (1 assertion(s))</code> | PASS |
| <code>is eq (1 assertion(s))</code> | PASS |
| <code>is not equalto (1 assertion(s))</code> | PASS |
| <code>is ge (1 assertion(s))</code> | PASS |
| <code>is gt (1 assertion(s))</code> | PASS |
| <code>is greaterthan (1 assertion(s))</code> | PASS |
| <code>is lt (1 assertion(s))</code> | PASS |
| <code>is lessthan (1 assertion(s))</code> | PASS |
| <code>is ne (1 assertion(s))</code> | PASS |
| <code>is eq on none (1 assertion(s))</code> | PASS |
| <code>is ne on none (1 assertion(s))</code> | PASS |
| <code>is ne on undefined (1 assertion(s))</code> | PASS |
| <code>is eq on array (1 assertion(s))</code> | PASS |
| <code>is ne on array (1 assertion(s))</code> | PASS |
| <code>is eq on object (1 assertion(s))</code> | PASS |
| <code>is ne on object (1 assertion(s))</code> | PASS |
| <code>is ne matches is not eq (1 assertion(s))</code> | PASS |
| <code>is ne on boolean (1 assertion(s))</code> | PASS |
| <code>is lt and gt (1 assertion(s))</code> | PASS |
| <code>is lower (1 assertion(s))</code> | PASS |
| <code>is upper (1 assertion(s))</code> | PASS |
| <code>is sameas boolean (1 assertion(s))</code> | PASS |
| <code>is sameas integer (1 assertion(s))</code> | PASS |
| <code>is sameas object (1 assertion(s))</code> | PASS |
| <code>is sameas ref object (1 assertion(s))</code> | PASS |
| <code>is sameas undefined (1 assertion(s))</code> | PASS |
| <code>is boolean (1 assertion(s))</code> | PASS |
| <code>is callable (1 assertion(s))</code> | PASS |
| <code>is escaped (NotImplemented: escaped test not implemented)</code> | SKIP |
| <code>is filter (NotImplemented: filter test not implemented)</code> | SKIP |
| <code>is float (1 assertion(s))</code> | PASS |
| <code>is integer (1 assertion(s))</code> | PASS |
| <code>is integer or float (1 assertion(s))</code> | PASS |
| <code>is sequence (1 assertion(s))</code> | PASS |
| <code>is test (1 assertion(s))</code> | PASS |
| <code>is undefined (1 assertion(s))</code> | PASS |
| <code>is none (1 assertion(s))</code> | PASS |
| <code>is string (1 assertion(s))</code> | PASS |
| <code>is number (1 assertion(s))</code> | PASS |
| <code>is iterable (1 assertion(s))</code> | PASS |
| <code>is mapping (1 assertion(s))</code> | PASS |
| <code>undefined is sequence (1 assertion(s))</code> | PASS |
| <code>undefined is iterable (1 assertion(s))</code> | PASS |
| <code>is in (array, true) (1 assertion(s))</code> | PASS |
| <code>is in (array, false) (1 assertion(s))</code> | PASS |
| <code>is in (string) (1 assertion(s))</code> | PASS |
| <code>is in (object keys) (1 assertion(s))</code> | PASS |
| <code>reject with in test (1 assertion(s))</code> | PASS |
| <code>select with in test (1 assertion(s))</code> | PASS |
| <code>tests (54 assertion(s))</code> | PASS |
| <code>string.upper() (1 assertion(s))</code> | PASS |
| <code>string.lower() (1 assertion(s))</code> | PASS |
| <code>string.strip() (1 assertion(s))</code> | PASS |
| <code>string.lstrip() (1 assertion(s))</code> | PASS |
| <code>string.rstrip() (1 assertion(s))</code> | PASS |
| <code>string.title() (1 assertion(s))</code> | PASS |
| <code>string.capitalize() (1 assertion(s))</code> | PASS |
| <code>string.startswith() true (1 assertion(s))</code> | PASS |
| <code>string.startswith() false (1 assertion(s))</code> | PASS |
| <code>string.endswith() true (1 assertion(s))</code> | PASS |
| <code>string.endswith() false (1 assertion(s))</code> | PASS |
| <code>string.split() with sep (1 assertion(s))</code> | PASS |
| <code>string.split() with maxsplit (1 assertion(s))</code> | PASS |
| <code>string.rsplit() with sep (1 assertion(s))</code> | PASS |
| <code>string.rsplit() with maxsplit (1 assertion(s))</code> | PASS |
| <code>string.replace() basic (1 assertion(s))</code> | PASS |
| <code>string.replace() empty (1 assertion(s))</code> | PASS |
| <code>string.replace() with count (NotImplemented: String replace with count argument not implemented)</code> | SKIP |
| <code>string.replace() count 0 is a no-op (1 assertion(s))</code> | PASS |
| <code>string.format() auto numbering (1 assertion(s))</code> | PASS |
| <code>string.format() manual numbering (NotImplemented: format() only supports simple '{}' placeholders)</code> | SKIP |
| <code>string.format() named fields (NotImplemented: format() only supports simple '{}' placeholders)</code> | SKIP |
| <code>string.format() escaped braces (NotImplemented: format() only supports simple '{}' placeholders)</code> | SKIP |
| <code>string.format() no fields (1 assertion(s))</code> | PASS |
| <code>undefined&#124;capitalize (1 assertion(s))</code> | PASS |
| <code>undefined&#124;title (1 assertion(s))</code> | PASS |
| <code>undefined&#124;truncate (1 assertion(s))</code> | PASS |
| <code>undefined&#124;upper (1 assertion(s))</code> | PASS |
| <code>undefined&#124;lower (1 assertion(s))</code> | PASS |
| <code>undefined&#124;replace (1 assertion(s))</code> | PASS |
| <code>undefined&#124;trim (1 assertion(s))</code> | PASS |
| <code>undefined&#124;wordcount (1 assertion(s))</code> | PASS |
| <code>string methods (28 assertion(s))</code> | PASS |
| <code>array&#124;selectattr by attribute (1 assertion(s))</code> | PASS |
| <code>array&#124;selectattr with operator (1 assertion(s))</code> | PASS |
| <code>array&#124;selectattr numeric-like with operator (1 assertion(s))</code> | PASS |
| <code>array&#124;selectattr ne keeps items without the attribute (1 assertion(s))</code> | PASS |
| <code>array&#124;rejectattr ne drops items without the attribute (1 assertion(s))</code> | PASS |
| <code>array&#124;select with test (1 assertion(s))</code> | PASS |
| <code>array&#124;reject with test (1 assertion(s))</code> | PASS |
| <code>array&#124;select without test (1 assertion(s))</code> | PASS |
| <code>array&#124;selectattr with test (1 assertion(s))</code> | PASS |
| <code>array&#124;rejectattr with test (1 assertion(s))</code> | PASS |
| <code>array&#124;selectattr with attr named like a test (1 assertion(s))</code> | PASS |
| <code>array&#124;tojson (1 assertion(s))</code> | PASS |
| <code>array&#124;tojson with strings (1 assertion(s))</code> | PASS |
| <code>array&#124;tojson nested (1 assertion(s))</code> | PASS |
| <code>array&#124;last (1 assertion(s))</code> | PASS |
| <code>array&#124;last single element (1 assertion(s))</code> | PASS |
| <code>array&#124;join with separator (1 assertion(s))</code> | PASS |
| <code>array&#124;join with custom separator (1 assertion(s))</code> | PASS |
| <code>array&#124;join default separator (1 assertion(s))</code> | PASS |
| <code>array&#124;join attribute (1 assertion(s))</code> | PASS |
| <code>array&#124;join numeric attribute (1 assertion(s))</code> | PASS |
| <code>array&#124;join numeric-like attribute (1 assertion(s))</code> | PASS |
| <code>array.pop() last (1 assertion(s))</code> | PASS |
| <code>array.pop() with index (1 assertion(s))</code> | PASS |
| <code>array.append() (1 assertion(s))</code> | PASS |
| <code>array&#124;map with attribute (1 assertion(s))</code> | PASS |
| <code>array&#124;map with attribute default (1 assertion(s))</code> | PASS |
| <code>array&#124;map without attribute default (1 assertion(s))</code> | PASS |
| <code>array&#124;map with numeric attribute (1 assertion(s))</code> | PASS |
| <code>array&#124;map with numeric-like attribute (1 assertion(s))</code> | PASS |
| <code>array&#124;map with negative attribute (1 assertion(s))</code> | PASS |
| <code>array&#124;map with filter (1 assertion(s))</code> | PASS |
| <code>array&#124;sum (1 assertion(s))</code> | PASS |
| <code>array&#124;min (1 assertion(s))</code> | PASS |
| <code>array&#124;max (1 assertion(s))</code> | PASS |
| <code>array&#124;min attribute (1 assertion(s))</code> | PASS |
| <code>array&#124;max attribute (1 assertion(s))</code> | PASS |
| <code>array&#124;map with filter int materialized (1 assertion(s))</code> | PASS |
| <code>array&#124;map with filter upper for schema union type (1 assertion(s))</code> | PASS |
| <code>array&#124;map rejects unsupported filter attribute (1 assertion(s))</code> | PASS |
| <code>array&#124;map rejects unknown keyword on undefined item (1 assertion(s))</code> | PASS |
| <code>array&#124;map attribute then filter upper (1 assertion(s))</code> | PASS |
| <code>array&#124;map with filter arguments (1 assertion(s))</code> | PASS |
| <code>array&#124;map with filter keyword arguments (1 assertion(s))</code> | PASS |
| <code>array&#124;map with count alias (1 assertion(s))</code> | PASS |
| <code>array&#124;map with join keyword arguments (1 assertion(s))</code> | PASS |
| <code>join rejects unknown keyword on ['a', 'b'] (1 assertion(s))</code> | PASS |
| <code>join rejects unknown keyword on [] (1 assertion(s))</code> | PASS |
| <code>join rejects unknown keyword on missing (1 assertion(s))</code> | PASS |
| <code>array&#124;map with default alias and arguments (1 assertion(s))</code> | PASS |
| <code>undefined&#124;select (1 assertion(s))</code> | PASS |
| <code>undefined&#124;selectattr (1 assertion(s))</code> | PASS |
| <code>undefined&#124;reject (1 assertion(s))</code> | PASS |
| <code>undefined&#124;rejectattr (1 assertion(s))</code> | PASS |
| <code>undefined&#124;list (1 assertion(s))</code> | PASS |
| <code>undefined&#124;string (1 assertion(s))</code> | PASS |
| <code>undefined&#124;first (1 assertion(s))</code> | PASS |
| <code>undefined&#124;last (1 assertion(s))</code> | PASS |
| <code>undefined&#124;length (1 assertion(s))</code> | PASS |
| <code>undefined&#124;join (1 assertion(s))</code> | PASS |
| <code>undefined&#124;join with keyword arguments (1 assertion(s))</code> | PASS |
| <code>undefined&#124;sort (1 assertion(s))</code> | PASS |
| <code>undefined&#124;reverse (1 assertion(s))</code> | PASS |
| <code>undefined&#124;map (1 assertion(s))</code> | PASS |
| <code>undefined&#124;min (1 assertion(s))</code> | PASS |
| <code>undefined&#124;max (1 assertion(s))</code> | PASS |
| <code>undefined&#124;unique (1 assertion(s))</code> | PASS |
| <code>undefined&#124;sum (1 assertion(s))</code> | PASS |
| <code>array methods (68 assertion(s))</code> | PASS |
| <code>object.get() existing key (1 assertion(s))</code> | PASS |
| <code>object.get() missing key (1 assertion(s))</code> | PASS |
| <code>object.get() missing key with default (1 assertion(s))</code> | PASS |
| <code>object.items() (1 assertion(s))</code> | PASS |
| <code>object.keys() (1 assertion(s))</code> | PASS |
| <code>object &#124; list (1 assertion(s))</code> | PASS |
| <code>object.values() (1 assertion(s))</code> | PASS |
| <code>dictsort ascending by key (1 assertion(s))</code> | PASS |
| <code>dictsort descending by key (1 assertion(s))</code> | PASS |
| <code>dictsort by value (1 assertion(s))</code> | PASS |
| <code>dictsort case sensitive (1 assertion(s))</code> | PASS |
| <code>object&#124;tojson (1 assertion(s))</code> | PASS |
| <code>nested object&#124;tojson (1 assertion(s))</code> | PASS |
| <code>array in object&#124;tojson (1 assertion(s))</code> | PASS |
| <code>object attribute and key access (1 assertion(s))</code> | PASS |
| <code>env should not have object methods (1 assertion(s))</code> | PASS |
| <code>expression as object key (1 assertion(s))</code> | PASS |
| <code>numeric as object key (template: Seed-OSS) (1 assertion(s))</code> | PASS |
| <code>undefined&#124;items (1 assertion(s))</code> | PASS |
| <code>dict from dict (1 assertion(s))</code> | PASS |
| <code>dict from kwargs (1 assertion(s))</code> | PASS |
| <code>dict from tuples (1 assertion(s))</code> | PASS |
| <code>dict from tuples and kwargs (1 assertion(s))</code> | PASS |
| <code>dict from dict and unpacked kwargs (1 assertion(s))</code> | PASS |
| <code>object methods (24 assertion(s))</code> | PASS |
| <code>not available without tts norm builtins (1 assertion(s))</code> | PASS |
| <code>tts_norm_scan splits text into matched and unmatched segments (1 assertion(s))</code> | PASS |
| <code>tts_norm_scan groups, optional group that did not match is empty (1 assertion(s))</code> | PASS |
| <code>tts_norm_scan rules as dict, the first rule that matches wins (1 assertion(s))</code> | PASS |
| <code>ordered alternation commits to the first branch that matches (1 assertion(s))</code> | PASS |
| <code>quantifiers are possessive (1 assertion(s))</code> | PASS |
| <code>quantifier ranges (1 assertion(s))</code> | PASS |
| <code>lookbehind: a minus sign is not part of a word (1 assertion(s))</code> | PASS |
| <code>lookahead: clock time not followed by a digit (1 assertion(s))</code> | PASS |
| <code>tts_norm_sub references: group, whole match and literal percent (1 assertion(s))</code> | PASS |
| <code>split letters and digits, non-ASCII letters included (1 assertion(s))</code> | PASS |
| <code>case-insensitive pattern and word boundary (1 assertion(s))</code> | PASS |
| <code>sets with multi-byte codepoints, negated sets with classes (1 assertion(s))</code> | PASS |
| <code>remove spaces between Han characters (1 assertion(s))</code> | PASS |
| <code>mini text normalizer (1 assertion(s))</code> | PASS |
| <code>error: unclosed group (1 assertion(s))</code> | PASS |
| <code>error: unbalanced parenthesis (1 assertion(s))</code> | PASS |
| <code>error: nothing to repeat (1 assertion(s))</code> | PASS |
| <code>error: multiple quantifiers (1 assertion(s))</code> | PASS |
| <code>error: bad quantifier range (1 assertion(s))</code> | PASS |
| <code>error: repeated assertion (1 assertion(s))</code> | PASS |
| <code>error: unknown class (1 assertion(s))</code> | PASS |
| <code>error: unescaped bracket (1 assertion(s))</code> | PASS |
| <code>error: no named groups (1 assertion(s))</code> | PASS |
| <code>error: wide lookbehind (1 assertion(s))</code> | PASS |
| <code>error: missing group in replacement (1 assertion(s))</code> | PASS |
| <code>error: bad rules (1 assertion(s))</code> | PASS |
| <code>tts norm patterns (27 assertion(s))</code> | PASS |
| <code>tts_dict is defined for task templates (1 assertion(s))</code> | PASS |
| <code>tts_dict returns the decoded JSON value (1 assertion(s))</code> | PASS |
| <code>tts_dict returns none for a missing key (1 assertion(s))</code> | PASS |
| <code>tts_dict first, last, empty and non-ASCII keys (1 assertion(s))</code> | PASS |
| <code>tts_dict null value is none, like a missing key (1 assertion(s))</code> | PASS |
| <code>tts_dict number outside the int64 range (1 assertion(s))</code> | PASS |
| <code>tts_dict selects the dictionary by name (1 assertion(s))</code> | PASS |
| <code>tts_dict perceptron-style score (1 assertion(s))</code> | PASS |
| <code>error: unknown dictionary (1 assertion(s))</code> | PASS |
| <code>error: key must be a string (1 assertion(s))</code> | PASS |
| <code>error: missing argument (1 assertion(s))</code> | PASS |
| <code>error: value is not JSON (1 assertion(s))</code> | PASS |
| <code>error: value nested too deep (1 assertion(s))</code> | PASS |
| <code>a key without a value is an error (2 assertion(s))</code> | PASS |
| <code>every key of a large dictionary is found (1 assertion(s))</code> | PASS |
| <code>random keys in any order (1 assertion(s))</code> | PASS |
| <code>tts dict (17 assertion(s))</code> | PASS |
| <code>tts template zonos3 (1 of 1 assertion(s) failed)</code> | FAIL |
| <code>tts template music3 (1 of 1 assertion(s) failed)</code> | FAIL |
| <code>shared AST with stats and input marking (8 assertion(s))</code> | PASS |
| <code>shared render (8 assertion(s))</code> | PASS |
| <code>state unchanged with empty input (1 assertion(s))</code> | PASS |
| <code>different inputs produce different hashes (1 assertion(s))</code> | PASS |
| <code>same inputs produce same hashes (1 assertion(s))</code> | PASS |
| <code>property: update(a ~ b) == update(a).update(b) (8 assertion(s))</code> | PASS |
| <code>property: update(a ~ b) == update(a).update(b) with more update passes (1 assertion(s))</code> | PASS |
| <code>property: non associativity of update (8 assertion(s))</code> | PASS |
| <code>property: different lengths produce different hashes (padding block size) (16 assertion(s))</code> | PASS |
| <code>hasher (36 assertion(s))</code> | PASS |
| <code>stats (10 assertion(s))</code> | PASS |
| <code>stats (10 assertion(s))</code> | PASS |
| <code>string content (2 assertion(s))</code> | PASS |
| <code>typed content, raises on string (2 assertion(s))</code> | PASS |
| <code>typed content, silently drops string (2 assertion(s))</code> | PASS |
| <code>string and typed content, behind a truthiness check (2 assertion(s))</code> | PASS |
| <code>caps (8 assertion(s))</code> | PASS |
| <code>comparison across part boundaries (6 assertion(s))</code> | PASS |
| <code>merge joins only the neighbours with the same type (4 assertion(s))</code> | PASS |
| <code>join keeps the marking of each item, like ~ (8 assertion(s))</code> | PASS |
| <code>split and rsplit mark every item as input (4 assertion(s))</code> | PASS |
| <code>tojson keeps the input marking (17 assertion(s))</code> | PASS |
| <code>join keeps the bits of each part, tojson keeps the bits common to every string (8 assertion(s))</code> | PASS |
| <code>custom mark bitfield (9 assertion(s))</code> | PASS |
| <code>value_mark_input (5 assertion(s))</code> | PASS |
| <code>string parts (61 assertion(s))</code> | PASS |
| <code>out of bound array access (100 assertion(s))</code> | PASS |
| <code>non-existing variables (100 assertion(s))</code> | PASS |
| <code>non-existing nested attributes (100 assertion(s))</code> | PASS |
| <code>invalid filter arguments (100 assertion(s))</code> | PASS |
| <code>chained filters on various types (100 assertion(s))</code> | PASS |
| <code>invalid builtin calls (100 assertion(s))</code> | PASS |
| <code>macro edge cases (13 assertion(s))</code> | PASS |
| <code>empty and none operations (9 assertion(s))</code> | PASS |
| <code>arithmetic edge cases (7 assertion(s))</code> | PASS |
| <code>deeply nested structures (20 assertion(s))</code> | PASS |
| <code>special characters in strings (6 assertion(s))</code> | PASS |
| <code>random template generation (100 assertion(s))</code> | PASS |
| <code>malformed templates (should error, not crash) (166 assertion(s))</code> | PASS |
| <code>type coercion edge cases (100 assertion(s))</code> | PASS |
| <code>fuzz builtin functions (100 assertion(s))</code> | PASS |
| <code>tojson ensure_ascii=true with invalid utf-8 (1 assertion(s))</code> | PASS |
| <code>fuzzing (1122 assertion(s))</code> | PASS |
