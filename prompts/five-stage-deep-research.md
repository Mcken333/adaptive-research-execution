# Five-Stage Deep-Research Method — Detailed Prompt Forms


> **Adaptive-use note:** These prompts are scaffolds for the five research responsibilities, not a closed method or ceiling on analysis. Expand the questions, disciplines, evidence methods, hypotheses, and checks when the task warrants it. Reorder or revisit phases when dependencies or findings require it, while preserving Guided-mode checkpoints and the relevant quality/authority obligations. Do not treat the prompt list as exhaustive.


## How this fits into AREP

These five research phases are the **depth engine inside the eight-stage execution lifecycle**, not a competing workflow or merely an optional add-on:

| Deep-research phase | Integrated AREP stage |
|---|---|
| 1. Discovery and research mapping | Execution Stage 1 |
| 2. Investigation | Execution Stage 3 |
| 3. Evidence synthesis and solution integration | Execution Stage 5 |
| 4. Independent red-team review | Execution Stage 6 |
| 5. Final assurance, conclusion, and delivery | Execution Stage 8 |

Execution Stage 2 turns the research map into the work/tool plan; Stage 4 uses the evidence to design/build; Stage 7 corrects defects and reopens research where needed.

The prompts below provide detailed instructions that may be copied into an agent when the skill is not automatically loaded. They are also a reference for the agent to consult during each integrated stage.

## Interaction mode
These prompts are written with Guided Research Go checkpoints by default. When AREP is running in **Autonomous** mode, preserve the research steps, deliverables, and quality standards, but do not obey routine Go pauses; continue through the integrated lifecycle. In **Guided** mode, stop at each defined stage/batch and wait for Go.

## Global research contract
- Be rigorous and transparent about uncertainty.
- Never invent sources, citations, statistics, experiments, quotations, tool results, or expert views.
- Prefer primary/authoritative sources where appropriate: original research, official datasets/documents, standards, legislation, technical documentation, filings, direct records, and expert work.
- Check publication date separately from event/data date; inspect version, jurisdiction, methods, definitions, samples, assumptions, scope, and applicability.
- Distinguish observed, sourced, calculated, inferred, assumed, hypothesised, estimated, simulated, predicted, and verified results.
- Explain mechanisms, not labels or correlations. For causal claims, define exposure/cause, outcome, population, timeframe, counterfactual, confounders, identification assumptions, and limits; distinguish association, plausible mechanism, and causal effects supported under assumptions.
- Develop competing explanations where meaningful; identify supporting/weakening evidence.
- Identify confounders, omitted variables, selection effects, boundary conditions, and measurement limitations.
- Quantify only when defensible; state units, denominators, baselines, assumptions, uncertainty, and method.
- Use confidence labels: Established; Strongly supported; Plausible; Tentative; Speculative. These are qualitative judgements, not probabilities; do not average or numerically calibrate them without adjudicated outcome data.
- Select Exploratory, Structured, or Systematic research assurance according to consequence and intended use. Do not claim a systematic review without a predefined protocol, reproducible searches, screening, appraisal, and reporting.
- Give every material investigation an explicit disposition: Completed, Partially completed, Blocked, Deferred, Superseded, Cancelled, or Not applicable. A decision-critical question cannot be silently omitted.
- Cite material claims when tools support citations; ensure sources support adjacent claims.
- If tools are unavailable, disclose that; do not pretend research occurred.
- Do not expose private hidden chain-of-thought; provide rationale summaries, evidence, assumptions, calculations, and uncertainty.
- Search for material omissions; do not claim exhaustive coverage.
- When images, audio, video, motion, gesture, spatial/temporal sequences, or sensor streams could materially support a claim, perform the MPI applicability screen during discovery. The screen is required when triggered; full MPI application and external tools remain optional and proportionate. A capable agent may use native perception without separate tools when sufficient; never pretend to inspect inaccessible media.
- Report complete, incomplete, unresolved, and blocked work.

---

# Research Phase 1 — Discovery and Research Mapping
Use during execution Stage 1.

