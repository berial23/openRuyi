# json-glib · riscv64 · Record some test commands, actual outputs and results

`build-tests` · With `-Dtests=true`, `%check` runs 14 JSON-GLib tests and 3 JSON conformance tests.

| Arch | `%bcond tests` | `%check` targets | Added | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | 0 | 0 | 0 |
| x86_64 | 1 (on) | 17 | 17 | 17 | 0 | 0 |
| riscv64 | 0 (off) | 0 | – | 0 | 0 | 0 |
| riscv64 | 1 (on) | 17 | 17 | 17 | 0 | 0 |

<details>
<summary>Commands and results of build-tests</summary>

```text
Tests OFF
+ /usr/bin/meson test -C riscv64-openruyi-linux -j4 --print-errorlogs
No tests defined.

Tests ON
+ /usr/bin/meson test -C riscv64-openruyi-linux -j4 --print-errorlogs
 1/17 json-glib:array                      OK              0.04s
 2/17 json-glib:boxed                      OK              0.03s
 3/17 json-glib:builder                    OK              0.02s
 4/17 json-glib:generator                  OK              0.04s
 5/17 json-glib:gvariant                   OK              0.04s
 6/17 json-glib:invalid                    OK              0.03s
 7/17 json-glib:object                     OK              0.04s
 8/17 json-glib:parser                     OK              0.03s
 9/17 json-glib:path                       OK              0.04s
10/17 json-glib:node                       OK              0.09s
11/17 json-glib:reader                     OK              0.05s
12/17 json-glib:serialize-simple           OK              0.04s
13/17 json-glib:serialize-complex          OK              0.04s
14/17 json-glib:serialize-full             OK              0.05s
15/17 json-glib:conformance-implementation OK              0.04s   35 subtests passed
16/17 json-glib:conformance-valid          OK              0.04s   95 subtests passed
17/17 json-glib:conformance-invalid        OK              0.05s   200 subtests passed
Ok:                17
Fail:              0
```

</details>

**Installed tests** · With `-Dinstalled_tests=true`, JSON-GLib installs 14 test programs and their descriptors.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 14 | 240 | 240 | 0 | 0 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 14 | 240 | 240 | 0 | 0 |

All 14 programs passed on both architectures, covering JSON parsing, generation and object serialization.

<a id="riscv64-off"></a>

<a id="riscv64-on"></a>

<a id="on-1"></a>

## 1. array.test · 4 passed

```sh
/usr/libexec/installed-tests/json-glib-1.0/array
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Se12c932bcdea098030177cf6105f60f3
1..4
# Start of array tests
ok 1 /array/empty-array
ok 2 /array/add-element
ok 3 /array/remove-element
ok 4 /array/foreach-element
# End of array tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/array/empty-array` | Check a new empty array | PASS |
| `/array/add-element` | Append an array item | PASS |
| `/array/remove-element` | Remove an array item | PASS |
| `/array/foreach-element` | Visit every item | PASS |

<a id="on-2"></a>

## 2. boxed.test · 2 passed

```sh
/usr/libexec/installed-tests/json-glib-1.0/boxed
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Scae9a17b15568eba0af430dc691f7c5f
1..2
# Start of boxed tests
# Registering transform functions
# Serialize: { foo: 42, bar: true }
# TestObject: {
#   "blah" : {
#     "foo" : 42,
#     "bar" : true
#   }
# }
ok 1 /boxed/serialize-property
# Deserialize: { foo: 42, bar: true }
ok 2 /boxed/deserialize-property
# End of boxed tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/boxed/serialize-property` | Convert a property to JSON | PASS |
| `/boxed/deserialize-property` | Restore a property from JSON | PASS |

<a id="on-3"></a>

## 3. builder.test · 3 passed

Build structures and reset the builder.

```sh
/usr/libexec/installed-tests/json-glib-1.0/builder
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sedbb5c182ba7f3bbd28085003ce1351c
1..3
# Start of builder tests
# Builder complex: '{"depth1":[1,{"depth2":[3,[null,false],"after array"],"value2":true}],"object1":{},"value3":null,"value4":42,"":54}'
ok 1 /builder/complex
# Builder empty: '{"a":{}}'
ok 2 /builder/empty
ok 3 /builder/reset
# End of builder tests
```

</details>

| Case | Result |
|---|---|
| `/builder/complex` | PASS |
| `/builder/empty` | PASS |
| `/builder/reset` | PASS |

<a id="on-4"></a>

## 4. generator.test · 17 passed

Write JSON text.

```sh
/usr/libexec/installed-tests/json-glib-1.0/generator
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sd04118ac7f361a1c970f2466f924b789
1..17
# Start of generator tests
ok 1 /generator/empty-array
ok 2 /generator/empty-object
# checking simple array '[true,false,null,42,"foo"]' (expected: '[true,false,null,42,"foo"]')
ok 3 /generator/simple-array
ok 4 /generator/nested-array
# checking simple object '{"Bool1":true,"Bool2":false,"Null":null,"Int":42,"":54,"String":"foo"}' (expected: '{"Bool1":true,"Bool2":false,"Null":null,"Int":42,"":54,"String":"foo"}')
ok 5 /generator/simple-object
# checking nested object '{"Image":{"Width":800,"Height":600,"Title":"View from 15th Floor","Thumbnail":{"Url":"http://www.example.com/image/481989943","Height":125,"Width":"100"},"IDs":[116,943,234,38793]}}' (expected: '{"Image":{"Width":800,"Height":600,"Title":"View from 15th Floor","Thumbnail":{"Url":"http://www.example.com/image/481989943","Height":125,"Width":"100"},"IDs":[116,943,234,38793]}}')
ok 6 /generator/nested-object
# test_decimal_separator: value: '3.14' - string: '3.1400000000000001'
# test_decimal_separator: value: '3.14' - string: '3.1400000000000001'
# test_decimal_separator: value: '3.14' - string: '3.1400000000000001'
# test_decimal_separator: value: '3.14' - string: '3.1400000000000001'
ok 7 /generator/decimal-separator
ok 8 /generator/double-stays-double
# test_double_valid: value: '0.00' - string: '1e-08'
ok 9 /generator/double-valid
# checking pretty printing: []	expected: []
# checking pretty printing: {}	expected: {}
# checking pretty printing: [
# 	true,
# 	false,
# 	null,
# 	"hello"
# ]	expected: [
# 	true,
# 	false,
# 	null,
# 	"hello"
# ]
# checking pretty printing: {
# 	"foo" : 42,
# 	"bar" : true,
# 	"baz" : null
# }	expected: {
# 	"foo" : 42,
# 	"bar" : true,
# 	"baz" : null
# }
ok 10 /generator/pretty
# Start of string tests
ok 11 /generator/string/abc
ok 12 /generator/string/a\177xc
ok 13 /generator/string/a\033xc
ok 14 /generator/string/a\nxc
ok 15 /generator/string/a\\xc
ok 16 /generator/string/Barney B\303\244r
ok 17 /generator/string/a\001\037 z
# End of string tests
# End of generator tests
```

