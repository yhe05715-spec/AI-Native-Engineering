# AI-Native-Engineering · AI 原生软件工程

**简体中文** · [English](README.en.md) · [在线体验](https://yhe05715-spec.github.io/AI-Native-Engineering/) · [Skill 源码](engineering-template/ai-native-engineering/SKILL.md) · [真实案例](examples/TaskBoard/) · [MIT](LICENSE)

**From Intent to Production, with AI.** 从业务意图到生产交付，让 AI 参与软件工程的完整生命周期。

你是 BigBoss。你只需要提出想法、确认方案和体验成果。一个 Codex Skill 在项目内配置三位原生角色。LeaderAgent 与你讨论，DeveloperAgent 实现前后端，QaAgent 自动化验证。最后由 LeaderAgent 亲自体验并验收。

## 复制给 Codex，一次安装

```text
请用 $skill-installer 安装这个 Skill，保留已有用户配置：
https://github.com/yhe05715-spec/AI-Native-Engineering/tree/main/engineering-template/ai-native-engineering
```

这是 [Skill 目录的直接链接](https://github.com/yhe05715-spec/AI-Native-Engineering/tree/main/engineering-template/ai-native-engineering)。无需手动下载整个项目或分别安装三个角色。若同名 Skill 已存在，先确认版本和自定义差异，避免覆盖。请使用支持子 Agent 的 Codex 和 Python 3.9+。若本轮尚未发现 Skill，请新开会话或重启 Codex。

## 先聊想法，再决定做什么

在准备做新项目的目录里发出第一条消息。

```text
$ai-native-engineering 我想做一个团队共用的任务清单。先跟我讨论谁可以编辑，
初版做什么，怎样才算好用。等我确认后再创建项目。
```

确认范围后，可以这样回复：

```text
确认方案。按刚才约定的范围开发，启用 DeveloperAgent 和 QaAgent。
验收通过后给我一个能直接打开的本地体验链接。
```

下一轮直接说“增加按标题筛选”。已有需求接续原编号，新功能才新建四份文档。只有主动选择的项目采用这个工作方式。

[![体验 TaskBoard 的排序和筛选](site/overview.zh.png)](https://yhe05715-spec.github.io/AI-Native-Engineering/)

## 谁负责什么

| 角色 | 项目默认模型 | 推理 | 职责 |
|---|---|---|---|
| LeaderAgent · 主会话 | `gpt-6.3-astra` | high | 产品讨论、架构方案、拆解任务、亲自体验、最终验收 |
| DeveloperAgent · developer | `gpt-6.2-sol` | high | 前后端实现、接口联调、启动预览、根据失败证据修复 |
| QaAgent · qa | `gpt-6.2-sol` | medium | 编写并运行自动化测试，失败返修，定向复测，报告证据 |

```mermaid
flowchart TD
 B[BigBoss 提出想法] --> L[LeaderAgent 讨论方案]
 L -->|待确认| B
 L -->|确认后建档| D[DeveloperAgent 全栈实现]
 D --> Q[QaAgent 自动化测试]
 Q -->|失败与证据| D
 Q -->|通过| R[LeaderAgent 实际体验]
 R -->|体验不通过| D
 R -->|验收通过| F[200 字以内功能总结与体验链接]
```

两个子 Agent 同级，禁止嵌套。不支持同级通信时由 LeaderAgent 转交结果。只有本轮新增或修改的行为进入验证。重复阻塞或关键范围变化时回到用户决策。

**模型边界**　项目配置只提供默认值。已启动的主会话可能保留客户端选择。需要严格使用这套配置时，请在 Codex 选择 GPT-6.3-Astra / High，并确认账号支持目标模型和委派。受限时应报告，不能把单人自测写成独立 QA。需要继承现有模型时可显式选用 `--inherit-models`。发布到公网需另行授权。

## 看一轮真实交付

- [这个框架自己的第 002 轮](docs/specs/002-native-team/acceptance.md) 记录本次开发、验证与终验。
- [TaskBoard 的三轮业务案例](examples/TaskBoard/README.md) 保留了历史需求。以[排序](examples/TaskBoard/docs/specs/003-sort/spec.md)为例，筛选 A → 切换最早优先 → 清空筛选，应看到 A2/A1 → A1/A2 → A1/B/A2。看[技术方案](examples/TaskBoard/docs/specs/003-sort/plan.md)、[任务清单](examples/TaskBoard/docs/specs/003-sort/tasks.md)和[实际观察](examples/TaskBoard/docs/specs/003-sort/acceptance.md)。
- 本地下载仓库后打开 [index.html](index.html)（保留 site 目录）可交互浏览。真实 TaskBoard 用 `python examples/TaskBoard/TaskBoardServer/server.py` 启动，访问 http://127.0.0.1:8765 。演示仅限本机，无鉴权。

<details><summary>开发者手动命令与验收检查</summary>

```sh
# 仓库根目录。预览不写入，确认后去掉 --dry-run
python engineering-template/init.py ../MyApp --lang zh --dry-run

# 在已生成项目中使用实际编号
python scripts/new_spec.py create "创建任务"
python scripts/check_spec.py 001
python scripts/check_spec.py 001 --ready
```

[四文件模板](engineering-template/ai-native-engineering/assets/template/docs/specs/_template.md) 对应 spec.md、plan.md、tasks.md 和 acceptance.md。检查工具只核对记录，无法代替测试和真人使用路径。旧项目不自动迁移。仓库维护者可运行 `python -m unittest discover -s tests`；更新样例后执行 `python site/build_cases.py`。

</details>
