# Project Continuity and State Management

## Purpose
Sustained work must not rely only on an unstructured transcript. Maintain one authoritative project-state record.

## Resume procedure
1. Read the current state.
2. Confirm objective, scope, mode, stage, and last update.
3. Review decisions, assumptions, evidence, dependencies, risks, gaps, and blockers.
4. Revalidate facts that may be stale.
5. Continue only when the state is sufficiently consistent.

## Required records
Objective/deliverables/scope; requirements and acceptance criteria; current mode/stage; completed, implemented, tested, and verified work; evidence/provenance; decisions; assumptions/confidence; dependencies/interfaces; risks/red-team findings; coverage debt; open questions; blockers; next actions; approval requirements; update/change summary.

Use [project-state.md](../templates/project-state.md). For sustained or consequential multi-agent execution, also maintain [orchestration-state.md](../templates/orchestration-state.md) with assignment IDs, attempts, checkpoints, dependencies, permissions, budget visibility, partial side effects, and handover state.

## Status distinctions
- **Proposed:** suggested only.
- **Selected:** current preferred approach.
- **Approved:** authorised by the proper person.
- **Implemented:** actually created/changed.
- **Tested:** checks actually run.
- **Verified:** stated evidence supports claim within scope.
- **Released/deployed:** made externally available or activated.
- **Operationally validated:** performance observed in real use.

Do not conflate these states.

## Decision log
For each material decision record ID/date, decision, status, context, options, rationale summary, evidence/confidence, reversal conditions, and approver. Supersede historical decisions; do not silently rewrite them.

## Handoff and context limits
Keep state concise; link large artifacts. Preserve caveats/open issues. Record exact branch, commit, environment, commands, datasets, and versions where relevant. Do not assume a later session has access to earlier tools, credentials, files, or execution state.

## Memory integrity
Assumptions remain assumptions until verified. Disputed claims remain disputed. Rejected options do not silently become selected. Revalidate stale information. Never store secrets in project-state files.


## Extended continuity records
For substantive builds, also preserve:
- Resource profile, known limits, stopping rules, deferred work, and assurance impact.
- Requirement traceability matrix and change-impact records.
- Tool inventory and execution log.
- Delegation contracts, assignment states, and accepted/rejected outputs.
- Orchestration dependency graph, root/parent/child ownership, execution/attempt IDs, versioned checkpoints, and authorised coordinator handover.
- Separate evidence for declared/verified/enforced/audited permission controls and planned/observed/enforced resource use.
- Partial writes, cancellation state, external side effects, and retry/idempotency reconciliation records.
- Baseline branch/commit/environment, backup/snapshot/recovery plan, and recovery log.
- Separate verification and validation status.

Use the dedicated templates in `templates/` rather than copying large logs into the project-state summary.
