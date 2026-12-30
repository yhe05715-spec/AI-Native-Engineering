# AI-Native-Engineering · AI 原生软件工程

[English](README.en.md) · **简体中文**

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
    D --> F[当轮联调与验收]
    E --> F
    F -->|通过| G[授权发布与监控]
    F -->|失败| H[修复并补测试] --> F
    G -->|反馈| B
```

| 工程决策 | 如何保证质量 | 如何控制 AI 成本 |
|---|---|---|
| 先定义验收条件 | 同时写清成功与失败行为 | 仅对复杂改动单独写规格 |
| 先约定接口 | 前后端复用契约和样例 | 避免两端反复猜测字段 |
| 按风险分工 | Lead 在主会话实现前后端，QA 测试，Lead 验收 | 仅委派一个 QA，不重复传递开发上下文 |
| 用工具验证 | 测试失败后修复、定向复测，记录未验证项 | 先用脚本定位失败，再按需扩大上下文 |
| 按授权发布 | 高风险变更需独立审查，明确监控与回滚条件 | 把重复操作沉淀为脚本 |

## 安装 Codex Skill

只安装 **ai-native-engineering**。需要 Python 3.9+，不需要安装第三方包。

1. 将独立 Skill 压缩包解压到 `$CODEX_HOME/skills/`（默认 `~/.codex/skills/`）。如果下载了完整仓库，只复制 `engineering-template/ai-native-engineering/`。保留隐藏文件，已有安装先比较差异。
2. 确认路径为 `~/.codex/skills/ai-native-engineering/SKILL.md`（自定义 CODEX_HOME 时使用对应路径）。重启 Codex，输入 `$ai-native-engineering` 确认可见。
3. 在空目录或仅含 .git 的目录中发送以下需求。也可只要求初始化。

```text
$ai-native-engineering 用中文初始化当前项目并开发任务清单。
使用原生 HTML 和 Python SQLite。允许委派一名 QA 验证空标题及刷新持久化，最后由 Lead 验收。
```

预期看到 docs/README.md 台账和首轮四份文档。Lead 在当前会话完成前后端。QA 返回测试证据，Lead 核对后报告通过、失败和未验证项。如果客户端不允许委派，Lead 明示自测。后续直接说“增加按标题筛选”，或显式使用同一个 Skill。不会生成第二个 Skill。

手动生成中文或英文项目可执行 `python engineering-template/init.py ../MyPlatform --lang zh` 或改用 `--lang en`。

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

默认继承模型。可选参数 --models 使用 Lead gpt-6.3-astra、QA gpt-6-luna，均为 low。先确认账号支持。模型选择与角色加载受客户端和项目权限影响，模板不会强制动态切换模型。

## 持续迭代

从[需求演进台账](examples/TaskBoard/docs/README.md)找到当前编号。先读 spec.md 和 plan.md，再按 tasks.md 分工，最后在 acceptance.md 记录实际结果。前后端共用一个编号，跨轮只读必要依赖。

| 迭代 | 需求规格 | 技术方案 | 开发任务 | 验收记录 |
|---|---|---|---|---|
| 001 新建 · 已验收 | [spec.md](examples/TaskBoard/docs/specs/001-create/spec.md) | [plan.md](examples/TaskBoard/docs/specs/001-create/plan.md) | [tasks.md](examples/TaskBoard/docs/specs/001-create/tasks.md) | [acceptance.md](examples/TaskBoard/docs/specs/001-create/acceptance.md) |
| 002 筛选 · 已验收 | [spec.md](examples/TaskBoard/docs/specs/002-search/spec.md) | [plan.md](examples/TaskBoard/docs/specs/002-search/plan.md) | [tasks.md](examples/TaskBoard/docs/specs/002-search/tasks.md) | [acceptance.md](examples/TaskBoard/docs/specs/002-search/acceptance.md) |
| 003 排序 · 草稿 | [spec.md](examples/TaskBoard/docs/specs/003-sort/spec.md) | [plan.md](examples/TaskBoard/docs/specs/003-sort/plan.md) | [tasks.md](examples/TaskBoard/docs/specs/003-sort/tasks.md) | [acceptance.md](examples/TaskBoard/docs/specs/003-sort/acceptance.md) |

001 和 002 根据已完成的本地实现及验收记录整理。003 仍在设计阶段。只评测本轮新增或修改的功能，不自动运行往期回归。复测追加记录，保留失败结果和脱敏证据。

```text
docs/
├── README.md                     # 需求演进台账
└── specs/
    ├── _template.md              # 统一四文件规范
    ├── 001-create/
    │   ├── spec.md               # 用户目标、边界和 AC-01 至 AC-03
    │   ├── plan.md               # 调用链、接口和持久化
    │   ├── tasks.md              # 依赖、交付物与验收编号
    │   └── acceptance.md         # 实际结果与脱敏证据
    ├── 002-search/
    │   ├── spec.md               # 新增 AC-04
    │   ├── plan.md               # 前端筛选，接口不变
    │   ├── tasks.md
    │   └── acceptance.md         # 本轮只判定筛选
    └── 003-sort/
        ├── spec.md               # 拟新增 AC-05、AC-06
        ├── plan.md
        ├── tasks.md              # 未开始
        └── acceptance.md         # 未执行
```

[标准模板](examples/TaskBoard/docs/specs/_template.md) · [生成器](examples/TaskBoard/scripts/new_spec.py) · [共享契约](examples/TaskBoard/contracts/openapi.yaml)

初始化项目后，在新项目根目录用 `python scripts/new_spec.py 001-create "创建任务"` 生成该轮四份文档并登记台账。已有编号不会覆盖。工具只创建骨架，开发者或 Codex 根据实际结果同步状态。旧版项目升级时请保留原始规格与验收记录，逐轮核对迁移。

## 完整案例

进入 [TaskBoard](examples/TaskBoard/) 阅读三轮迭代。可以让 Codex 接续已有任务：

> $ai-native-engineering 阅读 003-sort 的 spec.md 和 plan.md，只评审 T01 的依赖与验收条件，不改业务代码。

从仓库根目录运行 `python examples/TaskBoard/TaskBoardServer/server.py`，访问 http://127.0.0.1:8765 。本地演示支持创建与筛选，不包含排序、账号体系和生产部署。
