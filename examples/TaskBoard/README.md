# TaskBoard · 规格驱动迭代样例

先读[产品目标](specs/product.md)与[现行规格](specs/current/tasks.md)，再沿表格横向查看一轮完整交付。纵向比较 next.md，可以看到每次增加了哪些验收条件。

| 迭代 | 变更 | 完整规格 | 设计 | 任务 | 验收 |
| --- | --- | --- | --- | --- | --- |
| 001 新建 · 已验收 | [change.md](specs/changes/001-create/change.md) | [next.md](specs/changes/001-create/next.md) | [design.md](specs/changes/001-create/design.md) | [tasks.md](specs/changes/001-create/tasks.md) | [acceptance.md](specs/changes/001-create/acceptance.md) |
| 002 筛选 · 已验收 | [change.md](specs/changes/002-search/change.md) | [next.md](specs/changes/002-search/next.md) | [design.md](specs/changes/002-search/design.md) | [tasks.md](specs/changes/002-search/tasks.md) | [acceptance.md](specs/changes/002-search/acceptance.md) |
| 003 排序 · 草稿 | [change.md](specs/changes/003-sort/change.md) | [next.md](specs/changes/003-sort/next.md) | [design.md](specs/changes/003-sort/design.md) | [tasks.md](specs/changes/003-sort/tasks.md) | [acceptance.md](specs/changes/003-sort/acceptance.md) |

例如在第二轮，AC-04 从“按标题查找”落到前端筛选设计、任务 T01 和三组输入验证。旧行为由 T02、T03 回归。第三轮的 AC-05、AC-06 尚未验收，因此当前仍只有四条有效条件。前两轮的设计、任务和验收明细根据已有实现与验收记录复盘整理。

```text
specs/
├── README.md                 # 迭代规则
├── product.md                # 产品目标和边界
├── change.py                 # 创建、列出、验收及取消
├── current/
│   └── tasks.md              # 生效中，仅 AC-01 至 AC-04
└── changes/
    ├── 001-create/           # 首版，已验收
    │   ├── change.md         # 动机和交付结论
    │   ├── next.md           # AC-01 至 AC-03
    │   ├── design.md         # HTTP 与 SQLite 设计
    │   ├── tasks.md          # 实施清单
    │   ├── acceptance.md     # 验收操作与结果
    │   ├── base              # 初始基线
    │   └── accepted          # 已验收快照摘要
    ├── 002-search/           # 增量，已验收
    │   ├── change.md
    │   ├── next.md           # 继承前三条，新增 AC-04
    │   ├── design.md
    │   ├── tasks.md
    │   ├── acceptance.md     # 新增验证和存量回归
    │   ├── base
    │   └── accepted
    └── 003-sort/             # 候选，未实现
        ├── change.md
        ├── next.md           # 提议新增 AC-05、AC-06
        ├── design.md
        ├── tasks.md
        ├── acceptance.md     # 只有计划，没有通过记录
        └── base
```

[迭代命令说明](specs/README.md) · [共享接口契约](contracts/openapi.yaml)

## 运行与复验


在本目录运行 python TaskBoardServer/server.py，访问 http://127.0.0.1:8765 。仅限本地演示，无需登录。任务保存在 tasks.sqlite。

1. 首次启动显示空状态。输入“ 整理资料 ”，新任务应显示为“整理资料”。
2. 输入纯空格，页面提示标题不能为空，直接提交空标题到 API 返回 400。
3. 刷新页面或重启服务后任务仍在，按最新在前展示。断开服务后刷新应显示加载失败。
4. 在本目录运行 python TaskBoardServer/test_tasks.py 验证接口拒绝空标题和重启持久化。测试使用临时数据库。
5. 输入标题片段筛选，验证无匹配提示与清空恢复。参阅 specs/current/tasks.md 和 specs/changes/ 中的两轮验收记录。
