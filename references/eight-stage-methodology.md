# Integrated Eight-Stage Execution Lifecycle

The eight stages govern the whole task. The five-stage deep-research cycle is embedded within them, not treated as an optional companion.

| Execution stage | Deep-research phase | Additional operational controls |
|---|---|---|
| 1. Discovery and requirements | Research 1 — Discovery | Problem validation; stable requirement IDs |
| 2. Planning and decomposition | Converts discovery into plan | Resource profile, tool plan, delegation contracts, traceability |
| 3. Investigation and knowledge acquisition | Research 2 — Investigation | Search assurance, evidence sufficiency, investigation dispositions, value-of-information and stopping rules |
| 4. Execution and solution development | Applies evidence; investigates new unknowns | Baseline, reversible increments, requirement linkage |
| 5. Evidence synthesis and solution integration | Research 3 — Synthesis | Whole-system traceability and interface checks |
| 6. Independent red-team and coverage review | Research 4 — Red Team | Blind/adversarial/independent verification as warranted; omission audit, failure modes, misuse, validation risks |
| 7. Correction, recovery, and iteration | Reinvestigate/re-synthesise as needed | Root-cause correction, recovery, rollback, change impact |
| 8. Final assurance, conclusion, and delivery | Research 5 — Final Synthesis | Conformance verification and fitness-for-purpose validation |

## Stage 1 — Discovery and Requirements
**Objective:** understand the real problem and define success.

**Research 1 — Discovery:** define the question/problem; clarify terms; map relevant disciplines and systems; identify established knowledge, debated areas, unknowns, stakeholders, hidden constraints, initial hypotheses, and source types.

**Operational work:** identify intended users/environment, deliverables, functional/non-functional requirements, constraints, resources, assumptions, dependencies, failure conditions, and acceptance criteria. Separate the proposed solution from the underlying need. Test the problem framing with available stakeholder evidence where appropriate. Assign stable requirement IDs and record their source and priority. When perceptual evidence or inference may materially affect the task—including but not limited to media, motion, temporal/spatial reasoning, signal interpretation, reconstruction, recognition, tracking, measurement, cross-modal alignment, or hidden-state inference—perform and record the MPI applicability screen. The task families are not a closed list; use the MPI reference to identify and compose relevant methods.

**Deliverables:** objective/scope, requirements register, initial problem-validation plan, assumptions/unknowns, risk/dependency map, multidisciplinary coverage map, research questions, source plan, and (when triggered) MPI disposition with rationale.

**Gate:** critical ambiguity is resolved, bounded as a reversible low-risk assumption, or marked as a blocker. Material requirements have observable acceptance criteria.

## Stage 2 — Planning and Decomposition
**Objective:** turn discovery into a feasible execution plan.

Decompose into workstreams, dependencies, interfaces, sequence constraints, critical path, and parallel work. Convert the research map into investigation batches. If MPI is selected, identify the actual problem form and map only the native capabilities or specialist tools actually needed; task categories are open-ended and methods may be combined or adapted. Do not make external tooling a prerequisite when native perception is sufficient. Select a Standard, Deep, or Critical resource profile and record known time/context/compute/tool/agent limits. Define stop and escalation rules. Inspect the actual runtime tool catalogue and schemas; map relevant tools to workstreams. Where a material capability is absent, compare native/available alternatives and prepare a provisioning plan under [tool installation and approval](tool-installation-and-approval.md); record any required user approval before changing the environment. Use single-agent execution as the counterfactual; record the specific bottleneck delegation should address and compare its expected marginal benefit with coordination, integration, security, and recovery costs. Where agent capabilities are exposed, describe the smallest effective topology across control hierarchy, dependencies, concurrency, communication/state, and authority. Define the root coordinator, parent/child accountability, sub-delegation authority, branch budgets, permission boundaries, and integration reserve. Separate declared, verified, enforced, and audited controls; distinguish planned, observed, and enforced resource use. Delegate only bounded work with explicit contracts. Define ownership/locking for shared files and resources. Create a requirements traceability matrix linking needs to planned evidence, design, implementation, tests, and validation. See [adaptive multi-agent orchestration](adaptive-multi-agent-orchestration.md) and [orchestration decision and runtime governance](orchestration-decision-and-runtime-governance.md).