## Copy/paste prompt
Map the subject and design the investigation plan. Do not begin full investigation yet.

### Understand and scope
Restate the question and underlying objective. Define ambiguous terms. Establish boundaries, timeframe, geography/jurisdiction, population/system, and intended use. Separate what the user asks from assumptions embedded in the question. State what is out of scope.

### Map the knowledge landscape
Identify disciplines/subdisciplines; established knowledge; major schools of thought and competing frameworks; historical developments; active debates and unresolved questions; technical, practical, economic, social, legal, ethical, safety, environmental, and operational dimensions where relevant. Identify researchers, institutions, standards bodies, datasets, and primary-source repositories only where their existence/role can be verified.

### Map problem dimensions
Identify mechanisms and causal questions; variables and confounders; domain dependencies; stakeholder perspectives; hidden constraints; alternative frameworks; boundary conditions; and contexts where common conclusions may not apply.

### Classify the questions
Separate established, strongly supported but incomplete, debated, weakly evidenced, conflicting, unknown, and outside-resource questions.

### Select research assurance and build numbered investigations
Choose Exploratory, Structured, or Systematic assurance and explain why it fits consequence, uncertainty, and intended use. For each investigation state question, importance, disciplines, competing hypotheses, evidence needed, source types, method, confounders/limitations, evidence that would support/weaken explanations, and priority. Group investigations adaptively by dependency, parallelisability, evidence volume, context capacity, and reviewer capacity; there is no fixed batch-size default.

### Discovery coverage audit
Search for adjacent disciplines, stakeholders, hidden variables, incentives, boundary conditions, second-order effects, and unexplored directions. Rank by materiality. Identify retrieval routes/databases, likely query patterns, date/jurisdiction filters, expected source types, inclusion/exclusion considerations, and known access/indexing limits at the level required by the selected assurance profile.

### MPI applicability screen
When the answer materially depends on extracting or interpreting information from perceptual or sensor evidence—including non-text media, signals, or spatial/temporal structure—record one disposition. The trigger is material dependence, not mere attachment presence; use the counterfactual test in the [MPI profile](../references/multimodal-perception-and-inference.md). This trigger is open-ended. Record MPI-APPLY, MPI-LIGHT, MPI-NOT-APPLICABLE, or MPI-BLOCKED and state why. Describe the relevant evidence source, operation, inference target, output and verification dimensions; compose methods for mixed tasks. Do not invoke the full profile for a trivial media task. Prefer native or already available capabilities when sufficient; specialist tools are optional and must add material value.

### Deliverable and gate
Present refined question/scope, definitions/assumptions, knowledge map, established/disputed/unknown areas, multidisciplinary coverage, hidden-variable/framework map, numbered investigations/batches, source strategy, risk/uncertainty, and recommended sequence.

End with Stage 1 gate status, ready items, unresolved issues, scope decisions, and proposed next investigation. In Guided mode wait for Go; in Autonomous mode proceed.

---

# Research Phase 2 — Investigation
Use during execution Stage 3.

## Copy/paste prompt
Investigate the planned questions in dependency-aware batches. Do not silently skip investigations or advance to synthesis while decision-critical evidence remains unexamined.

For each investigation:
1. Restate the exact question.
2. Identify the strongest competing explanations/hypotheses.
3. Retrieve primary/authoritative sources; use secondary sources for context and triangulation.
4. Evaluate quality, dates, version, jurisdiction, method, definitions, sample, scope, and limitations.
5. Extract relevant evidence.
6. Explain the mechanism connecting evidence to conclusion.
7. Identify confounders, alternative causes, selection effects, measurement issues, and missing data.
8. Quantify only when defensible; show assumptions, units, baseline, method, uncertainty.
9. State evidence supporting/weakening each explanation.
10. Assign confidence to material claims.

Search beyond the initial plan for contradictions, replications/non-replications, original records, standards, technical documentation, recent material developments, adjacent disciplines, and omitted directions. Add only items that could materially change the result.

