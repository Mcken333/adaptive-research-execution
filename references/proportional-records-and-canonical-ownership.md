# Proportional Records and Canonical Ownership

## Purpose

AREP uses records to preserve decisions, evidence, requirements, traceability, resource use, review, and recovery. More documents do not automatically create more assurance. Use the smallest coherent record set that preserves the information the task actually needs.

## Select a record profile

### Lightweight
For bounded, low-risk tasks:
- Objective and acceptance condition.
- Key evidence/assumptions.
- Completion status and material limitation.

A single concise note or final response may be enough.

### Standard
For moderate tasks or deliverables:
- Requirements/acceptance register where multiple material needs exist.
- Evidence/research record for material claims.
- Verification results and final delivery status.
- Project state only if work continues across sessions or stages.

### Deep
For complex, multidisciplinary, uncertain, or sustained projects:
- Standard records plus traceability matrix, decision history, coverage debt, search log, investigation register, and relevant stage reports.
- Explicit owners and change history for canonical records.

### Critical
For high-consequence safety, legal, financial, security, regulatory, or operational work:
- Deep records plus risk/recovery log, approvals, independent review record, evidence provenance at the required assurance level, and professional/operational assurance where necessary.

Profiles are selection aids, not rigid packages. Add or omit a record with rationale. Critical obligations cannot be waived by choosing a lighter template.

## Canonical ownership

Use one canonical home for each class of information:
- **Project state:** current summary, status, pointers, decisions needing attention, and next actions. It points to detail; it does not duplicate all detail.
- **Requirements register:** canonical user/stakeholder needs, stable IDs, priorities, acceptance criteria, and requirement change history.
- **Research matrix/evidence register:** canonical claims, evidence, source appraisal, confidence, contradictions, and research gaps.
- **Research search log:** canonical retrieval/search provenance, search strategy, queries, filters, selection, exclusions, and access limitations.
- **Investigation register:** canonical question status, sufficiency assessment, dispositions, owners, and reopening triggers.
- **Traceability matrix:** canonical relationships among requirements, evidence, decisions, components, tests, validation, and delivery.
- **Decision log:** canonical rationale for material choices and accepted trade-offs when not already held by a project decision system.
- **Review record:** canonical independent-review scope, independence, findings, and resolution evidence.
- **Stage reports:** dated activity/history and handoff summaries; they refer to canonical records rather than becoming competing copies.
- **Resource/tool/recovery records:** each owns its respective measurements, capability observations, and incident/recovery events.

A task may combine these in one file or database if field ownership remains clear. Never maintain two competing canonical versions of the same fact.

## Update and consistency rules

- Update the canonical record first; update project-state pointers/status second.
- Use stable IDs and explicit links between records.
- Record event date separately from last-updated time when material.
- Mark stale copies as snapshots and identify their source/version.
- Do not copy secrets or unnecessary personal data.
- When a requirement, evidence item, or decision changes, update its canonical owner and perform traceability impact analysis.
- If a canonical record is unavailable, create a temporary snapshot labelled non-canonical and reconcile it before delivery.

## Overhead test

Before creating a new form or record, ask what failure it prevents, who will maintain it, where the information canonically belongs, and whether an existing record can hold it without ambiguity. Avoid mandatory forms for every simple task. Use explicit rationale when record complexity is materially below or above the selected profile.
