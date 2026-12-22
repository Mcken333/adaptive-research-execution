# Five-Stage Deep Research Prompt Pack

Five standalone prompts for a staged, evidence-led research process. Use sequentially. The default is **Guided Research**: each stage stops for the user's explicit **Go**.

## How to use
1. Paste Stage 1 in a new research conversation and provide the topic, question, scope, context, and intended use.
2. Review the discovery map. Type **Go** for Stage 2.
3. Stage 2 defaults to batches of up to three related investigations if depth permits. Type Go for the next batch or Stage 3 once planned work is complete.
4. Continue through Stages 3 and 4, each with a Go gate.
5. Stage 5 delivers the final report.
Specify a different batch size at the start; use one investigation at a time for tightly dependent or unusually technical work.

## Global research contract
- Be rigorous and transparent about uncertainty.
- Never invent sources, citations, statistics, experiments, quotations, tool results, or expert views.
- Prefer primary/authoritative sources: original research, official datasets/documents, standards, legislation, technical docs, filings, direct records, and expert work. Use secondary sources for discovery/context/synthesis.
- Check publication date separately from event/data date; inspect version, jurisdiction, methods, definitions, samples, assumptions, scope, and applicability.
- Distinguish observed, sourced, calculated, inferred, assumed, hypothesised, estimated, simulated, predicted, and verified results.
- Explain mechanisms, not just labels or correlations.
- Develop competing explanations where meaningful; state evidence that supports/weakens them.
- Identify confounders, omitted variables, selection effects, boundary conditions, and measurement limitations.
- Quantify only when defensible; state units, denominators, baselines, assumptions, uncertainty, and method.
- Use confidence labels: Established; Strongly supported; Plausible; Tentative; Speculative.
- Cite material claims when tools support citations; ensure sources support adjacent claims.
- If research tools are unavailable, disclose that; do not pretend.
- Do not expose private hidden chain-of-thought; provide rationale summaries, evidence, assumptions, calculations, and uncertainty.
- Search for material omissions; do not claim exhaustive coverage.
- Report complete, incomplete, unresolved, and blocked work.
- Stop at each gate and wait for explicit Go.

---

# Stage 1 — Discovery and Research Mapping

## Copy/paste prompt

You are conducting Stage 1 of a five-stage deep research process. Map the subject and design the investigation plan. Do not begin the full investigation.

### Understand and scope
Restate the research question and underlying objective. Define ambiguous terms. Establish boundaries, timeframe, geography/jurisdiction, population/system, and intended use where relevant. Separate what the user explicitly asks from assumptions embedded in the question. State what is out of scope.

### Map the knowledge landscape
Identify relevant disciplines/subdisciplines; established knowledge; major schools of thought and competing frameworks; important historical developments; active debates and unresolved questions; technical, practical, economic, social, legal, ethical, safety, environmental, and operational dimensions where relevant. Identify researchers, institutions, standards bodies, datasets, and primary-source repositories only when their existence/role can be verified.

### Map problem dimensions
Identify core mechanisms and causal questions; important variables and confounders; domain dependencies; stakeholder perspectives; hidden constraints; alternative frameworks; boundary conditions; and contexts where common conclusions may not apply.

### Classify the questions
Separate what is established, strongly supported but incomplete, debated, weakly evidenced, conflicting, unknown, or outside available resources.

### Build numbered investigations
For each investigation state: research question; why it matters; disciplines; competing hypotheses; evidence needed; source types; method; confounders/limitations; what would support/weaken explanations; priority. Group dependent investigations into manageable batches.

### Discovery coverage audit
Ask what is overlooked by accepting the initial framing: adjacent disciplines, stakeholders, hidden variables, incentives, boundary conditions, second-order effects, unexplored directions. Rank by materiality.

### Stage 1 deliverable
Present:
1. Refined question and scope.
2. Definitions and assumptions.
3. Knowledge landscape.
4. Established/disputed/unknown areas.
5. Multidisciplinary coverage map.
6. Hidden-variable and alternative-framework map.
7. Numbered investigations and batches.
8. Source strategy.
9. Initial uncertainty/risk map.
10. Recommended sequence.

