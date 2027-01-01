# python-pyside6 · Installed tests

| Architecture | Test results |
|---|---|
| [x86_64](x86_64-commands-and-output.md) | OFF · 1 entry (1 failed) · 1 case (1 failed)<br>ON · 38 entries (37 passed, 1 failed) · 319 cases (318 passed, 1 failed) |
| [riscv64](riscv64-commands-and-output.md) | OFF · 1 entry (1 failed) · 1 case (1 failed)<br>ON · 38 entries (37 passed, 1 failed) · 319 cases (318 passed, 1 failed) |

All 37 optional programs passed. The existing `qtpy2cpp` test failed with both settings because Python lacks `ast.NameConstant`. Qt marked `testTable(testBrokenTable)` as passed after an expected assertion failure.

[Scripts and logs](appendix.md)

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a><a id="findings"></a><a id="environment"></a><a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a><a id="x86_64-off"></a><a id="x86_64-on"></a><a id="riscv64-off"></a><a id="riscv64-on"></a>
