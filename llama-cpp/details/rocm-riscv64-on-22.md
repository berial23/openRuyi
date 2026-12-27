# llama-cpp · riscv64 · ROCm ON

<a id="rocm-on-22"></a>

## 22. test-jinja · 571 cases · 563 passed, 2 failed, 6 skipped

Render and validate Jinja templates.

```sh
/usr/bin/test-jinja
```

<details>
<summary>Command output · exit 1</summary>

```text
whitespace control
  trim_blocks removes newline after tag
  trim_blocks removes newline after tag (1 assertion(s))                        [PASS]
  lstrip_blocks removes leading whitespace
  lstrip_blocks removes leading whitespace (1 assertion(s))                     [PASS]
  for loop with trim_blocks
  for loop with trim_blocks (1 assertion(s))                                    [PASS]
  explicit strip both
  explicit strip both (1 assertion(s))                                          [PASS]
  expression whitespace control
  expression whitespace control (1 assertion(s))                                [PASS]
  inline block no newline
  inline block no newline (1 assertion(s))                                      [PASS]
whitespace control (6 assertion(s))                                             [PASS]
conditionals
  if true
  if true (1 assertion(s))                                                      [PASS]
  if false
  if false (1 assertion(s))                                                     [PASS]
  if else
  if else (1 assertion(s))                                                      [PASS]
  if elif else
  if elif else (1 assertion(s))                                                 [PASS]
  nested if
  nested if (1 assertion(s))                                                    [PASS]
  comparison operators
  comparison operators (1 assertion(s))                                         [PASS]
  chained comparison
  chained comparison (1 assertion(s))                                           [PASS]
  chained comparison short circuit
  chained comparison short circuit (1 assertion(s))                             [PASS]
  object comparison
  object comparison (1 assertion(s))                                            [PASS]
  array comparison
  array comparison (1 assertion(s))                                             [PASS]
  logical and
  logical and (1 assertion(s))                                                  [PASS]
  logical or
  logical or (1 assertion(s))                                                   [PASS]
  logical not
  logical not (1 assertion(s))                                                  [PASS]
  in operator (element in array)
  in operator (element in array) (1 assertion(s))                               [PASS]
  in operator (substring)
  in operator (substring) (1 assertion(s))                                      [PASS]
  in operator (object key)
  in operator (object key) (1 assertion(s))                                     [PASS]
  is defined
  is defined (1 assertion(s))                                                   [PASS]
  is not defined
  is not defined (1 assertion(s))                                               [PASS]
  is undefined falsy
  is undefined falsy (1 assertion(s))                                           [PASS]
  is undefined attribute falsy
  is undefined attribute falsy (1 assertion(s))                                 [PASS]
  is undefined key falsy
  is undefined key falsy (1 assertion(s))                                       [PASS]
  is empty array falsy
  is empty array falsy (1 assertion(s))                                         [PASS]
  is empty object falsy
  is empty object falsy (1 assertion(s))                                        [PASS]
  is empty string falsy
  is empty string falsy (1 assertion(s))                                        [PASS]
  is 0 falsy
  is 0 falsy (1 assertion(s))                                                   [PASS]
  is 0.0 falsy
  is 0.0 falsy (1 assertion(s))                                                 [PASS]
  is non-empty array truthy
  is non-empty array truthy (1 assertion(s))                                    [PASS]
  is non-empty object truthy
  is non-empty object truthy (1 assertion(s))                                   [PASS]
  is non-empty string truthy
  is non-empty string truthy (1 assertion(s))                                   [PASS]
  is 1 truthy
  is 1 truthy (1 assertion(s))                                                  [PASS]
  is 1.0 truthy
  is 1.0 truthy (1 assertion(s))                                                [PASS]
  function is truthy
  function is truthy (1 assertion(s))                                           [PASS]
  subscript on a function is undefined
  subscript on a function is undefined (1 assertion(s))                         [PASS]
conditionals (33 assertion(s))                                                  [PASS]
loops
  simple for
  simple for (1 assertion(s))                                                   [PASS]
  loop.index
  loop.index (1 assertion(s))                                                   [PASS]
  loop.index0
  loop.index0 (1 assertion(s))                                                  [PASS]
  loop.first and loop.last
  loop.first and loop.last (1 assertion(s))                                     [PASS]
  loop.length
  loop.length (1 assertion(s))                                                  [PASS]
  for over string
  for over string (1 assertion(s))                                              [PASS]
  for over string with loop metadata
  for over string with loop metadata (1 assertion(s))                           [PASS]
  for over empty string
  for over empty string (1 assertion(s))                                        [PASS]
  for over multipart string
  for over multipart string (1 assertion(s))                                    [PASS]
  for over string: loop.length and loop.last
  for over string: loop.length and loop.last (1 assertion(s))                   [PASS]
  for over string: loop.first and revindex
  for over string: loop.first and revindex (1 assertion(s))                     [PASS]
  for over multibyte string iterates bytes
  for over multibyte string iterates bytes (1 assertion(s))                     [PASS]
  for over string: nested loops
  for over string: nested loops (1 assertion(s))                                [PASS]
  for over string with filter recomputes length
  for over string with filter recomputes length (1 assertion(s))                [PASS]
  for over dict items
  for over dict items (1 assertion(s))                                          [PASS]
  for else empty
  for else empty (1 assertion(s))                                               [PASS]
  for undefined empty
  for undefined empty (1 assertion(s))                                          [PASS]
  nested for
  nested for (1 assertion(s))                                                   [PASS]
  loop assignments do not persist between iterations
  loop assignments do not persist between iterations (1 assertion(s))           [PASS]
  loop assignments shadow outer variables
  loop assignments shadow outer variables (1 assertion(s))                      [PASS]
  nested loop assignments do not persist between iterations
  nested loop assignments do not persist between iterations (1 assertion(s))    [PASS]
  reasoning is local to each message
  reasoning is local to each message (1 assertion(s))                           [PASS]
  for with range
  for with range (1 assertion(s))                                               [PASS]
loops (23 assertion(s))                                                         [PASS]
expressions
  simple variable
  simple variable (1 assertion(s))                                              [PASS]
  none in object
  none in object (1 assertion(s))                                               [PASS]
  none not in object
  none not in object (1 assertion(s))                                           [PASS]
  none in array
  none in array (1 assertion(s))                                                [PASS]
  dot notation
  dot notation (1 assertion(s))                                                 [PASS]
  dot notation (integer property)
  dot notation (integer property) (1 assertion(s))                              [PASS]
  dot notation (array index)
  dot notation (array index) (1 assertion(s))                                   [PASS]
  negative float (not dot notation)
  negative float (not dot notation) (1 assertion(s))                            [PASS]
  bracket notation
  bracket notation (1 assertion(s))                                             [PASS]
  empty computed member defaults to undefined
  empty computed member defaults to undefined (1 assertion(s))                  [PASS]
  empty computed member is undefined
  empty computed member is undefined (1 assertion(s))                           [PASS]
  undefined computed member is undefined
  undefined computed member is undefined (1 assertion(s))                       [PASS]
  array access
  array access (1 assertion(s))                                                 [PASS]
  array negative access
  array negative access (1 assertion(s))                                        [PASS]
  array index boundaries
  array index boundaries (1 assertion(s))                                       [PASS]
  array bool access
  array bool access (1 assertion(s))                                            [PASS]
  array non-index access
  array non-index access (1 assertion(s))                                       [PASS]
  array slice
  array slice (1 assertion(s))                                                  [PASS]
  array slice negative variable
  array slice negative variable (1 assertion(s))                                [PASS]
  array slice negative variable indent
  array slice negative variable indent (1 assertion(s))                         [PASS]
  unary minus variable
  unary minus variable (1 assertion(s))                                         [PASS]
  unary plus variable
  unary plus variable (1 assertion(s))                                          [PASS]
  unary plus float
  unary plus float (1 assertion(s))                                             [PASS]
  unary minus then abs filter
  unary minus then abs filter (1 assertion(s))                                  [PASS]
  unary minus then number test
  unary minus then number test (1 assertion(s))                                 [PASS]
  array slice step
  array slice step (1 assertion(s))                                             [PASS]
  tuple slice
  tuple slice (1 assertion(s))                                                  [PASS]
  multipart string comparison and access
  multipart string comparison and access (1 assertion(s))                       [PASS]
  string slice negative step
  string slice negative step (1 assertion(s))                                   [PASS]
  string slice negative start and step
  string slice negative start and step (1 assertion(s))                         [PASS]
  string index negative
  string index negative (1 assertion(s))                                        [PASS]
  string index negative out of range
  string index negative out of range (1 assertion(s))                           [PASS]
  string index negative on multipart string
  string index negative on multipart string (1 assertion(s))                    [PASS]
  string slice negative start, stop and step
  string slice negative start, stop and step (1 assertion(s))                   [PASS]
  arithmetic
  arithmetic (1 assertion(s))                                                   [PASS]
  floor division
  floor division (1 assertion(s))                                               [PASS]
  modulo
  modulo (1 assertion(s))                                                       [PASS]
  float modulo
  float modulo (1 assertion(s))                                                 [PASS]
  string comparison
  string comparison (1 assertion(s))                                            [PASS]
  unary minus after keyword
  unary minus after keyword (1 assertion(s))                                    [PASS]
  unary minus after elif
  unary minus after elif (1 assertion(s))                                       [PASS]
  unary and binary sign
  unary and binary sign (1 assertion(s))                                        [PASS]
  binary minus after keyword attribute
  binary minus after keyword attribute (1 assertion(s))                         [PASS]
  string concat ~
  string concat ~ (1 assertion(s))                                              [PASS]
  string repetition
  string repetition (1 assertion(s))                                            [PASS]
  reversed string repetition
  reversed string repetition (1 assertion(s))                                   [PASS]
  ternary
  ternary (1 assertion(s))                                                      [PASS]
  nested parentheses
  nested parentheses (1 assertion(s))                                           [PASS]
  too deeply nested parentheses
  too deeply nested parentheses (1 assertion(s))                                [PASS]
  undefined hint: missing object key (attr)
  undefined hint: missing object key (attr) (1 assertion(s))                    [PASS]
  undefined hint: missing object key (subscript)
  undefined hint: missing object key (subscript) (1 assertion(s))               [PASS]
  undefined hint: unknown array attribute
  undefined hint: unknown array attribute (1 assertion(s))                      [PASS]
  undefined hint: unknown string attribute
  undefined hint: unknown string attribute (1 assertion(s))                     [PASS]
  undefined hint: unknown int attribute
  undefined hint: unknown int attribute (1 assertion(s))                        [PASS]
expressions (54 assertion(s))                                                   [PASS]
set statement
  simple set
  simple set (1 assertion(s))                                                   [PASS]
  set with expression
  set with expression (1 assertion(s))                                          [PASS]
  set list
  set list (1 assertion(s))                                                     [PASS]
  set dict
  set dict (1 assertion(s))                                                     [PASS]
  set dict with mixed type keys
  set dict with mixed type keys (1 assertion(s))                                [PASS]
  print dict with mixed type keys
  print dict with mixed type keys (1 assertion(s))                              [PASS]
  print array with mixed types
  print array with mixed types (1 assertion(s))                                 [PASS]
  object member assignment with mixed key types
  object member assignment with mixed key types (1 assertion(s))                [PASS]
  tuple unpacking
  tuple unpacking (1 assertion(s))                                              [PASS]
set statement (9 assertion(s))                                                  [PASS]
filters
  upper rejects unknown keyword on 'hello'
  upper rejects unknown keyword on 'hello' (1 assertion(s))                     [PASS]
  upper rejects extra positional argument on 'hello'
  upper rejects extra positional argument on 'hello' (1 assertion(s))           [PASS]
  upper rejects unknown keyword on missing
  upper rejects unknown keyword on missing (1 assertion(s))                     [PASS]
  upper rejects extra positional argument on missing
  upper rejects extra positional argument on missing (1 assertion(s))           [PASS]
  lower rejects unknown keyword on 'hello'
  lower rejects unknown keyword on 'hello' (1 assertion(s))                     [PASS]
  lower rejects extra positional argument on 'hello'
  lower rejects extra positional argument on 'hello' (1 assertion(s))           [PASS]
  lower rejects unknown keyword on missing
  lower rejects unknown keyword on missing (1 assertion(s))                     [PASS]
  lower rejects extra positional argument on missing
  lower rejects extra positional argument on missing (1 assertion(s))           [PASS]
  title rejects unknown keyword on 'hello'
  title rejects unknown keyword on 'hello' (1 assertion(s))                     [PASS]
  title rejects extra positional argument on 'hello'
  title rejects extra positional argument on 'hello' (1 assertion(s))           [PASS]
  title rejects unknown keyword on missing
  title rejects unknown keyword on missing (1 assertion(s))                     [PASS]
  title rejects extra positional argument on missing
  title rejects extra positional argument on missing (1 assertion(s))           [PASS]
  capitalize rejects unknown keyword on 'hello'
  capitalize rejects unknown keyword on 'hello' (1 assertion(s))                [PASS]
  capitalize rejects extra positional argument on 'hello'
  capitalize rejects extra positional argument on 'hello' (1 assertion(s))      [PASS]
  capitalize rejects unknown keyword on missing
  capitalize rejects unknown keyword on missing (1 assertion(s))                [PASS]
  capitalize rejects extra positional argument on missing
  capitalize rejects extra positional argument on missing (1 assertion(s))      [PASS]
  string method rejects unknown keyword
  string method rejects unknown keyword (1 assertion(s))                        [PASS]
  upper
  upper (1 assertion(s))                                                        [PASS]
  lower
  lower (1 assertion(s))                                                        [PASS]
  upper array
  upper array (1 assertion(s))                                                  [PASS]
  upper dict
  upper dict (1 assertion(s))                                                   [PASS]
  capitalize
  capitalize (1 assertion(s))                                                   [PASS]
  title
  title (1 assertion(s))                                                        [PASS]
  trim
  trim (1 assertion(s))                                                         [PASS]
  trim chars
  trim chars (1 assertion(s))                                                   [PASS]
  trim chars keyword
  trim chars keyword (1 assertion(s))                                           [PASS]
  trim rejects unknown keyword on 'hello'
  trim rejects unknown keyword on 'hello' (1 assertion(s))                      [PASS]
  trim rejects extra positional argument on 'hello'
  trim rejects extra positional argument on 'hello' (1 assertion(s))            [PASS]
  trim rejects unknown keyword on missing
  trim rejects unknown keyword on missing (1 assertion(s))                      [PASS]
  trim rejects extra positional argument on missing
  trim rejects extra positional argument on missing (1 assertion(s))            [PASS]
  trim and strip unicode whitespace
  trim and strip unicode whitespace (1 assertion(s))                            [PASS]
  trim and strip multibyte custom chars
  trim and strip multibyte custom chars (1 assertion(s))                        [PASS]
  trim and strip with none
  trim and strip with none (1 assertion(s))                                     [PASS]
  strip rejects non-string non-none chars
  strip rejects non-string non-none chars (1 assertion(s))                      [PASS]
  length string
  length string (1 assertion(s))                                                [PASS]
  replace
  replace (1 assertion(s))                                                      [PASS]
  replace count 0 is a no-op
  replace count 0 is a no-op (1 assertion(s))                                   [PASS]
  replace count 0 with empty old
  replace count 0 with empty old (1 assertion(s))                               [PASS]
  replace count negative replaces all
  replace count negative replaces all (1 assertion(s))                          [PASS]
  length (count alias) list
  length (count alias) list (1 assertion(s))                                    [PASS]
  first
  first (1 assertion(s))                                                        [PASS]
  last
  last (1 assertion(s))                                                         [PASS]
  reverse
  reverse (1 assertion(s))                                                      [PASS]
  unique
  unique (1 assertion(s))                                                       [PASS]
  unique case sensitive
  unique case sensitive (1 assertion(s))                                        [PASS]
  unique case sensitive positional
  unique case sensitive positional (1 assertion(s))                             [PASS]
  unique with attribute
  unique with attribute (1 assertion(s))                                        [PASS]
  unique with attribute case sensitive
  unique with attribute case sensitive (1 assertion(s))                         [PASS]
  unique mixed types
  unique mixed types (1 assertion(s))                                           [PASS]
  unique empty
  unique empty (1 assertion(s))                                                 [PASS]
  unique length comparison
  unique length comparison (1 assertion(s))                                     [PASS]
  sort
  sort (1 assertion(s))                                                         [PASS]
  sort reverse
  sort reverse (1 assertion(s))                                                 [PASS]
  sort with attribute
  sort with attribute (1 assertion(s))                                          [PASS]
  sort with numeric attribute
  sort with numeric attribute (1 assertion(s))                                  [PASS]
  sort with numeric-like attribute
  sort with numeric-like attribute (1 assertion(s))                             [PASS]
  join
  join (1 assertion(s))                                                         [PASS]
  join default separator
  join default separator (1 assertion(s))                                       [PASS]
  abs
  abs (1 assertion(s))                                                          [PASS]
  int from string
  int from string (1 assertion(s))                                              [PASS]
  int from string with default
  int from string with default (1 assertion(s))                                 [PASS]
  int from string with base
  int from string with base (1 assertion(s))                                    [PASS]
  int from string beyond 32 bits
  int from string beyond 32 bits (1 assertion(s))                               [PASS]
  int from string with trailing garbage
  int from string with trailing garbage (1 assertion(s))                        [PASS]
  int from string with surrounding whitespace and sign
  int from string with surrounding whitespace and sign (1 assertion(s))         [PASS]
  int from string with hex base
  int from string with hex base (1 assertion(s))                                [PASS]
  int from float string
  int from float string (1 assertion(s))                                        [PASS]
  int from string that is not a number
  int from string that is not a number (1 assertion(s))                         [PASS]
  int from string with base 0 and leading zero
  int from string with base 0 and leading zero (1 assertion(s))                 [PASS]
  int from string with base 0 prefixes
  int from string with base 0 prefixes (1 assertion(s))                         [PASS]
  int from string with sign or space after base prefix
  int from string with sign or space after base prefix (1 assertion(s))         [PASS]
  int from float string at int64 min
  int from float string at int64 min (1 assertion(s))                           [PASS]
  int from string with leading unicode whitespace
  int from string with leading unicode whitespace (1 assertion(s))              [PASS]
  float from string
  float from string (1 assertion(s))                                            [PASS]
  default with value
  default with value (1 assertion(s))                                           [PASS]
  default without value
  default without value (1 assertion(s))                                        [PASS]
  default (d alias) with falsy value
  default (d alias) with falsy value (1 assertion(s))                           [PASS]
  tojson ensure_ascii=true
  tojson ensure_ascii=true (1 assertion(s))                                     [PASS]
  tojson ensure_ascii=true nested object
  tojson ensure_ascii=true nested object (1 assertion(s))                       [PASS]
  tojson ensure_ascii=true indent=2
  tojson ensure_ascii=true indent=2 (1 assertion(s))                            [PASS]
  tojson ensure_ascii=true preserves existing escapes
  tojson ensure_ascii=true preserves existing escapes (1 assertion(s))          [PASS]
  tojson sort_keys=true
  tojson sort_keys=true (1 assertion(s))                                        [PASS]
  tojson sort_keys=true nested with separators
  tojson sort_keys=true nested with separators (1 assertion(s))                 [PASS]
  tojson
  tojson (1 assertion(s))                                                       [PASS]
  tojson indent=4
  tojson indent=4 (1 assertion(s))                                              [PASS]
  tojson separators=(',',':')
  tojson separators=(',',':') (1 assertion(s))                                  [PASS]
  tojson separators=(',',': ') indent=2
  tojson separators=(',',': ') indent=2 (1 assertion(s))                        [PASS]
  indent
  indent (1 assertion(s))                                                       [PASS]
  indent first only
  indent first only (1 assertion(s))                                            [PASS]
  indent blank lines and first line
  indent blank lines and first line (1 assertion(s))                            [PASS]
  indent with default width
  indent with default width (1 assertion(s))                                    [PASS]
  indent with no newline
  indent with no newline (1 assertion(s))                                       [PASS]
  indent with trailing newline
  indent with trailing newline (1 assertion(s))                                 [PASS]
  indent with leading newline
  indent with leading newline (1 assertion(s))                                  [PASS]
  indent with leading blank lines
  indent with leading blank lines (1 assertion(s))                              [PASS]
  indent blank with leading blank lines
  indent blank with leading blank lines (1 assertion(s))                        [PASS]
  indent first with leading newline
  indent first with leading newline (1 assertion(s))                            [PASS]
  indent first and blank with leading blank lines
  indent first and blank with leading blank lines (1 assertion(s))              [PASS]
  indent with only newlines
  indent with only newlines (1 assertion(s))                                    [PASS]
  indent blank with only newlines
  indent blank with only newlines (1 assertion(s))                              [PASS]
  indent first with only newlines
  indent first with only newlines (1 assertion(s))                              [PASS]
  indent with string
  indent with string (1 assertion(s))                                           [PASS]
  chained filters
  chained filters (1 assertion(s))                                              [PASS]
  int filter on integer is identity
  int filter on integer is identity (1 assertion(s))                            [PASS]
  none to string
  none to string (1 assertion(s))                                               [PASS]
  tojson of a list that contains itself
  tojson of a list that contains itself (1 assertion(s))                        [PASS]
filters (106 assertion(s))                                                      [PASS]
literals
  integer
  integer (1 assertion(s))                                                      [PASS]
  float
  float (1 assertion(s))                                                        [PASS]
  string
  string (1 assertion(s))                                                       [PASS]
  boolean true
  boolean true (1 assertion(s))                                                 [PASS]
  boolean false
  boolean false (1 assertion(s))                                                [PASS]
  none
  none (1 assertion(s))                                                         [PASS]
  list literal
  list literal (1 assertion(s))                                                 [PASS]
  tuple literals and trailing commas
  tuple literals and trailing commas (1 assertion(s))                           [PASS]
  single-element tuple set and unpack
  single-element tuple set and unpack (1 assertion(s))                          [PASS]
  invalid lone comma tuple
  invalid lone comma tuple (1 assertion(s))                                     [PASS]
  invalid double comma tuple
  invalid double comma tuple (1 assertion(s))                                   [PASS]
  empty expression block
  empty expression block (1 assertion(s))                                       [PASS]
  dict literal
  dict literal (1 assertion(s))                                                 [PASS]
  integer|abs
  integer|abs (1 assertion(s))                                                  [PASS]
  integer|float
  integer|float (1 assertion(s))                                                [PASS]
  integer|tojson
  integer|tojson (1 assertion(s))                                               [PASS]
  float|abs
  float|abs (1 assertion(s))                                                    [PASS]
  float|int
  float|int (1 assertion(s))                                                    [PASS]
  float|tojson
  float|tojson (1 assertion(s))                                                 [PASS]
  tojson floats
  tojson floats (1 assertion(s))                                                [PASS]
  tojson floats, exponent
  tojson floats, exponent (1 assertion(s))                                      [PASS]
  tojson floats, nested with indent=2
  tojson floats, nested with indent=2 (1 assertion(s))                          [PASS]
  float|string
  float|string (1 assertion(s))                                                 [PASS]
  float output
  float output (1 assertion(s))                                                 [PASS]
  nan and inf
  nan and inf (1 assertion(s))                                                  [PASS]
  string|tojson
  string|tojson (1 assertion(s))                                                [PASS]
  boolean|int
  boolean|int (1 assertion(s))                                                  [PASS]
  boolean|float
  boolean|float (1 assertion(s))                                                [PASS]
  boolean|tojson
  boolean|tojson (1 assertion(s))                                               [PASS]
literals (29 assertion(s))                                                      [PASS]
hexadecimal escapes
  remove NUL from message content
  remove NUL from message content (1 assertion(s))                              [PASS]
  non-ASCII hex escape produces UTF-8
  non-ASCII hex escape produces UTF-8 (1 assertion(s))                          [PASS]
  consume exactly two hex digits
  consume exactly two hex digits (1 assertion(s))                               [PASS]
  escaped backslashes remain literal
  escaped backslashes remain literal (1 assertion(s))                           [PASS]
  reject "{{ '\\x' }}"
  reject "{{ '\\x' }}" (1 assertion(s))                                         [PASS]
  reject "{{ '\\x0' }}"
  reject "{{ '\\x0' }}" (1 assertion(s))                                        [PASS]
  reject "{{ '\\xG1' }}"
  reject "{{ '\\xG1' }}" (1 assertion(s))                                       [PASS]
  reject "{{ '\\x1G' }}"
  reject "{{ '\\x1G' }}" (1 assertion(s))                                       [PASS]
  reject "{{ '\\x"
  reject "{{ '\\x" (1 assertion(s))                                             [PASS]
  reject "{{ '\\x0"
  reject "{{ '\\x0" (1 assertion(s))                                            [PASS]
hexadecimal escapes (10 assertion(s))                                           [PASS]
comments
  inline comment
  inline comment (1 assertion(s))                                               [PASS]
  comment ignores code
  comment ignores code (1 assertion(s))                                         [PASS]
comments (2 assertion(s))                                                       [PASS]
macros
  simple macro
  simple macro (1 assertion(s))                                                 [PASS]
  macro default arg
  macro default arg (1 assertion(s))                                            [PASS]
  macro kwargs input
  macro kwargs input (1 assertion(s))                                           [PASS]
  macro with multiple args
  macro with multiple args (1 assertion(s))                                     [PASS]
  macro with kwarg out-of-order input
  macro with kwarg out-of-order input (1 assertion(s))                          [PASS]
  macro with unpacked args
  macro with unpacked args (1 assertion(s))                                     [PASS]
  filter with unpacked args
  filter with unpacked args (1 assertion(s))                                    [PASS]
  caller saved and called after its scope ended
  caller saved and called after its scope ended (1 assertion(s))                [PASS]
  macro with caller
  macro with caller (1 assertion(s))                                            [PASS]
  macro recursion
  macro recursion (1 assertion(s))                                              [PASS]
  endless macro recursion
  endless macro recursion (1 assertion(s))                                      [PASS]
macros (11 assertion(s))                                                        [PASS]
namespace
  namespace counter
  namespace counter (1 assertion(s))                                            [PASS]
  namespace attribute named like a dict method
  namespace attribute named like a dict method (1 assertion(s))                 [PASS]
  dict keeps its methods
  dict keeps its methods (1 assertion(s))                                       [PASS]
namespace (3 assertion(s))                                                      [PASS]
tests
  is odd
  is odd (1 assertion(s))                                                       [PASS]
  is even
  is even (1 assertion(s))                                                      [PASS]
  is false
  is false (1 assertion(s))                                                     [PASS]
  is true
  is true (1 assertion(s))                                                      [PASS]
  string is false
  string is false (1 assertion(s))                                              [PASS]
  is divisibleby
  is divisibleby (1 assertion(s))                                               [PASS]
  is divisibleby -1 with INT64_MIN
  is divisibleby -1 with INT64_MIN (1 assertion(s))                             [PASS]
  is divisibleby zero
  is divisibleby zero (1 assertion(s))                                          [PASS]
  is eq
  is eq (1 assertion(s))                                                        [PASS]
  is not equalto
  is not equalto (1 assertion(s))                                               [PASS]
  is ge
  is ge (1 assertion(s))                                                        [PASS]
  is gt
  is gt (1 assertion(s))                                                        [PASS]
  is greaterthan
  is greaterthan (1 assertion(s))                                               [PASS]
  is lt
  is lt (1 assertion(s))                                                        [PASS]
  is lessthan
  is lessthan (1 assertion(s))                                                  [PASS]
  is ne
  is ne (1 assertion(s))                                                        [PASS]
  is eq on none
  is eq on none (1 assertion(s))                                                [PASS]
  is ne on none
  is ne on none (1 assertion(s))                                                [PASS]
  is ne on undefined
  is ne on undefined (1 assertion(s))                                           [PASS]
  is eq on array
  is eq on array (1 assertion(s))                                               [PASS]
  is ne on array
  is ne on array (1 assertion(s))                                               [PASS]
  is eq on object
  is eq on object (1 assertion(s))                                              [PASS]
  is ne on object
  is ne on object (1 assertion(s))                                              [PASS]
  is ne matches is not eq
  is ne matches is not eq (1 assertion(s))                                      [PASS]
  is ne on boolean
  is ne on boolean (1 assertion(s))                                             [PASS]
  is lt and gt
  is lt and gt (1 assertion(s))                                                 [PASS]
  is lower
  is lower (1 assertion(s))                                                     [PASS]
  is upper
  is upper (1 assertion(s))                                                     [PASS]
  is sameas boolean
  is sameas boolean (1 assertion(s))                                            [PASS]
  is sameas integer
  is sameas integer (1 assertion(s))                                            [PASS]
  is sameas object
  is sameas object (1 assertion(s))                                             [PASS]
  is sameas ref object
  is sameas ref object (1 assertion(s))                                         [PASS]
  is sameas undefined
  is sameas undefined (1 assertion(s))                                          [PASS]
  is boolean
  is boolean (1 assertion(s))                                                   [PASS]
  is callable
  is callable (1 assertion(s))                                                  [PASS]
  is escaped
  is escaped (NotImplemented: escaped test not implemented)                     [SKIP]
  is filter
  is filter (NotImplemented: filter test not implemented)                       [SKIP]
  is float
  is float (1 assertion(s))                                                     [PASS]
  is integer
  is integer (1 assertion(s))                                                   [PASS]
  is integer or float
  is integer or float (1 assertion(s))                                          [PASS]
  is sequence
  is sequence (1 assertion(s))                                                  [PASS]
  is test
  is test (1 assertion(s))                                                      [PASS]
  is undefined
  is undefined (1 assertion(s))                                                 [PASS]
  is none
  is none (1 assertion(s))                                                      [PASS]
  is string
  is string (1 assertion(s))                                                    [PASS]
  is number
  is number (1 assertion(s))                                                    [PASS]
  is iterable
  is iterable (1 assertion(s))                                                  [PASS]
  is mapping
  is mapping (1 assertion(s))                                                   [PASS]
  undefined is sequence
  undefined is sequence (1 assertion(s))                                        [PASS]
  undefined is iterable
  undefined is iterable (1 assertion(s))                                        [PASS]
  is in (array, true)
  is in (array, true) (1 assertion(s))                                          [PASS]
  is in (array, false)
  is in (array, false) (1 assertion(s))                                         [PASS]
  is in (string)
  is in (string) (1 assertion(s))                                               [PASS]
  is in (object keys)
  is in (object keys) (1 assertion(s))                                          [PASS]
  reject with in test
  reject with in test (1 assertion(s))                                          [PASS]
  select with in test
  select with in test (1 assertion(s))                                          [PASS]
tests (54 assertion(s))                                                         [PASS]
string methods
  string.upper()
  string.upper() (1 assertion(s))                                               [PASS]
  string.lower()
  string.lower() (1 assertion(s))                                               [PASS]
  string.strip()
  string.strip() (1 assertion(s))                                               [PASS]
  string.lstrip()
  string.lstrip() (1 assertion(s))                                              [PASS]
  string.rstrip()
  string.rstrip() (1 assertion(s))                                              [PASS]
  string.title()
  string.title() (1 assertion(s))                                               [PASS]
  string.capitalize()
  string.capitalize() (1 assertion(s))                                          [PASS]
  string.startswith() true
  string.startswith() true (1 assertion(s))                                     [PASS]
  string.startswith() false
  string.startswith() false (1 assertion(s))                                    [PASS]
  string.endswith() true
  string.endswith() true (1 assertion(s))                                       [PASS]
  string.endswith() false
  string.endswith() false (1 assertion(s))                                      [PASS]
  string.split() with sep
  string.split() with sep (1 assertion(s))                                      [PASS]
  string.split() with maxsplit
  string.split() with maxsplit (1 assertion(s))                                 [PASS]
  string.rsplit() with sep
  string.rsplit() with sep (1 assertion(s))                                     [PASS]
  string.rsplit() with maxsplit
  string.rsplit() with maxsplit (1 assertion(s))                                [PASS]
  string.replace() basic
  string.replace() basic (1 assertion(s))                                       [PASS]
  string.replace() empty
  string.replace() empty (1 assertion(s))                                       [PASS]
  string.replace() with count
  string.replace() with count (NotImplemented: String replace with count argument not implemented) [SKIP]
  string.replace() count 0 is a no-op
  string.replace() count 0 is a no-op (1 assertion(s))                          [PASS]
  string.format() auto numbering
  string.format() auto numbering (1 assertion(s))                               [PASS]
  string.format() manual numbering
  string.format() manual numbering (NotImplemented: format() only supports simple '{}' placeholders) [SKIP]
  string.format() named fields
  string.format() named fields (NotImplemented: format() only supports simple '{}' placeholders) [SKIP]
  string.format() escaped braces
  string.format() escaped braces (NotImplemented: format() only supports simple '{}' placeholders) [SKIP]
  string.format() no fields
  string.format() no fields (1 assertion(s))                                    [PASS]
  undefined|capitalize
  undefined|capitalize (1 assertion(s))                                         [PASS]
  undefined|title
  undefined|title (1 assertion(s))                                              [PASS]
  undefined|truncate
  undefined|truncate (1 assertion(s))                                           [PASS]
  undefined|upper
  undefined|upper (1 assertion(s))                                              [PASS]
  undefined|lower
  undefined|lower (1 assertion(s))                                              [PASS]
  undefined|replace
  undefined|replace (1 assertion(s))                                            [PASS]
  undefined|trim
  undefined|trim (1 assertion(s))                                               [PASS]
  undefined|wordcount
  undefined|wordcount (1 assertion(s))                                          [PASS]
string methods (28 assertion(s))                                                [PASS]
array methods
  array|selectattr by attribute
  array|selectattr by attribute (1 assertion(s))                                [PASS]
  array|selectattr with operator
  array|selectattr with operator (1 assertion(s))                               [PASS]
  array|selectattr numeric-like with operator
  array|selectattr numeric-like with operator (1 assertion(s))                  [PASS]
  array|selectattr ne keeps items without the attribute
  array|selectattr ne keeps items without the attribute (1 assertion(s))        [PASS]
  array|rejectattr ne drops items without the attribute
  array|rejectattr ne drops items without the attribute (1 assertion(s))        [PASS]
  array|select with test
  array|select with test (1 assertion(s))                                       [PASS]
  array|reject with test
  array|reject with test (1 assertion(s))                                       [PASS]
  array|select without test
  array|select without test (1 assertion(s))                                    [PASS]
  array|selectattr with test
  array|selectattr with test (1 assertion(s))                                   [PASS]
  array|rejectattr with test
  array|rejectattr with test (1 assertion(s))                                   [PASS]
  array|selectattr with attr named like a test
  array|selectattr with attr named like a test (1 assertion(s))                 [PASS]
  array|tojson
  array|tojson (1 assertion(s))                                                 [PASS]
  array|tojson with strings
  array|tojson with strings (1 assertion(s))                                    [PASS]
  array|tojson nested
  array|tojson nested (1 assertion(s))                                          [PASS]
  array|last
  array|last (1 assertion(s))                                                   [PASS]
  array|last single element
  array|last single element (1 assertion(s))                                    [PASS]
  array|join with separator
  array|join with separator (1 assertion(s))                                    [PASS]
  array|join with custom separator
  array|join with custom separator (1 assertion(s))                             [PASS]
  array|join default separator
  array|join default separator (1 assertion(s))                                 [PASS]
  array|join attribute
  array|join attribute (1 assertion(s))                                         [PASS]
  array|join numeric attribute
  array|join numeric attribute (1 assertion(s))                                 [PASS]
  array|join numeric-like attribute
  array|join numeric-like attribute (1 assertion(s))                            [PASS]
  array.pop() last
  array.pop() last (1 assertion(s))                                             [PASS]
  array.pop() with index
  array.pop() with index (1 assertion(s))                                       [PASS]
  array.append()
  array.append() (1 assertion(s))                                               [PASS]
  array|map with attribute
  array|map with attribute (1 assertion(s))                                     [PASS]
  array|map with attribute default
  array|map with attribute default (1 assertion(s))                             [PASS]
  array|map without attribute default
  array|map without attribute default (1 assertion(s))                          [PASS]
  array|map with numeric attribute
  array|map with numeric attribute (1 assertion(s))                             [PASS]
  array|map with numeric-like attribute
  array|map with numeric-like attribute (1 assertion(s))                        [PASS]
  array|map with negative attribute
  array|map with negative attribute (1 assertion(s))                            [PASS]
  array|map with filter
  array|map with filter (1 assertion(s))                                        [PASS]
  array|sum
  array|sum (1 assertion(s))                                                    [PASS]
  array|min
  array|min (1 assertion(s))                                                    [PASS]
  array|max
  array|max (1 assertion(s))                                                    [PASS]
  array|min attribute
  array|min attribute (1 assertion(s))                                          [PASS]
  array|max attribute
  array|max attribute (1 assertion(s))                                          [PASS]
  array|map with filter int materialized
  array|map with filter int materialized (1 assertion(s))                       [PASS]
  array|map with filter upper for schema union type
  array|map with filter upper for schema union type (1 assertion(s))            [PASS]
  array|map rejects unsupported filter attribute
  array|map rejects unsupported filter attribute (1 assertion(s))               [PASS]
  array|map rejects unknown keyword on undefined item
  array|map rejects unknown keyword on undefined item (1 assertion(s))          [PASS]
  array|map attribute then filter upper
  array|map attribute then filter upper (1 assertion(s))                        [PASS]
  array|map with filter arguments
  array|map with filter arguments (1 assertion(s))                              [PASS]
  array|map with filter keyword arguments
  array|map with filter keyword arguments (1 assertion(s))                      [PASS]
  array|map with count alias
  array|map with count alias (1 assertion(s))                                   [PASS]
  array|map with join keyword arguments
  array|map with join keyword arguments (1 assertion(s))                        [PASS]
  join rejects unknown keyword on ['a', 'b']
  join rejects unknown keyword on ['a', 'b'] (1 assertion(s))                   [PASS]
  join rejects unknown keyword on []
  join rejects unknown keyword on [] (1 assertion(s))                           [PASS]
  join rejects unknown keyword on missing
  join rejects unknown keyword on missing (1 assertion(s))                      [PASS]
  array|map with default alias and arguments
  array|map with default alias and arguments (1 assertion(s))                   [PASS]
  undefined|select
  undefined|select (1 assertion(s))                                             [PASS]
  undefined|selectattr
  undefined|selectattr (1 assertion(s))                                         [PASS]
  undefined|reject
  undefined|reject (1 assertion(s))                                             [PASS]
  undefined|rejectattr
  undefined|rejectattr (1 assertion(s))                                         [PASS]
  undefined|list
  undefined|list (1 assertion(s))                                               [PASS]
  undefined|string
  undefined|string (1 assertion(s))                                             [PASS]
  undefined|first
  undefined|first (1 assertion(s))                                              [PASS]
  undefined|last
  undefined|last (1 assertion(s))                                               [PASS]
  undefined|length
  undefined|length (1 assertion(s))                                             [PASS]
  undefined|join
  undefined|join (1 assertion(s))                                               [PASS]
  undefined|join with keyword arguments
  undefined|join with keyword arguments (1 assertion(s))                        [PASS]
  undefined|sort
  undefined|sort (1 assertion(s))                                               [PASS]
  undefined|reverse
  undefined|reverse (1 assertion(s))                                            [PASS]
  undefined|map
  undefined|map (1 assertion(s))                                                [PASS]
  undefined|min
  undefined|min (1 assertion(s))                                                [PASS]
  undefined|max
  undefined|max (1 assertion(s))                                                [PASS]
  undefined|unique
  undefined|unique (1 assertion(s))                                             [PASS]
  undefined|sum
  undefined|sum (1 assertion(s))                                                [PASS]
array methods (68 assertion(s))                                                 [PASS]
object methods
  object.get() existing key
  object.get() existing key (1 assertion(s))                                    [PASS]
  object.get() missing key
  object.get() missing key (1 assertion(s))                                     [PASS]
  object.get() missing key with default
  object.get() missing key with default (1 assertion(s))                        [PASS]
  object.items()
  object.items() (1 assertion(s))                                               [PASS]
  object.keys()
  object.keys() (1 assertion(s))                                                [PASS]
  object | list
  object | list (1 assertion(s))                                                [PASS]
  object.values()
  object.values() (1 assertion(s))                                              [PASS]
  dictsort ascending by key
  dictsort ascending by key (1 assertion(s))                                    [PASS]
  dictsort descending by key
  dictsort descending by key (1 assertion(s))                                   [PASS]
  dictsort by value
  dictsort by value (1 assertion(s))                                            [PASS]
  dictsort case sensitive
  dictsort case sensitive (1 assertion(s))                                      [PASS]
  object|tojson
  object|tojson (1 assertion(s))                                                [PASS]
  nested object|tojson
  nested object|tojson (1 assertion(s))                                         [PASS]
  array in object|tojson
  array in object|tojson (1 assertion(s))                                       [PASS]
  object attribute and key access
  object attribute and key access (1 assertion(s))                              [PASS]
  env should not have object methods
  env should not have object methods (1 assertion(s))                           [PASS]
  expression as object key
  expression as object key (1 assertion(s))                                     [PASS]
  numeric as object key (template: Seed-OSS)
  numeric as object key (template: Seed-OSS) (1 assertion(s))                   [PASS]
  undefined|items
  undefined|items (1 assertion(s))                                              [PASS]
  dict from dict
  dict from dict (1 assertion(s))                                               [PASS]
  dict from kwargs
  dict from kwargs (1 assertion(s))                                             [PASS]
  dict from tuples
  dict from tuples (1 assertion(s))                                             [PASS]
  dict from tuples and kwargs
  dict from tuples and kwargs (1 assertion(s))                                  [PASS]
  dict from dict and unpacked kwargs
  dict from dict and unpacked kwargs (1 assertion(s))                           [PASS]
object methods (24 assertion(s))                                                [PASS]
tts norm patterns
  not available without tts norm builtins
  not available without tts norm builtins (1 assertion(s))                      [PASS]
  tts_norm_scan splits text into matched and unmatched segments
  tts_norm_scan splits text into matched and unmatched segments (1 assertion(s)) [PASS]
  tts_norm_scan groups, optional group that did not match is empty
  tts_norm_scan groups, optional group that did not match is empty (1 assertion(s)) [PASS]
  tts_norm_scan rules as dict, the first rule that matches wins
  tts_norm_scan rules as dict, the first rule that matches wins (1 assertion(s)) [PASS]
  ordered alternation commits to the first branch that matches
  ordered alternation commits to the first branch that matches (1 assertion(s)) [PASS]
  quantifiers are possessive
  quantifiers are possessive (1 assertion(s))                                   [PASS]
  quantifier ranges
  quantifier ranges (1 assertion(s))                                            [PASS]
  lookbehind: a minus sign is not part of a word
  lookbehind: a minus sign is not part of a word (1 assertion(s))               [PASS]
  lookahead: clock time not followed by a digit
  lookahead: clock time not followed by a digit (1 assertion(s))                [PASS]
  tts_norm_sub references: group, whole match and literal percent
  tts_norm_sub references: group, whole match and literal percent (1 assertion(s)) [PASS]
  split letters and digits, non-ASCII letters included
  split letters and digits, non-ASCII letters included (1 assertion(s))         [PASS]
  case-insensitive pattern and word boundary
  case-insensitive pattern and word boundary (1 assertion(s))                   [PASS]
  sets with multi-byte codepoints, negated sets with classes
  sets with multi-byte codepoints, negated sets with classes (1 assertion(s))   [PASS]
  remove spaces between Han characters
  remove spaces between Han characters (1 assertion(s))                         [PASS]
  mini text normalizer
  mini text normalizer (1 assertion(s))                                         [PASS]
  error: unclosed group
  error: unclosed group (1 assertion(s))                                        [PASS]
  error: unbalanced parenthesis
  error: unbalanced parenthesis (1 assertion(s))                                [PASS]
  error: nothing to repeat
  error: nothing to repeat (1 assertion(s))                                     [PASS]
  error: multiple quantifiers
  error: multiple quantifiers (1 assertion(s))                                  [PASS]
  error: bad quantifier range
  error: bad quantifier range (1 assertion(s))                                  [PASS]
  error: repeated assertion
  error: repeated assertion (1 assertion(s))                                    [PASS]
  error: unknown class
  error: unknown class (1 assertion(s))                                         [PASS]
  error: unescaped bracket
  error: unescaped bracket (1 assertion(s))                                     [PASS]
  error: no named groups
  error: no named groups (1 assertion(s))                                       [PASS]
  error: wide lookbehind
  error: wide lookbehind (1 assertion(s))                                       [PASS]
  error: missing group in replacement
  error: missing group in replacement (1 assertion(s))                          [PASS]
  error: bad rules
  error: bad rules (1 assertion(s))                                             [PASS]
tts norm patterns (27 assertion(s))                                             [PASS]
tts dict
  tts_dict is defined for task templates
  tts_dict is defined for task templates (1 assertion(s))                       [PASS]
  tts_dict returns the decoded JSON value
  tts_dict returns the decoded JSON value (1 assertion(s))                      [PASS]
  tts_dict returns none for a missing key
  tts_dict returns none for a missing key (1 assertion(s))                      [PASS]
  tts_dict first, last, empty and non-ASCII keys
  tts_dict first, last, empty and non-ASCII keys (1 assertion(s))               [PASS]
  tts_dict null value is none, like a missing key
  tts_dict null value is none, like a missing key (1 assertion(s))              [PASS]
  tts_dict number outside the int64 range
  tts_dict number outside the int64 range (1 assertion(s))                      [PASS]
  tts_dict selects the dictionary by name
  tts_dict selects the dictionary by name (1 assertion(s))                      [PASS]
  tts_dict perceptron-style score
  tts_dict perceptron-style score (1 assertion(s))                              [PASS]
  error: unknown dictionary
  error: unknown dictionary (1 assertion(s))                                    [PASS]
  error: key must be a string
  error: key must be a string (1 assertion(s))                                  [PASS]
  error: missing argument
  error: missing argument (1 assertion(s))                                      [PASS]
  error: value is not JSON
  error: value is not JSON (1 assertion(s))                                     [PASS]
  error: value nested too deep
  error: value nested too deep (1 assertion(s))                                 [PASS]
  a key without a value is an error
  a key without a value is an error (2 assertion(s))                            [PASS]
  every key of a large dictionary is found
  every key of a large dictionary is found (1 assertion(s))                     [PASS]
  random keys in any order
  random keys in any order (1 assertion(s))                                     [PASS]
tts dict (17 assertion(s))                                                      [PASS]
tts template zonos3
ASSERTION FAILED : template file is readable: /home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/../models/templates/Zyphra-ZONOS3-Mini-tts.jinja
tts template zonos3 (1 of 1 assertion(s) failed)                                [FAIL]
tts template music3
ASSERTION FAILED : template file is readable: /home/abuild/rpmbuild/BUILD/llama-cpp-rocm-1.2.0-build/llama.cpp-1.2.0/tests/../models/templates/MiniMaxAI-MiniMax-Music3-tts.jinja
tts template music3 (1 of 1 assertion(s) failed)                                [FAIL]
shared render
  shared AST with stats and input marking
  shared AST with stats and input marking (8 assertion(s))                      [PASS]
shared render (8 assertion(s))                                                  [PASS]
hasher
  state unchanged with empty input
  state unchanged with empty input (1 assertion(s))                             [PASS]
  different inputs produce different hashes
  different inputs produce different hashes (1 assertion(s))                    [PASS]
  same inputs produce same hashes
  same inputs produce same hashes (1 assertion(s))                              [PASS]
  property: update(a ~ b) == update(a).update(b)
  property: update(a ~ b) == update(a).update(b) (8 assertion(s))               [PASS]
  property: update(a ~ b) == update(a).update(b) with more update passes
  property: update(a ~ b) == update(a).update(b) with more update passes (1 assertion(s)) [PASS]
  property: non associativity of update
  property: non associativity of update (8 assertion(s))                        [PASS]
  property: different lengths produce different hashes (padding block size)
  property: different lengths produce different hashes (padding block size) (16 assertion(s)) [PASS]
hasher (36 assertion(s))                                                        [PASS]
stats
  stats
  stats (10 assertion(s))                                                       [PASS]
stats (10 assertion(s))                                                         [PASS]
caps
  string content
  string content (2 assertion(s))                                               [PASS]
  typed content, raises on string
  typed content, raises on string (2 assertion(s))                              [PASS]
  typed content, silently drops string
  typed content, silently drops string (2 assertion(s))                         [PASS]
  string and typed content, behind a truthiness check
  string and typed content, behind a truthiness check (2 assertion(s))          [PASS]
caps (8 assertion(s))                                                           [PASS]
string parts
  comparison across part boundaries
  comparison across part boundaries (6 assertion(s))                            [PASS]
  merge joins only the neighbours with the same type
  merge joins only the neighbours with the same type (4 assertion(s))           [PASS]
  join keeps the marking of each item, like ~
  join keeps the marking of each item, like ~ (8 assertion(s))                  [PASS]
  split and rsplit mark every item as input
  split and rsplit mark every item as input (4 assertion(s))                    [PASS]
  tojson keeps the input marking
  tojson keeps the input marking (17 assertion(s))                              [PASS]
  join keeps the bits of each part, tojson keeps the bits common to every string
  join keeps the bits of each part, tojson keeps the bits common to every string (8 assertion(s)) [PASS]
  custom mark bitfield
  custom mark bitfield (9 assertion(s))                                         [PASS]
  value_mark_input
  value_mark_input (5 assertion(s))                                             [PASS]
string parts (61 assertion(s))                                                  [PASS]
fuzzing
  out of bound array access
  out of bound array access (100 assertion(s))                                  [PASS]
  non-existing variables
  non-existing variables (100 assertion(s))                                     [PASS]
  non-existing nested attributes
  non-existing nested attributes (100 assertion(s))                             [PASS]
  invalid filter arguments
  invalid filter arguments (100 assertion(s))                                   [PASS]
  chained filters on various types
  chained filters on various types (100 assertion(s))                           [PASS]
  invalid builtin calls
  invalid builtin calls (100 assertion(s))                                      [PASS]
  macro edge cases
  macro edge cases (13 assertion(s))                                            [PASS]
  empty and none operations
  empty and none operations (9 assertion(s))                                    [PASS]
  arithmetic edge cases
  arithmetic edge cases (7 assertion(s))                                        [PASS]
  deeply nested structures
  deeply nested structures (20 assertion(s))                                    [PASS]
  special characters in strings
  special characters in strings (6 assertion(s))                                [PASS]
  random template generation
  random template generation (100 assertion(s))                                 [PASS]
  malformed templates (should error, not crash)
  malformed templates (should error, not crash) (166 assertion(s))              [PASS]
  type coercion edge cases
  type coercion edge cases (100 assertion(s))                                   [PASS]
  fuzz builtin functions
  fuzz builtin functions (100 assertion(s))                                     [PASS]
  tojson ensure_ascii=true with invalid utf-8
  tojson ensure_ascii=true with invalid utf-8 (1 assertion(s))                  [PASS]
fuzzing (1122 assertion(s))                                                     [PASS]

tests      : 571
assertions : 1751
failures   : 2
exceptions : 0
skipped    : 6
```

