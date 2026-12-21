# gtk3 3.24.52 — installation validation

This report covers the unchanged openRuyi SPEC with `%bcond tests 0`. Each architecture was tested in fresh openRuyi Creek containers with optional test installation disabled and enabled.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 64 passed; 4 failed; 1 passed with upstream skips |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 64 passed; 4 failed; 1 passed with upstream skips |

## Findings and limits

Both architectures had the same four failures. The affected entries were `displayclose.test`, `test-settings.test`, `accessibility-dump` and `state-record`. The test output for `test-settings.test` reported a failure even though the process returned 0. The other 65 entries passed, including `icontheme.test` with upstream skips.

## Installed test results

The tables list the upstream test entries and process exit codes for builds with tests enabled. A passing entry can include skipped subtests.

<a id="x86_64-off"></a>

### x86_64 with tests disabled

Installation and smoke checks passed. The optional test files were absent.

<a id="x86_64-on"></a>

### x86_64 with tests enabled

| Test entry | Result | Exit code |
|---|---|---:|
| `displayclose.test` | Failed | 134 |
| `icontheme.test` | Passed with upstream skips | 0 |
| `test-settings.test` | Failed | 0 |
| `accessibility-dump` | Failed | 1 |
| `state-record` | Failed | 1 |
| `a11ychildren.test` | Passed | 0 |
| `a11yderive.test` | Passed | 0 |
| `a11ymisc.test` | Passed | 0 |
| `a11ytext.test` | Passed | 0 |
| `a11ytree.test` | Passed | 0 |
| `a11yutil.test` | Passed | 0 |
| `a11yvalue.test` | Passed | 0 |
| `accel.test` | Passed | 0 |
| `accessible.test` | Passed | 0 |
| `action.test` | Passed | 0 |
| `adjustment.test` | Passed | 0 |
| `autotestkeywords.test` | Passed | 0 |
| `bitmask.test` | Passed | 0 |
| `builder.test` | Passed | 0 |
| `builderparser.test` | Passed | 0 |
| `cellarea.test` | Passed | 0 |
| `check-cursor-names.test` | Passed | 0 |
| `check-icon-names.test` | Passed | 0 |
| `clipboard.test` | Passed | 0 |
| `css/api.test` | Passed | 0 |
| `css/nodes/test-css-nodes.test` | Passed | 0 |
| `css/parser/test-css-parser.test` | Passed | 0 |
| `css/style/test-css-style.test` | Passed | 0 |
| `cssprovider.test` | Passed | 0 |
| `defaultvalue.test` | Passed | 0 |
| `entry.test` | Passed | 0 |
| `firefox-stylecontext.test` | Passed | 0 |
| `floating.test` | Passed | 0 |
| `focus.test` | Passed | 0 |
| `gestures.test` | Passed | 0 |
| `grid.test` | Passed | 0 |
| `gtkmenu.test` | Passed | 0 |
| `keyhash.test` | Passed | 0 |
| `listbox.test` | Passed | 0 |
| `no-gtk-init.test` | Passed | 0 |
| `notify.test` | Passed | 0 |
| `object.test` | Passed | 0 |
| `objects-finalize.test` | Passed | 0 |
| `papersize.test` | Passed | 0 |
| `rbtree.test` | Passed | 0 |
| `recentmanager.test` | Passed | 0 |
| `regression-tests.test` | Passed | 0 |
| `revealer-size.test` | Passed | 0 |
| `scrolledwindow.test` | Passed | 0 |
| `spinbutton.test` | Passed | 0 |
| `stylecontext.test` | Passed | 0 |
| `templates.test` | Passed | 0 |
| `test-simplify.test` | Passed | 0 |
| `textbuffer.test` | Passed | 0 |
| `textiter.test` | Passed | 0 |
| `treemodel.test` | Passed | 0 |
| `treepath.test` | Passed | 0 |
| `treeview.test` | Passed | 0 |
| `typename.test` | Passed | 0 |
| `window.test` | Passed | 0 |
| `cairo` | Passed | 0 |
| `display` | Passed | 0 |
| `encoding` | Passed | 0 |
| `keysyms` | Passed | 0 |
| `rectangle` | Passed | 0 |
| `rgba` | Passed | 0 |
| `seat` | Passed | 0 |
| `tree-performance` | Passed | 0 |
| `visual` | Passed | 0 |