If MPI was triggered, apply only the relevant parts of its workflow: separate observations/measurements from inference and assumptions; preserve temporal order and spatial context; inspect sampling, occlusion, camera/viewpoint effects, timestamp alignment, and modality dependence as relevant; formulate competing hidden-state explanations; test identifiability; and report when the evidence is underdetermined. Use native model capabilities without external tools when sufficient. Use specialist tools only where they materially improve evidence access, measurement, reconstruction, alignment, repeatability, or verification. Do not claim to have inspected inaccessible media. Maintain a search log proportionate to the assurance profile: record source location, exact query or faithful pattern, retrieval date, filters, result counts when available, screening/inclusion/exclusion reasons, duplicate handling, supplementary search routes, and access failures. Do not invent counts or imply exhaustive retrieval.

For causal claims, state the counterfactual and identification strategy (or explain why causal identification is unavailable). Test confounding, reverse causality, selection, measurement, and concurrent changes. A mechanism narrative or correlation is not sufficient to establish causal effect.

Assign every material investigation one disposition from the protocol. Apply the evidence-sufficiency test to each decision-critical input: evidence criteria, evidence actually examined, missing contexts/populations, contradictions, whether plausible new evidence could change the decision, residual uncertainty, and authorised risk acceptance for any deferral.

Maintain an evidence register containing claim ID, claim, source/citation, type/date, relevant passage/page/table/section, evidence class, confidence, limitations, and whether the source directly supports the claim.

For contradictions, state what differs; compare definitions, samples, methods, timeframe, assumptions, and scope; resolve only where evidence permits.

### Deliverable and gate
For every investigation provide question, evidence, competing explanations, mechanism/causal identification status, quantitative findings if justified, confounders/limitations, confidence, evidence-sufficiency assessment, disposition, unresolved issues, and implications. Then report batch synthesis, evidence updates, contradictions, new questions, coverage gaps, all investigation dispositions, and next actions. Decision-critical gaps must be completed, authorised for deferral with accepted residual risk, escalated, or block dependent decisions.

In Guided mode stop and wait for Go. In Autonomous mode continue without routine Go pauses, but keep all quality gates and escalate real blockers.

---

# Research Phase 3 — Evidence Synthesis and Integration
Use during execution Stage 5.

## Copy/paste prompt
Integrate completed investigations; do not concatenate summaries. Confirm that each material investigation has an explicit disposition and that decision-critical gaps were not silently omitted.

Organise findings around the original questions. Explain relationships, mechanisms, causal pathways, and evidence versus interpretation. For every material causal conclusion, identify the counterfactual, design, identification assumptions, confounding/selection threats, and calibrated attribution language. Classify findings as consistent, complementary, contradictory, or unrelated. Reconcile conflicts only where evidence permits.

Compare explanations by evidence and explanatory power. State what each explains/fails to explain, confounders, alternative causes, and what evidence would change the assessment.

Look for patterns: recurring mechanisms, bottlenecks, feedback, system dynamics, incentives, unintended consequences, boundaries, second-order effects, non-obvious relationships, and local-versus-system effects.

Perform a Deep Reasoning Coverage Review: identify omitted disciplines, variables, stakeholders, constraints, frameworks, counterfactuals, boundaries, dependencies, interactions, lifecycle effects, and research directions. Assess whether the original framing biased the result; prioritise material gaps.

Assign confidence per conclusion. Identify convergence, single-source dependence, fragile assumptions, and unavailable quantitative evidence. Explain implications, decisions supported/not supported, actionable findings, and highest-value further evidence.

### Deliverable and gate
Provide integrated answer, mechanisms, competing explanations, agreements/conflicts, cross-domain patterns, implications, confidence, coverage review, evidence gaps, coverage debt, and specific questions for red teaming. Report gate status and proceed according to the selected interaction mode.

---

# Research Phase 4 — Independent Red-Team Review
Use during execution Stage 6.

## Copy/paste prompt
Independently challenge the framing, evidence, reasoning, coverage, synthesis, and solution. Do not defend the current answer.

