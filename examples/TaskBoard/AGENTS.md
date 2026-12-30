# TaskBoard 研发约定

1. Lead 是当前 Codex 主会话，负责需求、设计、前端与后端实现、修复和最终验收。先确认用户目标、技术栈与交付范围。讨论方案时不自动实施。
2. 从 [需求台账](docs/README.md) 找到当前编号。阅读 spec.md、plan.md 并核对 tasks.md。新迭代用 python scripts/new_spec.py create "创建任务"（替换编号与标题），按 [四文件模板](docs/specs/_template.md) 建档。已有任务接续原编号。
3. 主会话遵循 TaskBoardFrontend 与 TaskBoardServer 的工程规范。跨端先更新 contracts/openapi.yaml，明确权限、类型和错误；按需加载上下文，优先执行本地脚本。记录各端运行、测试与构建命令。
4. 仅将测试验证交给一名获授权的 QA 子 Agent。按任务和验收编号验证本轮新增或修改项，不自动运行往期回归。报告命令、结果、脱敏证据与未验证项。无法委派时主会话自测并注明。
5. Lead 对照代码和证据逐项验收。失败则修复、定向复测，保留失败批次。同步 tasks.md、acceptance.md 和台账。区分真实与模拟结果，不把未验证项记为通过。最终验收由 Lead 决定，发布另需授权。

局部修复接续原任务，文案小改不单独立项。编号可自动分配。开发前对当轮运行 `python scripts/check_spec.py 001`（替换实际编号），Lead 验收前加 `--ready`。检查只核对文档关联与最近证据字段，仍须实际测试。已完成任务标“已完成”，复测追加，结果以“通过 · ”或“失败 · ”开头。
