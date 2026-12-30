# Iteration ledger

[New iteration guide](specs/_template.md) · [Working agreement](../AGENTS.md) · [API contract](../contracts/openapi.yaml)

## Iterations

| ID | Goal | Status | Scope | Plan and evidence |
|---|---|---|---|---|

Run `python scripts/new_spec.py create "Create tasks"` at the project root. Share one ID across frontend and backend. Update this ledger after verifying the changes. Keep earlier evidence.

Run `python scripts/check_spec.py 001 --ready` to inspect one iteration before LeaderAgent review. Use the actual ID. The script cannot run tests or judge whether evidence is true.