</details>

Two TTS cases try to open the ZONOS3 and Music3 templates under the build directory.

| Case | Result |
|---|---|
| `trim_blocks removes newline after tag (1 assertion(s))` | PASS |
| `lstrip_blocks removes leading whitespace (1 assertion(s))` | PASS |
| `for loop with trim_blocks (1 assertion(s))` | PASS |
| `explicit strip both (1 assertion(s))` | PASS |
| `expression whitespace control (1 assertion(s))` | PASS |
| `inline block no newline (1 assertion(s))` | PASS |
| `whitespace control (6 assertion(s))` | PASS |
| `if true (1 assertion(s))` | PASS |
| `if false (1 assertion(s))` | PASS |
| `if else (1 assertion(s))` | PASS |
| `if elif else (1 assertion(s))` | PASS |
| `nested if (1 assertion(s))` | PASS |
| `comparison operators (1 assertion(s))` | PASS |
| `chained comparison (1 assertion(s))` | PASS |
| `chained comparison short circuit (1 assertion(s))` | PASS |
| `object comparison (1 assertion(s))` | PASS |
| `array comparison (1 assertion(s))` | PASS |
| `logical and (1 assertion(s))` | PASS |
| `logical or (1 assertion(s))` | PASS |
| `logical not (1 assertion(s))` | PASS |
| `in operator (element in array) (1 assertion(s))` | PASS |
| `in operator (substring) (1 assertion(s))` | PASS |
| `in operator (object key) (1 assertion(s))` | PASS |
| `is defined (1 assertion(s))` | PASS |
| `is not defined (1 assertion(s))` | PASS |
| `is undefined falsy (1 assertion(s))` | PASS |
| `is undefined attribute falsy (1 assertion(s))` | PASS |
| `is undefined key falsy (1 assertion(s))` | PASS |
| `is empty array falsy (1 assertion(s))` | PASS |
| `is empty object falsy (1 assertion(s))` | PASS |
| `is empty string falsy (1 assertion(s))` | PASS |
| `is 0 falsy (1 assertion(s))` | PASS |
| `is 0.0 falsy (1 assertion(s))` | PASS |
| `is non-empty array truthy (1 assertion(s))` | PASS |
| `is non-empty object truthy (1 assertion(s))` | PASS |
| `is non-empty string truthy (1 assertion(s))` | PASS |
| `is 1 truthy (1 assertion(s))` | PASS |
| `is 1.0 truthy (1 assertion(s))` | PASS |
| `function is truthy (1 assertion(s))` | PASS |
| `subscript on a function is undefined (1 assertion(s))` | PASS |
| `conditionals (33 assertion(s))` | PASS |
| `simple for (1 assertion(s))` | PASS |
| `loop.index (1 assertion(s))` | PASS |
| `loop.index0 (1 assertion(s))` | PASS |
| `loop.first and loop.last (1 assertion(s))` | PASS |
| `loop.length (1 assertion(s))` | PASS |
| `for over string (1 assertion(s))` | PASS |
| `for over string with loop metadata (1 assertion(s))` | PASS |
| `for over empty string (1 assertion(s))` | PASS |
| `for over multipart string (1 assertion(s))` | PASS |
| `for over string: loop.length and loop.last (1 assertion(s))` | PASS |
| `for over string: loop.first and revindex (1 assertion(s))` | PASS |
| `for over multibyte string iterates bytes (1 assertion(s))` | PASS |
| `for over string: nested loops (1 assertion(s))` | PASS |
| `for over string with filter recomputes length (1 assertion(s))` | PASS |
| `for over dict items (1 assertion(s))` | PASS |
| `for else empty (1 assertion(s))` | PASS |
| `for undefined empty (1 assertion(s))` | PASS |
| `nested for (1 assertion(s))` | PASS |
| `loop assignments do not persist between iterations (1 assertion(s))` | PASS |
| `loop assignments shadow outer variables (1 assertion(s))` | PASS |
| `nested loop assignments do not persist between iterations (1 assertion(s))` | PASS |
| `reasoning is local to each message (1 assertion(s))` | PASS |
| `for with range (1 assertion(s))` | PASS |
| `loops (23 assertion(s))` | PASS |
| `simple variable (1 assertion(s))` | PASS |
| `none in object (1 assertion(s))` | PASS |
| `none not in object (1 assertion(s))` | PASS |
| `none in array (1 assertion(s))` | PASS |
| `dot notation (1 assertion(s))` | PASS |
| `dot notation (integer property) (1 assertion(s))` | PASS |
| `dot notation (array index) (1 assertion(s))` | PASS |
| `negative float (not dot notation) (1 assertion(s))` | PASS |
| `bracket notation (1 assertion(s))` | PASS |
| `empty computed member defaults to undefined (1 assertion(s))` | PASS |
| `empty computed member is undefined (1 assertion(s))` | PASS |
| `undefined computed member is undefined (1 assertion(s))` | PASS |
| `array access (1 assertion(s))` | PASS |
| `array negative access (1 assertion(s))` | PASS |
| `array index boundaries (1 assertion(s))` | PASS |
| `array bool access (1 assertion(s))` | PASS |
| `array non-index access (1 assertion(s))` | PASS |
| `array slice (1 assertion(s))` | PASS |
| `array slice negative variable (1 assertion(s))` | PASS |
| `array slice negative variable indent (1 assertion(s))` | PASS |
| `unary minus variable (1 assertion(s))` | PASS |
| `unary plus variable (1 assertion(s))` | PASS |
| `unary plus float (1 assertion(s))` | PASS |
| `unary minus then abs filter (1 assertion(s))` | PASS |
| `unary minus then number test (1 assertion(s))` | PASS |
| `array slice step (1 assertion(s))` | PASS |
| `tuple slice (1 assertion(s))` | PASS |
| `multipart string comparison and access (1 assertion(s))` | PASS |
| `string slice negative step (1 assertion(s))` | PASS |
| `string slice negative start and step (1 assertion(s))` | PASS |
| `string index negative (1 assertion(s))` | PASS |
| `string index negative out of range (1 assertion(s))` | PASS |
| `string index negative on multipart string (1 assertion(s))` | PASS |
| `string slice negative start, stop and step (1 assertion(s))` | PASS |
| `arithmetic (1 assertion(s))` | PASS |
| `floor division (1 assertion(s))` | PASS |
| `modulo (1 assertion(s))` | PASS |
| `float modulo (1 assertion(s))` | PASS |
| `string comparison (1 assertion(s))` | PASS |
| `unary minus after keyword (1 assertion(s))` | PASS |
| `unary minus after elif (1 assertion(s))` | PASS |
| `unary and binary sign (1 assertion(s))` | PASS |
| `binary minus after keyword attribute (1 assertion(s))` | PASS |
| `string concat ~ (1 assertion(s))` | PASS |
| `string repetition (1 assertion(s))` | PASS |
| `reversed string repetition (1 assertion(s))` | PASS |
| `ternary (1 assertion(s))` | PASS |
| `nested parentheses (1 assertion(s))` | PASS |
| `too deeply nested parentheses (1 assertion(s))` | PASS |
| `undefined hint: missing object key (attr) (1 assertion(s))` | PASS |
| `undefined hint: missing object key (subscript) (1 assertion(s))` | PASS |
| `undefined hint: unknown array attribute (1 assertion(s))` | PASS |
| `undefined hint: unknown string attribute (1 assertion(s))` | PASS |
| `undefined hint: unknown int attribute (1 assertion(s))` | PASS |
| `expressions (54 assertion(s))` | PASS |
| `simple set (1 assertion(s))` | PASS |
| `set with expression (1 assertion(s))` | PASS |
| `set list (1 assertion(s))` | PASS |
| `set dict (1 assertion(s))` | PASS |
| `set dict with mixed type keys (1 assertion(s))` | PASS |
| `print dict with mixed type keys (1 assertion(s))` | PASS |
| `print array with mixed types (1 assertion(s))` | PASS |
| `object member assignment with mixed key types (1 assertion(s))` | PASS |
| `tuple unpacking (1 assertion(s))` | PASS |
| `set statement (9 assertion(s))` | PASS |
| `upper rejects unknown keyword on 'hello' (1 assertion(s))` | PASS |
| `upper rejects extra positional argument on 'hello' (1 assertion(s))` | PASS |
| `upper rejects unknown keyword on missing (1 assertion(s))` | PASS |
| `upper rejects extra positional argument on missing (1 assertion(s))` | PASS |
| `lower rejects unknown keyword on 'hello' (1 assertion(s))` | PASS |
| `lower rejects extra positional argument on 'hello' (1 assertion(s))` | PASS |
| `lower rejects unknown keyword on missing (1 assertion(s))` | PASS |
| `lower rejects extra positional argument on missing (1 assertion(s))` | PASS |
| `title rejects unknown keyword on 'hello' (1 assertion(s))` | PASS |
| `title rejects extra positional argument on 'hello' (1 assertion(s))` | PASS |
| `title rejects unknown keyword on missing (1 assertion(s))` | PASS |
| `title rejects extra positional argument on missing (1 assertion(s))` | PASS |
| `capitalize rejects unknown keyword on 'hello' (1 assertion(s))` | PASS |
| `capitalize rejects extra positional argument on 'hello' (1 assertion(s))` | PASS |
| `capitalize rejects unknown keyword on missing (1 assertion(s))` | PASS |
| `capitalize rejects extra positional argument on missing (1 assertion(s))` | PASS |
| `string method rejects unknown keyword (1 assertion(s))` | PASS |
| `upper (1 assertion(s))` | PASS |
| `lower (1 assertion(s))` | PASS |
| `upper array (1 assertion(s))` | PASS |
| `upper dict (1 assertion(s))` | PASS |
| `capitalize (1 assertion(s))` | PASS |
| `title (1 assertion(s))` | PASS |
| `trim (1 assertion(s))` | PASS |
| `trim chars (1 assertion(s))` | PASS |
| `trim chars keyword (1 assertion(s))` | PASS |
| `trim rejects unknown keyword on 'hello' (1 assertion(s))` | PASS |
| `trim rejects extra positional argument on 'hello' (1 assertion(s))` | PASS |
| `trim rejects unknown keyword on missing (1 assertion(s))` | PASS |
| `trim rejects extra positional argument on missing (1 assertion(s))` | PASS |
| `trim and strip unicode whitespace (1 assertion(s))` | PASS |
| `trim and strip multibyte custom chars (1 assertion(s))` | PASS |
| `trim and strip with none (1 assertion(s))` | PASS |
| `strip rejects non-string non-none chars (1 assertion(s))` | PASS |
| `length string (1 assertion(s))` | PASS |
| `replace (1 assertion(s))` | PASS |
| `replace count 0 is a no-op (1 assertion(s))` | PASS |
| `replace count 0 with empty old (1 assertion(s))` | PASS |
| `replace count negative replaces all (1 assertion(s))` | PASS |
| `length (count alias) list (1 assertion(s))` | PASS |
| `first (1 assertion(s))` | PASS |
| `last (1 assertion(s))` | PASS |
| `reverse (1 assertion(s))` | PASS |
| `unique (1 assertion(s))` | PASS |
| `unique case sensitive (1 assertion(s))` | PASS |
| `unique case sensitive positional (1 assertion(s))` | PASS |
| `unique with attribute (1 assertion(s))` | PASS |
| `unique with attribute case sensitive (1 assertion(s))` | PASS |
| `unique mixed types (1 assertion(s))` | PASS |
| `unique empty (1 assertion(s))` | PASS |
| `unique length comparison (1 assertion(s))` | PASS |
| `sort (1 assertion(s))` | PASS |
| `sort reverse (1 assertion(s))` | PASS |
| `sort with attribute (1 assertion(s))` | PASS |
| `sort with numeric attribute (1 assertion(s))` | PASS |
| `sort with numeric-like attribute (1 assertion(s))` | PASS |
| `join (1 assertion(s))` | PASS |
| `join default separator (1 assertion(s))` | PASS |
| `abs (1 assertion(s))` | PASS |
| `int from string (1 assertion(s))` | PASS |
| `int from string with default (1 assertion(s))` | PASS |
| `int from string with base (1 assertion(s))` | PASS |
| `int from string beyond 32 bits (1 assertion(s))` | PASS |
| `int from string with trailing garbage (1 assertion(s))` | PASS |
| `int from string with surrounding whitespace and sign (1 assertion(s))` | PASS |
| `int from string with hex base (1 assertion(s))` | PASS |
| `int from float string (1 assertion(s))` | PASS |
| `int from string that is not a number (1 assertion(s))` | PASS |
| `int from string with base 0 and leading zero (1 assertion(s))` | PASS |
| `int from string with base 0 prefixes (1 assertion(s))` | PASS |
| `int from string with sign or space after base prefix (1 assertion(s))` | PASS |
| `int from float string at int64 min (1 assertion(s))` | PASS |
| `int from string with leading unicode whitespace (1 assertion(s))` | PASS |
| `float from string (1 assertion(s))` | PASS |
| `default with value (1 assertion(s))` | PASS |
| `default without value (1 assertion(s))` | PASS |
| `default (d alias) with falsy value (1 assertion(s))` | PASS |
| `tojson ensure_ascii=true (1 assertion(s))` | PASS |
| `tojson ensure_ascii=true nested object (1 assertion(s))` | PASS |
| `tojson ensure_ascii=true indent=2 (1 assertion(s))` | PASS |
| `tojson ensure_ascii=true preserves existing escapes (1 assertion(s))` | PASS |
| `tojson sort_keys=true (1 assertion(s))` | PASS |
| `tojson sort_keys=true nested with separators (1 assertion(s))` | PASS |
| `tojson (1 assertion(s))` | PASS |
| `tojson indent=4 (1 assertion(s))` | PASS |
| `tojson separators=(',',':') (1 assertion(s))` | PASS |
| `tojson separators=(',',': ') indent=2 (1 assertion(s))` | PASS |
| `indent (1 assertion(s))` | PASS |
| `indent first only (1 assertion(s))` | PASS |
| `indent blank lines and first line (1 assertion(s))` | PASS |
| `indent with default width (1 assertion(s))` | PASS |
| `indent with no newline (1 assertion(s))` | PASS |
| `indent with trailing newline (1 assertion(s))` | PASS |
| `indent with leading newline (1 assertion(s))` | PASS |
| `indent with leading blank lines (1 assertion(s))` | PASS |
| `indent blank with leading blank lines (1 assertion(s))` | PASS |
| `indent first with leading newline (1 assertion(s))` | PASS |
| `indent first and blank with leading blank lines (1 assertion(s))` | PASS |
| `indent with only newlines (1 assertion(s))` | PASS |
| `indent blank with only newlines (1 assertion(s))` | PASS |
| `indent first with only newlines (1 assertion(s))` | PASS |
| `indent with string (1 assertion(s))` | PASS |
| `chained filters (1 assertion(s))` | PASS |
| `int filter on integer is identity (1 assertion(s))` | PASS |
| `none to string (1 assertion(s))` | PASS |
| `tojson of a list that contains itself (1 assertion(s))` | PASS |
| `filters (106 assertion(s))` | PASS |
| `integer (1 assertion(s))` | PASS |
| `float (1 assertion(s))` | PASS |
| `string (1 assertion(s))` | PASS |
| `boolean true (1 assertion(s))` | PASS |
| `boolean false (1 assertion(s))` | PASS |
| `none (1 assertion(s))` | PASS |
| `list literal (1 assertion(s))` | PASS |
| `tuple literals and trailing commas (1 assertion(s))` | PASS |
| `single-element tuple set and unpack (1 assertion(s))` | PASS |
| `invalid lone comma tuple (1 assertion(s))` | PASS |
| `invalid double comma tuple (1 assertion(s))` | PASS |
| `empty expression block (1 assertion(s))` | PASS |
| `dict literal (1 assertion(s))` | PASS |
| <code>integer&#124;abs (1 assertion(s))</code> | PASS |
| <code>integer&#124;float (1 assertion(s))</code> | PASS |
| <code>integer&#124;tojson (1 assertion(s))</code> | PASS |
| <code>float&#124;abs (1 assertion(s))</code> | PASS |
| <code>float&#124;int (1 assertion(s))</code> | PASS |
| <code>float&#124;tojson (1 assertion(s))</code> | PASS |
| `tojson floats (1 assertion(s))` | PASS |
| `tojson floats, exponent (1 assertion(s))` | PASS |
| `tojson floats, nested with indent=2 (1 assertion(s))` | PASS |
| <code>float&#124;string (1 assertion(s))</code> | PASS |
| `float output (1 assertion(s))` | PASS |
| `nan and inf (1 assertion(s))` | PASS |
| <code>string&#124;tojson (1 assertion(s))</code> | PASS |
| <code>boolean&#124;int (1 assertion(s))</code> | PASS |
| <code>boolean&#124;float (1 assertion(s))</code> | PASS |
| <code>boolean&#124;tojson (1 assertion(s))</code> | PASS |
| `literals (29 assertion(s))` | PASS |
| `remove NUL from message content (1 assertion(s))` | PASS |
| `non-ASCII hex escape produces UTF-8 (1 assertion(s))` | PASS |
| `consume exactly two hex digits (1 assertion(s))` | PASS |
| `escaped backslashes remain literal (1 assertion(s))` | PASS |
| `reject "{{ '\\x' }}" (1 assertion(s))` | PASS |
| `reject "{{ '\\x0' }}" (1 assertion(s))` | PASS |
| `reject "{{ '\\xG1' }}" (1 assertion(s))` | PASS |
| `reject "{{ '\\x1G' }}" (1 assertion(s))` | PASS |
| `reject "{{ '\\x" (1 assertion(s))` | PASS |
| `reject "{{ '\\x0" (1 assertion(s))` | PASS |
| `hexadecimal escapes (10 assertion(s))` | PASS |
| `inline comment (1 assertion(s))` | PASS |
| `comment ignores code (1 assertion(s))` | PASS |
| `comments (2 assertion(s))` | PASS |
| `simple macro (1 assertion(s))` | PASS |
| `macro default arg (1 assertion(s))` | PASS |
| `macro kwargs input (1 assertion(s))` | PASS |
| `macro with multiple args (1 assertion(s))` | PASS |
| `macro with kwarg out-of-order input (1 assertion(s))` | PASS |
| `macro with unpacked args (1 assertion(s))` | PASS |
| `filter with unpacked args (1 assertion(s))` | PASS |
| `caller saved and called after its scope ended (1 assertion(s))` | PASS |
| `macro with caller (1 assertion(s))` | PASS |
| `macro recursion (1 assertion(s))` | PASS |
| `endless macro recursion (1 assertion(s))` | PASS |
| `macros (11 assertion(s))` | PASS |
| `namespace counter (1 assertion(s))` | PASS |
| `namespace attribute named like a dict method (1 assertion(s))` | PASS |
| `dict keeps its methods (1 assertion(s))` | PASS |
| `namespace (3 assertion(s))` | PASS |
| `is odd (1 assertion(s))` | PASS |
| `is even (1 assertion(s))` | PASS |
| `is false (1 assertion(s))` | PASS |
| `is true (1 assertion(s))` | PASS |
| `string is false (1 assertion(s))` | PASS |
| `is divisibleby (1 assertion(s))` | PASS |
| `is divisibleby -1 with INT64_MIN (1 assertion(s))` | PASS |
| `is divisibleby zero (1 assertion(s))` | PASS |
| `is eq (1 assertion(s))` | PASS |
| `is not equalto (1 assertion(s))` | PASS |
| `is ge (1 assertion(s))` | PASS |
| `is gt (1 assertion(s))` | PASS |
| `is greaterthan (1 assertion(s))` | PASS |
| `is lt (1 assertion(s))` | PASS |
| `is lessthan (1 assertion(s))` | PASS |
| `is ne (1 assertion(s))` | PASS |
| `is eq on none (1 assertion(s))` | PASS |
| `is ne on none (1 assertion(s))` | PASS |
| `is ne on undefined (1 assertion(s))` | PASS |
| `is eq on array (1 assertion(s))` | PASS |
| `is ne on array (1 assertion(s))` | PASS |
| `is eq on object (1 assertion(s))` | PASS |
| `is ne on object (1 assertion(s))` | PASS |
| `is ne matches is not eq (1 assertion(s))` | PASS |
| `is ne on boolean (1 assertion(s))` | PASS |
| `is lt and gt (1 assertion(s))` | PASS |
| `is lower (1 assertion(s))` | PASS |
| `is upper (1 assertion(s))` | PASS |
| `is sameas boolean (1 assertion(s))` | PASS |
| `is sameas integer (1 assertion(s))` | PASS |
| `is sameas object (1 assertion(s))` | PASS |
| `is sameas ref object (1 assertion(s))` | PASS |
| `is sameas undefined (1 assertion(s))` | PASS |
| `is boolean (1 assertion(s))` | PASS |
| `is callable (1 assertion(s))` | PASS |
| `is escaped (NotImplemented: escaped test not implemented)` | SKIP |
| `is filter (NotImplemented: filter test not implemented)` | SKIP |
| `is float (1 assertion(s))` | PASS |
| `is integer (1 assertion(s))` | PASS |
| `is integer or float (1 assertion(s))` | PASS |
| `is sequence (1 assertion(s))` | PASS |
| `is test (1 assertion(s))` | PASS |
| `is undefined (1 assertion(s))` | PASS |
| `is none (1 assertion(s))` | PASS |
| `is string (1 assertion(s))` | PASS |
| `is number (1 assertion(s))` | PASS |
| `is iterable (1 assertion(s))` | PASS |
| `is mapping (1 assertion(s))` | PASS |
| `undefined is sequence (1 assertion(s))` | PASS |
| `undefined is iterable (1 assertion(s))` | PASS |
| `is in (array, true) (1 assertion(s))` | PASS |
| `is in (array, false) (1 assertion(s))` | PASS |
| `is in (string) (1 assertion(s))` | PASS |
| `is in (object keys) (1 assertion(s))` | PASS |
| `reject with in test (1 assertion(s))` | PASS |
| `select with in test (1 assertion(s))` | PASS |
| `tests (54 assertion(s))` | PASS |
| `string.upper() (1 assertion(s))` | PASS |
| `string.lower() (1 assertion(s))` | PASS |
| `string.strip() (1 assertion(s))` | PASS |
| `string.lstrip() (1 assertion(s))` | PASS |
| `string.rstrip() (1 assertion(s))` | PASS |
| `string.title() (1 assertion(s))` | PASS |
| `string.capitalize() (1 assertion(s))` | PASS |
| `string.startswith() true (1 assertion(s))` | PASS |
| `string.startswith() false (1 assertion(s))` | PASS |
| `string.endswith() true (1 assertion(s))` | PASS |
| `string.endswith() false (1 assertion(s))` | PASS |
| `string.split() with sep (1 assertion(s))` | PASS |
| `string.split() with maxsplit (1 assertion(s))` | PASS |
| `string.rsplit() with sep (1 assertion(s))` | PASS |
| `string.rsplit() with maxsplit (1 assertion(s))` | PASS |
| `string.replace() basic (1 assertion(s))` | PASS |
| `string.replace() empty (1 assertion(s))` | PASS |
| `string.replace() with count (NotImplemented: String replace with count argument not implemented)` | SKIP |
| `string.replace() count 0 is a no-op (1 assertion(s))` | PASS |
| `string.format() auto numbering (1 assertion(s))` | PASS |
| `string.format() manual numbering (NotImplemented: format() only supports simple '{}' placeholders)` | SKIP |
| `string.format() named fields (NotImplemented: format() only supports simple '{}' placeholders)` | SKIP |
| `string.format() escaped braces (NotImplemented: format() only supports simple '{}' placeholders)` | SKIP |
| `string.format() no fields (1 assertion(s))` | PASS |
| <code>undefined&#124;capitalize (1 assertion(s))</code> | PASS |
| <code>undefined&#124;title (1 assertion(s))</code> | PASS |
| <code>undefined&#124;truncate (1 assertion(s))</code> | PASS |
| <code>undefined&#124;upper (1 assertion(s))</code> | PASS |
| <code>undefined&#124;lower (1 assertion(s))</code> | PASS |
| <code>undefined&#124;replace (1 assertion(s))</code> | PASS |
| <code>undefined&#124;trim (1 assertion(s))</code> | PASS |
| <code>undefined&#124;wordcount (1 assertion(s))</code> | PASS |
| `string methods (28 assertion(s))` | PASS |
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
| `array.pop() last (1 assertion(s))` | PASS |
| `array.pop() with index (1 assertion(s))` | PASS |
| `array.append() (1 assertion(s))` | PASS |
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
| `join rejects unknown keyword on ['a', 'b'] (1 assertion(s))` | PASS |
| `join rejects unknown keyword on [] (1 assertion(s))` | PASS |
| `join rejects unknown keyword on missing (1 assertion(s))` | PASS |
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
| `array methods (68 assertion(s))` | PASS |
| `object.get() existing key (1 assertion(s))` | PASS |
| `object.get() missing key (1 assertion(s))` | PASS |
| `object.get() missing key with default (1 assertion(s))` | PASS |
| `object.items() (1 assertion(s))` | PASS |
| `object.keys() (1 assertion(s))` | PASS |
| <code>object &#124; list (1 assertion(s))</code> | PASS |
| `object.values() (1 assertion(s))` | PASS |
| `dictsort ascending by key (1 assertion(s))` | PASS |
| `dictsort descending by key (1 assertion(s))` | PASS |
| `dictsort by value (1 assertion(s))` | PASS |
| `dictsort case sensitive (1 assertion(s))` | PASS |
| <code>object&#124;tojson (1 assertion(s))</code> | PASS |
| <code>nested object&#124;tojson (1 assertion(s))</code> | PASS |
| <code>array in object&#124;tojson (1 assertion(s))</code> | PASS |
| `object attribute and key access (1 assertion(s))` | PASS |
| `env should not have object methods (1 assertion(s))` | PASS |
| `expression as object key (1 assertion(s))` | PASS |
| `numeric as object key (template: Seed-OSS) (1 assertion(s))` | PASS |
| <code>undefined&#124;items (1 assertion(s))</code> | PASS |
| `dict from dict (1 assertion(s))` | PASS |
| `dict from kwargs (1 assertion(s))` | PASS |
| `dict from tuples (1 assertion(s))` | PASS |
| `dict from tuples and kwargs (1 assertion(s))` | PASS |
| `dict from dict and unpacked kwargs (1 assertion(s))` | PASS |
| `object methods (24 assertion(s))` | PASS |
| `not available without tts norm builtins (1 assertion(s))` | PASS |
| `tts_norm_scan splits text into matched and unmatched segments (1 assertion(s))` | PASS |
| `tts_norm_scan groups, optional group that did not match is empty (1 assertion(s))` | PASS |
| `tts_norm_scan rules as dict, the first rule that matches wins (1 assertion(s))` | PASS |
| `ordered alternation commits to the first branch that matches (1 assertion(s))` | PASS |
| `quantifiers are possessive (1 assertion(s))` | PASS |
| `quantifier ranges (1 assertion(s))` | PASS |
| `lookbehind: a minus sign is not part of a word (1 assertion(s))` | PASS |
| `lookahead: clock time not followed by a digit (1 assertion(s))` | PASS |
| `tts_norm_sub references: group, whole match and literal percent (1 assertion(s))` | PASS |
| `split letters and digits, non-ASCII letters included (1 assertion(s))` | PASS |
| `case-insensitive pattern and word boundary (1 assertion(s))` | PASS |
| `sets with multi-byte codepoints, negated sets with classes (1 assertion(s))` | PASS |
| `remove spaces between Han characters (1 assertion(s))` | PASS |
| `mini text normalizer (1 assertion(s))` | PASS |
| `error: unclosed group (1 assertion(s))` | PASS |
| `error: unbalanced parenthesis (1 assertion(s))` | PASS |
| `error: nothing to repeat (1 assertion(s))` | PASS |
| `error: multiple quantifiers (1 assertion(s))` | PASS |
| `error: bad quantifier range (1 assertion(s))` | PASS |
| `error: repeated assertion (1 assertion(s))` | PASS |
| `error: unknown class (1 assertion(s))` | PASS |
| `error: unescaped bracket (1 assertion(s))` | PASS |
| `error: no named groups (1 assertion(s))` | PASS |
| `error: wide lookbehind (1 assertion(s))` | PASS |
| `error: missing group in replacement (1 assertion(s))` | PASS |
| `error: bad rules (1 assertion(s))` | PASS |
| `tts norm patterns (27 assertion(s))` | PASS |
| `tts_dict is defined for task templates (1 assertion(s))` | PASS |
| `tts_dict returns the decoded JSON value (1 assertion(s))` | PASS |
| `tts_dict returns none for a missing key (1 assertion(s))` | PASS |
| `tts_dict first, last, empty and non-ASCII keys (1 assertion(s))` | PASS |
| `tts_dict null value is none, like a missing key (1 assertion(s))` | PASS |
| `tts_dict number outside the int64 range (1 assertion(s))` | PASS |
| `tts_dict selects the dictionary by name (1 assertion(s))` | PASS |
| `tts_dict perceptron-style score (1 assertion(s))` | PASS |
| `error: unknown dictionary (1 assertion(s))` | PASS |
| `error: key must be a string (1 assertion(s))` | PASS |
| `error: missing argument (1 assertion(s))` | PASS |
| `error: value is not JSON (1 assertion(s))` | PASS |
| `error: value nested too deep (1 assertion(s))` | PASS |
| `a key without a value is an error (2 assertion(s))` | PASS |
| `every key of a large dictionary is found (1 assertion(s))` | PASS |
| `random keys in any order (1 assertion(s))` | PASS |
| `tts dict (17 assertion(s))` | PASS |
| `tts template zonos3 (1 of 1 assertion(s) failed)` | FAIL |
| `tts template music3 (1 of 1 assertion(s) failed)` | FAIL |
| `shared AST with stats and input marking (8 assertion(s))` | PASS |
| `shared render (8 assertion(s))` | PASS |
| `state unchanged with empty input (1 assertion(s))` | PASS |
| `different inputs produce different hashes (1 assertion(s))` | PASS |
| `same inputs produce same hashes (1 assertion(s))` | PASS |
| `property: update(a ~ b) == update(a).update(b) (8 assertion(s))` | PASS |
| `property: update(a ~ b) == update(a).update(b) with more update passes (1 assertion(s))` | PASS |
| `property: non associativity of update (8 assertion(s))` | PASS |
| `property: different lengths produce different hashes (padding block size) (16 assertion(s))` | PASS |
| `hasher (36 assertion(s))` | PASS |
| `stats (10 assertion(s))` | PASS |
| `stats (10 assertion(s))` | PASS |
| `string content (2 assertion(s))` | PASS |
| `typed content, raises on string (2 assertion(s))` | PASS |
| `typed content, silently drops string (2 assertion(s))` | PASS |
| `string and typed content, behind a truthiness check (2 assertion(s))` | PASS |
| `caps (8 assertion(s))` | PASS |
| `comparison across part boundaries (6 assertion(s))` | PASS |
| `merge joins only the neighbours with the same type (4 assertion(s))` | PASS |
| `join keeps the marking of each item, like ~ (8 assertion(s))` | PASS |
| `split and rsplit mark every item as input (4 assertion(s))` | PASS |
| `tojson keeps the input marking (17 assertion(s))` | PASS |
| `join keeps the bits of each part, tojson keeps the bits common to every string (8 assertion(s))` | PASS |
| `custom mark bitfield (9 assertion(s))` | PASS |
| `value_mark_input (5 assertion(s))` | PASS |
| `string parts (61 assertion(s))` | PASS |
| `out of bound array access (100 assertion(s))` | PASS |
| `non-existing variables (100 assertion(s))` | PASS |
| `non-existing nested attributes (100 assertion(s))` | PASS |
| `invalid filter arguments (100 assertion(s))` | PASS |
| `chained filters on various types (100 assertion(s))` | PASS |
| `invalid builtin calls (100 assertion(s))` | PASS |
| `macro edge cases (13 assertion(s))` | PASS |
| `empty and none operations (9 assertion(s))` | PASS |
| `arithmetic edge cases (7 assertion(s))` | PASS |
| `deeply nested structures (20 assertion(s))` | PASS |
| `special characters in strings (6 assertion(s))` | PASS |
| `random template generation (100 assertion(s))` | PASS |
| `malformed templates (should error, not crash) (166 assertion(s))` | PASS |
| `type coercion edge cases (100 assertion(s))` | PASS |
| `fuzz builtin functions (100 assertion(s))` | PASS |
| `tojson ensure_ascii=true with invalid utf-8 (1 assertion(s))` | PASS |
| `fuzzing (1122 assertion(s))` | PASS |
