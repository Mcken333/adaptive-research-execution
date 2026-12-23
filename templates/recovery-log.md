# AREP Failure and Recovery Log

## Incident
- Failure ID:
- Date/time:
- Environment / branch / commit / version:
- Root task ID:
- Assignment ID / parent ID:
- Execution/attempt ID:
- Coordinator ID / epoch:
- State/checkpoint version:
- Failure classification:
- Severity:
- Affected requirements, users, data, and components:

## Evidence preservation
- Logs and outputs:
- Reproduction steps:
- Diff/change reference:
- Last known good state:
- Backups/snapshots available and integrity:
- Input/output manifest and versions:
- Outstanding agent attempts and status:
- Cancellation requested / confirmed / unknown:
- Partial writes, queued operations, external side effects:
- Resource budget: planned / observed / enforced:
- Permission state and enforcement evidence:

## Diagnosis
- What happened:
- Known facts:
- Hypotheses:
- Root cause or unresolved cause:
- Potential secondary effects:

## Recovery decision
- Chosen action: ROLLBACK / ROLL-FORWARD / RESTORE / CONTAIN-AND-PAUSE
- Alternatives considered:
- Why selected:
- Data/state risks:
- Approval required:
- Approval status:
- Retry/reassignment safe? Evidence:
- Idempotency/deduplication key or reconciliation method:
- Stale-worker fencing/ownership control:
- Successor coordinator authorised by (if applicable):

## Recovery execution
- Exact action/commands:
- Files/resources changed:
- Operator/tool:
- Time:
- Result:
- New execution/attempt ID:
- State version / checkpoint after recovery:
- Reconciled external state:

## Post-recovery verification and validation
| Check | Method | Result | Evidence | Limitation |
|---|---|---|---|---|

## Closure
- Root cause:
- Corrective action:
- Preventive action:
- Residual risk:
- Follow-up owner/trigger:
- Status: RESOLVED / PARTIALLY RESOLVED / BLOCKED / OPEN
