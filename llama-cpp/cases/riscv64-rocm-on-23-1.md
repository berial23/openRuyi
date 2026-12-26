# test-json-schema · 1–64

[Back to the test item](../riscv64-commands-and-output.md#rocm-on-23)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/bin/test-json-schema
```

64 passed.

| Case | Result |
|---|---|
| <code>empty schema (2 assertion(s))</code> | PASS |
| <code>keywords that do not imply a type (1 assertion(s))</code> | PASS |
| <code>boolean true is any (2 assertion(s))</code> | PASS |
| <code>any (5 assertion(s))</code> | PASS |
| <code>null, boolean, number (3 assertion(s))</code> | PASS |
| <code>primitives (3 assertion(s))</code> | PASS |
| <code>unbounded (3 assertion(s))</code> | PASS |
| <code>inclusive bounds (3 assertion(s))</code> | PASS |
| <code>exclusive bounds are folded (3 assertion(s))</code> | PASS |
| <code>fractional bounds round inwards (3 assertion(s))</code> | PASS |
| <code>integer (12 assertion(s))</code> | PASS |
| <code>defaults (5 assertion(s))</code> | PASS |
| <code>all keywords are kept (5 assertion(s))</code> | PASS |
| <code>formats (10 assertion(s))</code> | PASS |
| <code>pattern, length and known format imply a string (8 assertion(s))</code> | PASS |
| <code>string (28 assertion(s))</code> | PASS |
| <code>items with bounds (4 assertion(s))</code> | PASS |
| <code>no items (4 assertion(s))</code> | PASS |
| <code>items imply an array (2 assertion(s))</code> | PASS |
| <code>array (10 assertion(s))</code> | PASS |
| <code>prefixItems (4 assertion(s))</code> | PASS |
| <code>items as an array (3 assertion(s))</code> | PASS |
| <code>tuple (7 assertion(s))</code> | PASS |
| <code>type alone accepts any object (3 assertion(s))</code> | PASS |
| <code>properties (12 assertion(s))</code> | PASS |
| <code>unknown required entries are ignored (3 assertion(s))</code> | PASS |
| <code>additionalProperties false implies an object (3 assertion(s))</code> | PASS |
| <code>additionalProperties schema (4 assertion(s))</code> | PASS |
| <code>nested (5 assertion(s))</code> | PASS |
| <code>object (30 assertion(s))</code> | PASS |
| <code>const (2 assertion(s))</code> | PASS |
| <code>enum (6 assertion(s))</code> | PASS |
| <code>const wins over enum, enum wins over type (3 assertion(s))</code> | PASS |
| <code>const and enum (11 assertion(s))</code> | PASS |
| <code>anyOf and oneOf (7 assertion(s))</code> | PASS |
| <code>oneOf wins over anyOf and type (3 assertion(s))</code> | PASS |
| <code>properties win over oneOf and anyOf (4 assertion(s))</code> | PASS |
| <code>type array expands with sibling keywords (7 assertion(s))</code> | PASS |
| <code>any_of (21 assertion(s))</code> | PASS |
| <code>components (5 assertion(s))</code> | PASS |
| <code>properties win over allOf (2 assertion(s))</code> | PASS |
| <code>other types ignore allOf (1 assertion(s))</code> | PASS |
| <code>all_of (8 assertion(s))</code> | PASS |
| <code>target is owned by the document (5 assertion(s))</code> | PASS |
| <code>definitions (3 assertion(s))</code> | PASS |
| <code>recursive (6 assertion(s))</code> | PASS |
| <code>pointer through an array (3 assertion(s))</code> | PASS |
| <code>targets survive moving the document (4 assertion(s))</code> | PASS |
| <code>ref (21 assertion(s))</code> | PASS |
| <code>leaves (8 assertion(s))</code> | PASS |
| <code>composites (5 assertion(s))</code> | PASS |
| <code>ref (3 assertion(s))</code> | PASS |
| <code>may_be_string (16 assertion(s))</code> | PASS |
| <code>leaves (7 assertion(s))</code> | PASS |
| <code>any_of is the union, all_of is the intersection (3 assertion(s))</code> | PASS |
| <code>ref (1 assertion(s))</code> | PASS |
| <code>value_types (11 assertion(s))</code> | PASS |
| <code>not a schema (1 assertion(s))</code> | PASS |
| <code>false schema (1 assertion(s))</code> | PASS |
| <code>type (3 assertion(s))</code> | PASS |
| <code>ref (7 assertion(s))</code> | PASS |
| <code>alternatives (3 assertion(s))</code> | PASS |
| <code>keywords (8 assertion(s))</code> | PASS |
| <code>errors (23 assertion(s))</code> | PASS |
