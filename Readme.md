# AI-Native-Engineering · AI 原生软件工程

**From Intent to Production, with AI.**

从业务意图到生产交付，让 AI 参与软件工程的完整生命周期。

将已有的软件工程最佳实践、AI Agent 协作和可执行工具结合起来，使其他开发者能够真正复用，同时兼顾研发质量与 AI 使用成本。

[安装 Codex Skill](#安装-codex-skill) · [完整案例](#完整案例) · [启动套件](engineering-template/ai-native-engineering/) · [离线首页](index.html) · [MIT](LICENSE)

## 从意图到交付

**AI-Native-Engineering** 提供研发方法，**AI-Native-Starter** 把方法落到项目文件里。Codex 用户安装一个 Skill 即可按项目启用。框架不要求使用固定技术栈。

```mermaid
flowchart LR
    A[业务意图] --> B[可验证的需求] --> C[接口契约]
    C --> D[前端交互]
    C --> E[后端实现]
    D --> F[联调与回归]
    E --> F
    F -->|通过| G[授权发布与监控]
    F -->|失败| H[修复并补测试] --> F
    G -->|反馈| B
```

| 工程决策 | 如何保证质量 | 如何控制 AI 成本 |
|---|---|---|
| 先定义验收条件 | 同时写清成功与失败行为 | 仅对复杂改动单独写规格 |
| 先约定接口 | 前后端复用契约和样例 | 避免两端反复猜测字段 |
| 按风险分工 | Lead 统筹，Frontend、Backend、QA、Ops 按需参与 | 默认单 Agent，获授权后最多两个子 Agent 并行 |
| 用工具验证 | 测试失败后修复、回归，记录未验证项 | 先用脚本定位失败，再按需扩大上下文 |
| 按授权发布 | 高风险变更需独立审查，明确监控与回滚条件 | 把重复操作沉淀为脚本 |

## 安装 Codex Skill

下载并解压仓库，在 Codex 里打开仓库，把下面这句话发给它。也可以手动复制目录。需要 Python 3.9+，无第三方依赖。

> 请将 engineering-template/ai-native-engineering 整个文件夹复制到我的 ~/.agents/skills/ 下，保留隐藏文件。如果目标已存在，请先比较差异，不要覆盖。不要修改全局研发规则。

独立 Skill 压缩包用户直接把解压出的 ai-native-engineering 放入同一位置。确认 ~/.agents/skills/ai-native-engineering/SKILL.md 存在。重新打开 Codex，在选定的空项目中输入：

```text
$ai-native-engineering 在当前目录初始化 AI-Native-Starter。先只生成模板。
```

也可一次提出业务目标：

```text
$ai-native-engineering 在当前空项目开发任务清单。用原生 HTML 和 Python SQLite。
先写接口契约，再实现新增和查看。拒绝空标题，刷新后保留数据，运行测试。
```

入口只接受显式调用。生成后在该项目用 $ai-native-iteration 继续迭代。其他项目不自动应用这套规则。若无需安装，可在仓库根目录执行 python engineering-template/init.py ../MyPlatform。目标须为新目录、空目录或仅含 .git 的目录。

## 仓库与生成结果

```text
AI-Native-Engineering/
├── Readme.md、index.html、LICENSE
├── engineering-template/
│   ├── init.py                       命令行入口
│   └── ai-native-engineering/        安装这个完整目录
│       ├── SKILL.md                  Codex 执行说明
│       ├── agents/openai.yaml        显式调用策略
│       ├── scripts/init.py           AI-Native-Starter 生成器
│       └── assets/template/          研发规范、角色、规格与契约
└── examples/TaskBoard/               已完成的独立案例
```

默认继承模型。可选参数 --models 使用 Lead gpt-6.3-astra、前后端 gpt-6.2-sol、QA 和 Ops gpt-6-luna，均为 low。先确认账号支持。模型选择与角色加载受客户端和项目权限影响，模板不会强制动态切换模型。

## 持续迭代

每个业务能力独立维护。先读现行规格，按需查历史。内部重构与修复已有行为可以直接补回归测试。

| 阶段 | TaskBoard 发生了什么 | 留下的证据 |
| --- | --- | --- |
| 001 | 新建任务、拒绝空白标题、刷新和重启后保留 | [第一轮快照](examples/TaskBoard/specs/changes/001-create/next.md) |
| 002 | 追加本地标题筛选，接口不变，保留 AC-01 至 AC-03 | [第二轮验收](examples/TaskBoard/specs/changes/002-search/change.md) |
| 下一轮 | 从包含 AC-01 至 AC-04 的现行规格继续，未验收前不更新现行版本 | [当前有效规格](examples/TaskBoard/specs/current/tasks.md) |

在 TaskBoard 目录里对 Codex 说：

> $ai-native-iteration 为 tasks 增加按创建顺序排序。沿用现有筛选与空标题规则，先列出变更和必须保留的验收场景。

也可手动运行 python specs/change.py new 003-sort tasks。在新目录编辑 change.md 与 next.md，完成验证后记录证据并勾选验收项，再运行 python specs/change.py accept 003-sort。脚本只校验记录和基线，不执行测试。详见[变更指南](examples/TaskBoard/specs/README.md)。

## 完整案例

[TaskBoard](examples/TaskBoard/) 展示从空模板到可运行应用的区别。标有 ★ 的文件在初始化之后实现或填充，生成新项目不会复制示例业务。

```text
TaskBoard/
├── AGENTS.md                               项目研发约定
├── .codex/
│   ├── config.toml                         推理与并发配置
│   └── agents/                             frontend、backend、qa、ops
├── .agents/skills/ai-native-iteration/
│   └── SKILL.md                            项目迭代流程
├── specs/
│   ├── README.md、change.py                 迭代指南与命令
│   ├── current/tasks.md                 ★  现行规格
│   └── changes/                         ★  001-create、002-search
├── contracts/openapi.yaml               ★  GET 与 POST /tasks
├── TaskBoardFrontend/
│   ├── AGENTS.md                           前端规范
│   └── index.html                       ★  表单与列表
└── TaskBoardServer/
    ├── AGENTS.md                           后端规范
    ├── server.py                        ★  HTTP 服务与 SQLite 持久化
    └── test_tasks.py                    ★  接口与重启回归测试
```

从仓库根目录依次运行：

```sh
python examples/TaskBoard/TaskBoardServer/test_tasks.py
python examples/TaskBoard/TaskBoardServer/server.py
```

打开 [本地任务清单](http://127.0.0.1:8765)，添加一条任务，刷新确认仍在，再输入纯空格确认拒绝提交。按 Ctrl+C 停止。应用仅供本地演示，无鉴权。生产发布、监控和回滚需要结合具体项目配置。

[验收场景](examples/TaskBoard/specs/current/tasks.md) · [接口契约](examples/TaskBoard/contracts/openapi.yaml) · [前端](examples/TaskBoard/TaskBoardFrontend/index.html) · [后端](examples/TaskBoard/TaskBoardServer/server.py) · [测试](examples/TaskBoard/TaskBoardServer/test_tasks.py)
