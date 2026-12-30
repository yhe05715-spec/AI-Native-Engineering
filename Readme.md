# AI-Native-Engineering

**给从 0 到 1 的全栈项目一套可执行的 Codex 研发规范。** 用 Python 生成项目模板，让前后端共用验收条件与接口契约，再通过测试确认交付结果。只作用于选定的新项目。

[快速开始](#快速开始) · [生成器](engineering-template/init.py) · [研发规范](engineering-template/template/AGENTS.md) · [迭代 Skill](engineering-template/template/.agents/skills/ai-native-iteration/SKILL.md) · [MIT](LICENSE)

下载仓库后用浏览器打开 [index.html](index.html)，可离线浏览结构图、查看迭代示例并复制命令。GitHub 文件页展示 HTML 源码。

## 如何协作

以开发任务清单为例，先写下“空标题不能提交、刷新后任务仍在”，再约定请求字段和错误响应。前端用同一份样例开发，后端验证输入和持久化，最后用真实接口验收。

```mermaid
flowchart LR
    A[用户需求] --> B[规格与验收条件] --> C[API 契约]
    C --> D[前端交互]
    C --> E[后端实现]
    D --> F[联调与测试]
    E --> F
    F --> G[交付与反馈]
    F -->|未通过| C
```

小改动直接验证，常规功能先定验收条件，跨端变更先定契约。涉及资金、权限等高风险变更时增加独立审查与隔离演练。默认单 Agent，获得授权后再按需分工。

## 仓库结构

```text
AI-Native-Engineering/
├── Readme.md
├── index.html                  离线导览
├── LICENSE
└── engineering-template/
    ├── init.py                  项目生成器
    └── template/                可编辑的项目模板
```
## 快速开始

下载并解压完整仓库。在仓库根目录打开终端，使用 Python 3.9 或更新版本，无需安装依赖。

```sh
python engineering-template/init.py ../MyPlatform
```

也可以使用 python3。目标须为新目录或空目录，名称支持中文、字母、数字、下划线和短横线。不会修改全局配置。生成器只写入规范、配置和样例，应用代码与测试由后续开发补齐。

用 Codex 打开生成的 MyPlatform 根目录，审阅并信任项目配置后，试着输入：

> 使用 $ai-native-iteration 开发任务清单。前端 Vue 3，后端 FastAPI。第一版只做新建任务和查看列表，标题不能为空，刷新后数据仍在。先写验收条件和接口契约，再实现并联调，给出本地运行命令和测试结果。

## 生成内容

| 文件或目录 | 用途 |
| --- | --- |
| AGENTS.md | 主会话担任 Lead，负责拆解与验收 |
| MyPlatformFrontend/、MyPlatformServer/ | 两个独立工程的编码约定 |
| specs/feature.md、contracts/openapi.yaml | 功能规格样本和空 API 契约 |
| .agents/skills/ai-native-iteration/ | 小改直接验证，普通需求按规格实施，跨端先定契约，高风险增加独立审查 |
| .codex/ | 4 个可选子角色，最多并发两个，默认 low 推理 |

默认继承可用模型。确认账号支持下列模型后，可在初始化时选择预设：

```sh
python engineering-template/init.py ../AnotherProject --models
```

Lead 使用 gpt-6.3-astra，前后端使用 gpt-6.2-sol，QA 和 Ops 使用 gpt-6-luna。可编辑生成的 TOML。是否加载、模型选择及子 Agent 使用以客户端版本、项目权限和当前会话为准。模板不自动切换模型或启动子 Agent。

## 自定义

修改 engineering-template/template/ 中的文件再生成新项目。目录名中的 PROJECT 和正文中的 {{project}} 会替换为目标目录名。生成后的项目独立维护。

MIT License