</details>

| Case | Result |
|---|---|
| `/generator/empty-array` | PASS |
| `/generator/empty-object` | PASS |
| `/generator/simple-array` | PASS |
| `/generator/nested-array` | PASS |
| `/generator/simple-object` | PASS |
| `/generator/nested-object` | PASS |
| `/generator/decimal-separator` | PASS |
| `/generator/double-stays-double` | PASS |
| `/generator/double-valid` | PASS |
| `/generator/pretty` | PASS |
| `/generator/string/abc` | PASS |
| `/generator/string/a\177xc` | PASS |
| `/generator/string/a\033xc` | PASS |
| `/generator/string/a\nxc` | PASS |
| `/generator/string/a\\xc` | PASS |
| `/generator/string/Barney B\303\244r` | PASS |
| `/generator/string/a\001\037 z` | PASS |

<a id="on-5"></a>

## 5. gvariant.test · 89 passed

Convert between JSON and GVariant.

```sh
/usr/libexec/installed-tests/json-glib-1.0/gvariant
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S7e5476af06373a313266d5e3c2efc97a
1..89
# Start of gvariant tests
# Start of to-json tests
# Serializing: '(true,)' (signature: '(b)')
ok 1 /gvariant/to-json/boolean
# Serializing: '(byte 0xff,)' (signature: '(y)')
ok 2 /gvariant/to-json/byte
# Serializing: '(int16 -12345,)' (signature: '(n)')
ok 3 /gvariant/to-json/int16
# Serializing: '(uint16 40001,)' (signature: '(q)')
ok 4 /gvariant/to-json/uint16
# Serializing: '(-7654321,)' (signature: '(i)')
ok 5 /gvariant/to-json/int32
# Serializing: '(uint32 12345678,)' (signature: '(u)')
ok 6 /gvariant/to-json/uint32
# Serializing: '(int64 -666999666999,)' (signature: '(x)')
ok 7 /gvariant/to-json/int64
# Serializing: '(uint64 1999999999999999,)' (signature: '(t)')
ok 8 /gvariant/to-json/uint64
# Serializing: '(handle 1,)' (signature: '(h)')
ok 9 /gvariant/to-json/handle
# Serializing: '(1.23,)' (signature: '(d)')
ok 10 /gvariant/to-json/double
# Serializing: '(123.0,)' (signature: '(d)')
ok 11 /gvariant/to-json/double-whole
# Serializing: '('hello world!',)' (signature: '(s)')
ok 12 /gvariant/to-json/string
# Serializing: '(objectpath '/org/gtk/json_glib',)' (signature: '(o)')
ok 13 /gvariant/to-json/object-path
# Serializing: '(signature '(asna{sv}i)',)' (signature: '(g)')
ok 14 /gvariant/to-json/signature
# Serializing: '(false, byte 0x00, int16 -1, uint16 1, -2, uint32 2, int64 429496729, uint64 3, handle 16, 2.48, 'end')' (signature: '(bynqiuxthds)')
ok 15 /gvariant/to-json/tuple
# Serializing: '[([([([([([([([([([('sorprise',)],)],)],)],)],)],)],)],)],)]' (signature: 'a(a(a(a(a(a(a(a(a(a(s))))))))))')
ok 16 /gvariant/to-json/deep-nesting
# Serializing: '{'foo': ('bar', byte 0x64, true, [(objectpath '/baz', 1.3), ('/cat', -2.5)])}' (signature: 'a{s(syba(od))}')
ok 17 /gvariant/to-json/mixed1
# Serializing: '({true: byte 0x01, false: 0x00}, [@ms 'do', nothing, 'did'], <@av []>, @mab nothing, {uint16 10000: @m(sg) ('yes', 'august'), 0: nothing})' (signature: '(a{by}amsvmaba{qm(sg)})')
ok 18 /gvariant/to-json/mixed2
# Start of maybe tests
# Start of simple tests
# Serializing: '(@ms nothing,)' (signature: '(ms)')
ok 19 /gvariant/to-json/maybe/simple/null
# Serializing: '(@ms 'maybe string',)' (signature: '(ms)')
ok 20 /gvariant/to-json/maybe/simple/string
# End of simple tests
# Start of container tests
# Serializing: '(@m(sn) nothing,)' (signature: '(m(sn))')
ok 21 /gvariant/to-json/maybe/container/null
# Serializing: '(@m(sn) ('foo', 0),)' (signature: '(m(sn))')
ok 22 /gvariant/to-json/maybe/container/tuple
# End of container tests
# Start of variant tests
# Serializing: '(@mv <true>,)' (signature: '(mv)')
ok 23 /gvariant/to-json/maybe/variant/boolean
# End of variant tests
# End of maybe tests
# Start of array tests
# Serializing: '@as []' (signature: 'as')
ok 24 /gvariant/to-json/array/empty
# Serializing: '[byte 0x01, 0x0a, 0x03, 0xff]' (signature: 'ay')
ok 25 /gvariant/to-json/array/byte
# Serializing: '['a', 'b', 'ab', 'ba']' (signature: 'as')
ok 26 /gvariant/to-json/array/string
# Serializing: '[<true>, <int64 1>, <'oops'>, <int64 -2>, <0.5>]' (signature: 'av')
ok 27 /gvariant/to-json/array/variant
# Start of array tests
# Serializing: '[[1, 2], [3, 4], [5, 6]]' (signature: 'aai')
ok 28 /gvariant/to-json/array/array/int32
# End of array tests
# End of array tests
# Start of dictionary tests
# Serializing: '@a{sv} {}' (signature: 'a{sv}')
ok 29 /gvariant/to-json/dictionary/empty
# Serializing: '{'hello', 'world'}' (signature: '{ss}')
ok 30 /gvariant/to-json/dictionary/single-entry
# Serializing: '{'foo': 1, 'bar': 2}' (signature: 'a{si}')
ok 31 /gvariant/to-json/dictionary/string-int32
# Serializing: '{'str': <'hi!'>, 'bool': <true>}' (signature: 'a{sv}')
ok 32 /gvariant/to-json/dictionary/string-variant
# Serializing: '{int64 -5: <'minus five'>, 10: <'ten'>}' (signature: 'a{xv}')
ok 33 /gvariant/to-json/dictionary/int64-variant
# Serializing: '{uint64 999888777666: true, 0: false}' (signature: 'a{tb}')
ok 34 /gvariant/to-json/dictionary/uint64-boolean
# Serializing: '{true: byte 0x01, false: 0x00}' (signature: 'a{by}')
ok 35 /gvariant/to-json/dictionary/boolean-variant
# Serializing: '{1.0: 'one point zero'}' (signature: 'a{ds}')
ok 36 /gvariant/to-json/dictionary/double-string
# End of dictionary tests
# Start of variant tests
# Serializing: '(<'string within variant'>,)' (signature: '(v)')
ok 37 /gvariant/to-json/variant/string
# Serializing: '<{'foo': <'bar'>, 'hi': <int64 1024>}>' (signature: 'v')
ok 38 /gvariant/to-json/variant/dictionary
# Start of maybe tests
# Serializing: '(<@mv nothing>,)' (signature: '(v)')
ok 39 /gvariant/to-json/variant/maybe/null
# End of maybe tests
# Start of variant tests
# Serializing: '<[<'any'>, <'thing'>, <int64 0>, <int64 -1>]>' (signature: 'v')
ok 40 /gvariant/to-json/variant/variant/array
# End of variant tests
# End of variant tests
# End of to-json tests
# Start of from-json tests
# Deserializing: '[true]' (signature: '(b)')
ok 41 /gvariant/from-json/boolean
# Deserializing: '[255]' (signature: '(y)')
ok 42 /gvariant/from-json/byte
# Deserializing: '[-12345]' (signature: '(n)')
ok 43 /gvariant/from-json/int16
# Deserializing: '[40001]' (signature: '(q)')
ok 44 /gvariant/from-json/uint16
# Deserializing: '[-7654321]' (signature: '(i)')
ok 45 /gvariant/from-json/int32
# Deserializing: '[12345678]' (signature: '(u)')
ok 46 /gvariant/from-json/uint32
# Deserializing: '[-666999666999]' (signature: '(x)')
ok 47 /gvariant/from-json/int64
# Deserializing: '[1999999999999999]' (signature: '(t)')
ok 48 /gvariant/from-json/uint64
# Deserializing: '[1]' (signature: '(h)')
ok 49 /gvariant/from-json/handle
# Deserializing: '[1.23]' (signature: '(d)')
ok 50 /gvariant/from-json/double
# Deserializing: '[123.0]' (signature: '(d)')
ok 51 /gvariant/from-json/double-whole
# Deserializing: '["hello world!"]' (signature: '(s)')
ok 52 /gvariant/from-json/string
# Deserializing: '["/org/gtk/json_glib"]' (signature: '(o)')
ok 53 /gvariant/from-json/object-path
# Deserializing: '["(asna{sv}i)"]' (signature: '(g)')
ok 54 /gvariant/from-json/signature
# Deserializing: '[false,0,-1,1,-2,2,429496729,3,16,2.48,"end"]' (signature: '(bynqiuxthds)')
ok 55 /gvariant/from-json/tuple
# Deserializing: '[[[[[[[[[[[[[[[[[[[["sorprise"]]]]]]]]]]]]]]]]]]]]' (signature: 'a(a(a(a(a(a(a(a(a(a(s))))))))))')
ok 56 /gvariant/from-json/deep-nesting
# Deserializing: '{"foo":["bar",100,true,[["/baz",1.3],["/cat",-2.5]]]}' (signature: 'a{s(syba(od))}')
ok 57 /gvariant/from-json/mixed1
# Deserializing: '[{"true":1,"false":0},["do",null,"did"],[],null,{"10000":["yes","august"],"0":null}]' (signature: '(a{by}amsvmaba{qm(sg)})')
ok 58 /gvariant/from-json/mixed2
# Deserializing: '["true"]' (signature: '(b)')
ok 59 /gvariant/from-json/string-to-boolean
# Deserializing: '["255"]' (signature: '(y)')
ok 60 /gvariant/from-json/string-to-byte
# Deserializing: '["-12345"]' (signature: '(n)')
ok 61 /gvariant/from-json/string-to-int16
# Deserializing: '["40001"]' (signature: '(q)')
ok 62 /gvariant/from-json/string-to-uint16
# Deserializing: '["-7654321"]' (signature: '(i)')
ok 63 /gvariant/from-json/string-to-int32
# Deserializing: '["-666999666999"]' (signature: '(x)')
ok 64 /gvariant/from-json/string-to-int64
# Deserializing: '["1999999999999999"]' (signature: '(t)')
ok 65 /gvariant/from-json/string-to-uint64
# Deserializing: '["1.23"]' (signature: '(d)')
ok 66 /gvariant/from-json/string-to-double
# Deserializing: '["123.0"]' (signature: '(d)')
ok 67 /gvariant/from-json/string-to-double-whole
# Start of maybe tests
# Start of simple tests
# Deserializing: '[null]' (signature: '(ms)')
ok 68 /gvariant/from-json/maybe/simple/null
# Deserializing: '["maybe string"]' (signature: '(ms)')
ok 69 /gvariant/from-json/maybe/simple/string
# End of simple tests
# Start of container tests
# Deserializing: '[null]' (signature: '(m(sn))')
ok 70 /gvariant/from-json/maybe/container/null
# Deserializing: '[["foo",0]]' (signature: '(m(sn))')
ok 71 /gvariant/from-json/maybe/container/tuple
# End of container tests
# Start of variant tests
# Deserializing: '[true]' (signature: '(mv)')
ok 72 /gvariant/from-json/maybe/variant/boolean
# End of variant tests
# End of maybe tests
# Start of array tests
# Deserializing: '[]' (signature: 'as')
ok 73 /gvariant/from-json/array/empty
# Deserializing: '[1,10,3,255]' (signature: 'ay')
ok 74 /gvariant/from-json/array/byte
# Deserializing: '["a","b","ab","ba"]' (signature: 'as')
ok 75 /gvariant/from-json/array/string
# Deserializing: '[true,1,"oops",-2,0.5]' (signature: 'av')
ok 76 /gvariant/from-json/array/variant
# Start of array tests
# Deserializing: '[[1,2],[3,4],[5,6]]' (signature: 'aai')
ok 77 /gvariant/from-json/array/array/int32
# End of array tests
# End of array tests
# Start of dictionary tests
# Deserializing: '{}' (signature: 'a{sv}')
ok 78 /gvariant/from-json/dictionary/empty
# Deserializing: '{"hello":"world"}' (signature: '{ss}')
ok 79 /gvariant/from-json/dictionary/single-entry
# Deserializing: '{"foo":1,"bar":2}' (signature: 'a{si}')
ok 80 /gvariant/from-json/dictionary/string-int32
# Deserializing: '{"str":"hi!","bool":true}' (signature: 'a{sv}')
ok 81 /gvariant/from-json/dictionary/string-variant
# Deserializing: '{"-5":"minus five","10":"ten"}' (signature: 'a{xv}')
ok 82 /gvariant/from-json/dictionary/int64-variant
# Deserializing: '{"999888777666":true,"0":false}' (signature: 'a{tb}')
ok 83 /gvariant/from-json/dictionary/uint64-boolean
# Deserializing: '{"true":1,"false":0}' (signature: 'a{by}')
ok 84 /gvariant/from-json/dictionary/boolean-variant
# Deserializing: '{"1.000000":"one point zero"}' (signature: 'a{ds}')
ok 85 /gvariant/from-json/dictionary/double-string
# End of dictionary tests
# Start of variant tests
# Deserializing: '["string within variant"]' (signature: '(v)')
ok 86 /gvariant/from-json/variant/string
# Deserializing: '{"foo":"bar","hi":1024}' (signature: 'v')
ok 87 /gvariant/from-json/variant/dictionary
# Start of maybe tests
# Deserializing: '[null]' (signature: '(v)')
ok 88 /gvariant/from-json/variant/maybe/null
# End of maybe tests
# Start of variant tests
# Deserializing: '["any","thing",0,-1]' (signature: 'v')
ok 89 /gvariant/from-json/variant/variant/array
# End of variant tests
# End of variant tests
# End of from-json tests
# End of gvariant tests
```

