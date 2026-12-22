# Causal Reasoning and Attribution

## Purpose

A plausible mechanism, temporal sequence, correlation, or agreement among sources does not by itself establish causation. This protocol prevents mechanistic storytelling and causal language from outrunning the design and evidence.

Use it when a material claim asks why something happened, whether an intervention caused an outcome, which factor is responsible, what would happen under a change, or whether an observed improvement can be attributed to a decision.

## Define the causal question

Before evaluating evidence, specify:
- Cause/exposure/intervention and the outcome.
- Target population/system, unit of analysis, context, and timeframe.
- Temporal order and relevant lag.
- Comparison or counterfactual: what would have happened to the same or a comparable unit without the cause/intervention?
- Target quantity or estimand where appropriate (for example, average effect, subgroup effect, risk difference, rate change, or mediated effect).
- Whether the question concerns a causal effect, causal mechanism, prediction, or explanation of a specific event. These are related but not interchangeable.

## Build and challenge the causal model

Map plausible pathways and competing explanations. Identify:
- Common causes/confounders of exposure and outcome.
- Reverse causality and feedback.
- Selection, survivorship, collider, and measurement biases.
- Mediators, moderators, effect modifiers, and interactions.
- Time-varying confounding, spillovers, interference, and treatment/adoption differences.
- Missing data, measurement error, changes in definitions, and concurrent interventions.
- Boundary conditions and populations to which a result may not generalise.

Use a causal graph or another explicit model when it clarifies assumptions. Do not treat a diagram as proof; state which arrows/relationships are supported, assumed, or uncertain. Distinguish confounders from mediators and colliders before deciding what to adjust for.

## Match method to claim and data

Select methods based on the causal question, data-generating process, ethical/practical constraints, and identification assumptions. Possible approaches include randomised experiments, natural experiments, regression discontinuity, difference-in-differences, instrumental variables, matching/weighting, interrupted time series, longitudinal designs, mechanistic experiments, process tracing, and structured case comparison.

For the chosen method, state:
- Why it can answer the question.
- The identifying assumptions and how plausible they are.
- Threats to validity, diagnostics, sensitivity checks, and negative/control tests where appropriate.
- Whether estimates are descriptive, predictive, associational, or causal under assumptions.
- Precision, uncertainty, heterogeneity, and external validity.
- What evidence would falsify or materially weaken the explanation.

Do not name-drop a method without assessing whether its assumptions fit. Statistical adjustment alone does not remove unmeasured confounding. A prediction model can be accurate without identifying causes. Mechanism evidence can support plausibility without quantifying an effect.

## Use calibrated causal language

Choose the strongest wording the evidence permits:
1. **Observed association:** variables co-vary in the observed data; causal attribution is not established.
2. **Temporally compatible association:** the proposed cause precedes the outcome, but confounding and alternatives remain.
3. **Plausible mechanism:** a coherent pathway exists and has some supporting evidence; causal identification may still be absent.
4. **Causal effect supported under stated assumptions:** the design and evidence identify an effect conditional on explicit assumptions and scope.
5. **Causal effect robust across credible tests:** key assumptions and alternative explanations withstand relevant sensitivity, replication, and independent checks within a defined context.
6. **Causation established within defined scope:** reserve for unusually strong, convergent evidence and a narrow claim; still state scope and limitations.

These are reporting distinctions, not a score or universal evidence ladder. Do not promote a conclusion merely because its mechanism sounds convincing.

## Attribution of improvement

For claims that an intervention, system, strategy, or protocol improved an outcome, define baseline, comparison, population, metric, time window, adoption/fidelity, competing changes, and measurement process before interpreting the result where practical. Separate:
- Observed change after implementation.
- Association between exposure/adoption and outcome.
- Effect estimated under an identification strategy and its assumptions.
- Sustained effect across time/settings.
- Generalisable effect beyond the evaluated sample.

A before/after difference alone may reflect regression to the mean, trends, selection, seasonality, concurrent changes, or measurement drift.

## Reporting

For each material causal conclusion report the question/estimand, proposed causal model, evidence and design, identification assumptions, alternatives/confounders, sensitivity/replication, scope, confidence, and calibrated causal wording. If the evidence is not causal, say what it supports and what design or data would be needed. See [evidence and confidence](evidence-and-confidence.md) and [validation framework](validation-framework.md).
