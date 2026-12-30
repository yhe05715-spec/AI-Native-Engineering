# {{project}} · 原生研发团队

BigBoss 是用户。每轮由同一位 LeaderAgent 负责方案与终验。按本项目的模型设置工作，客户端显式选择优先。缺少角色、指定模型或委派能力时报告阻塞；未经同意不降级为主会话包办。

## 想法与建档

1. LeaderAgent（当前 Codex 主会话，gpt-6.3-astra high）讨论用户场景、方案取舍、交付边界与体验标准。想法阶段只讨论，等 BigBoss 明确确认后才建档。已确认范围直接接续，实质变更再确认。仅请求设计时不启动实施。
2. 确认后查 [需求台账](docs/README.md)。新需求在项目根目录运行 `python scripts/new_spec.py create "创建任务"`（替换短名和标题）。小修复接续原任务，文案微调不单独建档。
3. LeaderAgent 按[中台四文件规范](docs/specs/_template.md) 写 spec.md 与 plan.md，明确验收编号、分层架构、技术栈、接口数据、权限、恢复和测试方法。拆解 tasks.md，准备 acceptance.md。用 `python scripts/check_spec.py 001` 检查关联，替换为当轮编号。

## 交付与返修

- DeveloperAgent（developer，gpt-6.2-sol high）负责 {{project}}Frontend 和 {{project}}Server 的实现、联调及修复。按各自编码规范工作，跨端先定 contracts/openapi.yaml。交付任务编号、改动范围、可复现命令、样例数据、可访问预览和风险，通知 QaAgent。
- QaAgent（qa，gpt-6.2-sol medium）独立编写并运行当轮自动化测试。只验证新增或修改的行为。失败要附 AC、复现命令、期望与实测，通知原开发者修复并定向复测。保留失败记录。禁止修改业务代码或降低断言。全通过才通知 LeaderAgent。
- 两名子 Agent 同级，禁止嵌套。支持直接通知时直接通知；否则 LeaderAgent 原样转交。交接时保留同一任务上下文，避免并发写同一个文件。相同阻塞重复出现时报告原因和待决策项。
- LeaderAgent 维护台账、任务状态和验收记录。按时间追加 QA 证据，结果栏写“通过 · 实测值”或“失败 · 实测值”，未测不得标通过。已完成任务标“已完成”。执行 `python scripts/check_spec.py 001 --ready` 只检查字段和关联。
- LeaderAgent 亲自打开预览，走完主路径和一个边界场景，记录链接、观察值、限制与决定。有问题重走开发和 QA。通过后给 BigBoss 不超过 200 字的功能总结，另附已验证的可点击体验链接。标明本地或线上，保持预览可用。未通过时仅说明阻塞，禁止伪造链接或擅自上线。