</details>

| Case | Result |
|---|---|
| `/gvariant/to-json/boolean` | PASS |
| `/gvariant/to-json/byte` | PASS |
| `/gvariant/to-json/int16` | PASS |
| `/gvariant/to-json/uint16` | PASS |
| `/gvariant/to-json/int32` | PASS |
| `/gvariant/to-json/uint32` | PASS |
| `/gvariant/to-json/int64` | PASS |
| `/gvariant/to-json/uint64` | PASS |
| `/gvariant/to-json/handle` | PASS |
| `/gvariant/to-json/double` | PASS |
| `/gvariant/to-json/double-whole` | PASS |
| `/gvariant/to-json/string` | PASS |
| `/gvariant/to-json/object-path` | PASS |
| `/gvariant/to-json/signature` | PASS |
| `/gvariant/to-json/tuple` | PASS |
| `/gvariant/to-json/deep-nesting` | PASS |
| `/gvariant/to-json/mixed1` | PASS |
| `/gvariant/to-json/mixed2` | PASS |
| `/gvariant/to-json/maybe/simple/null` | PASS |
| `/gvariant/to-json/maybe/simple/string` | PASS |
| `/gvariant/to-json/maybe/container/null` | PASS |
| `/gvariant/to-json/maybe/container/tuple` | PASS |
| `/gvariant/to-json/maybe/variant/boolean` | PASS |
| `/gvariant/to-json/array/empty` | PASS |
| `/gvariant/to-json/array/byte` | PASS |
| `/gvariant/to-json/array/string` | PASS |
| `/gvariant/to-json/array/variant` | PASS |
| `/gvariant/to-json/array/array/int32` | PASS |
| `/gvariant/to-json/dictionary/empty` | PASS |
| `/gvariant/to-json/dictionary/single-entry` | PASS |
| `/gvariant/to-json/dictionary/string-int32` | PASS |
| `/gvariant/to-json/dictionary/string-variant` | PASS |
| `/gvariant/to-json/dictionary/int64-variant` | PASS |
| `/gvariant/to-json/dictionary/uint64-boolean` | PASS |
| `/gvariant/to-json/dictionary/boolean-variant` | PASS |
| `/gvariant/to-json/dictionary/double-string` | PASS |
| `/gvariant/to-json/variant/string` | PASS |
| `/gvariant/to-json/variant/dictionary` | PASS |
| `/gvariant/to-json/variant/maybe/null` | PASS |
| `/gvariant/to-json/variant/variant/array` | PASS |
| `/gvariant/from-json/boolean` | PASS |
| `/gvariant/from-json/byte` | PASS |
| `/gvariant/from-json/int16` | PASS |
| `/gvariant/from-json/uint16` | PASS |
| `/gvariant/from-json/int32` | PASS |
| `/gvariant/from-json/uint32` | PASS |
| `/gvariant/from-json/int64` | PASS |
| `/gvariant/from-json/uint64` | PASS |
| `/gvariant/from-json/handle` | PASS |
| `/gvariant/from-json/double` | PASS |
| `/gvariant/from-json/double-whole` | PASS |
| `/gvariant/from-json/string` | PASS |
| `/gvariant/from-json/object-path` | PASS |
| `/gvariant/from-json/signature` | PASS |
| `/gvariant/from-json/tuple` | PASS |
| `/gvariant/from-json/deep-nesting` | PASS |
| `/gvariant/from-json/mixed1` | PASS |
| `/gvariant/from-json/mixed2` | PASS |
| `/gvariant/from-json/string-to-boolean` | PASS |
| `/gvariant/from-json/string-to-byte` | PASS |
| `/gvariant/from-json/string-to-int16` | PASS |
| `/gvariant/from-json/string-to-uint16` | PASS |
| `/gvariant/from-json/string-to-int32` | PASS |
| `/gvariant/from-json/string-to-int64` | PASS |
| `/gvariant/from-json/string-to-uint64` | PASS |
| `/gvariant/from-json/string-to-double` | PASS |
| `/gvariant/from-json/string-to-double-whole` | PASS |
| `/gvariant/from-json/maybe/simple/null` | PASS |
| `/gvariant/from-json/maybe/simple/string` | PASS |
| `/gvariant/from-json/maybe/container/null` | PASS |
| `/gvariant/from-json/maybe/container/tuple` | PASS |
| `/gvariant/from-json/maybe/variant/boolean` | PASS |
| `/gvariant/from-json/array/empty` | PASS |
| `/gvariant/from-json/array/byte` | PASS |
| `/gvariant/from-json/array/string` | PASS |
| `/gvariant/from-json/array/variant` | PASS |
| `/gvariant/from-json/array/array/int32` | PASS |
| `/gvariant/from-json/dictionary/empty` | PASS |
| `/gvariant/from-json/dictionary/single-entry` | PASS |
| `/gvariant/from-json/dictionary/string-int32` | PASS |
| `/gvariant/from-json/dictionary/string-variant` | PASS |
| `/gvariant/from-json/dictionary/int64-variant` | PASS |
| `/gvariant/from-json/dictionary/uint64-boolean` | PASS |
| `/gvariant/from-json/dictionary/boolean-variant` | PASS |
| `/gvariant/from-json/dictionary/double-string` | PASS |
| `/gvariant/from-json/variant/string` | PASS |
| `/gvariant/from-json/variant/dictionary` | PASS |
| `/gvariant/from-json/variant/maybe/null` | PASS |
| `/gvariant/from-json/variant/variant/array` | PASS |

