# Validation Framework — Are We Building the Right Thing?

## Purpose

Validation is distinct from verification.

- **Verification:** does the artifact conform to its specification, design, or stated requirements? "Did we build it right?"
- **Validation:** does the artifact solve the actual user/problem need in its intended context? "Did we build the right thing?"

A result can pass technical tests and still fail the user's real objective. Neither agent confidence nor a completed checklist substitutes for evidence from intended users, stakeholders, realistic operating conditions, or qualified experts when those are needed.

## Validation evidence dimensions, not maturity levels

Select only dimensions relevant to the objective and intended context. These are not a universal maturity ladder and do not imply that every project must progress through all seven.

1. **Problem validation:** confirm the problem is real, correctly framed, material, and worth solving.
2. **Requirement validation:** confirm requirements represent user/stakeholder needs and important operating constraints.
3. **Concept validation:** test whether the proposed approach plausibly addresses the need before expensive implementation.
4. **Prototype validation:** use mockups, prototypes, experiments, technical proofs, or walkthroughs to test key assumptions.
5. **User/stakeholder acceptance:** evaluate whether intended users can use the result and consider it fit for purpose.
6. **Operational validation:** evaluate in a representative environment, workflow, load, or pilot.
7. **Outcome validation:** measure whether the real-world outcome or objective improved against a defined baseline.

Not every project needs all dimensions. A research report may need expert/reader review rather than a production pilot. A physical product may require prototype, environmental, manufacturing, and field validation. A software change may need user acceptance, staging, and operational telemetry. State why a dimension is not applicable or is deferred.

## Validation plan

For each important objective or user need, record:
- Who needs the result and in what context?
- What population, users, stakeholders, or operational environment is intended?
- What problem/outcome must change?
- What observable evidence would demonstrate suitability?
- What baseline or comparison will be used?
- Which users/stakeholders should evaluate it, and why are they representative?
- What scenario, prototype, pilot, field test, or expert review is suitable?
- What are predefined pass/fail/adjust criteria and decision thresholds?
- What adverse outcomes, dropouts, failures, or non-adoption will be captured?
- What limitations, selection effects, missing perspectives, or biases affect representativeness?
- What decision follows from each possible result?

Prefer realistic tasks and observed behaviour to stated preference alone. Record sample selection, recruitment, context, task success, assistance required, failure modes, and adverse/negative outcomes where relevant. Define criteria before seeing results where practical; avoid choosing success metrics after the fact.

## Validation evidence and outcome attribution

Distinguish:
- User opinion or preference.
- Observed usability/behaviour.
- Stakeholder acceptance.
- Prototype performance.
- Operational performance.
- Measured outcome change.
- Independent expert judgement.

These evidence types answer different questions. A positive user reaction does not prove technical safety. A benchmark does not prove that a workflow improves the business. A successful pilot does not prove long-term reliability.

For impact/outcome claims distinguish:
1. **Observed change:** metric changed during/after implementation.
2. **Association:** exposure/adoption is associated with the change.
3. **Effect supported under assumptions:** an appropriate comparison/design identifies an effect conditional on stated assumptions.
4. **Sustained impact:** effect persists over defined follow-up and operating conditions.
5. **Generalisable impact:** evidence supports wider contexts/populations beyond the evaluated sample.

A before/after change alone does not establish attribution. Consider secular trends, seasonality, selection, regression to the mean, concurrent changes, implementation fidelity, and measurement drift. Use [causal reasoning](causal-reasoning.md) for consequential attribution claims.

## Feedback and iteration

When validation fails or reveals a mismatch:
1. Determine whether the problem lies in framing, requirements, concept, implementation, adoption, or measurement.
2. Reopen the originating stage.
3. Update requirements and traceability.
4. Revise the solution or recommend a different solution.
5. Retest and revalidate affected claims.

Do not automatically treat user feedback as technically correct; examine evidence and context. Equally, do not dismiss stakeholder evidence simply because the design passed internal tests.

## Completion language

Report separately:
- **Verified against specification:** checks passed for stated scope.
- **Validated for intended use:** the stated validation method supports suitability for a defined context.
- **Pilot validated:** evaluated in a limited real/representative pilot.
- **Operationally validated:** outcomes observed in actual operation over a stated period.
- **Not validated:** validation was not performed or evidence is inadequate.

Never imply a higher level than the evidence supports. Record the size and selection of the validation sample, representativeness, decision thresholds, adverse results, outcome attribution, and follow-up period where material.
