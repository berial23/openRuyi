# openRuyi 安装后测试运行器

[English](README.md) · [运行器自测](#self-tests) · [下载完整工具包](https://raw.githubusercontent.com/berial23/openRuyi/test-reports/installed-tests-reviewer-guide-20261214/installed-test-runner/installed-test-runner.tar.gz) · [单独下载 runner.py](https://raw.githubusercontent.com/berial23/openRuyi/test-reports/installed-tests-reviewer-guide-20261214/installed-test-runner/runner.py) · [SHA-256 校验值](SHA256SUMS)

可以按包名、用例名筛选已安装的测试，统一控制超时，收集日志和 JSON 结果。单文件 [runner.py](runner.py) 适用于 Linux 和 Python 3.9 及以上版本，仅依赖标准库。运行器使用当前用户身份执行命令，请在隔离环境中仅加载可信清单。


源码包筛选：[筛选工具与使用说明](screening/README.md) · [初筛 243 包](screening/curated/initial_candidates_243.txt) · [复核通过 36 包](screening/curated/reviewed_capability_36.txt) · [最终纳入 29 包](screening/curated/final_candidates_29.txt)。

`screening/` 子目录提供完整筛选工具、配置快照与复核结果，可按[下载和复现说明](screening/README.md#使用方法)获取。下方运行器压缩包用于执行已安装测试。

## 快速开始

以下演示无需安装目标 RPM。在装有 curl、tar 和 sha256sum 的环境中，进入空目录后执行。

```sh
base=https://raw.githubusercontent.com/berial23/openRuyi/test-reports/installed-tests-reviewer-guide-20261214/installed-test-runner/
curl -fsSLO "${base}installed-test-runner.tar.gz"
curl -fsSLO "${base}SHA256SUMS"
grep '  installed-test-runner.tar.gz$' SHA256SUMS | sha256sum -c -
tar -xzf installed-test-runner.tar.gz
cd installed-test-runner
python3 runner.py --suite examples/demo.json --list
python3 runner.py --suite examples/demo.json --output test-results
```

[演示清单](examples/demo.json) 包含两个用例。预期输出为 1 项 PASS 和 1 项 SKIP，运行器退出码为 0。输出首行是本次运行目录，包含 results.json 和每项测试的日志。

## 运行已安装的软件包测试

安装启用测试选项的 RPM、运行时依赖和测试数据后，先列举用例。以 gcab 为例，确认上游描述文件已安装在 `/usr/share/installed-tests/libgcab-1.0/`。

```sh
runner=runner.py
python3 "$runner" --suite examples/gcab.json --list
python3 "$runner" --suite examples/gcab.json --case '*self-test*' --timeout 120
```

部署时，把每包的 JSON 和配套脚本随测试内容安装到 `/usr/share/openruyi/installed-tests/`。运行器默认读取该目录顶层的 `*.json`。也可以把清单单独放在验收工具目录，通过 `--suite 文件或目录` 指定，已有 RPM 无需调整。

```sh
python3 "$runner" --list
python3 "$runner" --package 'glib*' --package gcab --case '*network*' --case '*self-test*' -j 2
```

- `--suite` 和 `--inventory 包名=路径` 均可重复，显式指定后停用默认目录。
- `--package` 和 `--case` 区分大小写，支持 shell 通配符。同一参数多次传入取并集，包和用例条件取交集。用引号保护通配符。用例名以 `--list` 为准。
- 按包名、用例名排序，默认串行。独立用例可以用 `--jobs N` 并发。共享服务、端口或固定工作目录的套件请保持串行。
- 默认每例 300 秒。清单的 `timeout` 覆盖默认值，命令行 `--timeout` 覆盖所有选中用例。超时向独立进程组发送 TERM，0.3 秒后发送 KILL，随后继续其他测试。脚本不要另建会话脱离进程组。

## 新包接口

每包一个版本化 JSON。一个用例对应一条参数数组，既可以直接启动二进制，也可以调用包内脚本。

```json
{
  "version": 1,
  "package": "example",
  "cases": [
    {
      "name": "parser/utf8",
      "command": ["sh", "check.sh", "utf8"],
      "cwd": ".",
      "environment": {"LANG": "C.UTF-8"},
      "timeout": 60
    }
  ]
}
```

`name` 在包内唯一。`command` 按参数原样执行，不隐式展开 shell 表达式。`cwd` 默认是清单所在目录，相对路径也以此为基准。`environment` 叠加到当前环境。每例提供独立可写目录 `$OPENRUYI_TEST_WORKDIR`，用于临时数据和附加证据。标准输入关闭，标准输出和错误输出合并直写独立日志。

脚本应返回真实判定，0 表示通过，77 表示上游跳过，其他值表示失败。运行器也识别退出 0 时常见的 TAP 失败行、Bail out 和 GoogleTest 失败汇总。特殊语义由包脚本核验，例如 rtkit 还需验证调度结果。一个命令只产生一个入口结果，内部子测试需要独立筛选时应分别声明。

- [gcab](examples/gcab.json) 展示 `descriptors` 目录。递归读取上游 `*.test` 中的 `[Test] Exec` 和分号分隔的 `TestEnvironment`，以相对路径为用例名。仅指定真正的描述文件目录，避免把同后缀的测试程序当成元数据。会话、显示服务等由调用环境提供。
- [HDF5](examples/hdf5.json) 展示两个入口共用一个脚本。执行前把 `srcdir` 设为已准备好的对应版本测试数据绝对路径。
- [MariaDB](examples/mariadb.json) 展示把上游 `main.select` 映射为单个用例，使用独立 vardir。当前缺少安装验证，属于接入示例。

## 与现有验收流程的边界

运行前请核验 RPM 文件和用例所需的环境。可用 `--inventory` 接收该类流程产生的 `installed-test-inventory.json`，读取 `entries` 中的 `name`、`command`、`environment` 及 `status`。保留 `BLOCKED_*` 分类和原因，仅执行 `PENDING`，不接受已经跑完的结果作输入。清单和上游描述文件默认使用调用者当前目录。

历史清单适合用 `--list` 核对接入。实际执行请使用与当前安装内容和环境匹配的执行前清单。清单没有保存的用户切换、私有 D-Bus、测试数据、硬件、额外环境变量和专用断言，仍需由原有准备流程或包脚本提供。

## 结果与退出码

每次执行在 `--output` 下新建 `run-*/`，默认父目录为 `test-results`。首行打印运行目录。结束时原子写入 `results.json`，包含版本、机器架构、UTC 起止时间、总数、各状态计数和有序的 `results` 数组。如已安装 jq，进入运行目录后可以查询失败和阻塞项。

```sh
jq -r '.results[] | select(.status != "PASS" and .status != "SKIP") |
  [.package, .name, .status, .exit_code, .duration_s, .log_path] | @tsv' results.json
```

`log_path` 相对结果目录。未启动的用例退出码为 null，信号终止时记录负信号值。超时和中断即使进程自行返回 0 仍保留对应状态。不要在测试输出中打印凭据。

| 运行器退出码 | 含义 |
| --- | --- |
| 0 | 列举成功，或仅有 PASS、SKIP |
| 1 | 存在 FAIL、TIMEOUT、ERROR 或 BLOCKED |
| 2 | 参数、清单、结果文件错误或无匹配用例 |
| 130 | 收到中断或终止信号，未完成项记为 CANCELLED |

<a id="self-tests"></a>
## 运行器自测

[基础自测脚本](test_runner.py) 覆盖第 1–5 项，[计划与适配器自测脚本](test_plan.py) 覆盖第 6–9 项。按上方“快速开始”下载并解压完整工具包，进入 `installed-test-runner/` 后执行。需要 Linux、Python 3.9 或更新版本、`sh` 和常用命令行工具，无需目标 RPM、Podman、网络或管理员权限。

```sh
python3 -B -m unittest -v test_runner test_plan
```

全部通过时，每项显示 `ok`，末尾显示 `Ran 9 tests in …s` 和 `OK`，自测进程退出码为 0。单独执行下表任一命令时应显示 `Ran 1 test` 和 `OK`。表中失败、跳过、超时和非零退出码来自刻意构造的样例，判断自测是否成功请看 unittest 的最终结果。临时目录会自动清理。

| # | 测试内容 | 单项命令 | 预期效果 |
|---|---|---|---|
| 1 | 包名和用例筛选、脚本传参与日志 | `python3 -B -m unittest -v test_runner.RunnerTests.test_filter_list_and_script` | 仅列出 first 的 run/test，列举时不创建结果目录。执行时日志依次含 a b yes 和 err，两次运行使用独立工作目录。 |
| 2 | 并发调度和结果分类 | `python3 -B -m unittest -v test_runner.RunnerTests.test_outcomes` | 两个并发任务处理 6 个样例。汇总为 1 PASS、3 FAIL、1 SKIP、1 ERROR，运行器返回 1。保留退出码 5 和 77，命令不存在时记为 null。 |
| 3 | 超时清理和后续调度 | `python3 -B -m unittest -v test_runner.RunnerTests.test_timeout_kills_descendant_and_continues` | 0.2 秒的全局时限覆盖用例的 5 秒时限。首项 TIMEOUT，日志保留 begin，忽略终止信号的子进程未写出 leaked，下一项 PASS。 |
| 4 | 读取 .test 描述文件和 JSON 清单 | `python3 -B -m unittest -v test_runner.RunnerTests.test_inventory_and_descriptor` | 两个可执行项分别输出 a=b 和 ran。手动项记作 BLOCKED，原因为 needs display，退出码为 null。 |
| 5 | 执行前校验 | `python3 -B -m unittest -v test_runner.RunnerTests.test_invalid_before_execution` | 无匹配、无效时限、并发数为零、重复用例、错误命令类型和负时限均返回 2，未创建 unexpected 文件。 |
| 6 | 超时状态与实际信号 | `python3 -B -m unittest -v test_plan.PlanTests.test_timeout_policy_preserves_process_status` | 宽限期为 0 时记录 SIGKILL（−9），宽限期为 0.3 秒时记录 SIGTERM（−15）。两次状态均为 TIMEOUT。 |
| 7 | 对比结果分类 | `python3 -B -m unittest -v test_plan.PlanTests.test_strict_difference_categories` | 识别超时退出码变化、通过项的子用例标记变化，以及从通过变为失败。 |
| 8 | 双架构计划覆盖和环境分配 | `python3 -B -m unittest -v test_plan.PlanTests.test_unique_paths_and_private_environments` | 每包的计划路径与参考路径完全一致，每条恰好一次。检查 colord 的 ICC 目录及 dbus、systemd 的专用挂载分配。 |
| 9 | 准备阶段保持筛选结果 | `python3 -B -m unittest -v test_plan.PlanTests.test_preparation_cannot_reschedule_a_case` | 枚举与准备结束后，未选项均为 NOT_SELECTED，已选项保持 PENDING，准备脚本无法把未选项重新加入队列。 |

第 8 项读取随包提供的 [x86_64](fixtures/x86_64.json)（29 个包、3,291 条路径）和 [riscv64](fixtures/riscv64.json)（27 个包、3,158 条路径）计划快照。它只检查路径和环境分配，不会启动这 6,449 个入口。

## 可选的原生容器适配器

[宿主调度脚本](native.py) · [容器内适配脚本](acceptance.py)

已有 openRuyi 验收环境的维护者可以执行 `python3 runner.py native RUN_ID PACKAGE`。运行器从脚本所在目录的上一级读取可信的 `plan.json`，需要匹配的本地 Podman 镜像、RPM、测试脚本和夹具。执行前请检查计划的命令、挂载目录、用户及权限。此模式沿用归档验收脚本的超时策略，到达时限直接向进程组发送 SIGKILL。每个执行目录的 `result.json`、`runner.jsonl` 和 `done.json` 分别记录测试结果、执行过程和容器状态。队列结束不代表所有用例通过。

下载包提供运行器、适配器、示例和自测。测试机专用计划、镜像与 RPM 需自行准备。只运行已安装用例时，使用上面的 JSON 清单即可。