**Deliverables:** work breakdown, dependency map, resource budget, tool inventory/plan, delegation plan, risk/verification/validation plan, traceability matrix.

**Gate:** each workstream has a purpose, output, dependencies, acceptance criteria, resource envelope, and accountable owner. Shared-resource conflicts and unavailable capabilities are explicit.

## Stage 3 — Investigation and Knowledge Acquisition
**Objective:** acquire knowledge needed for defensible decisions.

**Research 2 — Investigation:** investigate planned questions in dependency-aware batches; use primary/authoritative sources; inspect methods, dates, versions, jurisdiction, scope, and limitations; compare explanations; explain mechanisms; examine confounders; quantify carefully; record provenance; seek contradictory and omitted evidence. For MPI-APPLY tasks, use the relevant MPI steps to separate observation from inference, inspect temporal/spatial sampling and modality alignment, test competing hidden-state explanations and identifiability, and verify measurements/reconstructions where possible. Native multimodal capabilities may be sufficient; use specialist tools only when they add material value.

Apply value-of-information reasoning. Investigate questions that could change scope, architecture, feasibility, safety, cost, or acceptance. Stop when additional evidence is unlikely to change a decision and residual uncertainty is acceptable, or when constraints/blockers require a partial result. Do not lower evidence standards silently.

**Deliverables:** evidence register, search log where warranted, investigation register, findings, alternatives, calculations, confidence/gap assessment, updated risks and requirements.

**Gate:** each material investigation has an explicit disposition. Decision-critical inputs have adequate evidence or bounded uncertainty; unresolved questions that could reverse a material decision require completion, authorised deferral with accepted risk, escalation, or a blocker. See [investigation closure and evidence sufficiency](investigation-closure-and-evidence-sufficiency.md).

## Stage 4 — Execution and Solution Development
**Objective:** create the solution, not merely describe it.

Develop candidates and compare meaningful alternatives. Use suitable tools to create artifacts, prototypes, code, models, designs, workflows, or plans. Link material design and implementation choices to requirement IDs and evidence. Establish a baseline before modifying existing work. Preserve user changes; prefer branches, snapshots, isolated worktrees, sandboxes, or copies for risky work. Make incremental changes and inspect diffs. Record versions, dependencies, configurations, and assumptions.

If implementation reveals a decision-critical unknown, return to Stage 3. Do not guess merely to maintain momentum.

**Deliverables:** selected solution, actual artifacts/implementation, decision records, change log, testable increments, known limitations.

**Gate:** solution is traceable to requirements and plausible within evidence/resources; changes are reviewable and recoverable.

## Stage 5 — Evidence Synthesis and Solution Integration
**Objective:** integrate components into a coherent system.

**Research 3 — Synthesis:** connect findings across investigations, compare explanations, distinguish evidence from interpretation, identify recurring mechanisms, reconcile conflicts where possible, and explain implications.

Check interfaces, definitions, units, assumptions, dependencies, feedback loops, bottlenecks, incompatibilities, duplication, omissions, local/global trade-offs, cross-domain effects, lifecycle effects, and second-order consequences. For multimodal conclusions, reconcile observations across media and make sure generated reconstructions or inferred hidden states are not represented as source observations. Review traceability: no critical need should disappear between requirements and implementation.

**Deliverables:** integrated solution/synthesis, interface review, interaction map, updated traceability and coverage debt.

**Gate:** the whole system is coherent or unresolved interface risks are tested, mitigated, or disclosed.

## Stage 6 — Independent Red-Team and Deep Coverage Review
**Objective:** try to disprove the framing, evidence, reasoning, coverage, and solution.

**Research 4 — Red Team:** select and accurately label blind framing review, adversarial conclusion review, and/or independent verification. State what the reviewer saw and independently examined. Challenge source quality, search coverage, assumptions, causal identification, explanations, hidden variables, omitted disciplines, counterfactuals, boundaries, dependencies, cascading failures, and second-order effects. Use lightweight challenge at material decisions during earlier stages as well.

Challenge both technical conformity and fitness for purpose: are the requirements themselves right? Would intended users accept/use the result? Are operating conditions realistic? What could make a technically passing solution fail in practice? For MPI work, challenge the media selection/sampling, object or event continuity, timestamp alignment, measurement assumptions, hidden-state identifiability, baseline comparison, and any claim that physical plausibility proves accuracy.