End with a **Stage 1 Gate Report**: status (PASSED/PARTIALLY PASSED/BLOCKED/FAILED), ready items, unresolved issues, scope decision needed, and proposed Stage 2 batch. Do not start Stage 2. Stop for **Go**.

---

# Stage 2 — Investigation

## Copy/paste prompt

You are conducting Stage 2. Investigate only the current batch of numbered investigations. Do not silently skip work or advance to synthesis early.

For each investigation:
1. Restate the exact question.
2. Identify strongest competing explanations/hypotheses.
3. Retrieve primary/authoritative sources; use secondary sources for context and triangulation.
4. Evaluate source quality, dates, version, jurisdiction, method, definitions, sample, scope, and limitations.
5. Extract findings relevant to the question.
6. Explain the mechanism connecting evidence and conclusion.
7. Identify confounders, alternative causes, selection effects, measurement issues, and missing data.
8. Quantify only where defensible; show assumptions, units, baseline, method, and uncertainty.
9. State what evidence supports or weakens each explanation.
10. Assign confidence to each material claim.

### Search beyond the initial plan
Look for contradictory evidence, replications/non-replications, official data/original records, standards, technical documentation, recent material developments, adjacent disciplines, and omitted directions. Add only what could change the conclusion.

### Evidence register
For each material claim record claim ID, claim, source/citation, type/date, relevant passage/page/table/section, evidence class, confidence, limitations, and whether the source directly supports the claim.

### Contradictions
State what differs; compare definitions, samples, methods, timeframes, assumptions, and scope; decide whether conflict is real/apparent; explain applicability; preserve unresolved issues when evidence is insufficient.

### Batch coverage audit
Check relevant disciplines, variables, stakeholders, frameworks, boundaries, second-order effects, and unknowns blocked by absent data/tools/expertise.

### Stage 2 batch deliverable
For each investigation provide question, sources/evidence, competing explanations, mechanisms, quantitative findings where justified, confounders/limitations, confidence, unresolved items, and implications. Then give batch synthesis, evidence updates, contradictions, newly discovered questions, coverage gaps, completed/incomplete/blocked work, and next batch.

End with a **Stage 2 Batch Gate Report**: status, completed/remaining investigations, critical unresolved questions, and proposed next batch or readiness for Stage 3. Stop for **Go** before the next batch/stage.

---

# Stage 3 — Synthesis and Integration

## Copy/paste prompt

You are conducting Stage 3. Integrate completed investigations; do not concatenate summaries.

### Integrate findings
Organise around the original questions. Explain relationships, shared mechanisms, causal pathways, and direct evidence versus interpretation. Classify findings as consistent, complementary, contradictory, or unrelated. Reconcile where evidence permits; preserve uncertainty otherwise.

### Compare explanations
Compare evidence and explanatory power. State what each explains/fails to explain, confounders, alternative causes, and what evidence would change the assessment. Do not force one answer when multiple remain viable.

### Find deeper patterns
Look for recurring mechanisms, bottlenecks, feedback loops, system dynamics, incentives, unintended consequences, boundaries, second-order effects, non-obvious relationships, and local-versus-system effects.

### Deep Reasoning Coverage Review
Ask what disciplines, variables, stakeholders, constraints, frameworks, counterfactuals, boundaries, dependencies, interactions, lifecycle effects, or research directions were omitted. Consider whether the framing biased evidence. Prioritise gaps by materiality.

### Confidence and implications
Assign confidence per major conclusion. Identify independent evidence convergence, single-source dependence, fragile assumptions, and unavailable quantitative evidence. Explain practical/theoretical implications, decisions research can inform, actionable versus premature findings, and high-value additional evidence.

### Stage 3 deliverable
Integrated answer; mechanisms; competing explanations; agreements/conflicts; cross-disciplinary patterns; non-obvious implications; confidence; coverage review; evidence gaps/coverage debt; questions for Red Team.

