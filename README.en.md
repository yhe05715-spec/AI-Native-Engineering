# AI-Native-Engineering

**English** · [简体中文](Readme.md) · [Live demo](https://yhe05715-spec.github.io/AI-Native-Engineering/index.en.html) · [Skill source](engineering-template/ai-native-engineering/SKILL.md) · [TaskBoard](examples/TaskBoard/) · [MIT](LICENSE)

**From Intent to Production, with AI.**

You are BigBoss. Bring an idea, confirm the scope and try the result. AI-Native-Starter uses one opt-in Codex Skill and three native roles.

## Paste this into Codex

```text
Use $skill-installer to install the Skill at this URL. Preserve existing user settings.
https://github.com/yhe05715-spec/AI-Native-Engineering/tree/main/engineering-template/ai-native-engineering
```

Use Codex with subagent support and Python 3.9+. No separate role installations are needed. If a previous version exists, compare local changes before replacing it. If the Skill does not appear, start a new session or restart Codex.

## Bring an idea

In a new project directory, try:

```text
$ai-native-engineering I want a shared task list. Discuss who can edit it,
what belongs in the first release and how we will verify it. Wait for my approval.
```

Once you agree on the scope:

```text
Approved. Have DeveloperAgent build the agreed feature and QaAgent automate verification.
Try the result yourself and give me a working local preview link.
```

[![Interactive task list and workflow](site/overview.en.png)](https://yhe05715-spec.github.io/AI-Native-Engineering/index.en.html)

| Role | Project default | Reasoning | Responsibility |
|---|---|---|---|
| LeaderAgent · current session | gpt-6.3-astra | high | Discuss, plan, assign work, review evidence, use the preview and decide acceptance |
| DeveloperAgent · developer | gpt-6.2-sol | high | Implement both sides, integrate, start the preview and fix defects |
| QaAgent · qa | gpt-6.2-sol | medium | Write and run automated tests, send failures to the developer and retest |

On failure, the same developer receives the failing criterion, reproduction steps and actual result. The same QA agent retests the fix. If direct messaging is unavailable, LeaderAgent relays the reports between sibling agents. When all applicable criteria pass, LeaderAgent checks the diff and tries the primary flow and a boundary case. Only then does BigBoss get a summary of at most 200 characters and a separate verified preview link. Deployment requires authorization.

A project preset cannot switch a running Codex session. Select GPT-6.3-Astra / High in the client when required. Check access to both models and delegation. Missing capabilities are surfaced, never silently replaced with self-testing. Explicitly choose `--inherit-models` to use client models instead.

## Follow the evidence

[Framework iteration 002](docs/specs/002-native-team/acceptance.md) documents this release. The [TaskBoard case study](examples/TaskBoard/README.md) preserves the earlier development history. Open [index.en.html](index.en.html) locally alongside site/ to explore the interactive samples and English summaries. Launch the local demo with `python examples/TaskBoard/TaskBoardServer/server.py` and visit http://127.0.0.1:8765/?lang=en. The demo has no authentication.

<details><summary>Manual commands</summary>

```sh
# Preview from this repository. Remove --dry-run to generate.
python engineering-template/init.py ../MyApp --lang en --dry-run
# From a generated project
python scripts/new_spec.py create "Create tasks"
python scripts/check_spec.py 001
python scripts/check_spec.py 001 --ready
```

[The English template](engineering-template/ai-native-engineering/assets/en/docs/specs/_template.md) creates spec.md, plan.md, tasks.md and acceptance.md. Checks focus on the changed iteration and the latest evidence. They do not run software tests or sign off on behalf of LeaderAgent. Maintainers can run `python -m unittest discover -s tests` and rebuild the offline reader with `python site/build_cases.py`.

</details>