<a id="riscv64-off"></a>

### riscv64 with tests disabled

Installation and smoke checks passed. The optional test files were absent.

<a id="riscv64-on"></a>

### riscv64 with tests enabled

| Test entry | Result | Exit code |
|---|---|---:|
| `displayclose.test` | Failed | 134 |
| `icontheme.test` | Passed with upstream skips | 0 |
| `test-settings.test` | Failed | 0 |
| `accessibility-dump` | Failed | 1 |
| `state-record` | Failed | 1 |
| `a11ychildren.test` | Passed | 0 |
| `a11yderive.test` | Passed | 0 |
| `a11ymisc.test` | Passed | 0 |
| `a11ytext.test` | Passed | 0 |
| `a11ytree.test` | Passed | 0 |
| `a11yutil.test` | Passed | 0 |
| `a11yvalue.test` | Passed | 0 |
| `accel.test` | Passed | 0 |
| `accessible.test` | Passed | 0 |
| `action.test` | Passed | 0 |
| `adjustment.test` | Passed | 0 |
| `autotestkeywords.test` | Passed | 0 |
| `bitmask.test` | Passed | 0 |
| `builder.test` | Passed | 0 |
| `builderparser.test` | Passed | 0 |
| `cellarea.test` | Passed | 0 |
| `check-cursor-names.test` | Passed | 0 |
| `check-icon-names.test` | Passed | 0 |
| `clipboard.test` | Passed | 0 |
| `css/api.test` | Passed | 0 |
| `css/nodes/test-css-nodes.test` | Passed | 0 |
| `css/parser/test-css-parser.test` | Passed | 0 |
| `css/style/test-css-style.test` | Passed | 0 |
| `cssprovider.test` | Passed | 0 |
| `defaultvalue.test` | Passed | 0 |
| `entry.test` | Passed | 0 |
| `firefox-stylecontext.test` | Passed | 0 |
| `floating.test` | Passed | 0 |
| `focus.test` | Passed | 0 |
| `gestures.test` | Passed | 0 |
| `grid.test` | Passed | 0 |
| `gtkmenu.test` | Passed | 0 |
| `keyhash.test` | Passed | 0 |
| `listbox.test` | Passed | 0 |
| `no-gtk-init.test` | Passed | 0 |
| `notify.test` | Passed | 0 |
| `object.test` | Passed | 0 |
| `objects-finalize.test` | Passed | 0 |
| `papersize.test` | Passed | 0 |
| `rbtree.test` | Passed | 0 |
| `recentmanager.test` | Passed | 0 |
| `regression-tests.test` | Passed | 0 |
| `revealer-size.test` | Passed | 0 |
| `scrolledwindow.test` | Passed | 0 |
| `spinbutton.test` | Passed | 0 |
| `stylecontext.test` | Passed | 0 |
| `templates.test` | Passed | 0 |
| `test-simplify.test` | Passed | 0 |
| `textbuffer.test` | Passed | 0 |
| `textiter.test` | Passed | 0 |
| `treemodel.test` | Passed | 0 |
| `treepath.test` | Passed | 0 |
| `treeview.test` | Passed | 0 |
| `typename.test` | Passed | 0 |
| `window.test` | Passed | 0 |
| `cairo` | Passed | 0 |
| `display` | Passed | 0 |
| `encoding` | Passed | 0 |
| `keysyms` | Passed | 0 |
| `rectangle` | Passed | 0 |
| `rgba` | Passed | 0 |
| `seat` | Passed | 0 |
| `tree-performance` | Passed | 0 |
| `visual` | Passed | 0 |

## Source revision

Upstream commit [`1adeed772015`](https://github.com/openRuyi-Project/openRuyi/commit/1adeed772015c2d82090029aa5163dc5a6797a99) · SPEC SHA-256 `fa1c56e1139a55338341b2e9fdcc5ffec6842a903b3111e5c9fc473d23c2d06f`
