# 001 · 本地验证与边界

| 批次与版本 | 编号 | 真实或模拟 | 实际结果与结论 | 脱敏证据 |
|---|---|---|---|---|
| QA-01 / v0.7 | AC-01 | 真实临时项目 | 通过 · 双语各 10 个生成文件，Git 元数据保留 | 预览零写入、重复运行被拒绝 |
| QA-01 / v0.7 | AC-02 | 构造冲突 | 失败 · 固定临时文件名冲突产生孤立目录，英文表头加空格后新增记录语言不符 | 已存在 .ledger-005-fifth.tmp，台账无 005 |
| QA-01 / v0.7 | AC-03 | 构造记录 | 失败 · 仅有 PASS 且无观察值时未拦截 | 英文及中文均复现 |
| QA-02 / v0.7 | AC-02 | 真实临时项目与模拟替换失败 | 通过 · 临时文件保留，英文台账重排后仍写入英文，替换失败可恢复 | 独立复测及 test_failed_index_replace_leaves_no_untracked_iteration |
| QA-02 / v0.7 | AC-03 | 构造记录 | 通过 · 单写通过被拦截，追加实际观察值可进入 Lead 审查 | test_latest_evidence_and_missing_task |
| Lead / v0.7 | AC-04 | 真实本地 | 通过 · 两种语言均可查看三轮四文件及排序记录 | 320 至 1360px 浏览器检查及 TaskBoard 003 独立 QA 记录 |

## Lead 结论

本地范围通过。[TaskBoard 003 证据](../../../examples/TaskBoard/docs/specs/003-sort/acceptance.md) 与 [自动化测试](../../../tests/test_starter.py) 可供复查。运行 `python -m unittest discover -s tests -v`。验收记录根据实际操作汇总，未执行生产发布、全新账号的付费模型端到端调用或跨平台成本基准。
