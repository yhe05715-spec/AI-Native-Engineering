# 需求演进台账

[新增需求模板](specs/_template.md) · [研发约定](../AGENTS.md) · [接口契约](../contracts/openapi.yaml)

## 当前需求

| 编号 | 目标 | 状态 | 影响范围 | 方案与证据 |
|---|---|---|---|---|

## 维护方式

在项目根目录执行 `python scripts/new_spec.py create "创建任务"`。每轮前后端共用同一编号。先读规格与方案，再核对任务依赖。更新任务状态、验收结果和本表，保留历史批次。只评测本轮新增或修改的功能，不自动运行往期回归。

只核对当轮材料。运行 `python scripts/check_spec.py 001 --ready`，替换实际编号。该命令不会执行测试，LeaderAgent 仍需核对证据与结论。
