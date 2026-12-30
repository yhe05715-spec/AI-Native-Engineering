# 002-search

保留 AC-01 至 AC-03，增加 AC-04 标题筛选。仅过滤当前列表，不改接口、数据库及已存任务。

python TaskBoardServer/test_tasks.py 回归通过。浏览器新增 Demo 与 Report，刷新两项仍在。输入带空格的 dEMo 只显示 Demo，输入 zzz 显示无匹配，清空恢复两项。空白标题仍被拒绝。仅验证本地场景。

- [x] 新增验收与存量回归均已通过
