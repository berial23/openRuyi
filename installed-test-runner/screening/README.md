# installed-tests 源码包筛选工具

从 openRuyi 全量源码包的构建配置中识别测试安装选项，结合配置能力复核、范围规则和构建验证结果，生成候选清单。命令行入口为 `scan.py`。

## 筛选流程与结果

```mermaid
flowchart TD
    A["全量源码包：6,688 包"] -->|初筛脚本 scan.py| B["初筛通过：243 包"]
    B -->|复核安装配置、安装规则和构建入口| C["复核通过：36 包"]
    C -->|排除静态支持库 2 包、暂缓 4 包、排除构建失败 1 包| D["最终纳入：29 包"]
    D --> E["宏修改：26 包"]
    D --> F["原 SPEC 验证：3 包"]
```

**全量源码包 → 初筛 243 包 → 复核 36 包 → 最终纳入 29 包。**

复核通过的 36 包具备明确的测试安装配置及安装规则，再按以下条件确定最终范围：

| 处理 | 包名 | 原因 |
|---|---|---|
| 排除 2 包 | SDL2、SDL3 | 现有 test 内容提供静态测试支持库，筛选目标为可安装运行的测试程序。 |
| 暂缓 4 包 | bolt、libinput、python-torch、xdg-desktop-portal | 既有 `test`/`tests` 宏同时控制构建期 `%check` 或 `%meson_test`。 |
| 构建失败排除 1 包 | mariadb | x86_64、riscv64 的 tests OFF/ON 构建均在 CTest 阶段失败。 |

**36 − 2 − 4 − 1 = 29。** 最终范围包含 26 个宏修改包，以及 colord、glib、gtk3 三个原 SPEC 验证包。这三个包已有所需安装开关，直接验证社区 SPEC。

