---
name: ai-native-engineering
description: 用户显式选择 AI-Native-Engineering 时，在新项目初始化全栈研发规范、角色配置和规格模板，并按验收条件推进开发、联调与验证。支持后续在已初始化的项目中迭代。
---

# AI-Native-Engineering · AI 原生软件工程

From Intent to Production, with AI.
从业务意图到生产交付，让 AI 参与软件工程的完整生命周期。

核心启动套件 AI-Native-Starter 位于 scripts/ 和 assets/template/。把软件工程实践、Agent 协作和可执行工具结合起来。先用低成本、可重复的检查获取证据，再把需要判断的工作交给模型。按失败风险决定验证范围，不能为节省额度跳过关键验证。

以本 SKILL.md 所在目录为根目录定位 scripts 和 assets，始终在用户选定的项目中工作，不依赖原仓库或网络。

## 选择操作

- 如果用户只想了解框架，解释下方流程和生成内容，不写入项目。
- 目标已有本框架的 AGENTS.md 与 .agents/skills/ai-native-iteration/SKILL.md 时，跳过初始化。旧项目迁移须保留旧文件与验收信息，按编号映射到 docs/specs，发现冲突先核对，不覆盖原记录。再读取项目规范与迭代 Skill。
- 初始化时使用用户指定路径，若用户指定当前项目就使用当前目录。没有给出可判断的目标时询问项目名或路径。目标非空时保护原文件，可在明确指定的新子目录创建，禁止自动覆盖或清空。
- 对新目录、空目录或仅含 .git 的目录，运行 Python 3.9+ 命令。将尖括号替换为绝对路径，脚本位于本 Skill 内，目标路径相对于用户工作区解析。

```sh
python "<本 Skill 目录>/scripts/init.py" "<目标项目>"
```

可改用 python3。默认继承模型，用户明确要求使用内置模型且环境支持时才加 --models。不修改全局配置。检查命令结果和生成的两个工程目录、AGENTS.md、角色配置、迭代 Skill、规格与契约。仅要求生成模板时，报告路径与下一步，不擅自实现示例业务。

## 从需求到交付

用户给出开发目标时，生成后直接读取项目的 AGENTS.md 与 .agents/skills/ai-native-iteration/SKILL.md，无需等新会话。当前会话不假定刚写入的角色配置已加载。

1. 先读 docs/README.md，定位前置需求和当前迭代。确认用户要求是讨论、建档还是实施，不把设计讨论自动扩展为开发。
2. 新迭代执行 python scripts/new_spec.py 001-create "创建任务"（替换为实际编号和标题），生成 docs/specs/<编号-短名>/ 下的 spec.md、plan.md、tasks.md、acceptance.md。已有迭代继续原目录，按 docs/specs/_template.md 编写。
3. 先读规格和方案，按任务编号澄清交付物、依赖和验收编号。跨端先定契约，按授权实施。只评测当轮新增或修改的功能，不自动运行往期回归。
4. 同步台账、任务进度与脱敏验收证据，区分真实和模拟结果。未执行或受阻项保持原状态。仅在获授权时执行发布。