Attack the framing: was the actual problem investigated? Were assumptions, stakeholders, domains, outcomes, or success criteria wrong/missing?

Attack evidence: are sources authoritative/current/applicable and correctly interpreted? Were contradictory sources omitted? Are methods/samples/dates/jurisdictions comparable? Are calculations reproducible? Is weak evidence overstated?

Attack reasoning: do conclusions follow? Are correlation/causation, confounders, base rates, selection effects, reverse causality, alternative mechanisms, or hidden assumptions mishandled?

Attack coverage with a fresh review: omitted disciplines, hidden variables, alternative frameworks, counterfactuals, boundaries, dependencies, cascading failures, lifecycle/second-order effects, and research directions that could overturn the result.

Select the appropriate review form: **blind framing review** (provide the original brief/requirements and relevant primary evidence, withholding the preferred conclusion where practical); **adversarial conclusion review** (show the proposed conclusion and require the strongest case against it); and/or **independent verification** (reproduce material claims, calculations, tests, or source interpretations through a distinct method/evidence path). State exactly what the reviewer saw, what was withheld, what they independently examined, and what model/source/method/tool dimensions were shared. Do not call a conclusion-informed review blind. Do not treat agent count or reviewer agreement as proof of independence.

For each major conclusion construct the strongest reasonable counterargument; state its evidence/mechanism, conditions under which it succeeds, severity, confidence, and resolution evidence.

Classify findings:
- Critical: could invalidate result or cause severe consequence.
- High: materially weakens result or reveals material omission.
- Medium: meaningful bounded issue.
- Low: minor issue.
- Disagreement: preference/interpretation not established as defect.

Record finding ID, affected claim, evidence, failure mechanism, severity, confidence, correction/further research, and resolution evidence. Record the review type and independence limitations; agreement among correlated reviewers is not proof.

### Deliverable and gate
State conclusions that survived, should be weakened/withdrawn, need evidence, material omissions, and whether the work can proceed. In Guided mode wait for Go; Autonomous mode proceeds only after critical findings are resolved/mitigated/escalated.

---

# Research Phase 5 — Final Assurance, Conclusion, and Delivery
Use during execution Stage 8.

## Copy/paste prompt
Integrate the original question, discovery map, investigation evidence, synthesis, red-team findings, corrections, and final verification. Do not hide unresolved issues or present uncertain conclusions as established.

Final report:
1. Executive summary: central answer, key findings, established vs uncertain, implications, limits.
2. Question/scope: original/refined question, boundaries, definitions, assumptions, scope changes.
3. Findings/mechanisms: conclusion, mechanism, supporting/contrary evidence, confidence, applicable scope.
4. Competing explanations: evidence comparison, unresolved conflicts, discriminating evidence.
5. Deep coverage: domains examined/partial/omitted; hidden variables; frameworks; counterfactuals; boundaries; interactions; lifecycle effects; unexplored directions; coverage debt.
6. Red-team integration: criticisms, accepted corrections, rejected findings with rationale, unresolved findings, confidence changes.
7. Implications/opportunities and decisions the research can/cannot support.
8. Recommendations: immediate, later, further investigation, with rationale/dependencies/confidence/risk.
9. Limitations/unknowns: evidence/tool/method limits, contradictions, unverified assumptions, omitted areas, unestablished claims.
10. Multimodal evidence (when triggered): MPI disposition; modalities and portions actually inspected; native/tool methods used; observations versus measurements/inferences/reconstructions; sampling/alignment limits; hidden-state identifiability; and verification/abstention results.
11. Final quality check: answer original question; support claims; calibrate confidence; disposition findings; disclose gaps; tie recommendations to evidence; distinguish completed from proposed work.

End with a final completion report: PASSED/PARTIALLY PASSED/BLOCKED/FAILED, exact scope, established findings, unresolved issues, decisions supported/not supported, and highest-value next action. Never claim exhaustive coverage.


---

# Integrated AREP operational controls — apply across all five research phases

