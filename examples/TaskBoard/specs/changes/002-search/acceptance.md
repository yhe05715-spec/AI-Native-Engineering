# 002-search · 验收与回归

根据已交付实现与原验收记录复盘整理。 已通过本地验收，未验证生产环境。

| 任务 | 编号 | 操作 | 预期 | 结果 |
| --- | --- | --- | --- | --- |
| T01 | AC-04 | 新建 Demo 与 Report，依次输入带空格的 dEMo、zzz、空字符串 | 依次显示 Demo、没有匹配任务、Report 和 Demo | 浏览器通过 |
| T02 | AC-01、AC-02 | 提交纯空格，再提交带空格的 Demo | 无效请求被拒绝，有效标题清理后可见 | 浏览器与接口通过 |
| T03 | AC-03 | 刷新列表，运行服务重启测试 | 两项刷新后可见，重启测试保留已写入条目 | 浏览器与接口通过 |

从 TaskBoard 根目录运行 `python TaskBoardServer/test_tasks.py` 验证后端。另运行 `python TaskBoardServer/server.py`，访问 http://127.0.0.1:8765 验证页面。用独立的空数据目录或样例副本，按上表准备数据。接口测试不覆盖浏览器交互。

[变更记录](change.md) · [本轮完整规格](next.md) · [现行规格](../../current/tasks.md)
