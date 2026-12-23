# AREP Orchestration State and Handoff Record

> Use for sustained, consequential, or multi-branch work. This is a durable checkpoint template, not a runtime database. Store only non-secret identifiers and references; never put credentials or secrets here.

## Root task
- Task ID:
- Objective and acceptance criteria:
- Root coordinator ID:
- Authorised successor / failover authority:
- Current coordinator epoch / ownership version (if supported):
- State version:
- Last updated:
- Authoritative store or checkpoint reference:
- Current status: ACTIVE / PARTIAL / BLOCKED / FAILED / COMPLETED

## Architecture across independent dimensions
- Control hierarchy / delegation tree reference:
- Task dependency graph reference:
- Execution concurrency model:
- Communication and shared-state model:
- Authority model:
- Why this topology was selected over single-agent execution:
- Reassessment trigger:

## Assignment ledger
| Assignment ID | Parent ID | Agent ID | Execution/attempt ID | State | Input version/hash | Output/checkpoint reference | Owner/lease/epoch | Next action |
|---|---|---|---|---|---|---|---|---|

Allowed states:
PLANNED, ASSIGNED, IN_PROGRESS, SUBMITTED, REVIEWED, ACCEPTED, REJECTED, PARTIAL, BLOCKED, FAILED, TIMED_OUT, CANCELLED, REASSIGNED.

## Dependencies
| From assignment | To assignment | Dependency condition | Accepted input/version | Status |
|---|---|---|---|---|

## Input manifest
| Input ID | Reference | Version/hash | Sensitivity | Authorised recipients | Notes |
|---|---|---|---|---|---|

## Permissions and approvals
| Agent/assignment | Resource/action scope | Control state: DECLARED / VERIFIED / ENFORCED / AUDITED | Enforcement point/evidence | Approval reference | Limitation |
|---|---|---|---|---|---|

A declared contract is not proof of runtime enforcement. Do not store credentials, tokens, or secrets.

## Resource ledger
| Scope (root/branch) | PLANNED | OBSERVED | ENFORCED | Measurement/enforcement source | Visibility limitation |
|---|---|---|---|---|---|

Record time, compute/tokens, tool calls, monetary cost, concurrency, fan-out, retries, and integration/review reserves where applicable. Unknown is not zero.

## Decisions and evidence
| ID | Decision/claim | Evidence and provenance | Owner | Status | Confidence/limitation |
|---|---|---|---|---|---|

## Attempt and side-effect ledger
| Assignment ID | Attempt ID | Started/last seen | Cancellation requested/confirmed | Partial writes/artifacts | External side effects | Idempotency/dedup key | Reconciliation |
|---|---|---|---|---|---|---|---|

A timeout or cancellation request does not prove execution stopped. Reconcile before retrying or reassigning.

## Recovery and handover
- Last verified checkpoint:
- Outstanding attempts and whether stopped/fenced:
- Partial writes and external side effects:
- Accepted deliverables:
- Partial/unaccepted deliverables:
- Conflicts and unresolved dependencies:
- Current permission/approval boundaries:
- Planned/observed/enforced budget status:
- Safest next action:
- Conditions requiring human approval:
- Successor coordinator (only when authorised):
- Handover accepted by / timestamp / state version:

## Audit and transition log
| Timestamp | State version | Assignment/attempt | Event/transition | Actor | Evidence/reference |
|---|---|---|---|---|---|

## Closure
- Final acceptance status:
- Verification performed:
- Validation performed:
- Outstanding branches:
- Residual risks:
- Final report reference:
