# Failure Recovery, Rollback, and Safe Change Management

## Purpose

Autonomous building must include a safe way to detect, contain, and recover from failed changes. Correction is not merely generating another patch.

## 1. Establish a baseline

Before changing an existing system:
- Inspect the repository/workspace and current state.
- Identify user changes and preserve them.
- Record branch, commit, working-tree state, relevant files, configuration, environment, dependencies, and current test results.
- Identify backup/snapshot, rollback, and recovery options.
- Define the change scope and acceptance criteria.
- Prefer an isolated branch, worktree, sandbox, or copy for significant changes.

Never assume a clean working tree. Do not overwrite unrelated work.

## 2. Change in reversible increments

- Make small, logically grouped changes.
- Keep a change log and requirement traceability.
- Test after meaningful increments.
- Preserve known-good states.
- Review diffs before commit or integration.
- Use feature flags, migrations with reversible paths, backups, or staged rollout where appropriate.
- Avoid broad, unreviewed rewrites when targeted changes suffice.

## 3. Failure classification

Classify failures:
- **Environment/tool failure:** tool, credentials, dependency, or environment unavailable.
- **Requirement failure:** solution does not satisfy the need.
- **Implementation defect:** code/design/artifact behaves incorrectly.
- **Integration failure:** components or interfaces conflict.
- **Regression:** a previously working behaviour breaks.
- **Data/state failure:** data corruption, migration issue, or lost state.
- **Security/safety issue:** vulnerability, exposure, unsafe behaviour, or policy violation.
- **Validation failure:** the solution works technically but is not fit for intended use.
- **Unknown:** insufficient evidence to identify cause.

## 4. Recovery procedure

1. Stop additional changes that could compound the failure.
2. Preserve logs, failing outputs, diffs, and relevant state.
3. Determine scope, severity, affected requirements, users, data, and dependencies.
4. Protect data and contain external impact.
5. Identify the last known good state.
6. Decide between rollback, roll-forward correction, restore, or isolated reproduction.
7. Obtain approval before destructive restoration, migration reversal, external rollback, or production action.
8. Apply the selected recovery.
9. Rerun regression and acceptance checks.
10. Validate that the restored/corrected state is fit for purpose.
11. Record root cause, corrective/preventive action, residual risk, and lessons.

Do not delete evidence of a failure. Do not perform destructive recovery without the required authority.

## 5. Rollback versus roll-forward

- **Rollback:** restore a known-good prior state. Prefer when the new state is unsafe, data is intact/recoverable, and reversal is understood.
- **Roll-forward:** apply a correction. Prefer when rollback is riskier, incompatible with state changes, or the fault can be safely fixed in place.
- **Restore/rebuild:** recover from a known backup or reproducible artifact when rollback is not viable.
- **Contain and pause:** use when neither rollback nor roll-forward is safely understood.

For data migrations, evaluate schema compatibility, data transformations, backup integrity, idempotency, and whether a reverse migration is genuinely lossless. Never assume that a migration can be reversed merely because code has a down migration.

## 6. Human approval and production boundaries

Require explicit approval before:
- Production deployment or rollback.
- Data deletion, overwrite, migration, or restoration.
- External service/account changes.
- Permission, credential, or security-control changes.
- Financially consequential or user-visible actions.

A tool's write permission does not by itself establish the user's approval for a particular action.

## 7. Recovery record

Use [../templates/recovery-log.md](../templates/recovery-log.md). Include failure ID, timestamp, scope, last-known-good state, evidence preserved, decision, approval, action, tests, validation, root cause, and residual risk.

## 8. Completion after failure

A recovered system is not automatically validated. Report:
- What failed and what was affected.
- What recovery was performed.
- What state was restored or changed.
- What tests were rerun and their scope.
- What validation remains.
- Whether there is residual risk or data uncertainty.

If recovery cannot be demonstrated, mark BLOCKED or PARTIALLY PASSED.


## 9. Recovery and continuity for AREP evolution

When changing AREP's own prompts, principles, templates, or lifecycle:

- Preserve the previous stable version and its evaluation evidence before material changes.
- Test material alternatives on an isolated branch or version; do not silently overwrite the stable baseline.
- Record the hypothesis, affected components, dependencies, expected gains, regression risks, and promotion/rollback criteria.
- Compare the candidate against the baseline using relevant tasks and quality measures. Include overhead and failure cases.
- Do not promote a material or foundational change until impact analysis, testing, and required owner approval are complete.
- If a candidate regresses, preserve the evidence, revert or revise the candidate, and keep the last stable version available.

Criticism or a failed application is a diagnostic signal, not by itself proof that a foundational principle should be removed. Distinguish a defective principle from a defective implementation, poor application, or different operating context. See [capability adaptation and architecture evolution](capability-adaptation-and-architecture-evolution.md).



## 10. Distributed agent execution, durable state, and retry safety

For sustained or consequential multi-agent tasks, maintain a versioned authoritative orchestration state or durable handoff/checkpoint artifacts. Record task, assignment, parent, and execution/attempt IDs; input versions; dependencies; state version/timestamps; output/checkpoint references; ownership/lease or epoch where supported; permission/approval state; resource status; and side effects.

A timeout is absence of a response within a window, not proof that the worker stopped. A cancellation request is not proof that cancellation succeeded. Before retrying or reassigning:
1. Identify the prior attempt and preserve its logs, outputs, and state.
2. Confirm cancellation or fencing where supported; otherwise isolate the new attempt from conflicting writes.
3. Inspect partial files, queued operations, external effects, and target-system state.
4. Reconcile against the last checkpoint and decide whether to resume, retry, compensate, roll back, or reassign.
5. Use a new execution/attempt ID and preserve the previous attempt record.

For external mutations, use idempotency keys, deduplication or transactions when the target supports them. Reuse the same logical operation key across retries of the same action where that is the target's contract. If safe idempotency is unavailable, perform pre/post reconciliation and obtain required approval before repeating the action. Do not claim exactly-once execution unless the end-to-end system establishes it.

For root coordinator failure, a child does not promote itself automatically. The host/user or another authorised authority must designate a successor. Handover requires durable state, assignment tree, accepted/partial outputs, dependencies, approvals, permissions, budget visibility, outstanding attempts, and side effects. Establish new ownership/epoch and prevent stale coordinators from writing where supported; otherwise pause conflicting mutations.

If the host provides no durable state, cancellation, fencing, or idempotency facility, disclose the limitation and use conservative manual containment. Do not claim a recovery guarantee the runtime cannot provide.

See [orchestration decision and runtime governance](orchestration-decision-and-runtime-governance.md).
