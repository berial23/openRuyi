# Installed-test validation reports

[Installed-test runner and usage guide](installed-test-runner/README.md) · [运行器使用说明](installed-test-runner/README.zh-CN.md) · [Runner self-tests](installed-test-runner/README.md#self-tests) · [运行器九项自测](installed-test-runner/README.zh-CN.md#self-tests) · [Download the runner bundle](https://raw.githubusercontent.com/berial23/openRuyi/test-reports/installed-tests-reviewer-guide-20261214/installed-test-runner/installed-test-runner.tar.gz)

[JSON index](report-index.json) · [Scripts and logs](artifacts/README.md)

Each package links to one report covering x86_64 and riscv64 with tests OFF and ON. The tables summarize the primary tests ON configuration. Open each package for OFF and ON, individual commands and reported cases. Passed entries can include skipped subtests. Limited entries need hardware, data, resources or manual interaction.

## Submitted pull requests (27)

[OBS and repository validation](OBS-review.md) covers the 25 open packages under review. Mesa, libqb and the unchanged SPECs retain their earlier records.

| Package | Version | PR | x86_64 | riscv64 |
|---|---|---|---|---|
| [dbus](dbus/README.md) | 1.16.6 (candidate) | [#2002](https://github.com/openRuyi-Project/openRuyi/pull/2002) | [65 entries (64 passed, 1 limited) · 477 cases (400 passed, 77 skipped)](dbus/x86_64-commands-and-output.md) | [Install failed](dbus/riscv64-commands-and-output.md) |
| [gcab](gcab/README.md) | 1.6 | [#2161](https://github.com/openRuyi-Project/openRuyi/pull/2161) | [1 entry (1 passed) · 13 cases (13 passed)](gcab/x86_64-commands-and-output.md) | [1 entry (1 passed) · 13 cases (13 passed)](gcab/riscv64-commands-and-output.md) |
| [gdk-pixbuf](gdk-pixbuf/README.md) | 2.44.8 | [#2160](https://github.com/openRuyi-Project/openRuyi/pull/2160) | [23 entries (23 passed) · 343 cases (319 passed, 24 skipped)](gdk-pixbuf/x86_64-commands-and-output.md) | [23 entries (23 passed) · 343 cases (319 passed, 24 skipped)](gdk-pixbuf/riscv64-commands-and-output.md) |
| [gimp](gimp/README.md) | 3.2.0 | [#2181](https://github.com/openRuyi-Project/openRuyi/pull/2181) | [5 entries (2 passed, 3 failed) · 1,588 cases (1,466 passed, 122 failed)](gimp/x86_64-commands-and-output.md) | [5 entries (1 passed, 2 failed, 2 limited) · 1,578 cases (1,458 passed, 120 failed)](gimp/riscv64-commands-and-output.md) |
| [glib-networking](glib-networking/README.md) | 2.80.1 | [#2162](https://github.com/openRuyi-Project/openRuyi/pull/2162) | [4 entries (4 passed) · 91 cases (90 passed, 1 skipped)](glib-networking/x86_64-commands-and-output.md) | [4 entries (4 passed) · 91 cases (90 passed, 1 skipped)](glib-networking/riscv64-commands-and-output.md) |
| [graphene](graphene/README.md) | 1.10.8 | [#2171](https://github.com/openRuyi-Project/openRuyi/pull/2171) | [19 entries (19 passed) · 647 cases (647 passed)](graphene/x86_64-commands-and-output.md) | [19 entries (19 passed) · 640 cases (640 passed)](graphene/riscv64-commands-and-output.md) |
| [hdf5](hdf5/README.md) | 2.3.0 | [#2164](https://github.com/openRuyi-Project/openRuyi/pull/2164) | [2 entries (2 passed) · 1,144 cases (1,082 passed, 62 skipped)](hdf5/x86_64-commands-and-output.md) | [2 entries (2 passed) · 1,144 cases (1,082 passed, 62 skipped)](hdf5/riscv64-commands-and-output.md) |
| [ibus](ibus/README.md) | 1.5.35 | [#2175](https://github.com/openRuyi-Project/openRuyi/pull/2175) | [16 entries (14 passed, 1 skipped, 1 limited) · 54 cases (53 passed, 1 skipped)](ibus/x86_64-commands-and-output.md) | [16 entries (14 passed, 1 skipped, 1 limited) · 54 cases (50 passed, 4 skipped)](ibus/riscv64-commands-and-output.md) |
| [json-glib](json-glib/README.md) | 1.10.8 | [#2165](https://github.com/openRuyi-Project/openRuyi/pull/2165) | [14 entries (14 passed) · 240 cases (240 passed)](json-glib/x86_64-commands-and-output.md) | [14 entries (14 passed) · 240 cases (240 passed)](json-glib/riscv64-commands-and-output.md) |
| [kpipewire](kpipewire/README.md) | 6.8.2 | [#2177](https://github.com/openRuyi-Project/openRuyi/pull/2177) | [3 entries (3 limited)](kpipewire/x86_64-commands-and-output.md) | [3 entries (3 limited)](kpipewire/riscv64-commands-and-output.md) |
| [kronosnet](kronosnet/README.md) | 1.33 | [#2176](https://github.com/openRuyi-Project/openRuyi/pull/2176) | [79 entries (78 passed, 1 limited)](kronosnet/x86_64-commands-and-output.md) | [79 entries (79 passed)](kronosnet/riscv64-commands-and-output.md) |
| [libdrm](libdrm/README.md) | 2.4.134 | [#2099](https://github.com/openRuyi-Project/openRuyi/pull/2099) | [19 entries (3 passed, 16 limited)](libdrm/x86_64-commands-and-output.md) | [19 entries (3 passed, 16 limited)](libdrm/riscv64-commands-and-output.md) |
| [libqb](libqb/README.md) | 2.0.9 | [#2166](https://github.com/openRuyi-Project/openRuyi/pull/2166) | 10 passed | 10 passed |
| [libsoup](libsoup/README.md) | 3.7.1 | [#2167](https://github.com/openRuyi-Project/openRuyi/pull/2167) | [36 entries (36 passed) · 562 cases (541 passed, 21 skipped)](libsoup/x86_64-commands-and-output.md) | [36 entries (36 passed) · 562 cases (541 passed, 21 skipped)](libsoup/riscv64-commands-and-output.md) |
| [llama-cpp](llama-cpp/README.md) | 1.2.0 (candidate) | [#2179](https://github.com/openRuyi-Project/openRuyi/pull/2179) | [51 entries (46 passed, 4 failed, 1 limited) · 1,232 cases (1,215 passed, 4 failed, 13 skipped)](llama-cpp/x86_64-commands-and-output.md) | [51 entries (46 passed, 4 failed, 1 limited) · 1,232 cases (1,215 passed, 4 failed, 13 skipped)](llama-cpp/riscv64-commands-and-output.md) |
| [mariadb](mariadb/README.md) | 11.8.10 (candidate) | [#2183](https://github.com/openRuyi-Project/openRuyi/pull/2183) | [2 entries (1 passed, 1 failed) · 19 cases (19 passed)](mariadb/x86_64-commands-and-output.md) | [2 entries (1 passed, 1 failed) · 19 cases (19 passed)](mariadb/riscv64-commands-and-output.md) |
| [mesa](mesa/README.md) | 26.3.2 | [#2100](https://github.com/openRuyi-Project/openRuyi/pull/2100) | 9 limited | 9 limited |
| [opencv](opencv/README.md) | 5.1.0 | [#2178](https://github.com/openRuyi-Project/openRuyi/pull/2178) | [16 entries (14 passed, 2 failed) · 46,934 cases (46,878 passed, 56 failed)](opencv/x86_64-commands-and-output.md) | [16 entries (10 passed, 5 failed, 1 timed out) · 24,614 cases (24,552 passed, 59 failed, 1 timed out, 2 incomplete)](opencv/riscv64-commands-and-output.md) |
| [pipewire](pipewire/README.md) | 1.5.84 | [#2102](https://github.com/openRuyi-Project/openRuyi/pull/2102) | [59 entries (22 passed, 1 failed, 36 limited)](pipewire/x86_64-commands-and-output.md) | [59 entries (22 passed, 1 failed, 36 limited)](pipewire/riscv64-commands-and-output.md) |
| [python-dbus-python](python-dbus-python/README.md) | 1.5.1 | [#2169](https://github.com/openRuyi-Project/openRuyi/pull/2169) | [8 entries (8 passed) · 12 cases (11 passed, 1 skipped)](python-dbus-python/x86_64-commands-and-output.md) | [8 entries (8 passed) · 12 cases (11 passed, 1 skipped)](python-dbus-python/riscv64-commands-and-output.md) |
| [python-pyside6](python-pyside6/README.md) | 6.12.0 | [#2184](https://github.com/openRuyi-Project/openRuyi/pull/2184) | [38 entries (37 passed, 1 failed) · 320 cases (318 passed, 1 failed, 1 expected failure)](python-pyside6/x86_64-commands-and-output.md) | [38 entries (37 passed, 1 failed) · 320 cases (318 passed, 1 failed, 1 expected failure)](python-pyside6/riscv64-commands-and-output.md) |
| [python-torch-ruyiai](python-torch-ruyiai/README.md) | 2.15.0~a0+git20260921.6d667e1 | [#2186](https://github.com/openRuyi-Project/openRuyi/pull/2186) | [124 entries (122 passed, 1 failed, 1 timed out) · 3,594 cases (3,576 passed, 12 failed, 4 skipped, 1 timed out, 1 incomplete)](python-torch-ruyiai/x86_64-commands-and-output.md) | [124 entries (122 passed, 2 failed) · 4,157 cases (4,151 passed, 6 skipped)](python-torch-ruyiai/riscv64-commands-and-output.md) |
| [rtkit](rtkit/README.md) | 0.14 | [#2101](https://github.com/openRuyi-Project/openRuyi/pull/2101) | [1 entry (1 failed)](rtkit/x86_64-commands-and-output.md) | [1 entry (1 passed)](rtkit/riscv64-commands-and-output.md) |
| [signon](signon/README.md) | 8.61 | [#2170](https://github.com/openRuyi-Project/openRuyi/pull/2170) | [8 entries (8 passed) · 112 cases (106 passed, 6 skipped)](signon/x86_64-commands-and-output.md) | [8 entries (8 passed) · 112 cases (106 passed, 6 skipped)](signon/riscv64-commands-and-output.md) |
| [strace](strace/README.md) | 6.19 | [#2182](https://github.com/openRuyi-Project/openRuyi/pull/2182) | [1,467 entries (1,260 passed, 8 failed, 199 skipped)](strace/x86_64-commands-and-output.md) | [1,467 entries (1,211 passed, 6 failed, 250 skipped)](strace/riscv64-commands-and-output.md) |
| [systemd](systemd/README.md) | 262.2 (candidate) | [#2003](https://github.com/openRuyi-Project/openRuyi/pull/2003) | [810 entries (370 passed, 2 failed, 21 skipped, 1 timed out, 416 limited)](systemd/x86_64-commands-and-output.md) | [OBS failed](systemd/riscv64-commands-and-output.md) |
| [upower](upower/README.md) | 1.91.5 | [#2174](https://github.com/openRuyi-Project/openRuyi/pull/2174) | [Install failed](upower/x86_64-commands-and-output.md) | [Install failed](upower/riscv64-commands-and-output.md) |

## Unchanged SPECs (3)

These packages already provide the test switch. Their reports cover the upstream SPEC directly.

| Package | Version | x86_64 | riscv64 |
|---|---|---|---|
| [colord](colord/README.md) | 1.4.8 | 2 passed | 2 passed |
| [glib](glib/README.md) | 2.90.2 | 342 passed, 1 skipped | 342 passed, 1 skipped |
| [gtk3](gtk3/README.md) | 3.24.52 | 65 passed, 4 failed | 65 passed, 4 failed |
