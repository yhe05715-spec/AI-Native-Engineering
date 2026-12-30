---
name: ai-native-engineering
description: "Explicit Codex entry for AI-Native-Starter. Initialize full-stack projects, plan numbered iterations, implement both ends in the main session, delegate verification to QA, and let Lead accept delivery. 显式调用，支持中文及英文初始化、规格迭代、开发、测试和验收。"
---

# AI-Native-Engineering · AI 原生软件工程

From Intent to Production, with AI.

Respond in the user's language. For new workspaces choose --lang zh for Chinese and --lang en for English unless explicitly requested otherwise. For existing projects keep the language of docs/README.md. Never install another Skill or change global settings.

## Start or resume / 初始化与接续

- For explanations, answer without writing files. For design requests, stop at the requested design. For template-only requests, report generated files and stop.
- Resolve the target against the user's workspace. If AGENTS.md and docs/README.md already exist, read them and continue the matching iteration. Never overwrite an existing project or silently migrate older conventions.
- For a new folder, an empty directory or one containing only .git, run Python 3.9+ with absolute paths. Resolve the script relative to this SKILL.md. Use python3 when appropriate.

```sh
python "<skill>/scripts/init.py" "<project>" --lang en
```

- Use --models only if requested and supported. Verify the project guidelines, frontend and server directories, contract, QA configuration and docs. Read the generated AGENTS.md immediately when implementation was requested. Newly written roles may not yet be loaded.
- 中文用户可直接说“在当前空目录初始化中文项目并开发任务清单”。后续直接描述需求，继续使用同一个入口。

## One iteration / 单轮交付

1. Lead is the current Codex session. Read docs/README.md, then the relevant spec.md, plan.md and tasks.md. For a new iteration run python scripts/new_spec.py 001-create "Create tasks" with the actual unused number and localized title. Follow docs/specs/_template.md. Keep design separate from implementation.
2. Lead implements both frontend and backend in this session. Agree on contracts before cross-layer edits. Use scripts for deterministic checks. Never delegate implementation or start separate frontend, backend or Ops agents.
3. When authorized and available, delegate only verification to one QA agent. Supply the changed scope, task and acceptance IDs, reproduction steps and evidence required. If unavailable, run the same checks directly and disclose self-verification. Test only new or changed behavior. Preserve failed attempts and retest results.
4. Lead inspects the diff and QA evidence against every applicable acceptance criterion. Repair failures and request targeted retests. Update tasks.md, acceptance.md and the ledger. Mark unverified or blocked conditions explicitly. Only Lead records the final acceptance decision. Release and external actions require their own authorization.
