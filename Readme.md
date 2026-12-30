# AI-Native-Engineering · AI 原生软件工程

**简体中文** · [English](README.en.md) · [Codex Skill](engineering-template/ai-native-engineering/) · [完整案例](examples/TaskBoard/) · [MIT](LICENSE)

**From Intent to Production, with AI.** 从业务意图到生产交付，让 AI 参与软件工程的完整生命周期。

AI-Native-Starter 面向独立全栈开发者。你提出用户场景，Codex 主会话写前后端，QA 验证变化，主会话检查证据并验收。每轮留下四份可追溯的文档，换个会话也能从原任务继续。

[![TaskBoard 交互示例与交付流程](site/overview.zh.png)](index.html)

## 从一个真实需求开始

**一次安装**　下载仓库，在仓库中打开 Codex，发送下方指令。需要 Python 3.9+，无需 pip 或后台服务。

```text
将 engineering-template/ai-native-engineering 整个文件夹复制到我的 Codex 用户技能目录
（$CODEX_HOME/skills，默认 ~/.codex/skills）。保留隐藏文件，遇到同名文件先停止。
```

有独立 Skill 压缩包时直接解压到上述目录。确认路径以 `skills/ai-native-engineering/SKILL.md` 结尾，重启 Codex。常驻的全局开发规则不会改变。

**第一个项目**　在新目录输入以下需求。项目已有 README、LICENSE、.git 或 .gitignore 也可以。其他项目内容会触发保护，已有业务项目不会被自动接管。

```text
$ai-native-engineering 在当前目录用中文开发任务清单。用 HTML、Python 和 SQLite。
支持新增与查看，拒绝空标题，刷新后数据仍在。委派一名 QA 验证，最后由 Lead 验收。
```

**下一轮**　在同一项目直接说“增加按标题筛选，忽略大小写，清空后恢复列表”。独立功能新建编号，小修复接续原任务，文案微调无需另建迭代。只验证当轮新增或修改的行为。

## 从一个编号看到交付全过程

[TaskBoard 三轮台账](examples/TaskBoard/docs/README.md) 中的第三轮要求排序与筛选互不干扰。打开本地 [中文导览](index.html) 输入 A，切换排序，再清空筛选。导览使用内存样本，真实验证来自独立运行的本地应用。

| 你想知道什么 | 打开第 003 轮 | 实际记录 |
|---|---|---|
| 用户要什么 | [spec.md](examples/TaskBoard/docs/specs/003-sort/spec.md) | AC-06 要求清空筛选后保留排序 |
| 为何这么实现 | [plan.md](examples/TaskBoard/docs/specs/003-sort/plan.md) | 先筛选再对副本排序，不改变 API |
| 谁负责实现 | [tasks.md](examples/TaskBoard/docs/specs/003-sort/tasks.md) | 主会话完成 T01，T02 负责组合行为 |
| 怎么知道通过了 | [acceptance.md](examples/TaskBoard/docs/specs/003-sort/acceptance.md) | QA 观察到 A2/A1 → A1/A2 → A1/B/A2，Lead 核对并给出本地结论 |

主会话兼任 Lead、Frontend、Backend。最多委派一名 QA，不允许嵌套。只有获得授权且客户端支持时才委派；否则主会话自测并注明。不会把自测当独立 QA，也不会自动部署。

## 工具与约定

以下命令供手动检查。日常使用时交给 Codex 即可。

```sh
# 仓库根目录。先预览，去掉 --dry-run 后才会生成
python engineering-template/init.py ../MyApp --lang zh --dry-run

# 已生成的项目根目录，首轮自动编号 001
python scripts/new_spec.py create "创建任务"
python scripts/check_spec.py 001
python scripts/check_spec.py 001 --ready
```

- 生成物包括前后端目录、各自的编码规范、项目约定、共享 OpenAPI 契约、编号台账和 QA 配置。业务代码在首次开发时按选定技术栈实现。
- 先填规格、方案、任务和验收行，再检查编号关联。验收前检查任务状态和最新一次观察值。脚本不执行测试，也不能替代 Lead 判断。失败复测追加证据。
- 默认继承模型。显式加 `--models` 才预设 Lead 为 gpt-6.3-astra、QA 为 gpt-6-luna，使用前确认账号支持。框架不自动升档，不承诺节省比例。
- 使用 `--lang en` 生成英文项目。只安装一个 Skill，项目规则保存在 AGENTS.md。
- 本地打开 index.html 时保留 site 目录。在仓库根目录执行 `python -m unittest discover -s tests` 验证 Starter。更新样例文档后运行 `python site/build_cases.py` 刷新离线阅读器。

[项目模板](engineering-template/ai-native-engineering/assets/template/) · [四文件规范](engineering-template/ai-native-engineering/assets/template/docs/specs/_template.md) · [本版验收](docs/specs/001-starter/acceptance.md)
