# AI-Native-Engineering

用一条命令生成项目级 AI-Native-Starter，让 Codex 按需求、接口契约、实现、验证的顺序开发全栈项目。适合从零开始的新项目。只生成研发模板，技术栈和业务代码在第一次开发时确定。

## 开始

下载并解压完整仓库。在包含 init.py 的目录打开终端，使用 Python 3.9 或更新版本，无需安装依赖。

```sh
python init.py ../MyPlatform
```

也可以使用 python3。目标须为新目录或空目录，名称支持中文、字母、数字、下划线和短横线。不会修改全局配置。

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
python init.py ../AnotherProject --models
```

Lead 使用 gpt-6.3-astra，前后端使用 gpt-6.2-sol，QA 和 Ops 使用 gpt-6-luna。可编辑生成的 TOML。是否加载、模型选择及子 Agent 使用以客户端版本、项目权限和当前会话为准。模板不自动切换模型或启动子 Agent。

## 自定义

修改 template/ 中的文件再生成新项目。目录名中的 PROJECT 和正文中的 {{project}} 会替换为目标目录名。生成后的项目独立维护。

MIT License
