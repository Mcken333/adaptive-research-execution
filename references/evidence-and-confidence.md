# Evidence, Provenance, and Confidence

## Evidence classes
- **Observed:** directly seen in data, environment, test, measurement, or record.
- **Sourced:** reported by an identifiable source.
- **Calculated:** derived using stated inputs and method.
- **Inferred:** reasoned from observed/sourced facts.
- **Assumption:** adopted provisionally to proceed.
- **Hypothesis:** proposed testable explanation.
- **Estimate:** approximate value/range with method and uncertainty.
- **Simulation:** output under model assumptions.
- **Prediction:** claim about future/unobserved outcomes.
- **Verified result:** passed a stated verification method; specify exact scope.

Evidence class alone does not prove source quality.

## Keep five judgements separate

1. **Source reliability:** is the source trustworthy for this claim, considering provenance, methods, conflicts, and proximity to the underlying data/event?
2. **Evidence relevance:** does the evidence address the defined question, population, timeframe, jurisdiction, and context?
3. **Evidence strength:** how strongly do the data and design support the inference being made?
4. **Claim confidence:** how defensible is this specific conclusion after considering all supporting and contrary evidence?
5. **Decision risk:** what are the consequences if the claim or decision is wrong?

Do not collapse these into a single evidence score. Many sources repeating one originating report are not independent corroboration.

## Confidence labels

| Label | Meaning |
|---|---|
| Established | High-quality converging evidence or settled method within stated scope. |
| Strongly supported | Substantial support, with material uncertainty remaining. |
| Plausible | Reasonable and consistent with available information, but not established. |
| Tentative | Preliminary, weak, incomplete, or context-dependent. |
| Speculative | Possible but insufficiently supported. |

Apply confidence claim by claim. These are qualitative labels, not probabilities, fixed score intervals, or calibrated likelihoods. Do not average them or convert them to percentages. Where outcomes can be repeatedly and independently adjudicated, assess calibration empirically (for example, by recording forecasts and comparing confidence bins with observed frequencies). Without such data, disclose that calibration is untested; do not claim that qualitative labels are calibrated.

High decision risk does not itself reduce evidential confidence; it changes the assurance required before acting. A well-supported claim can still underpin a high-risk decision.

## Source evaluation

Assess authority, proximity, primary/secondary status, publication and event/data dates separately, version, jurisdiction, methods, definitions, sample, assumptions, conflicts of interest, limitations, replication, and applicability. Primary sources may still be flawed. For broad or consequential evidence gathering, record search provenance and source selection at the level required by the chosen assurance profile; see [research assurance and provenance](research-assurance-and-provenance.md).

## Competing explanations

State leading and alternative explanations, predictions, supporting/weakening evidence, confounders, discriminating evidence, and best-supported current view. Avoid false balance while preserving unresolved uncertainty.

For causal claims, use [causal reasoning](causal-reasoning.md): define exposure, outcome, population, timeframe, counterfactual, plausible alternatives, and identification assumptions. Separate observed association, temporally compatible association, plausible mechanism, causal effect supported under assumptions, and robust causal attribution within a bounded scope. Do not treat a narrative mechanism or before/after change as causal identification.

## Quantification

State units, definitions, denominator, baseline, sample, timeframe, assumptions, method, and uncertainty. Use ranges/sensitivity checks where point estimates imply false precision; independently recalculate consequential results when practical. For causal effect estimates, state the estimand, design, identifying assumptions, diagnostics, uncertainty, and external-validity limits.

## Citations

Cite material claims when retrieval tools support it; verify citations support the adjacent claim. Do not cite a snippet as inspected full text. Never invent papers, DOIs, authors, standards, URLs, quotes, statistics, or dates. Record source and relevant page/section. Distinguish publication date from event/data date and retrieval date.

## Evidence inflation to avoid

Do not present generated examples as real results, predictions as observations, simulation as physical validation, unit tests as total correctness, source assertions as independently verified facts, planned work as completed, or repeated model claims as new evidence. Do not upgrade confidence without new evidence. A lack of retrieved evidence does not prove that no evidence exists.
