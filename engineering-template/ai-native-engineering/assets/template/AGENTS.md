# {{project}} 研发约定

主会话担任 Lead，负责理解需求、设计、集成、审查和验收。首次开发先确认目标用户、核心场景及技术栈，优先交付一条可运行的用户路径。技术选型明确后分别初始化 {{project}}Frontend 和 {{project}}Server，记录各自安装、运行、测试、构建命令。

- 从 [需求演进台账](docs/README.md) 确认当前迭代。先读 spec.md 和 plan.md，再按用户指定范围核对 tasks.md。设计讨论与实施分开。新需求按 [四文件模板](docs/specs/_template.md) 建档，执行 .agents/skills/ai-native-iteration/SKILL.md。
- 跨端先更新 contracts/openapi.yaml，约定权限、类型、可空性、单位与错误响应。用同一组样例做前端 Mock 和后端测试，最后真实联调。
- 默认单 Agent，获授权后才按需并行，最多两个子 Agent。Frontend 和 Backend 各自负责同名项目，QA 验证，Ops 负责构建与交付。分配互不重叠的写入范围。
- 按需读取上下文，优先使用本地脚本。简单任务优先经济模型 low，常规开发标准模型 low，复杂排错 medium，架构和关键风险用高级模型 medium 或 high。模型选择受当前工具支持限制。
- 遵循技术栈官方编码规范，锁定依赖。只评测本轮新增或修改的功能，不自动运行往期回归。按影响执行适用的构建、静态检查及专项验证。更新 tasks.md、acceptance.md 与台账，复测追加脱敏证据，注明未执行项。
