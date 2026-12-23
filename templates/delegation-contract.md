# AREP Agent Delegation Contract

## Assignment
- Work item ID:
- Role/specialty:
- Agent or specialist tool (if no agent is assigned):
- Parent assignment ID:
- Parent/coordinator agent:
- Root task ID:
- Root coordinator:
- Assigned agent/session/runtime:
- Agent role/capability fit:
- Agent identity evidence: RUNTIME_AUTHENTICATED / HOST_ASSIGNED_UNVERIFIED / DECLARED_ONLY / UNKNOWN
- Identity evidence reference:
- Topology position: ROOT / DIRECT CHILD / NESTED CHILD
- Control hierarchy / parent-child graph reference:
- Dependency graph / handoff conditions:
- Execution/concurrency model:
- Communication and state model:
- Authority model:
- Status: PLANNED / ASSIGNED / IN PROGRESS / SUBMITTED / REVIEWED / ACCEPTED / REJECTED / PARTIAL / BLOCKED / FAILED / TIMED OUT / CANCELLED / REASSIGNED
- Execution/attempt ID:
- State version / checkpoint reference:

## Objective
- Exact question or deliverable:
- Why this work is delegated:
- Single-agent counterfactual / limitation addressed:
- Expected marginal benefit:
- Coordination, security, integration, and recovery costs:
- Expected output format:

## Context and inputs
- Relevant objective/requirements:
- Key decisions:
- Sources/evidence:
- Files/data/interfaces and versions:
- Dependencies:

## Scope and constraints
- Included:
- Excluded:
- Technical constraints:
- Time/resource budget:
- PLANNED resource allocation (time/context/compute/tool calls/cost):
- OBSERVED resource usage and telemetry source:
- ENFORCED resource cap and enforcement evidence:
- Aggregate branch allocation / parent ceiling:
- Concurrency, fan-out, nesting, and retry limits:
- Resource visibility: COMPLETE / PARTIAL / UNAVAILABLE / UNKNOWN
- Privacy/security constraints:
- Assumptions to preserve or challenge:

## Permissions
- Read-only / bounded write scope:
- Allowed resources/files:
- Prohibited actions:
- External side effects requiring approval:
- Control evidence: DECLARED / VERIFIED / ENFORCED / AUDITED (record separately):
- Actual enforcement point and evidence:
- May this agent create/delegate to subagents? YES / NO
- If YES: permitted subtree scope, child permissions, depth/fan-out limits, resource ceiling, and approval constraints:
- Tools and connected resources actually available to this agent (confirm independently):

## Acceptance criteria
| Criterion | Required evidence | Pass condition |
|---|---|---|

## Evidence and handoff
- Sources/citations:
- Calculations/commands/tests:
- Files changed and diff/reference:
- Branch/commit/artifact ID:
- Input manifest references and versions/hashes:
- State/checkpoint version and reference:
- Execution/attempt ID:
- Idempotency/deduplication/reconciliation reference (for mutations):
- Assumptions and limitations:
- Conflicts or unanswered questions:
- Child assignments created (IDs, owners, states, outputs):
- Descendant resource usage (known / approximate / unavailable):
- Failed, timed-out, cancelled, or reassigned branches:
- Risks or recommended follow-up:

## Coordinator review
- Scope respected:
- Acceptance criteria met:
- Outputs inspected:
- Independent checks performed:
- Conflicts reconciled:
- Decision: ACCEPTED / REJECTED / NEEDS REVISION
- Reason and next action:


## Parent / subtree review
- Parent accepts this assignment's own deliverable:
- Child assignments reviewed (if sub-delegation was authorised):
- Subtree outputs integrated and conflicts reconciled:
- Descendant permissions and resource limits respected:
- Shared-resource changes inspected:
- Parent decision: ACCEPTED / REJECTED / NEEDS REVISION / PARTIAL
- Root-level escalation required:


## Runtime enforcement, resource, and recovery evidence
- Agent identity verified by:
- Delegated scope is a subset of parent authority:
- Child runtime permissions inspected independently:
- Permission state by operation/resource: DECLARED / VERIFIED / ENFORCED / AUDITED
- External enforcement point:
- Budget state: PLANNED / OBSERVED / ENFORCED
- Usage source and unobservable components:
- Durable state/checkpoint and version:
- Cancellation/timeout confirmation:
- Partial-write and external-side-effect reconciliation:
- Retry safety / idempotency evidence:
- Root handover authority (if applicable):


### Status-transition discipline
Record each state transition with actor, timestamp, previous/new state, and evidence. A new retry or reassignment receives a new execution/attempt ID; preserve the previous attempt instead of rewriting its history. A timeout or cancellation request is not a confirmed stop.


## Approval records
| Action | Scope | Approver ID | Status: PENDING / APPROVED / REJECTED / EXPIRED / NOT_REQUIRED | Approval reference | Approved at / expiry |
|---|---|---|---|---|---|
| | | | | | |

An action requiring approval remains unauthorised until a valid approval covers the specific action and scope. A parent or child agent cannot approve on behalf of the user unless that authority was explicitly granted.
