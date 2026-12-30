# TaskBoard · 新建与查看任务

在本目录运行 python TaskBoardServer/server.py，访问 http://127.0.0.1:8765 。仅限本地演示，无需登录。任务保存在 tasks.sqlite。

1. 首次启动显示空状态。输入“ 整理资料 ”，新任务应显示为“整理资料”。
2. 输入纯空格，页面提示标题不能为空，直接提交空标题到 API 返回 400。
3. 刷新页面或重启服务后任务仍在，按最新在前展示。断开服务后刷新应显示加载失败。
4. 在本目录运行 python TaskBoardServer/test_tasks.py 验证接口拒绝空标题和重启持久化。测试使用临时数据库。
5. 输入标题片段筛选，验证无匹配提示与清空恢复。参阅 specs/current/tasks.md 和 specs/changes/ 中的两轮验收记录。
