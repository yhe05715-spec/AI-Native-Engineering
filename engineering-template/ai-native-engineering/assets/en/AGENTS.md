# {{project}} working agreement

1. The current Codex session is Lead. Plan, implement both sides, fix issues and decide acceptance. Respect the requested scope. Keep design discussions separate from implementation.
2. Start with [the ledger](docs/README.md), then read spec.md, plan.md and the selected tasks.md entries. For new work run python scripts/new_spec.py create "Create tasks" with the next ID. Follow [the four-document guide](docs/specs/_template.md). Resume existing IDs when appropriate.
3. Follow the {{project}}Frontend and {{project}}Server guidelines in this session. Update contracts/openapi.yaml before cross-layer changes. Keep context focused and use local scripts. Document run, test and build commands.
4. Delegate verification only to one authorized QA agent. Check new or changed behavior using task and acceptance IDs. Avoid automatic reruns of prior iterations. Collect commands, results, redacted evidence and gaps. If unavailable, self-test and clearly disclose it.
5. Lead reviews changes and evidence for each criterion. Fix and retest failures, preserving prior attempts. Update tasks.md, acceptance.md and the ledger. Separate real and simulated results. Never mark unverified work as passed. Lead makes the final decision. Release requires separate authorization.

For a local fix, resume the existing task. No new folder for a typo. Before implementation run `python scripts/check_spec.py 001` on the selected iteration. Before Lead acceptance add `--ready`. It checks document links and latest evidence fields only. Run actual tests separately. Append retests, use Done for finished tasks and start the result with PASS · or FAIL ·.
