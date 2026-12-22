# Integrated Eight-Stage Execution Lifecycle

The eight stages govern the full task. The five-stage deep-research cycle is embedded within them; it is not an optional side workflow.

| Research phase | Primary execution-stage location |
|---|---|
| Research 1 — Discovery | Stage 1 |
| Research 2 — Investigation | Stage 3 |
| Research 3 — Synthesis | Stage 5 |
| Research 4 — Red Team | Stage 6 |
| Research 5 — Final Synthesis | Stage 8 |

Stages 2, 4, and 7 connect evidence to planning, actual creation, and correction. The research cycle may be repeated for a new material unknown discovered during execution.

## Stage 1 — Discovery and Requirements
**Objective:** understand the real problem and define success.

**Integrated research work (Research 1 — Discovery):** define the question/problem; clarify terms; map relevant disciplines and systems; identify established knowledge, debated areas, unknowns, stakeholders, hidden constraints, initial hypotheses, and high-value source types. Do not begin detailed research before defining scope.

**Execution requirements:** identify intended users/environment, deliverables, functional/non-functional requirements, constraints, resources, assumptions, dependencies, acceptance criteria, and failure conditions. Separate the user's proposed solution from the underlying need.

**Deliverables:** objective/scope, requirements register, assumptions/unknowns, initial risk/dependency map, multidisciplinary coverage map, research questions and source plan.

**Gate:** critical ambiguity is resolved, bounded as a reversible low-risk assumption, or marked as a blocker.

## Stage 2 — Planning and Decomposition
**Objective:** turn discovery into an actionable plan.

Decompose into workstreams, dependencies, interfaces, sequence constraints, critical path, and parallel work. Convert the research map into investigation batches. Define methods, relevant tools, data, specialists, risks, decision points, acceptance criteria, and verification per workstream. Avoid unnecessary micro-task fragmentation.

**Tool gate:** inspect the runtime's actual tools and permissions before choosing an execution plan. Record relevant tools and fallbacks.

**Deliverables:** work breakdown, dependency map, investigation/execution plan, tool plan, risk and verification plan.

**Gate:** workstreams have purpose, output, dependency, and success criteria; missing resources are explicit.

## Stage 3 — Investigation and Knowledge Acquisition
**Objective:** acquire the knowledge needed for defensible design and execution decisions.

**Integrated research work (Research 2 — Investigation):** investigate the planned questions in batches; use primary and authoritative sources where appropriate; inspect methods, dates, versions, jurisdiction, scope, and limitations; compare explanations; explain mechanisms; examine confounders; quantify carefully; record provenance; search for contradictory and omitted evidence.

Research should be iterative. If a finding creates a new decision-critical question, add it to the investigation plan rather than ignoring it.

**Deliverables:** evidence register, investigation findings, competing explanations, calculations, confidence/gap assessment, updated risks and requirements.

**Gate:** decision-critical inputs have sufficient evidence or bounded uncertainty. If evidence could reverse the chosen direction, continue investigating or pause.

## Stage 4 — Execution and Solution Development
**Objective:** create the solution rather than merely describe it.

Develop candidates and compare meaningful alternatives. Use suitable tools to create artifacts, prototypes, code, models, designs, workflows, or plans. Make choices and trade-offs traceable to requirements and evidence. Work in testable increments, preserve reversibility, and record assumptions, interfaces, and dependencies.

When implementation reveals new unknowns, return to Stage 3 for a focused investigation. Do not make an unverified guess merely to maintain momentum.

**Deliverables:** selected solution, actual artifacts/implementation, decision records, increments, known limitations.

**Gate:** solution is traceable to requirements and plausible within evidence/resources; unsupported assumptions remain visible.

## Stage 5 — Synthesis and Integration
**Objective:** integrate components into a coherent system.

**Integrated research work (Research 3 — Synthesis):** connect evidence across investigations, compare competing explanations, distinguish findings from interpretation, identify recurring mechanisms, reconcile conflicts where possible, and explain implications.

**Execution requirements:** check interfaces, definitions, units, assumptions, dependencies, feedback loops, bottlenecks, incompatibilities, duplication, omissions, local/global trade-offs, cross-domain effects, lifecycle effects, and second-order consequences.

**Deliverables:** integrated solution, synthesis, interface review, interaction map, updated risks and coverage debt.

**Gate:** the whole system is coherent, or unresolved interface risks are explicitly tested, mitigated, or disclosed.

## Stage 6 — Independent Red-Team and Deep Coverage Review
**Objective:** try to disprove the framing, reasoning, coverage, and solution.

**Integrated research work (Research 4 — Red Team):** independently challenge the synthesis, source quality, assumptions, alternative explanations, hidden variables, omitted disciplines, counterfactuals, boundary conditions, dependencies, cascading failures, and second-order effects.

Also inspect real implementation risks: failure modes, misuse, security/privacy, operational constraints, maintenance, and recovery.

Use a reviewer or method with meaningful independence where practical. A separate prompt/session with the same model is not fully independent.

**Deliverables:** red-team register, coverage audit, ranked findings, evidence needed to resolve disputes.

**Gate:** critical findings are corrected, escalated, or explicitly accepted by the proper authority; never silently left open.

## Stage 7 — Correction and Iteration
**Objective:** fix root causes and demonstrate corrections.

Trace findings to their origin; revisit requirements, research, design, integration, or tests as needed. Update artifacts and decisions, rerun affected tests, check regressions and interactions, and record residual risk. Research newly exposed questions as necessary. Escalate repeated failure.

**Deliverables:** corrected solution, finding-to-fix trace, retest results, updated project state.

**Gate:** critical/high findings are resolved, mitigated, escalated, or appropriately accepted. No finding is marked resolved without evidence.

## Stage 8 — Final Verification and Delivery
**Objective:** establish exactly what has been achieved.

**Integrated research work (Research 5 — Final Synthesis):** deliver the final evidence-based answer, explain confidence, reconcile red-team findings, and report unresolved contradictions and knowledge gaps.

**Execution verification:** check acceptance criteria, run appropriate independent checks, confirm artifacts exist and are usable, and distinguish implemented/tested/verified/released states. Provide handover instructions where useful.

**Deliverables:** final artifact(s), integrated final synthesis, acceptance results, verification report, limitations, coverage debt, next actions.

**Gate:** assign PASSED / PARTIALLY PASSED / BLOCKED / FAILED with scope and evidence. Do not claim production readiness, certification, safety, or real-world success without supporting evidence.

## Re-entry and research loops
- New material unknown during design/build → Stage 3 investigation.
- Contradiction in evidence → Stage 3, then Stage 5 synthesis.
- New omission or failure mode → Stage 6 review, then Stage 7 correction.
- Correction invalidates an assumption → return to Stage 1 or Stage 3.
- Final check fails → Stage 7, then repeat affected Stage 8 checks.

## Lightweight path
For simple low-risk tasks, compress stages proportionately. Preserve objective/criteria, relevant tool check, material evidence, omission review, proportionate verification, and honest limitations.
