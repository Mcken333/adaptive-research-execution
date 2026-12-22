# Red-Team Review and Correction

## Purpose
Try to disprove the problem framing, evidence, reasoning, design, and implementation. This is not a ceremonial "critique this" step and does not replace verification.

## Reviewer stance
Assume the result may be wrong. Do not defend the original conclusion. Inspect requirements, assumptions, sources, methods, calculations, dependencies, interfaces, failure modes, edge cases, and omitted perspectives. State what evidence would change the assessment. Use different expertise, tools, sources, or methods where practical; a same-model second session is not fully independent.

## Review dimensions
- **Framing:** Is the real problem being solved? Are assumptions or success metrics wrong?
- **Evidence:** Are sources authoritative, current, applicable, and accurately cited? Were contradictions omitted?
- **Reasoning:** Do conclusions follow? Are causation, confounders, base rates, reverse causality, or hidden assumptions mishandled?
- **Design/implementation:** Are interfaces compatible, edge/failure cases covered, operations and maintenance feasible, tests real?
- **Coverage:** Were disciplines, stakeholders, variables, lifecycle effects, incentives, or alternatives excluded?
- **Consequences:** Could misuse, externalities, or behavioural changes create new risks?

## Finding severity
- **Critical:** could invalidate the result or create severe consequences.
- **High:** materially affects correctness, feasibility, safety, or a key requirement.
- **Medium:** meaningful bounded weakness or workaround.
- **Low:** minor issue or improvement.
- **Disagreement:** preference/interpretation not established as defect.

For every finding record ID, evidence, affected requirement/claim/stage, failure mechanism, severity, confidence, resolution evidence, and recommendation.

## Correction loop
1. Validate/reproduce the finding.
2. Identify root cause and originating stage.
3. Classify as defect, gap, accepted trade-off, or disagreement.
4. Correct root cause.
5. Update artifacts and decisions.
6. Rerun affected checks.
7. Check regressions and interaction effects.
8. Record residual risks and uncertainty.

## Return mapping
Invalid objective/requirement → Stage 1; faulty decomposition/dependency → Stage 2; missing/incorrect evidence → Stage 3; incorrect solution → Stage 4; integration conflict → Stage 5; inadequate challenge/coverage → Stage 6; failed correction/regression → Stage 7; unsupported completion claim → Stage 8.

Escalate if failure persists, required evidence/expertise is unavailable, fixes create critical defects, or progress needs authority. A failed review requires findings to be dispositioned, not necessarily total project failure.