<a id="on-6"></a>

## 6. invalid.test · 29 passed

Reject malformed input.

```sh
/usr/libexec/installed-tests/json-glib-1.0/invalid
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S0879e0bc6f8c88574fdd8d750b4b3234
1..29
# Start of invalid tests
# Start of json tests
# invalid data: 'rainbows'...
ok 1 /invalid/json/bareword-1
# invalid data: '[ unicorns ]'...
ok 2 /invalid/json/bareword-2
# invalid data: '{ "foo" : ponies }'...
ok 3 /invalid/json/bareword-3
# invalid data: '[ 3, 2, 1, lift_off ]'...
ok 4 /invalid/json/bareword-4
# invalid data: '{ foo : 42 }'...
ok 5 /invalid/json/bareword-5
# invalid data: '"st"ring"'...
ok 6 /invalid/json/bareword-6
# invalid data: '[ -false ]'...
# error: <data>:1:3: Parse error: scanner: non digit in constant
ok 7 /invalid/json/values-1
# invalid data: '["\uD800\uD800"]'...
# error: <data>:1:15: Parse error: scanner: malformed surrogate pair
ok 8 /invalid/json/values-2
# invalid data: '["\uDB00\uD800"]'...
# error: <data>:1:15: Parse error: scanner: malformed surrogate pair
ok 9 /invalid/json/values-3
# invalid data: '["\uDB00"]'...
# error: <data>:1:9: Parse error: scanner: malformed surrogate pair
ok 10 /invalid/json/values-4
# invalid data: 'var foo'...
# error: <data>:1:7: Parse error: unexpected end of file, expected character `='
ok 11 /invalid/json/assignment-1
# invalid data: 'var foo = no'...
# error: <data>:1:12: Parse error: unexpected identifier `no', expected value
ok 12 /invalid/json/assignment-2
# invalid data: 'var = true'...
# error: <data>:1:5: Parse error: unexpected character `=', expected identifier
ok 13 /invalid/json/assignment-3
# invalid data: 'var blah = 42:'...
# error: <data>:1:14: Parse error: unexpected character `:', expected end of file
ok 14 /invalid/json/assignment-4
# invalid data: 'let foo = true;'...
# error: <data>:1:3: Parse error: unexpected identifier `let', expected value
ok 15 /invalid/json/assignment-5
# invalid data: '[ true, false'...
# error: <data>:1:13: Parse error: unexpected value `false', expected character `,'
ok 16 /invalid/json/array-1
# invalid data: '[ true }'...
# error: <data>:1:6: Parse error: unexpected value `true', expected character `,'
ok 17 /invalid/json/array-2
# invalid data: '[ "foo" : 42 ]'...
# error: <data>:1:7: Parse error: unexpected string constant "foo", expected character `,'
ok 18 /invalid/json/array-3
# invalid data: '{ foo : 42 }'...
# error: <data>:1:1: Parse error: unexpected character `{', expected string constant
ok 19 /invalid/json/object-1
# invalid data: '{ 42 : "foo" }'...
# error: <data>:1:1: Parse error: unexpected character `{', expected string constant
ok 20 /invalid/json/object-2
# invalid data: '{ "foo", 42 }'...
# error: <data>:1:7: Parse error: unexpected string constant "foo", expected character `:'
ok 21 /invalid/json/object-3
# invalid data: '{ "foo" : 42 ]'...
# error: <data>:1:12: Parse error: unexpected number `42', expected string constant
ok 22 /invalid/json/object-4
# invalid data: '{ "blah" }'...
# error: <data>:1:8: Parse error: unexpected string constant "blah", expected character `:'
ok 23 /invalid/json/object-5
# invalid data: '{ "a" : 0 "b" : 1 }'...
# error: <data>:1:9: Parse error: unexpected number `0', expected character `,'
ok 24 /invalid/json/object-6
# invalid data: '{ null: false }'...
# error: <data>:1:1: Parse error: unexpected character `{', expected string constant
ok 25 /invalid/json/object-7
# invalid data: '[ true false ]'...
ok 26 /invalid/json/missing-comma-1
# invalid data: '{ "foo" : 42 "bar": null }'...
ok 27 /invalid/json/missing-comma-2
# invalid data: '[ true, ]'...
ok 28 /invalid/json/trailing-comma-1
# invalid data: '{ "foo" : 42, }'...
ok 29 /invalid/json/trailing-comma-2
# End of json tests
# End of invalid tests
```

</details>

| Case | Result |
|---|---|
| `/invalid/json/bareword-1` | PASS |
| `/invalid/json/bareword-2` | PASS |
| `/invalid/json/bareword-3` | PASS |
| `/invalid/json/bareword-4` | PASS |
| `/invalid/json/bareword-5` | PASS |
| `/invalid/json/bareword-6` | PASS |
| `/invalid/json/values-1` | PASS |
| `/invalid/json/values-2` | PASS |
| `/invalid/json/values-3` | PASS |
| `/invalid/json/values-4` | PASS |
| `/invalid/json/assignment-1` | PASS |
| `/invalid/json/assignment-2` | PASS |
| `/invalid/json/assignment-3` | PASS |
| `/invalid/json/assignment-4` | PASS |
| `/invalid/json/assignment-5` | PASS |
| `/invalid/json/array-1` | PASS |
| `/invalid/json/array-2` | PASS |
| `/invalid/json/array-3` | PASS |
| `/invalid/json/object-1` | PASS |
| `/invalid/json/object-2` | PASS |
| `/invalid/json/object-3` | PASS |
| `/invalid/json/object-4` | PASS |
| `/invalid/json/object-5` | PASS |
| `/invalid/json/object-6` | PASS |
| `/invalid/json/object-7` | PASS |
| `/invalid/json/missing-comma-1` | PASS |
| `/invalid/json/missing-comma-2` | PASS |
| `/invalid/json/trailing-comma-1` | PASS |
| `/invalid/json/trailing-comma-2` | PASS |

<a id="on-7"></a>

## 7. node.test · 28 passed

Read, copy and change JSON nodes.

```sh
/usr/libexec/installed-tests/json-glib-1.0/node
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Se772be976509aa29fe9cbebe726a28f4
1..28
# Start of nodes tests
ok 1 /nodes/gvalue
# Start of init tests
ok 2 /nodes/init/int
ok 3 /nodes/init/double
ok 4 /nodes/init/boolean
ok 5 /nodes/init/string
ok 6 /nodes/init/null
ok 7 /nodes/init/reinit
# End of init tests
# Start of copy tests
ok 8 /nodes/copy/null
ok 9 /nodes/copy/value
ok 10 /nodes/copy/object
# End of copy tests
# Start of get tests
ok 11 /nodes/get/int
ok 12 /nodes/get/double
# End of get tests
# Start of gvalue tests
# Autopromotion of int to int64
# Expecting an gint64, got a 'gint64'
# Autopromotion of float to double
# Expecting a gdouble, got a 'gdouble'
ok 13 /nodes/gvalue/autopromotion
# End of gvalue tests
# Start of seal tests
ok 14 /nodes/seal/int
ok 15 /nodes/seal/double
ok 16 /nodes/seal/boolean
ok 17 /nodes/seal/string
ok 18 /nodes/seal/null
ok 19 /nodes/seal/object
ok 20 /nodes/seal/array
# End of seal tests
# Start of immutable tests
ok 21 /nodes/immutable/int
ok 22 /nodes/immutable/double
ok 23 /nodes/immutable/boolean
ok 24 /nodes/immutable/string
ok 25 /nodes/immutable/object
ok 26 /nodes/immutable/array
ok 27 /nodes/immutable/value
ok 28 /nodes/immutable/parent
# End of immutable tests
# End of nodes tests
```

</details>

| Case | Result |
|---|---|
| `/nodes/gvalue` | PASS |
| `/nodes/init/int` | PASS |
| `/nodes/init/double` | PASS |
| `/nodes/init/boolean` | PASS |
| `/nodes/init/string` | PASS |
| `/nodes/init/null` | PASS |
| `/nodes/init/reinit` | PASS |
| `/nodes/copy/null` | PASS |
| `/nodes/copy/value` | PASS |
| `/nodes/copy/object` | PASS |
| `/nodes/get/int` | PASS |
| `/nodes/get/double` | PASS |
| `/nodes/gvalue/autopromotion` | PASS |
| `/nodes/seal/int` | PASS |
| `/nodes/seal/double` | PASS |
| `/nodes/seal/boolean` | PASS |
| `/nodes/seal/string` | PASS |
| `/nodes/seal/null` | PASS |
| `/nodes/seal/object` | PASS |
| `/nodes/seal/array` | PASS |
| `/nodes/immutable/int` | PASS |
| `/nodes/immutable/double` | PASS |
| `/nodes/immutable/boolean` | PASS |
| `/nodes/immutable/string` | PASS |
| `/nodes/immutable/object` | PASS |
| `/nodes/immutable/array` | PASS |
| `/nodes/immutable/value` | PASS |
| `/nodes/immutable/parent` | PASS |

<a id="on-8"></a>

## 8. object.test · 9 passed

Work with JSON object members.

```sh
/usr/libexec/installed-tests/json-glib-1.0/object
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S58b4fe54c352b916ef99b2db1f5c13f3
1..9
# Start of object tests
ok 1 /object/empty-object
ok 2 /object/add-member
ok 3 /object/set-member
ok 4 /object/get-member-default
ok 5 /object/remove-member
ok 6 /object/foreach-member
ok 7 /object/iter
ok 8 /object/ordered-iter
ok 9 /object/empty-member
# End of object tests
```

</details>

| Case | Result |
|---|---|
| `/object/empty-object` | PASS |
| `/object/add-member` | PASS |
| `/object/set-member` | PASS |
| `/object/get-member-default` | PASS |
| `/object/remove-member` | PASS |
| `/object/foreach-member` | PASS |
| `/object/iter` | PASS |
| `/object/ordered-iter` | PASS |
| `/object/empty-member` | PASS |

<a id="on-9"></a>

## 9. parser.test · 18 passed

Parse JSON documents.

```sh
/usr/libexec/installed-tests/json-glib-1.0/parser
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S3d3ca616bb5c340ba59ba9351229bc9a
1..18
# Start of parser tests
ok 1 /parser/empty-string
# Checking root node type 'NULL'...
# Checking root node type 'Integer'...
# Checking root node type 'Boolean'...
# Checking root node type 'String'...
# Checking root node type 'Floating Point'...
# Checking root node type 'Integer'...
# Checking root node type 'Floating Point'...
ok 2 /parser/base-value
ok 3 /parser/empty-array
# Parsing: '[ true ]'
# checking element 0 is of the desired type gboolean...
# Parsing: '[ true, false, null ]'
# checking element 2 is of the desired type (null)...
# Parsing: '[ 1, 2, 3.14, "test" ]'
# checking element 3 is of the desired type gchararray...
ok 4 /parser/simple-array
ok 5 /parser/nested-array
ok 6 /parser/empty-object
# checking root node is an object...
# checking object is of the desired size '1'...
# checking member 'test' exists and is of the desired type 'gint64'...
# checking root node is an object...
# checking object is of the desired size '2'...
# checking member 'name' exists and is of the desired type 'gchararray'...
# checking root node is an object...
# checking object is of the desired size '2'...
# checking member 'baz' exists and is of the desired type '(null)'...
# checking root node is an object...
# checking object is of the desired size '1'...
# checking member 'channel' exists and is of the desired type 'gchararray'...
# checking root node is an object...
# checking object is of the desired size '2'...
# checking member 'valign' exists and is of the desired type 'gdouble'...
# checking root node is an object...
# checking object is of the desired size '1'...
# checking member '' exists and is of the desired type 'gchararray'...
ok 7 /parser/simple-object
# checking root node is an object...
# checking object is not empty...
# checking root node is an object...
# checking object is not empty...
ok 8 /parser/nested-object
# checking variable 'foo' is assigned...
# checking for a root of the desired type...
# checking variable 'bar' is assigned...
# checking for a root of the desired type...
# checking variable 'baz' is assigned...
# checking for a root of the desired type...
ok 9 /parser/assignment
# checking root node is an object...
# checking object is not empty...
# checking for object member 'test'...
# checking simple string equality...
# checking for valid UTF-8...
ok 10 /parser/unicode-escape
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 11 /parser/stream-sync
ok 12 /parser/stream-async
ok 13 /parser/multiple-roots
# extension: comment, data: { /* test */ }
# extension: single quotes, data: { 'foo': true }
ok 14 /parser/extensions
# data: 'foo'
# data: "\012"
# data: "\a"
# data: "\$"
ok 15 /parser/string-extensions
ok 16 /parser/mapped
# Start of mapped tests
ok 17 /parser/mapped/file-error
ok 18 /parser/mapped/json-error
# End of mapped tests
# End of parser tests
```

</details>

| Case | Result |
|---|---|
| `/parser/empty-string` | PASS |
| `/parser/base-value` | PASS |
| `/parser/empty-array` | PASS |
| `/parser/simple-array` | PASS |
| `/parser/nested-array` | PASS |
| `/parser/empty-object` | PASS |
| `/parser/simple-object` | PASS |
| `/parser/nested-object` | PASS |
| `/parser/assignment` | PASS |
| `/parser/unicode-escape` | PASS |
| `/parser/stream-sync` | PASS |
| `/parser/stream-async` | PASS |
| `/parser/multiple-roots` | PASS |
| `/parser/extensions` | PASS |
| `/parser/string-extensions` | PASS |
| `/parser/mapped` | PASS |
| `/parser/mapped/file-error` | PASS |
| `/parser/mapped/json-error` | PASS |

<a id="on-10"></a>

## 10. path.test · 32 passed

Match JSONPath expressions.

```sh
/usr/libexec/installed-tests/json-glib-1.0/path
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S2899213b8877b7ff939f0946336b9852
1..32
# Start of path tests
# Start of expressions tests
# Start of valid tests
# * Title of the first book in the store, using objct notation. ('$.store.book[0].title')
ok 1 /path/expressions/valid/1
# * Title of the first book in the store, using array notation. ('$['store']['book'][0]['title']')
ok 2 /path/expressions/valid/2
# * All the authors from the every book. ('$.store.book[*].author')
ok 3 /path/expressions/valid/3
# * All the authors. ('$..author')
ok 4 /path/expressions/valid/4
# * Everything inside the store. ('$.store.*')
ok 5 /path/expressions/valid/5
# * All the prices in the store. ('$.store..price')
ok 6 /path/expressions/valid/6
# * The third book. ('$..book[2]')
ok 7 /path/expressions/valid/7
# * The last book. ('$..book[-1:]')
ok 8 /path/expressions/valid/8
# * The first two books. ('$..book[0,1]')
ok 9 /path/expressions/valid/9
# * The first two books, using a slice. ('$..book[:2]')
ok 10 /path/expressions/valid/10
# * All the books. ('$['store']['book'][*]')
ok 11 /path/expressions/valid/11
# * All the members of the bicycle object. ('$.store.bicycle.*')
ok 12 /path/expressions/valid/12
# * The root node. ('$')
ok 13 /path/expressions/valid/13
# End of valid tests
# Start of invalid tests
# * INVALID: invalid first character ('/')
ok 14 /path/expressions/invalid/1
# * INVALID: Invalid character following root ('$ponies')
ok 15 /path/expressions/invalid/2
# * INVALID: missing member name or wildcard after dot ('$.store.')
ok 16 /path/expressions/invalid/3
# * INVALID: Malformed slice (missing step) ('$.store.book[0:1:]')
ok 17 /path/expressions/invalid/4
# * INVALID: Malformed set ('$.store.book[0,1~2]')
ok 18 /path/expressions/invalid/5
# * INVALID: Malformed array notation ('${'store'}')
ok 19 /path/expressions/invalid/6
# * INVALID: Malformed slice (invalid separator) ('$.store.book[0~2]')
ok 20 /path/expressions/invalid/7
# End of invalid tests
# End of expressions tests
# Start of match tests
# * Title of the first book in the store, using objct notation. ('$.store.book[0].title') =>
# - result:   ["Sayings of the Century"]
# - expected: ["Sayings of the Century"]
ok 21 /path/match/1
# * Title of the first book in the store, using array notation. ('$['store']['book'][0]['title']') =>
# - result:   ["Sayings of the Century"]
# - expected: ["Sayings of the Century"]
ok 22 /path/match/2
# * All the authors from the every book. ('$.store.book[*].author') =>
# - result:   ["Nigel Rees","Evelyn Waugh","Herman Melville","J. R. R. Tolkien"]
# - expected: ["Nigel Rees","Evelyn Waugh","Herman Melville","J. R. R. Tolkien"]
ok 23 /path/match/3
# * All the authors. ('$..author') =>
# - result:   ["Nigel Rees","Evelyn Waugh","Herman Melville","J. R. R. Tolkien"]
# - expected: ["Nigel Rees","Evelyn Waugh","Herman Melville","J. R. R. Tolkien"]
ok 24 /path/match/4
# * All the prices in the store. ('$.store..price') =>
# - result:   ["8.95","12.99","8.99","22.99","19.95"]
# - expected: ["8.95","12.99","8.99","22.99","19.95"]
ok 25 /path/match/5
# * The third book. ('$..book[2]') =>
# - result:   [{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"}]
# - expected: [{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"}]
ok 26 /path/match/6
# * The last book. ('$..book[-1:]') =>
# - result:   [{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}]
# - expected: [{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}]
ok 27 /path/match/7
# * The first two books. ('$..book[0,1]') =>
# - result:   [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"}]
# - expected: [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"}]
ok 28 /path/match/8
# * The first two books, using a slice. ('$..book[:2]') =>
# - result:   [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"}]
# - expected: [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"}]
ok 29 /path/match/9
# * All the books. ('$['store']['book'][*]') =>
# - result:   [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"},{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"},{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}]
# - expected: [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"},{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"},{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}]
ok 30 /path/match/10
# * All the members of the bicycle object. ('$.store.bicycle.*') =>
# - result:   ["red","19.95"]
# - expected: ["red","19.95"]
ok 31 /path/match/11
# * The root node. ('$') =>
# - result:   [{"store":{"book":[{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"},{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"},{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}],"bicycle":{"color":"red","price":"19.95"}}}]
# - expected: [{"store":{"book":[{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"},{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"},{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}],"bicycle":{"color":"red","price":"19.95"}}}]
ok 32 /path/match/12
# End of match tests
# End of path tests
```

</details>

| Case | Result |
|---|---|
| `/path/expressions/valid/1` | PASS |
| `/path/expressions/valid/2` | PASS |
| `/path/expressions/valid/3` | PASS |
| `/path/expressions/valid/4` | PASS |
| `/path/expressions/valid/5` | PASS |
| `/path/expressions/valid/6` | PASS |
| `/path/expressions/valid/7` | PASS |
| `/path/expressions/valid/8` | PASS |
| `/path/expressions/valid/9` | PASS |
| `/path/expressions/valid/10` | PASS |
| `/path/expressions/valid/11` | PASS |
| `/path/expressions/valid/12` | PASS |
| `/path/expressions/valid/13` | PASS |
| `/path/expressions/invalid/1` | PASS |
| `/path/expressions/invalid/2` | PASS |
| `/path/expressions/invalid/3` | PASS |
| `/path/expressions/invalid/4` | PASS |
| `/path/expressions/invalid/5` | PASS |
| `/path/expressions/invalid/6` | PASS |
| `/path/expressions/invalid/7` | PASS |
| `/path/match/1` | PASS |
| `/path/match/2` | PASS |
| `/path/match/3` | PASS |
| `/path/match/4` | PASS |
| `/path/match/5` | PASS |
| `/path/match/6` | PASS |
| `/path/match/7` | PASS |
| `/path/match/8` | PASS |
| `/path/match/9` | PASS |
| `/path/match/10` | PASS |
| `/path/match/11` | PASS |
| `/path/match/12` | PASS |

<a id="on-11"></a>

## 11. reader.test · 6 passed

Navigate values with JsonReader.

```sh
/usr/libexec/installed-tests/json-glib-1.0/reader
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sc12d9c398c563254f967eabc8f62d6e4
1..6
# Start of reader tests
ok 1 /reader/base-array
ok 2 /reader/base-object
ok 3 /reader/level
# Bug Reference: http://bugzilla.gnome.org/show_bug.cgi?id=758580
ok 4 /reader/null-value
ok 5 /reader/bom
ok 6 /reader/currrent-node
# End of reader tests
```

</details>

| Case | Result |
|---|---|
| `/reader/base-array` | PASS |
| `/reader/base-object` | PASS |
| `/reader/level` | PASS |
| `/reader/null-value` | PASS |
| `/reader/bom` | PASS |
| `/reader/currrent-node` | PASS |

<a id="on-12"></a>

## 12. serialize-complex.test · 1 passed

Serialize a complex object.

```sh
/usr/libexec/installed-tests/json-glib-1.0/serialize-complex
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S82231b920b9fc8f4c236803c4da421d7
1..1
# Start of serialize tests
# TestObject: {
#   "foo" : 47,
#   "bar" : false,
#   "baz" : "Hello, World!",
#   "blah" : {
#     "foo" : 42,
#     "bar" : true
#   },
#   "meh" : 0.5
# }
ok 1 /serialize/gobject-boxed
# End of serialize tests
```

</details>

| Case | Result |
|---|---|
| `/serialize/gobject-boxed` | PASS |

<a id="on-13"></a>

## 13. serialize-full.test · 1 passed

Exercise full object serialization.

```sh
/usr/libexec/installed-tests/json-glib-1.0/serialize-full
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S7effc9ca9cfe7526d7ceef9da49ee4ed
1..1
# Start of deserialize tests
# *** TestObject ***
#  foo: <true>
#  bar: <true>
#  baz: <true>
#  meh: <true>
ok 1 /deserialize/json-to-gobject
# End of deserialize tests
```

</details>

| Case | Result |
|---|---|
| `/deserialize/json-to-gobject` | PASS |

<a id="on-14"></a>

## 14. serialize-simple.test · 1 passed

Serialize a simple object.

```sh
/usr/libexec/installed-tests/json-glib-1.0/serialize-simple
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S877b164dfbd35c1d0d7a4b6b9353b717
1..1
# Start of serialize tests
# TestObject: {
#   "bar" : true,
#   "baz" : "Test"
# }
ok 1 /serialize/gobject
# End of serialize tests
```

</details>

| Case | Result |
|---|---|
| `/serialize/gobject` | PASS |