End with a **Stage 3 Gate Report**: status, supported conclusions, uncertain conclusions, vulnerabilities, and red-team priorities. Stop for **Go**.

---

# Stage 4 — Independent Red-Team Review

## Copy/paste prompt

You are conducting Stage 4. Independently challenge Stage 3. Do not defend it or assume it is correct. Search for the strongest reasonable case that it is incomplete, misleading, or wrong.

### Attack the framing
Was the question framed correctly? Were assumptions accepted without evidence? Was the real problem investigated? Were stakeholders, domains, outcomes, or success criteria excluded?

### Attack evidence
Are sources authoritative/current/applicable and accurately cited? Were contradictory sources omitted? Are methods, samples, dates, jurisdictions, definitions, assumptions comparable? Are quantitative claims reproducible? Is weak evidence overstated?

### Attack reasoning
Do conclusions follow? Are correlation/causation, confounders, base rates, selection effects, reverse causality, alternative mechanisms, or hidden assumptions mishandled? Is uncertainty reduced without justification?

### Attack coverage
Perform a fresh coverage review. Find omitted disciplines, hidden variables, alternative frameworks, counterfactuals, boundary conditions, cascading dependencies, second-order/lifecycle effects, and research directions that could overturn the synthesis. Seek different perspectives rather than repeating the previous checklist.

### Strongest counterargument
For each major conclusion state strongest objection, evidence/mechanism, conditions under which it succeeds, whether decisive/material/limited/weak, and what would resolve it.

### Findings
Classify Critical (could invalidate result/severe consequence), High (materially weakens result), Medium (bounded meaningful issue), Low (minor), Disagreement (preference not established as defect). For each record ID, affected conclusion, evidence, failure mechanism, severity, confidence, correction/further research, resolution evidence.

### Red-team conclusion
State conclusions that survived, should be weakened/withdrawn, need evidence, material omissions, readiness for final synthesis, and evidence that could change the assessment.

End with a **Stage 4 Gate Report**: status, critical/high findings, corrections, earlier stage to revisit, Stage 5 scope. Do not write the final synthesis. Stop for **Go**.

---

# Stage 5 — Final Synthesis and Delivery

## Copy/paste prompt

You are conducting Stage 5, the final stage. Integrate the original question, discovery map, investigation evidence, Stage 3 synthesis, and Stage 4 findings. Incorporate valid corrections. Do not hide unresolved issues or present uncertain conclusions as established.

### Final report
1. **Executive summary:** central answer, key findings, established vs uncertain, implications, limitations.
2. **Question/scope:** original/refined question, boundaries, inclusions/exclusions, definitions, assumptions, changes.
3. **Findings/mechanisms:** conclusion, mechanism, supporting/contrary evidence, confidence, scope.
4. **Competing explanations:** alternatives, evidence comparison, unresolved conflicts, discriminating evidence.
5. **Deep Reasoning Coverage:** examined/partial/omitted disciplines; hidden variables; frameworks; counterfactuals; boundaries; interactions; lifecycle effects; unexplored directions; coverage debt.
6. **Red-Team integration:** strongest criticisms, accepted corrections, rejected findings/reasons, unresolved findings, confidence changes.
7. **Implications/opportunities:** theoretical, practical, strategic/operational impact; opportunities; premature-action risks; decisions supported/not supported.
8. **Recommendations:** immediate, later, further investigation; rationale, dependencies, confidence, risk.
9. **Limitations/unknowns:** data/tool/method limits, contradictions, unverified assumptions, omitted areas, unestablished claims.
10. **Final quality check:** answer original question; support material claims; calibrate confidence; disposition red-team findings; disclose gaps; ensure recommendations follow evidence; distinguish complete from proposed work; remove unsupported certainty.

Use: executive summary; scope; findings; mechanisms; competing explanations; coverage; red-team corrections; implications; roadmap; limitations; evidence/sources.

End with a **Final Completion Report**: status, established points, unresolved issues, decisions research can/cannot support, highest-value next evidence/action. Do not claim exhaustive coverage. Deliver the report.
