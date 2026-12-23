# Independent Review Protocol

## Purpose

"Independent review" is an assurance claim, not a synonym for asking another model to critique an answer. Reviewers can inherit the same framing, evidence, tools, assumptions, and incentives. Select the review form that addresses the actual risk and report how independent it was.

A dedicated Stage 6 review remains important for substantial work. Lightweight challenge should also occur at material decisions during Stages 2–5 so fundamental errors are not discovered only after integration.

## Three complementary review forms

### 1. Blind framing review

**Question:** What conclusion would a reviewer reach when independently approaching the problem?

Give the reviewer the original objective, material requirements, context, and relevant primary evidence, but withhold the preferred conclusion and persuasive synthesis where practical. Ask them to define the problem, identify likely explanations, assess evidence, and derive their own provisional findings.

Use when anchoring, confirmation bias, or contested framing is material. Record what the reviewer did and did not see. If full blinding is impossible, state why and what information may have anchored the review.

### 2. Adversarial conclusion review

**Question:** What is the strongest evidence-based case that the proposed conclusion is wrong?

Provide the proposed conclusion and its supporting argument. Ask the reviewer to attack assumptions, evidence, causal claims, calculations, alternatives, applicability, and omitted conditions. Require the strongest counterargument and the evidence that would change the reviewer's assessment.

Use for decision-critical claims, high-impact recommendations, and integrated designs. This review is deliberately conclusion-informed and should not be described as blind.

### 3. Independent verification

**Question:** Can a material claim or result be reproduced by a distinct method or evidence path?

Examples: independently recalculate a result, rerun tests from a clean environment, consult the governing specification, reproduce an analysis from raw data, inspect source passages directly, or conduct a representative physical/user check.

Use for claims where an error can be directly tested. State exact inputs, method, environment, scope, and limitations. A second opinion that repeats the original method is not independent verification.

## Independence is multidimensional

Describe actual separation across:
- Reviewer identity and incentives.
- Model/provider/family and training lineage where known.
- Prompt and initial framing.
- Evidence and source set.
- Analytical method, data, calculation, or execution path.
- Tools, environment, and access.
- Evaluation criteria and adjudication.

No single dimension guarantees independence. Different agents using the same copied synthesis and sources may be highly correlated. A separate model may still share source biases or assumptions. Human review is not automatically independent if the reviewer is anchored or conflicted.

## Plan the review

At planning, identify which claims, requirements, or failure modes need which review form, why, and at what stage. Prefer a blind framing review when framing independence matters; adversarial review when robustness of a proposed conclusion matters; independent verification when reproducibility or conformity matters. Combine forms only when the added assurance justifies cost.

During Stages 2–5, use brief challenge at material decisions: ask what could reverse the choice, what evidence is missing, and what alternative remains viable. Do not mistake continuous self-critique for an independent Stage 6 review.

## Reviewer brief and output

Specify:
- Review type and purpose.
- Original objective and scope.
- Material requirements/claims to review.
- Inputs and sources made available; information withheld.
- Permitted tools/actions and conflicts of interest.
- Expected method and deliverable.
- Independence limitations.
- Criteria for critical/high findings and escalation.

Record findings with IDs, affected claims/requirements, evidence, failure mechanism, severity, confidence, what was independently examined, and resolution evidence. Record both findings and the limits of the review. Agreement is not proof; disagreement is not automatically a defect.

If a genuinely independent reviewer is unavailable, perform the strongest available distinct-method check, label it as such, disclose correlated blind spots, and block or qualify claims whose assurance requirement cannot be met. See [red-team and correction](red-team-and-correction.md).
