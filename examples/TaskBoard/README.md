# TaskBoard · 全栈迭代案例

从[需求演进台账](docs/README.md)找到当前编号。先读 spec.md 和 plan.md，再按 tasks.md 分工，最后在 acceptance.md 记录实际结果。前后端共用一个编号，跨轮只读必要依赖。

| 迭代 | 需求规格 | 技术方案 | 开发任务 | 验收记录 |
|---|---|---|---|---|
| 001 新建 · 已验收 | [spec.md](docs/specs/001-create/spec.md) | [plan.md](docs/specs/001-create/plan.md) | [tasks.md](docs/specs/001-create/tasks.md) | [acceptance.md](docs/specs/001-create/acceptance.md) |
| 002 筛选 · 已验收 | [spec.md](docs/specs/002-search/spec.md) | [plan.md](docs/specs/002-search/plan.md) | [tasks.md](docs/specs/002-search/tasks.md) | [acceptance.md](docs/specs/002-search/acceptance.md) |
| 003 排序 · 草稿 | [spec.md](docs/specs/003-sort/spec.md) | [plan.md](docs/specs/003-sort/plan.md) | [tasks.md](docs/specs/003-sort/tasks.md) | [acceptance.md](docs/specs/003-sort/acceptance.md) |

001 和 002 根据已完成的本地实现及验收记录整理。003 仍在设计阶段。只评测本轮新增或修改的功能，不自动运行往期回归。复测追加记录，保留失败结果和脱敏证据。

```text
docs/
├── README.md                     # 需求演进台账
└── specs/
    ├── _template.md              # 统一四文件规范
    ├── 001-create/
    │   ├── spec.md               # 用户目标、边界和 AC-01 至 AC-03
    │   ├── plan.md               # 调用链、接口和持久化
    │   ├── tasks.md              # 依赖、交付物与验收编号
    │   └── acceptance.md         # 实际结果与脱敏证据
    ├── 002-search/
    │   ├── spec.md               # 新增 AC-04
    │   ├── plan.md               # 前端筛选，接口不变
    │   ├── tasks.md
    │   └── acceptance.md         # 本轮只判定筛选
    └── 003-sort/
        ├── spec.md               # 拟新增 AC-05、AC-06
        ├── plan.md
        ├── tasks.md              # 未开始
        └── acceptance.md         # 未执行
```

[标准模板](docs/specs/_template.md) · [生成器](scripts/new_spec.py) · [共享契约](contracts/openapi.yaml)

在本目录运行 python TaskBoardServer/server.py，访问 http://127.0.0.1:8765 。任务保存在本机 tasks.sqlite。仅供本机演示。
