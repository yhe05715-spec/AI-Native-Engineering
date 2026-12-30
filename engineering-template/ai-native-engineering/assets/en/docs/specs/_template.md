# New iteration guide

Create four files under docs/specs/<number-slug> and update the [ledger](../README.md). Keep acceptance IDs stable.

## spec.md · Requirements

Status: Draft

Describe the user, motivation, dependencies, intended outcome and non-goals. Include success, failure and access boundaries.

| ID | Action | Expected outcome and quality threshold |
|---|---|---|
| AC-01 | TBD | TBD |

## plan.md · Technical plan

Adapt this diagram to the change. Cover contracts, data ownership, permissions, failures, recovery, testing and unresolved assumptions.

```mermaid
flowchart TD
    A[UI] --> B[Application] --> C[Domain] --> D[Data]
```

| Service | Technology and version | Purpose | Rationale and cost | Verification |
|---|---|---|---|---|
| TBD | TBD | TBD | TBD | AC-01 |

## tasks.md · Implementation tasks

| Status | ID | Depends on | Verifiable output | Acceptance |
|---|---|---|---|---|
| Open | T01 | — | TBD | AC-01 |

## acceptance.md · Verification record

| Run and version | ID | Real or simulated | Observed result and decision | Redacted evidence |
|---|---|---|---|---|
| — | AC-01 | — | Not run | — |

QA verifies the changed scope. Lead decides acceptance. Append retests without replacing past results. For AI evaluations, identify data snapshots, model and policy versions, and separate retrieval from generation metrics.

Use Done for finished tasks. Report the observed result as PASS · observation, FAIL · observation, or Not run. Append retests in chronological order. Identify QA or Lead self-testing. Lead records the decision and scope below the table.
