# 需求演进台账

[新增需求模板](specs/_template.md) · [研发约定](../AGENTS.md) · [接口契约](../contracts/openapi.yaml)

## 当前需求

| 编号 | 目标 | 状态 | 影响范围 | 方案与证据 |
|---|---|---|---|---|
| 003 | [切换创建顺序](specs/003-sort/spec.md) | 设计草稿 · 未实现 | 前端排序与筛选组合 | [方案](specs/003-sort/plan.md) · [任务](specs/003-sort/tasks.md) · [验收](specs/003-sort/acceptance.md) |
| 002 | [按标题筛选](specs/002-search/spec.md) | 本地验收通过 | 前端筛选 | [方案](specs/002-search/plan.md) · [任务](specs/002-search/tasks.md) · [验收](specs/002-search/acceptance.md) |
| 001 | [创建与查看任务](specs/001-create/spec.md) | 本地验收通过 | 表单、HTTP、SQLite | [方案](specs/001-create/plan.md) · [任务](specs/001-create/tasks.md) · [验收](specs/001-create/acceptance.md) |

## 维护方式

在项目根目录执行 `python scripts/new_spec.py 001-create "创建任务"`。每轮前后端共用同一编号。先读规格与方案，再核对任务依赖。更新任务状态、验收结果和本表，保留历史批次。只评测本轮新增或修改的功能，不自动运行往期回归。