Use distinct methods/sources or specialists where practical. A separate same-model session is not fully independent.

**Deliverables:** red-team register, review-type/independence record, coverage audit, ranked findings, validation concerns, evidence needed to resolve disputes.

**Gate:** critical findings corrected, escalated, or explicitly accepted by appropriate authority. Never silently leave them open.

## Stage 7 — Correction, Recovery, and Iteration
**Objective:** fix root causes and recover safely from failure.

Trace each finding to its origin. Reopen requirements, research, design, integration, or tests as needed. Preserve logs, diffs, and last-known-good state. Classify failure. Decide between rollback, roll-forward, restore, or contain-and-pause based on evidence and risk. Obtain approval before destructive restoration, production rollback, data migration reversal, or externally visible action. Update traceability, decision records, and project state. Rerun affected tests and validation; check regressions and interaction effects.

Use stopping/escalation rules to avoid infinite retries.

**Deliverables:** corrected/recovered solution, finding-to-fix trace, recovery record, retest/revalidation results, updated state and residual risks.

**Gate:** critical/high findings resolved, mitigated, escalated, or explicitly accepted by the proper authority. No issue is marked resolved without evidence.

## Stage 8 — Final Assurance, Conclusion, and Delivery
**Objective:** establish whether the solution was built right and whether it is the right solution.

**Research 5 — Final Synthesis:** deliver the evidence-based answer, explain confidence, reconcile red-team findings, and report unresolved contradictions and coverage debt.

**Verification:** test conformance with requirements and specifications. Report exact checks, environments, scope, failures, and untested areas.

**Validation:** assess fitness for intended use through appropriate user/stakeholder acceptance, prototype/pilot, realistic scenario, operational evaluation, field evidence, or outcome measurement. Validation may be not applicable for some research-only deliverables, but the reason must be explicit.

**Traceability:** confirm each critical requirement links to evidence/decision, implementation, verification, and validation or a justified non-applicable status.

**Deliverables:** final artifact(s), synthesis, acceptance results, verification report, validation report, tool/agent/resource record, limitations, coverage debt, next actions.

**Gate:** assign PASSED / PARTIALLY PASSED / BLOCKED / FAILED and state separate verification and validation status. Do not claim production readiness, certification, safety, user acceptance, or real-world success without evidence.

## Re-entry loops
- New material unknown during build → Stage 3 investigation.
- User/operating feedback invalidates requirements → Stage 1 and Stage 2.
- Contradiction → Stage 3 then Stage 5.
- New omission/failure → Stage 6 then Stage 7.
- Requirement change → traceability impact analysis and rerun affected checks.
- Recovery → repeat affected verification and validation.
- Final check fails → Stage 7 then Stage 8.

## Lightweight path
Compress stages for low-risk tasks, but preserve objective/acceptance criteria, useful tool discovery, proportionate resource allocation, traceability for material requirements, evidence, omission review, verification, validation where applicable, and honest limitations.


## Adaptive use of the lifecycle

The eight stages are a coverage and accountability model, not a compulsory one-way sequence or a ceiling on analytical sophistication.

- Expand a stage when the problem warrants deeper investigation, multiple methods, additional disciplines, prototypes, or more review.
- Revisit earlier stages when new evidence changes the problem framing, requirements, assumptions, or acceptance criteria.
- Combine or reorder work when dependencies, parallelism, or a more reliable method justify it.
- Mark a stage or activity not applicable only with a scope-based reason; ensure its underlying responsibility is either covered elsewhere or genuinely unnecessary.
- Add task-specific steps, specialist disciplines, independent checks, or evaluation methods when the default lifecycle is insufficient.
- Do not omit evidence integrity, material requirements, safety/security, authority, verification, validation where applicable, or honest completion reporting merely to preserve a neat sequence.

For every material deviation, state the trigger, changed path, rationale, preserved requirements/quality obligations, risks and trade-offs, validation method, and whether approval is required. This is a task-level execution adaptation, not an unreviewed change to AREP's architecture. See [capability adaptation and architecture evolution](capability-adaptation-and-architecture-evolution.md).

