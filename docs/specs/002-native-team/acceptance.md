# 002 · 执行记录

| 批次与版本 | 编号 | 真实或模拟 | 实际结果与结论 | 脱敏证据 |
|---|---|---|---|---|
| QA 1 · 0.8.0 候选 | AC-01 | 真实 | 通过 · 中英文初始化、冲突保护与模型配置检查通过，项目有 developer 与 qa 两个同级角色 | [9 项自动化测试](../../../tests/test_starter.py)，Codex 在隔离可信项目读取到 gpt-6.3-astra high。远程安装见下文 |
| QA 1 · 0.8.0 候选 | AC-02 | 实测与审阅 | 通过 · 双语指令分别表达讨论、批准与下一轮需求。本轮 Leader 建档，开发修改模板及页面，QA 独立编写测试 | [工作约定](../../../engineering-template/ai-native-engineering/SKILL.md) 与 [页面测试](../../../tests/verify_landing_browser.py) |
| QA 1 · 0.8.0 候选 | AC-03 | 模拟记录 | 通过 · 临时项目中缺失任务、仅写通过和最新失败记录均被拦截，追加有实测值的通过记录后可验收 | test_bilingual_archive_failure_and_retest 和 test_latest_evidence_and_missing_task |
| Leader 1 · 0.8.0 候选 | AC-04 | 真实 | 失败 · 英文筛选 A 时，B 的标题 Build the API 也匹配，排序后多出 B | [英文体验](../../../index.en.html)，已退回原 DeveloperAgent |
| QA 2 · 0.8.0 候选 | AC-03 | 真实 | 通过 · 原开发者将 B 改为 Build endpoint，QA 增加顺序断言，双语各 320px 和 1360px 共四组通过 | python tests/verify_landing_browser.py |
| Leader 2 · 0.8.0 候选 | AC-04 | 真实 | 通过 · 双语页面筛选 A、切换排序、清空依次为 A2/A1、A1/A2、A1/B/A2，无结果后可重置，能打开 AC-06 | [本地体验入口](../../../index.html)，下载仓库后保留 site 目录。页面演示使用样例数据 |
| QA 2 · 0.8.0 候选 | AC-05 | 真实 | 部分通过 · 双语入口复制的安装指令均指向唯一 Skill 子目录，待公开源安装核对 | [中文说明](../../../Readme.md) 和 [English](../../../README.en.md) |
| Leader 3 · 9eaa74f | AC-05 | 真实 | 通过 · 官方安装器在临时目录下载 21 个文件，统一换行后逐一比对一致。Codex skills/list 仅发现一个启用的同名 Skill | [实测安装地址](https://github.com/yhe05715-spec/AI-Native-Engineering/tree/main/engineering-template/ai-native-engineering)，使用 --dest 隔离 |
| Leader 3 · 9eaa74f | AC-01 | 真实 | 通过 · 下载版本生成中文新项目，创建 001-create 迭代和 developer.toml、qa.toml | scripts/init.py 和 scripts/new_spec.py。模型为项目预设，账号可用性由客户端决定 |

终验通过。交付范围为可安装的 Skill 与双语本地体验页。现有会话的实际模型不由本项目切换。