各包的构建和安装测试结果见[评审报告分支](https://github.com/berial23/openRuyi/tree/test-reports/installed-tests-reviewer-guide-20261214)；MariaDB 的排除依据见[构建失败报告](https://github.com/berial23/openRuyi/blob/test-reports/installed-tests-reviewer-guide-20261214/mariadb/README.md)。

## 筛选规则

### 全量枚举与初筛

枚举全部 `SPECS/<包名>/<包名>.spec`，解析版本、Source 声明、源码校验值和构建系统，读取源码归档、配置快照及本地 Source 文件中的构建配置。

识别内容包括：

- `installed_tests`、`installed-tests`、`install-tests`、`INSTALL_TEST(S)`、`TEST_*_INSTALL` 等配置名及说明文字。
- qmake `CONFIG+=install_tests`、Autotools `--enable-ptest`、GIMP `file-plug-ins-test` 等配置形式。
- Meson、CMake、Autotools、Make、Waf、qmake、Cargo、Python、Perl、SCons、Bazel、GN/GYP、MSBuild、Gradle、Mozilla 等构建配置文件。

初筛记录相关命中及其文件位置、行号和上下文，包括内嵌依赖中的命中，供复核时判断归属。本基线得到 **243 个候选包**。

### 配置能力复核

候选包须同时满足：

1. 当前打包版本的上游提供专门的测试安装配置。
2. 该配置具有实际安装本软件测试程序或测试套件的规则。
3. 当前 SPEC 使用对应的构建入口。

通用 `BUILD_TESTS` 开关、单独的安装目标、安装路径，以及框架、夹具或安装行为验证用例，分别归类记录。符合专门测试安装配置要求的包共 **36 个**。

### 确定处理范围

按静态支持库用途、既有宏与构建检查的关系、双架构构建复现结果筛选，确定最终 **29 包**。

宏修改规则：

- 新增开关使用 `%bcond tests 0`；已有开关沿用名称和默认值。
- 宏覆盖测试安装配置、新增依赖、安装操作和文件清单。
- 保持既有包结构、文件归属及 `test`/`tests` 命名。
- 新增安装宏与构建期检查分开控制；已有宏同时控制构建检查的包暂缓操作。
- 已有安装配置符合要求的包进入原 SPEC 验证通道。

## 候选分级与处理顺序

| 分级 | 识别依据 |
|---|---|
| A | 具有明确测试安装配置及原生安装规则，进入 36 包复核通过清单。 |
| B | 通用编译或组合开关联动安装。 |
| C | 安装目标、路径或运行标记。 |
| D | 安装行为验证、依赖、框架、夹具、名称误报或构建入口不匹配。 |
| U | 输入待人工复核。 |

| 优先级 | 处理方式 |
|---|---|
| P0 | 补充人工复核。 |
| P1 | 处理最终范围中的 26 个宏修改包。 |
| P2 | 暂缓 4 个既有宏控制构建检查的包。 |
| P3 | 对已有配置符合要求的 3 包进行原 SPEC 验证，计入最终 29 包。 |
| P4 | 排除静态支持库、构建失败或不满足配置要求的包。 |

逐包分级、优先级及识别依据见 [CANDIDATES.md](CANDIDATES.md)；命中上下文和源码身份见 [report.json](results/replay/report.json)。

## 使用方法

### 环境

- Python 3.9 或更新版本，使用 Python 标准库。
- 扫描仓库时需要 Git 和源码下载网络。
- tar、gzip、bzip2、xz、zip、newc cpio 可直接读取；lzip、zstd 等格式通过系统 `libarchive` 读取。

### 获取完整工具

本工具位于[安装后测试运行器](https://github.com/berial23/openRuyi/tree/test-reports/installed-tests-reviewer-guide-20261214/installed-test-runner)的 `screening/` 子目录。在空目录中执行：

```sh
base=https://raw.githubusercontent.com/berial23/openRuyi/test-reports/installed-tests-reviewer-guide-20261214/installed-test-runner/screening/
curl -fsSLo download-screening.py "${base}download.py"
python3 download-screening.py --destination screening
cd screening
```

下载器按 [SHA256SUMS](SHA256SUMS) 获取并校验代码、清单、结果和配置快照，重复运行可接续下载。

### 复现筛选结果

在本目录执行：

```sh
python3 scan.py verify
python3 scan.py replay --expect-candidates 243
```

配置快照以 gzip 分片保存在 `snapshots/parts/`；首次使用时自动校验分片、还原 SQLite 并核对完整 SHA256。`verify` 校验输入快照；`replay` 读取配置文本、验证 SHA256 并运行初筛规则，再关联复核结果和范围规则。`--expect-candidates 243` 检查输出数量。

默认输出到 `results/replay/`，也可通过 `--output` 指定目录：

| 文件 | 内容 |
|---|---|
| [CANDIDATES.md](results/replay/CANDIDATES.md) | 243 包的分级、优先级和审查依据。 |
| [report.json](results/replay/report.json) | 命中行号、上下文、SHA256、复核结论及筛选统计。 |
| [candidates.txt](results/replay/candidates.txt) | 初筛 243 包。 |
| [qualified-matching-review.txt](results/replay/qualified-matching-review.txt) | 复核通过的 36 包。 |
| [final-candidates-matching-review.txt](results/replay/final-candidates-matching-review.txt) | 最终纳入的 29 包。 |
| [modified-recipes-matching-review.txt](results/replay/modified-recipes-matching-review.txt) | 26 个宏修改包。 |
| [original-spec-validation-matching-review.txt](results/replay/original-spec-validation-matching-review.txt) | 3 个原 SPEC 验证包。 |

包名文本使用“、”分隔。`scripts/audit_delivery.py` 核对筛选统计、包名集合、文档和文件校验值；使用 `--archive /path/to/installed-tests-screening-toolkit.zip` 可一并校验压缩包。

### 扫描指定仓库

准备含 `SPECS/<包名>/<包名>.spec` 的仓库，执行：

```sh
python3 scan.py scan \
  --repo /absolute/path/to/openRuyi \
  --output results/new-baseline \
  --cache /absolute/path/to/source-cache \
  --workers 6
```

扫描器枚举全部 SPEC，校验并复用归档缓存，按需从公开源码缓存和上游地址下载源码。SPEC 中的宏采用静态解析。

更新仓库后，候选数量随包版本和配置变化。SPEC 与源码身份匹配的包复用已保存的复核结论，其余候选进入 `U/P0`。

| 选项 | 用途 |
|---|---|
| `--offline` | 使用本地归档缓存。 |
| `--package signon` | 选择单包调试；可重复指定。 |
| `--refresh` | 重新生成包的扫描记录。 |
| `--timeout 120` | 设置网络读取超时，默认 60 秒。 |
| `--max-download-mib 256` | 设置单个下载的体积上限，默认不限。 |

归档缓存按 `<cache>/<包名>/Source0.archive` 存放。校验采用 SPEC 中的 SHA256；未指定时记录公开源码目录 MD5 和下载内容 SHA256。

获取、校验或格式读取待解决的输入记录为 `unresolved`，可在准备好输入后重新运行。

| 退出码 | 含义 |
|---|---|
| 0 | 扫描或复现完成。 |
| 1 | 输入或完整性错误。 |
| 2 | 存在待解决的源码获取、校验或格式读取问题。 |

### 查看配置和运行自测

```sh
python3 scan.py evidence --package signon
python3 scan.py evidence --package signon --member signond-VERSION_8.61/tests/tests.pri
python3 -m unittest discover -s tests -v
python3 scripts/audit_delivery.py
```

## 输入数据与名单

扫描基线为社区提交 `b030eec1836d4133a5231b66971cfc898f38ce17`，包含 **6,688 个源码包、7,635 个 Source 声明**。

配置快照保存 203,760 个配置文件引用、551 个本地输入引用和 6,688 份 SPEC，按 SHA256 去重、压缩存放于 SQLite 数据库。复现使用快照记录的文件集合，各包的读取方式和提取范围保存在 `evidence_sources`。预编译包、数据包的分类依据见 [nonbuilding-scopes.json](data/nonbuilding-scopes.json)。

可直接使用的名单：

- [初筛 243 包](curated/initial_candidates_243.txt)
- [复核通过 36 包](curated/reviewed_capability_36.txt)
- [最终纳入 29 包](curated/final_candidates_29.txt)（[JSON](curated/final_candidates_29.json)）
- [宏修改 26 包](curated/modified_recipe_candidates_26.txt)
- [原 SPEC 验证 3 包](curated/validation_only_3.txt)
- [暂缓 4 包](curated/deferred_4.txt)
- [静态支持库排除 2 包](curated/static_support_exclusions_2.txt)
- [构建失败排除 1 包](curated/build_reproduction_exclusions_1.txt)

完整范围与筛选统计见 [scope.json](data/scope.json)。各包的构建和安装测试结果由评审报告记录。

## 目录结构

```text
scan.py                   命令行入口
scanner/                  识别规则、源码读取和报告生成
snapshots/                配置快照及校验清单
data/                     复核结论、分级和范围规则
curated/                  包名清单和 JSON
results/replay/           筛选结果及命中依据
provenance/               配置复核依据和验证记录
scripts/                  清单导出及快照制作工具
tests/                    自测
```

工具许可见 [LICENSE](LICENSE)。源码配置文本保留各上游文件的版权和许可声明。
