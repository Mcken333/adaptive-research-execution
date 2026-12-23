# Red-Team Review and Correction

## Purpose
Try to disprove the problem framing, evidence, reasoning, design, and implementation. This is not a ceremonial "critique this" step and does not replace verification.

## Review type and independence

Select the review form that addresses the assurance question:
- **Blind framing review:** give a reviewer the original objective, material requirements, and relevant primary evidence while withholding the preferred conclusion and persuasive synthesis where practical. Ask them to independently frame the question and derive provisional findings.
- **Adversarial conclusion review:** show the proposed conclusion and supporting case, then require the strongest evidence-based attempt to disprove it.
- **Independent verification:** reproduce material claims/calculations/tests through a distinct evidence or method path.

These forms are complementary, not interchangeable. State what the reviewer saw, what was withheld, what was independently examined, and which dimensions may be correlated. A same-model second session, multiple agents using one shared synthesis, or reviewer agreement is not by itself independent confirmation. See [independent review protocol](independent-review-protocol.md) and use [the review record](../templates/independent-review-record.md) for substantial reviews.

Challenge material decisions continuously during Stages 2–5 with brief counter-questions; do not wait until Stage 6 to test foundational assumptions. Stage 6 remains a dedicated review for substantial tasks.

## Reviewer stance
Assume the result may be wrong. Do not defend the original conclusion. Inspect requirements, assumptions, sources, methods, calculations, dependencies, interfaces, failure modes, edge cases, and omitted perspectives. State what evidence would change the assessment. Use different expertise, tools, sources, or methods where practical. If full independence is impossible, state the limits and reduce the strength of the assurance claim.

## Review dimensions
- **Framing:** Is the real problem being solved? Are assumptions or success metrics wrong?
- **Evidence:** Are sources authoritative/current/applicable and accurately cited? Were contradictions and search limitations disclosed?
- **Reasoning:** Do conclusions follow? Are association, causal identification, confounders, base rates, reverse causality, or hidden assumptions mishandled?
- **Design/implementation:** Are interfaces compatible, edge/failure cases covered, operations and maintenance feasible, tests real?
- **Coverage:** Were disciplines, stakeholders, variables, lifecycle effects, incentives, or alternatives excluded?
- **Consequences:** Could misuse, externalities, or behavioural changes create new risks?
- **Fitness for purpose:** Were intended users, representative contexts, validation criteria, and adverse outcomes considered?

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
