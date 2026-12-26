# json-glib 1.10.8 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/json-glib)

Check the JSON parser, generator, data model, builders and GVariant conversion.

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/json-glib/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/json-glib/_log?nostream=1) | PASS | present | PASS | 14 entries (14 passed) · 240 cases (240 passed) |

<a id="riscv64-off"></a>

## Tests OFF

[Build log](evidence/riscv64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/json-glib/appendix.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/json-glib-1.10.8-3.1.nor.it20261201off.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' json-glib
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libjson-glib-1.0.so.0'"'"'); print("library load OK")'
```

</details>

<a id="riscv64-on"></a>

## Tests ON

Build-time checks · ok 17, fail 0.

[Build log](evidence/riscv64-on-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/json-glib/appendix.md)

### Installed tests · ON

14 of 14 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>array.test</code>](#on-1) | PASS | 4 | 4 passed | Mutate and iterate JSON arrays |
| [<code>boxed.test</code>](#on-2) | PASS | 2 | 2 passed | Convert boxed properties to and from JSON |
| [<code>builder.test</code>](#on-3) | PASS | 3 | 3 passed | Build structures and reset the builder |
| [<code>generator.test</code>](#on-4) | PASS | 17 | 17 passed | Write JSON text |
| [<code>gvariant.test</code>](#on-5) | PASS | 89 | 89 passed | Convert between JSON and GVariant |
| [<code>invalid.test</code>](#on-6) | PASS | 29 | 29 passed | Reject malformed input |
| [<code>node.test</code>](#on-7) | PASS | 28 | 28 passed | Read, copy and change JSON nodes |
| [<code>object.test</code>](#on-8) | PASS | 9 | 9 passed | Work with JSON object members |
| [<code>parser.test</code>](#on-9) | PASS | 18 | 18 passed | Parse JSON documents |
| [<code>path.test</code>](#on-10) | PASS | 32 | 32 passed | Match JSONPath expressions |
| [<code>reader.test</code>](#on-11) | PASS | 6 | 6 passed | Navigate values with JsonReader |
| [<code>serialize-complex.test</code>](#on-12) | PASS | 1 | 1 passed | Serialize a complex object |
| [<code>serialize-full.test</code>](#on-13) | PASS | 1 | 1 passed | Exercise full object serialization |
| [<code>serialize-simple.test</code>](#on-14) | PASS | 1 | 1 passed | Serialize a simple object |

Cases share the command and process exit shown above them unless listed individually.

<a id="on-1"></a>

### 1. array.test

**PASS** · exit 0 · 4 TAP results · 4 passed · UID 2000 · <code>entry-00000.log</code>

```sh
/usr/libexec/installed-tests/json-glib-1.0/array
```


| Case | Result |
|---|---|
| <code>/array/empty-array</code> | PASS |
| <code>/array/add-element</code> | PASS |
| <code>/array/remove-element</code> | PASS |
| <code>/array/foreach-element</code> | PASS |

<a id="on-2"></a>

### 2. boxed.test

**PASS** · exit 0 · 2 TAP results · 2 passed · UID 2000 · <code>entry-00001.log</code>

```sh
/usr/libexec/installed-tests/json-glib-1.0/boxed
```


| Case | Result |
|---|---|
| <code>/boxed/serialize-property</code> | PASS |
| <code>/boxed/deserialize-property</code> | PASS |

<a id="on-3"></a>

### 3. builder.test

**PASS** · exit 0 · 3 TAP results · 3 passed · UID 2000 · <code>entry-00002.log</code>

```sh
/usr/libexec/installed-tests/json-glib-1.0/builder
```


| Case | Result |
|---|---|
| <code>/builder/complex</code> | PASS |
| <code>/builder/empty</code> | PASS |
| <code>/builder/reset</code> | PASS |

<a id="on-4"></a>

### 4. generator.test

**PASS** · exit 0 · 17 TAP results · 17 passed · UID 2000 · <code>entry-00003.log</code>

```sh
/usr/libexec/installed-tests/json-glib-1.0/generator
```


| Case | Result |
|---|---|
| <code>/generator/empty-array</code> | PASS |
| <code>/generator/empty-object</code> | PASS |
| <code>/generator/simple-array</code> | PASS |
| <code>/generator/nested-array</code> | PASS |
| <code>/generator/simple-object</code> | PASS |
| <code>/generator/nested-object</code> | PASS |
| <code>/generator/decimal-separator</code> | PASS |
| <code>/generator/double-stays-double</code> | PASS |
| <code>/generator/double-valid</code> | PASS |
| <code>/generator/pretty</code> | PASS |
| <code>/generator/string/abc</code> | PASS |
| <code>/generator/string/a\177xc</code> | PASS |
| <code>/generator/string/a\033xc</code> | PASS |
| <code>/generator/string/a\nxc</code> | PASS |
| <code>/generator/string/a\\xc</code> | PASS |
| <code>/generator/string/Barney B\303\244r</code> | PASS |
| <code>/generator/string/a\001\037 z</code> | PASS |

<a id="on-5"></a>

### 5. gvariant.test

**PASS** · exit 0 · 89 TAP results · 89 passed · UID 2000 · <code>entry-00004.log</code>

```sh
/usr/libexec/installed-tests/json-glib-1.0/gvariant
```


Case results · [1–89](cases/riscv64-on-5-1.md)

<a id="on-6"></a>

### 6. invalid.test

**PASS** · exit 0 · 29 TAP results · 29 passed · UID 2000 · <code>entry-00005.log</code>

```sh
/usr/libexec/installed-tests/json-glib-1.0/invalid
```


| Case | Result |
|---|---|
| <code>/invalid/json/bareword-1</code> | PASS |
| <code>/invalid/json/bareword-2</code> | PASS |
| <code>/invalid/json/bareword-3</code> | PASS |
| <code>/invalid/json/bareword-4</code> | PASS |
| <code>/invalid/json/bareword-5</code> | PASS |
| <code>/invalid/json/bareword-6</code> | PASS |
| <code>/invalid/json/values-1</code> | PASS |
| <code>/invalid/json/values-2</code> | PASS |
| <code>/invalid/json/values-3</code> | PASS |
| <code>/invalid/json/values-4</code> | PASS |
| <code>/invalid/json/assignment-1</code> | PASS |
| <code>/invalid/json/assignment-2</code> | PASS |
| <code>/invalid/json/assignment-3</code> | PASS |
| <code>/invalid/json/assignment-4</code> | PASS |
| <code>/invalid/json/assignment-5</code> | PASS |
| <code>/invalid/json/array-1</code> | PASS |
| <code>/invalid/json/array-2</code> | PASS |
| <code>/invalid/json/array-3</code> | PASS |
| <code>/invalid/json/object-1</code> | PASS |
| <code>/invalid/json/object-2</code> | PASS |
| <code>/invalid/json/object-3</code> | PASS |
| <code>/invalid/json/object-4</code> | PASS |
| <code>/invalid/json/object-5</code> | PASS |
| <code>/invalid/json/object-6</code> | PASS |
| <code>/invalid/json/object-7</code> | PASS |
| <code>/invalid/json/missing-comma-1</code> | PASS |
| <code>/invalid/json/missing-comma-2</code> | PASS |
| <code>/invalid/json/trailing-comma-1</code> | PASS |
| <code>/invalid/json/trailing-comma-2</code> | PASS |

<a id="on-7"></a>

### 7. node.test

**PASS** · exit 0 · 28 TAP results · 28 passed · UID 2000 · <code>entry-00006.log</code>

```sh
/usr/libexec/installed-tests/json-glib-1.0/node
```


| Case | Result |
|---|---|
| <code>/nodes/gvalue</code> | PASS |
| <code>/nodes/init/int</code> | PASS |
| <code>/nodes/init/double</code> | PASS |
| <code>/nodes/init/boolean</code> | PASS |
| <code>/nodes/init/string</code> | PASS |
| <code>/nodes/init/null</code> | PASS |
| <code>/nodes/init/reinit</code> | PASS |
| <code>/nodes/copy/null</code> | PASS |
| <code>/nodes/copy/value</code> | PASS |
| <code>/nodes/copy/object</code> | PASS |
| <code>/nodes/get/int</code> | PASS |
| <code>/nodes/get/double</code> | PASS |
| <code>/nodes/gvalue/autopromotion</code> | PASS |
| <code>/nodes/seal/int</code> | PASS |
| <code>/nodes/seal/double</code> | PASS |
| <code>/nodes/seal/boolean</code> | PASS |
| <code>/nodes/seal/string</code> | PASS |
| <code>/nodes/seal/null</code> | PASS |
| <code>/nodes/seal/object</code> | PASS |
| <code>/nodes/seal/array</code> | PASS |
| <code>/nodes/immutable/int</code> | PASS |
| <code>/nodes/immutable/double</code> | PASS |
| <code>/nodes/immutable/boolean</code> | PASS |
| <code>/nodes/immutable/string</code> | PASS |
| <code>/nodes/immutable/object</code> | PASS |
| <code>/nodes/immutable/array</code> | PASS |
| <code>/nodes/immutable/value</code> | PASS |
| <code>/nodes/immutable/parent</code> | PASS |

<a id="on-8"></a>

### 8. object.test

**PASS** · exit 0 · 9 TAP results · 9 passed · UID 2000 · <code>entry-00007.log</code>

```sh
/usr/libexec/installed-tests/json-glib-1.0/object
```


| Case | Result |
|---|---|
| <code>/object/empty-object</code> | PASS |
| <code>/object/add-member</code> | PASS |
| <code>/object/set-member</code> | PASS |
| <code>/object/get-member-default</code> | PASS |
| <code>/object/remove-member</code> | PASS |
| <code>/object/foreach-member</code> | PASS |
| <code>/object/iter</code> | PASS |
| <code>/object/ordered-iter</code> | PASS |
| <code>/object/empty-member</code> | PASS |

<a id="on-9"></a>

### 9. parser.test

**PASS** · exit 0 · 18 TAP results · 18 passed · UID 2000 · <code>entry-00008.log</code>

```sh
/usr/libexec/installed-tests/json-glib-1.0/parser
```


| Case | Result |
|---|---|
| <code>/parser/empty-string</code> | PASS |
| <code>/parser/base-value</code> | PASS |
| <code>/parser/empty-array</code> | PASS |
| <code>/parser/simple-array</code> | PASS |
| <code>/parser/nested-array</code> | PASS |
| <code>/parser/empty-object</code> | PASS |
| <code>/parser/simple-object</code> | PASS |
| <code>/parser/nested-object</code> | PASS |
| <code>/parser/assignment</code> | PASS |
| <code>/parser/unicode-escape</code> | PASS |
| <code>/parser/stream-sync</code> | PASS |
| <code>/parser/stream-async</code> | PASS |
| <code>/parser/multiple-roots</code> | PASS |
| <code>/parser/extensions</code> | PASS |
| <code>/parser/string-extensions</code> | PASS |
| <code>/parser/mapped</code> | PASS |
| <code>/parser/mapped/file-error</code> | PASS |
| <code>/parser/mapped/json-error</code> | PASS |

<a id="on-10"></a>

### 10. path.test

**PASS** · exit 0 · 32 TAP results · 32 passed · UID 2000 · <code>entry-00009.log</code>

```sh
/usr/libexec/installed-tests/json-glib-1.0/path
```


| Case | Result |
|---|---|
| <code>/path/expressions/valid/1</code> | PASS |
| <code>/path/expressions/valid/2</code> | PASS |
| <code>/path/expressions/valid/3</code> | PASS |
| <code>/path/expressions/valid/4</code> | PASS |
| <code>/path/expressions/valid/5</code> | PASS |
| <code>/path/expressions/valid/6</code> | PASS |
| <code>/path/expressions/valid/7</code> | PASS |
| <code>/path/expressions/valid/8</code> | PASS |
| <code>/path/expressions/valid/9</code> | PASS |
| <code>/path/expressions/valid/10</code> | PASS |
| <code>/path/expressions/valid/11</code> | PASS |
| <code>/path/expressions/valid/12</code> | PASS |
| <code>/path/expressions/valid/13</code> | PASS |
| <code>/path/expressions/invalid/1</code> | PASS |
| <code>/path/expressions/invalid/2</code> | PASS |
| <code>/path/expressions/invalid/3</code> | PASS |
| <code>/path/expressions/invalid/4</code> | PASS |
| <code>/path/expressions/invalid/5</code> | PASS |
| <code>/path/expressions/invalid/6</code> | PASS |
| <code>/path/expressions/invalid/7</code> | PASS |
| <code>/path/match/1</code> | PASS |
| <code>/path/match/2</code> | PASS |
| <code>/path/match/3</code> | PASS |
| <code>/path/match/4</code> | PASS |
| <code>/path/match/5</code> | PASS |
| <code>/path/match/6</code> | PASS |
| <code>/path/match/7</code> | PASS |
| <code>/path/match/8</code> | PASS |
| <code>/path/match/9</code> | PASS |
| <code>/path/match/10</code> | PASS |
| <code>/path/match/11</code> | PASS |
| <code>/path/match/12</code> | PASS |

<a id="on-11"></a>

### 11. reader.test

**PASS** · exit 0 · 6 TAP results · 6 passed · UID 2000 · <code>entry-00010.log</code>

```sh
/usr/libexec/installed-tests/json-glib-1.0/reader
```


| Case | Result |
|---|---|
| <code>/reader/base-array</code> | PASS |
| <code>/reader/base-object</code> | PASS |
| <code>/reader/level</code> | PASS |
| <code>/reader/null-value</code> | PASS |
| <code>/reader/bom</code> | PASS |
| <code>/reader/currrent-node</code> | PASS |

<a id="on-12"></a>

### 12. serialize-complex.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00011.log</code>

```sh
/usr/libexec/installed-tests/json-glib-1.0/serialize-complex
```


| Case | Result |
|---|---|
| <code>/serialize/gobject-boxed</code> | PASS |

<a id="on-13"></a>

### 13. serialize-full.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00012.log</code>

```sh
/usr/libexec/installed-tests/json-glib-1.0/serialize-full
```


| Case | Result |
|---|---|
| <code>/deserialize/json-to-gobject</code> | PASS |

<a id="on-14"></a>

### 14. serialize-simple.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00013.log</code>

```sh
/usr/libexec/installed-tests/json-glib-1.0/serialize-simple
```


| Case | Result |
|---|---|
| <code>/serialize/gobject</code> | PASS |


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/json-glib-1.10.8-3.1.nor.it20261201on.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' json-glib
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V json-glib
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libjson-glib-1.0.so.0'"'"'); print("library load OK")'
```

</details>