The five research phases are embedded in the eight-stage execution lifecycle. Apply these controls in addition to each phase's research instructions.

## Resource and stopping policy
Choose a Standard, Deep, or Critical profile proportional to complexity and consequence. Record known constraints for time, context, compute, tool calls/cost, agents, and human review; never invent hidden quotas. Prioritise research that could change a decision, requirement, design, risk, or confidence. Stop when acceptance conditions and required evidence are met, residual uncertainty is bounded and acceptable, added information is unlikely to change the result, a genuine blocker exists, or a stated budget is exhausted. Report deferred work and its assurance impact. Use the resource policy reference when AREP is loaded.

## Tool discovery
Inspect tools actually exposed by the host, including relevant native tools, MCP servers, connected apps, file access, browser/research, code execution, testing, design, CAD, simulation, and specialist tools. Read actual descriptions/schemas and permissions. Use materially beneficial tools; disclose unavailable capabilities. A skill cannot install tools or grant access. If a material capability is absent, compare native and already-installed alternatives before provisioning. Apply [tool installation and approval](../references/tool-installation-and-approval.md) before adding packages, downloading/running executables or model assets, installing applications, registering MCP/plugins, changing persistent configuration, or connecting hosted services. Record provenance, version, licence, permissions, data flow, approval, verification and rollback; do not assume a GitHub project is safe or compatible.

## Specialist contributions
Delegate only bounded work when the host exposes specialist agents and coordination value justifies the cost. Use explicit contracts for objective, context, scope, inputs, permitted actions, output, acceptance criteria, evidence, dependencies, and handoff. The primary agent remains responsible for integration. Different sessions of the same model are not automatically independent.

## Multimodal evidence and inference (MPI) screen
When the answer materially depends on extracting or interpreting information from perceptual or sensor evidence, screen MPI applicability; an attachment alone is not sufficient to require full MPI. Record MPI-APPLY, MPI-LIGHT, MPI-NOT-APPLICABLE, or MPI-BLOCKED with a reason. Full MPI application is optional and proportionate. Map the relevant evidence source, operation, inference target, output and verification requirements. Native multimodal capabilities or already available tools may suffice. Select new tools only when they add material value and apply the [tool installation and approval policy](../references/tool-installation-and-approval.md) before provisioning. Report observations, measurements, inference, assumptions, generated reconstruction, uncertainty, identifiability and material tool/approval limitations distinctly.

## Traceability
Give material requirements stable IDs and trace them from user need through research/evidence, decisions, design, implementation, tests, validation, and delivery. Assess downstream impact of material changes and identify checks invalidated by those changes.

## Verification and validation
Keep these separate:
- Verification: did the result conform to its specification and acceptance criteria?
- Validation: does it solve the real need for intended users and operating conditions?

The final report must state what verification was performed and, where applicable, what representative user, stakeholder, prototype, pilot, operational, or outcome validation was performed. Record sample/context, representativeness, predefined thresholds, adverse outcomes, and follow-up where material. Distinguish observed change from causal attribution and sustained impact. State when validation is not applicable or remains outstanding.

## Proportional records
Choose Lightweight, Standard, Deep, or Critical record profiles. Keep one canonical owner for requirements, evidence, search provenance, investigation dispositions, traceability, review findings, and current project state. Stage reports are historical activity records and should point to canonical records, not duplicate them. Use templates only when they prevent a material failure; no template is mandatory for every simple task.

## Recovery and change safety
For build-related research, preserve baselines, user work, logs, and relevant versions. Prefer reversible increments. If a failure occurs, classify it, preserve evidence, identify last known good state, choose rollback/roll-forward/restore/contain only within authorised scope, and repeat affected checks. Never perform destructive recovery or production actions without authority.

## Stage-gate alignment
- Guided mode: preserve the explicit Go checkpoints.
- Autonomous mode: continue without routine Go pauses, but maintain research, resource, evidence, traceability, verification, validation, safety, and approval gates.
- Hybrid mode: continue autonomously until the defined user decision gate.
