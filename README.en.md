# AI-Native-Engineering

**English** · [简体中文](Readme.md) · [Codex Skill](engineering-template/ai-native-engineering/) · [Case study](examples/TaskBoard/) · [MIT](LICENSE)

**From Intent to Production, with AI.**

AI-Native-Starter helps solo developers ship verifiable changes. One Codex session owns the UI and backend. A QA agent checks the change. Lead reviews the evidence and decides what is ready. Each iteration leaves four documents so a future session can resume the work.

[![TaskBoard interaction and workflow](site/overview.en.png)](index.en.html)

## Start with a real request

**Install once.** Download the repository, open it in Codex and send the following prompt. Use Python 3.9 or later. No pip packages or running service are required.

```text
Copy engineering-template/ai-native-engineering into my Codex skills directory
($CODEX_HOME/skills, normally ~/.codex/skills). Include hidden files. Stop on conflicts.
```

If you have a standalone Skill ZIP, extract it into that directory instead. Check that the path ends in `skills/ai-native-engineering/SKILL.md`, then restart Codex.

**Start a project.** Choose a new directory. Standard metadata such as README.md, LICENSE, .git and .gitignore is preserved. The installer refuses to take over an existing application.

```text
$ai-native-engineering Start an English project here with HTML, Python and SQLite.
Build a task list. Reject blank titles and keep tasks after refresh.
Delegate verification to one QA agent. Have Lead review the evidence.
```

**Continue in the same project.** Ask “Add a case-insensitive title filter and restore the full list when cleared.” A new capability gets a number. Small fixes can reuse an existing task. Verify only new or changed behavior.

## Trace one decision

Open [the local guide](index.en.html) with the site directory alongside it. Enter A, change the order, then clear the filter. The preview uses three in-memory items. The test observations come from a real local TaskBoard server.

| Question | Iteration 003 | Answer |
|---|---|---|
| What should happen? | [Spec](examples/TaskBoard/docs/specs/003-sort/spec.md) | AC-06 preserves order when clearing a filter. |
| Why this design? | [Plan](examples/TaskBoard/docs/specs/003-sort/plan.md) | Sort a filtered copy without changing the API. |
| Which tasks delivered it? | [Tasks](examples/TaskBoard/docs/specs/003-sort/tasks.md) | T01 adds the selector. T02 keeps both controls independent. |
| What did QA observe? | [Acceptance](examples/TaskBoard/docs/specs/003-sort/acceptance.md) | A2/A1 → A1/A2 → A1/B/A2. Lead accepted this local behavior. |

The guide summarizes the Chinese case files in English. Run `python examples/TaskBoard/TaskBoardServer/server.py` and visit http://127.0.0.1:8765/?lang=en for the local application. Do not expose this unauthenticated demo to the public.

## Optional manual checks

```sh
# In the repo. Remove --dry-run to generate files.
python engineering-template/init.py ../MyApp --lang en --dry-run

# In the generated project. Use the actual iteration ID.
python scripts/new_spec.py create "Create tasks"
python scripts/check_spec.py 001
python scripts/check_spec.py 001 --ready
```

Fill the spec, plan, task table and acceptance rows before checking links. The readiness check inspects task status and the latest evidence fields. It cannot run tests or judge their truth. Preserve failed attempts and append retests.

Lead handles both implementations. Only one QA agent can be delegated with permission. If unavailable, Lead discloses self-testing. Publishing needs separate authorization. Models are inherited by default. Use `--models` only if your account supports gpt-6.3-astra and gpt-6-luna. No automatic model upgrades.

[English template](engineering-template/ai-native-engineering/assets/en/docs/specs/_template.md) · [Release evidence](docs/specs/001-starter/acceptance.md)

Maintainers can run `python -m unittest discover -s tests` and refresh the offline reader with `python site/build_cases.py`.
