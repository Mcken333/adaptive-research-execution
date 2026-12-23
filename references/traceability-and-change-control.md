# Requirements Traceability and Change Control

## Purpose

Maintain an unbroken link between the user's objective and the delivered outcome. This prevents scope drift and makes it possible to assess what a requirement change affects.

## Traceability chain

For each material requirement, connect:

**User need → Requirement → Research question/evidence → Decision → Design/component → Implementation/artifact → Test/verification → User/operational validation → Delivery status**

Not every requirement needs every link. State why a link is not applicable rather than leaving ambiguity.

## Requirement identifiers

Assign stable IDs (for example R-001). Keep IDs stable when wording changes; create a new ID only when the requirement is materially different. Record source, priority, rationale, and acceptance criteria.

Use [../templates/traceability-matrix.md](../templates/traceability-matrix.md).

## Traceability checks

At planning and delivery:
- Every critical requirement has a solution path.
- Every implemented feature maps to an approved or selected requirement.
- Every material design decision maps to a requirement, evidence, or explicitly accepted trade-off.
- Every acceptance criterion has an appropriate test or validation method.
- Every failed/partial result maps back to an affected requirement.
- Every omitted requirement has an explicit disposition.
- No extra feature silently expands scope or risk.

## Change impact analysis

When a requirement, assumption, source, component, interface, tool, or constraint changes:
1. Record the change, source, date, requester, and approval where required.
2. Identify affected requirements and downstream links.
3. Reassess research, decisions, design, implementation, tests, security, cost, schedule, and risks.
4. Identify which previous verification/validation results are invalidated.
5. Update the plan and project state.
6. Obtain approval for material scope, budget, risk, or external-state changes.
7. Rerun affected checks after implementation.

Do not assume a small textual change has small system impact.

## Decision traceability

For every material decision record options, evidence, assumptions, rationale summary, trade-offs, confidence, approver/status, and conditions that would cause reversal.

## Version and artifact traceability

For software/design/build tasks, record relevant branch, commit, file path, schema/version, dependency versions, environment, tool versions, generated artifact IDs, and test commands. Do not claim reproducibility if those records are missing.

## Change-control states

Use PROPOSED, APPROVED, IMPLEMENTED, VERIFIED, VALIDATED, RELEASED, or SUPERSEDED as appropriate. These states are distinct. A change can be implemented but not verified, or verified but not user-validated.


## Traceability for adaptations and architecture changes

For a material task-level deviation, record the reason, changed sequence/method, requirements and quality obligations preserved, affected checks, risks, validation, and approval status. Reassess downstream traceability whenever the deviation changes evidence, design, implementation, or acceptance.

When changing AREP itself, trace the proposal from the observed problem and supporting evidence through the affected principle/component, dependent references/prompts/templates/evaluations, experiment, review, approval, implementation, verification, and promotion status. Classify the change as execution adaptation, local refinement, reversible experiment, material component change, or foundational change. Preserve a stable baseline and record the route to revert. See [capability adaptation and architecture evolution](capability-adaptation-and-architecture-evolution.md).

