# Eight-Stage AREP Methodology

## 1 — Discovery and Requirements
**Objective:** define success before choosing a solution.
**Work:** restate objective; separate underlying problem from proposed solution; identify stakeholders, use environment, deliverables, functional/non-functional requirements, constraints, resources, assumptions, dependencies, acceptance criteria, failure conditions, and relevant safety/legal/security/privacy/accessibility/environment/regulatory considerations. Map likely disciplines and system boundaries.
**Deliver:** objective/scope, requirements register, assumptions/unknowns, preliminary risks/dependencies, initial coverage map.
**Gate:** resolve material ambiguity, bound it as a reversible low-risk assumption, or mark blocked.

## 2 — Planning and Decomposition
**Objective:** create a feasible work plan.
**Work:** decompose workstreams; map dependencies/interfaces/sequence/critical path/parallelism; identify knowledge gaps, tools/data/methods, specialists, risks, decision points, and verification. Define output and success criteria per workstream. Avoid needless micro-task fragmentation.
**Deliver:** work breakdown, dependency map, research/execution plan, resource plan, risk/verification plan.
**Gate:** major workstreams have purpose, output, dependencies, criteria; resource gaps are explicit.

## 3 — Investigation and Knowledge Acquisition
**Objective:** acquire evidence for defensible decisions.

For a bounded, evidence-heavy question, the five-stage deep-research prompt pack may be used as a subworkflow. In Autonomous Execution, it must not silently change the top-level interaction mode or introduce routine Go checkpoints; apply its investigation, synthesis, and red-team methods while continuing autonomous progression.
**Work:** seek primary, authoritative, current, applicable sources; check publication date separately from event/data date, jurisdiction, version, methods, definitions, samples, assumptions, limitations. Compare hypotheses; explain mechanisms; assess confounders; quantify carefully; record provenance and unavailable evidence. Use calculation/code/data/tools where helpful.
**Deliver:** evidence register, investigation results, alternatives, confidence/gap assessment, updated risks/requirements.
**Gate:** critical inputs have evidence or bounded uncertainty; potentially decision-reversing gaps trigger investigation/pause.

## 4 — Execution and Solution Development
**Objective:** create the solution, not merely describe it.
**Work:** develop candidate approaches; compare meaningful alternatives; state trade-offs; create artifacts/prototypes/code/plans/models in testable increments; record assumptions/interfaces/dependencies; preserve reversibility. Generated output is not automatically validated.
**Deliver:** selected approach, artifacts, decision records, testable increments, limitations.
**Gate:** solution traces to requirements and is plausible within evidence/resources; unsupported assumptions exposed.

## 5 — Synthesis and Integration
**Objective:** make components coherent as a whole.
**Work:** check interfaces, definitions, units, assumptions, dependencies, feedback, bottlenecks, conflict, duplication, omissions, local/global trade-offs, cross-domain effects, lifecycle and second-order effects.
**Deliver:** integrated solution, interface review, interaction map, updated risks/coverage gaps.
**Gate:** whole-system coherence established or unresolved interface risks tested/mitigated/disclosed.

## 6 — Independent Red-Team and Coverage Review
**Objective:** try to disprove the framing and result.
**Work:** challenge requirements, assumptions, evidence, reasoning, design, implementation, boundaries, edge cases, unintended consequences, alternative frameworks, and hidden variables. Separate defects from preferences. Rank by severity, likelihood, uncertainty, consequence. Seek distinct methods/source sets; same-model critique is not fully independent.
**Deliver:** red-team register, coverage audit, ranked findings, evidence needed.
**Gate:** critical findings corrected, escalated, or accepted by the proper authority; never silently left open.

## 7 — Correction and Iteration
**Objective:** fix defects and demonstrate corrections.
**Work:** trace findings to root cause; reopen originating stage when needed; update artifacts/decisions; retest affected areas; check regressions/interactions; record residual risk; escalate repeated failure.
**Deliver:** corrected solution, finding-to-fix trace, retest, updated state.
**Gate:** critical/high findings resolved, mitigated, escalated, or explicitly accepted; no resolution without evidence.

## 8 — Final Verification and Delivery
**Objective:** establish what was achieved.
**Work:** test acceptance criteria; independently check where possible; review provenance, coverage debt, limitations, unknowns; confirm artifacts are usable; provide handover; separate completed from proposed work.
**Deliver:** final artifacts, acceptance results, verification report, coverage limitations, next actions.
**Gate:** status justified criterion by criterion. Do not claim readiness, safety, certification, or real-world success without evidence.

## Returns and lightweight path
When later stages expose earlier defects, identify origin, impact, reopen/correct, rerun downstream checks, and record why revised result is defensible. Low-risk tasks may compress stages but must retain objective/criteria, relevant evidence, omission check, proportional verification, and honest limitations.
