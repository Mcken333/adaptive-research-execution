# AREP Resource and Depth Plan

## Task
- Objective:
- Operating mode:
- Date:
- Profile: STANDARD / DEEP / CRITICAL
- Why this profile fits:

## Known limits
| Resource | Budget/limit | Source of limit | Confidence / caveat |
|---|---|---|---|
| Time/deadline | | User / host / estimate | |
| Context | | Host / approximate | |
| Compute/tokens | | Host / user / unavailable | |
| Tool calls/cost | | Host / estimate / unavailable | |
| Agents/sessions | | Host / user / estimate | |
| Human review | | Confirmed / unavailable | |

Do not invent limits. Mark unavailable when the host does not expose them.

## Workstream allocation
| Workstream | Importance/consequence | Uncertainty | Planned effort/depth | Tools/agents | Stop or escalation trigger |
|---|---|---|---|---|---|

## Decision-critical uncertainties
| Question | Decision it could change | Expected value of information | Cost to investigate | Priority |
|---|---|---|---|---|

## Three-layer stopping hierarchy

### 1. Quality — completion gate
- Acceptance criteria:
- Evidence and verification required for claimed completion:
- Validation level appropriate to intended use:
- Criteria currently met / unmet / unverified:
- Supported completion status: PASSED / PARTIALLY PASSED / BLOCKED / FAILED

### 2. Value — marginal-effort decision
- What could additional work materially change?
- Expected benefit and uncertainty reduction:
- Estimated cost in time, context, tools, and money:
- Mandatory obligations that still require action:
- Decision: CONTINUE / DEPRIORITISE / STOP WITH PARTIAL STATUS
- Rationale:

### 3. Time and resources — execution boundary
- Time/deadline limit and whether hard or flexible:
- Remaining authorised budget:
- Trigger for pausing:
- Work that must be preserved at the limit:
- Deferred criteria/tasks and unresolved risks:
- Impact on assurance:
- Additional authority/budget needed to continue:

**Rule:** Reaching a time/resource limit does not constitute successful completion. Pause, preserve verified work, disclose unmet criteria and unresolved risks, and report PARTIALLY PASSED, BLOCKED, or FAILED as supported. Never lower evidence or approval standards to meet a deadline.

## Handoff and resource review
- Context/state checkpoint:
- Work deferred:
- Why deferred:
- Impact on assurance:
- Next highest-value task:


## Multi-agent allocation (complete when delegation is used)
- Root coordinator:
- Single-agent counterfactual and why delegation is justified:
- Selected topology pattern(s):
- Control hierarchy reference:
- Task dependency graph reference:
- Execution/concurrency model:
- Communication/state model:
- Authority model:
- Overall authorised budget:
- Integration, verification, recovery, and reporting reserve:

| Assignment / agent | Parent ID | Workstream | PLANNED allocation | OBSERVED usage/source | ENFORCED cap/evidence | Permission scope | Child delegation allowed? | Status |
|---|---|---|---|---|---|---|---|---|
| | | | | | | | | |

- Aggregate descendant usage (known / approximate / unavailable):
- Planned vs observed vs enforced variance:
- Coordination/context-transfer overhead:
- Fan-out, nesting, concurrency, retry limits and enforcement:
- Duplicate or overlapping assignments:
- Budget exhaustion and branch disposition:
- Resource visibility limitations:

**Rule:** a planned allocation is not observed usage; observed usage is not an enforced cap. A child coordinator may distribute only its authorised share. Aggregate visible descendant usage, disclose missing telemetry, and reserve integration/review capacity. Unknown is not zero or proof of compliance.
