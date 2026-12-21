# Installed-test validation reports

[Installed-test runner and usage guide](installed-test-runner/README.md) · [运行器使用说明](installed-test-runner/README.zh-CN.md) · [Runner self-tests](installed-test-runner/README.md#self-tests) · [运行器九项自测](installed-test-runner/README.zh-CN.md#self-tests) · [Download the runner bundle](https://raw.githubusercontent.com/berial23/openRuyi/test-reports/installed-tests-reviewer-guide-20261214/installed-test-runner/installed-test-runner.tar.gz)

[JSON index](report-index.json) · [Scripts and logs](artifacts/README.md)

Each package links to one report covering x86_64 and riscv64 with tests OFF and ON. The tables summarize installed entries with tests ON for the primary build of each package. Passed entries can include skipped subtests. Limited entries need hardware, data, resources or manual interaction.

## Submitted pull requests (27)

| Package | Version | PR | x86_64 | riscv64 |
|---|---|---|---|---|
| [dbus](dbus/README.md) | 1.16.6 | [#2002](https://github.com/openRuyi-Project/openRuyi/pull/2002) | 58 passed, 6 skipped, 1 limited | 57 passed, 1 failed, 6 skipped, 1 limited |
| [gcab](gcab/README.md) | 1.6 | [#2161](https://github.com/openRuyi-Project/openRuyi/pull/2161) | 1 passed | 1 passed |
| [gdk-pixbuf](gdk-pixbuf/README.md) | 2.44.8 | [#2160](https://github.com/openRuyi-Project/openRuyi/pull/2160) | 23 passed | 23 passed |
| [gimp](gimp/README.md) | 3.2.0 | [#2181](https://github.com/openRuyi-Project/openRuyi/pull/2181) | 2 passed, 3 failed | 2 passed, 3 failed |
| [glib-networking](glib-networking/README.md) | 2.80.1 | [#2162](https://github.com/openRuyi-Project/openRuyi/pull/2162) | 4 passed | 4 passed |
| [graphene](graphene/README.md) | 1.10.8 | [#2171](https://github.com/openRuyi-Project/openRuyi/pull/2171) | 19 passed | 19 passed |
| [hdf5](hdf5/README.md) | 2.2.0 | [#2164](https://github.com/openRuyi-Project/openRuyi/pull/2164) | 2 passed | 2 passed |
| [ibus](ibus/README.md) | 1.5.35 | [#2175](https://github.com/openRuyi-Project/openRuyi/pull/2175) | 14 passed, 1 skipped, 1 limited | 14 passed, 1 skipped, 1 limited |
| [json-glib](json-glib/README.md) | 1.10.8 | [#2165](https://github.com/openRuyi-Project/openRuyi/pull/2165) | 14 passed | 14 passed |
| [kpipewire](kpipewire/README.md) | 6.8.2 | [#2177](https://github.com/openRuyi-Project/openRuyi/pull/2177) | 3 limited | 3 limited |
| [kronosnet](kronosnet/README.md) | 1.33 | [#2176](https://github.com/openRuyi-Project/openRuyi/pull/2176) | 78 passed, 1 limited | 79 passed |
| [libdrm](libdrm/README.md) | 2.4.134 | [#2099](https://github.com/openRuyi-Project/openRuyi/pull/2099) | 3 passed, 16 limited | 3 passed, 16 limited |
| [libqb](libqb/README.md) | 2.0.9 | [#2166](https://github.com/openRuyi-Project/openRuyi/pull/2166) | 10 passed | 10 passed |
| [libsoup](libsoup/README.md) | 3.7.1 | [#2167](https://github.com/openRuyi-Project/openRuyi/pull/2167) | 36 passed | 36 passed |
| [llama-cpp](llama-cpp/README.md) | 0.4.1 | [#2179](https://github.com/openRuyi-Project/openRuyi/pull/2179) | 35 passed, 2 failed, 3 limited | 35 passed, 2 failed, 3 limited |
| [mariadb](mariadb/README.md) | 11.8.6 | [#2183](https://github.com/openRuyi-Project/openRuyi/pull/2183) | Build failed | Build failed |
| [mesa](mesa/README.md) | 26.3.1 | [#2100](https://github.com/openRuyi-Project/openRuyi/pull/2100) | 9 limited | 9 limited |
| [opencv](opencv/README.md) | 5.1.0 | [#2178](https://github.com/openRuyi-Project/openRuyi/pull/2178) | 14 passed, 2 failed | 11 passed, 5 failed |
| [pipewire](pipewire/README.md) | 1.5.84 | [#2102](https://github.com/openRuyi-Project/openRuyi/pull/2102) | 22 passed, 1 failed, 36 limited | 22 passed, 1 failed, 36 limited |
| [python-dbus-python](python-dbus-python/README.md) | 1.5.1 | [#2169](https://github.com/openRuyi-Project/openRuyi/pull/2169) | 8 passed | 8 passed |
| [python-pyside6](python-pyside6/README.md) | 6.12.0 | [#2184](https://github.com/openRuyi-Project/openRuyi/pull/2184) | 37 passed, 1 failed | 37 passed, 1 failed |
| [python-torch-ruyiai](python-torch-ruyiai/README.md) | 2.15.0~a0+git20260921.6d667e1 | [#2186](https://github.com/openRuyi-Project/openRuyi/pull/2186) | 122 passed, 1 failed, 1 timed out | 122 passed, 2 tested case by case (620 passed, 3 skipped) |
| [rtkit](rtkit/README.md) | 0.14 | [#2101](https://github.com/openRuyi-Project/openRuyi/pull/2101) | 1 passed | 1 passed |
| [signon](signon/README.md) | 8.61 | [#2170](https://github.com/openRuyi-Project/openRuyi/pull/2170) | 8 passed | 8 passed |
| [strace](strace/README.md) | 6.19 | [#2182](https://github.com/openRuyi-Project/openRuyi/pull/2182) | 1260 passed, 8 failed, 199 skipped | 1211 passed, 6 failed, 250 skipped |
| [systemd](systemd/README.md) | 262.2 | [#2003](https://github.com/openRuyi-Project/openRuyi/pull/2003) | 375 passed, 19 skipped, 416 limited | 375 passed, 19 skipped, 416 limited |
| [upower](upower/README.md) | 1.91.5 | [#2174](https://github.com/openRuyi-Project/openRuyi/pull/2174) | 1 passed | 1 passed |

## Unchanged SPECs (3)

These packages already provide the test switch. Their reports cover the upstream SPEC directly.

| Package | Version | x86_64 | riscv64 |
|---|---|---|---|
| [colord](colord/README.md) | 1.4.8 | 2 passed | 2 passed |
| [glib](glib/README.md) | 2.90.2 | 342 passed, 1 skipped | 342 passed, 1 skipped |
| [gtk3](gtk3/README.md) | 3.24.52 | 65 passed, 4 failed | 65 passed, 4 failed |
