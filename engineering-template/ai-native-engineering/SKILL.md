---
name: ai-native-engineering
description: "Set up AI-Native-Starter in a chosen full-stack project or continue a numbered change in Codex. 主会话负责前后端与验收，QA 独立验证。仅在用户显式调用时启用。"
---

# AI-Native-Engineering

Match the user's language. One installation serves multiple opt-in projects. Do not install project Skills, alter global defaults, launch a team, or publish on initialization.

## Decide what the user wants

- **Explain or review** — answer the question. Do not scaffold or implement.
- **Initialize** — choose the requested workspace, not this Skill directory. If the project already has the ledger, working agreement and scripts, resume it. Preserve older workflows and custom files. Do not migrate them silently.
- **Plan only** — record requirements and design within scope. Keep implementation and acceptance open.
- **Build** — after setup, keep going in the same session. For a small fix reuse the matching task. A new user-visible capability gets a new number.

## Bootstrap once

Resolve the script relative to this SKILL.md. Use Python 3.9+ and the absolute target. Select zh or en from the request. Run the preview first if the folder contains files.

```sh
python "<skill>/scripts/init.py" "<project>" --lang zh --dry-run
python "<skill>/scripts/init.py" "<project>" --lang zh
```

Default to inherited models. Only request --models when the user wants the optional preset and both IDs are available. On a conflict, keep existing work, identify the conflicting paths and use a new target only when intended. Do not discard files to make setup pass.

## Deliver one change

Read the generated AGENTS.md and docs/README.md. Follow the project's working agreement, including its frontend and server rules. For new work, run `python scripts/new_spec.py short-slug "User outcome"` in the project; the script allocates the next ID. Prefer the user's number if specified. Reuse an existing matching iteration.

Lead owns both implementations. At verification, hand only the changed scope to one QA when authorized. Supply the iteration path, task IDs, acceptance IDs, how to run it, and any prohibited side effects. Request commands, observed behavior, failures and untested scope. If the role is unavailable, use a single authorized general agent for QA or explicitly disclose Lead self-testing.

Lead decides after reviewing evidence and running the project's scoped check. The check detects documentation gaps, not software correctness. Report the outcome, what was actually tested, remaining uncertainty and the path to acceptance.md. Distinguish local verification from production release.
