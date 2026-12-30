# AI-Native-Engineering

**English** · [简体中文](Readme.md)

**From Intent to Production, with AI.**

Install one Codex Skill to turn a feature request into a small, verifiable delivery. AI-Native-Starter includes project guidelines, a four-document workflow, an API contract and one optional QA role. It only applies to projects you choose.

## Install once

1. Use Python 3.9+ and Codex. Extract the standalone Skill ZIP into `$CODEX_HOME/skills/` (normally `~/.codex/skills/`). From this repository, copy only [ai-native-engineering](engineering-template/ai-native-engineering/), including hidden files. Review existing files before replacing them.
2. Check that `~/.codex/skills/ai-native-engineering/SKILL.md` exists, adjusting for a custom CODEX_HOME. Restart Codex and type `$ai-native-engineering` to check discovery.
3. Open a new folder, an empty folder or a folder containing only .git. Try this prompt.

```text
$ai-native-engineering Start an English project here. Build a task list with HTML, Python and SQLite.
Allow one QA agent to test blank titles and persistence after refresh. Have Lead review the results.
```

Prefer to inspect the starter first? Ask for initialization only, or run `python engineering-template/init.py ../MyPlatform --lang en` from this repository. Use `--lang zh` for Chinese. No additional packages are needed.

## What happens next?

| Stage | Owner | Evidence |
|---|---|---|
| Plan | Lead in the current session | Acceptance criteria and technical choices |
| Implement | Same session for both frontend and backend | UI, API and focused checks |
| Verify | One QA agent when authorized and available | Reproduction steps, results and gaps |
| Accept | Lead | Review of the diff and evidence, with a decision for each criterion |

If delegation is unavailable Lead explicitly discloses self-testing. Model availability depends on Codex. By default roles inherit the available model. Optional `--models` requests gpt-6.3-astra for Lead and gpt-6-luna for QA. No other Skill is installed.

## Continue an iteration

Ask “Add a title filter” in the same project. Lead reads the ledger and creates a numbered folder for a new feature. Each iteration verifies only its new or modified behavior. Retests preserve earlier evidence.

```text
docs/
├── README.md                 Iteration ledger
└── specs/
    ├── _template.md
    └── 001-create/
        ├── spec.md           User outcomes and acceptance IDs
        ├── plan.md           Design, API, risk and recovery
        ├── tasks.md          Deliverables linked to criteria
        └── acceptance.md     Observations and Lead decision
```

To create the next entry manually, run `python scripts/new_spec.py 002-search "Filter by title"` in the generated project.

## Explore TaskBoard

[English guide](index.en.html) · [English template](engineering-template/ai-native-engineering/assets/en/docs/specs/_template.md) · [Original Chinese case files](examples/TaskBoard/docs/README.md)

The first iteration creates and saves tasks. The second adds local filtering. The third proposes sorting and has no passing results yet. Run `python examples/TaskBoard/TaskBoardServer/server.py` from the repository and open http://127.0.0.1:8765 for the local Chinese demo. It has no authentication and is intended for local use only.

[MIT License](LICENSE)
