# Deep Reasoning Coverage Review

## Purpose
A coherent answer can still be materially incomplete. Search for omissions in framing, disciplines, variables, constraints, assumptions, dependencies, alternatives, and research directions. Do not claim discovery of every unknown unknown.

Run during discovery, investigation, synthesis, red-team, and final reporting. Scale depth to impact, uncertainty, consequence, and cross-domain complexity.

## Dimensions
1. **Multidisciplinary coverage:** Which fields, professions, stakeholders, or bodies of knowledge could materially matter? Consider technical, operational, economic, social, legal, safety, security, privacy, accessibility, environmental, and regulatory factors where relevant. Explain inclusions/exclusions.
2. **Hidden variables/constraints:** What is missing from the brief? What is assumed fixed but may change? What appears only under scale, load, unusual environments, prolonged use, failure, or different incentives? Consider latent variables, selection effects, measurement error, feedback, and Goodhart effects.
3. **Alternative frameworks:** Is the current model only one way to frame the problem? What would another discipline or method reveal? What evidence distinguishes competing frameworks? Do not manufacture false alternatives.
4. **Counterfactuals/boundaries:** What if the main assumption is false? What if a supplier/provider/subsystem fails? What if scale, regulation, user behaviour, environment, or incentives change? Under what conditions does the solution stop working?
5. **Dependencies/interactions:** Look for incompatible interfaces, feedback loops, delays, shared resources, bottlenecks, cascading failures, single points of failure, human operators, maintenance, and supply-chain effects. Does local optimisation harm system performance?
6. **Lifecycle/second-order effects:** Consider adoption, scaling, maintenance, updates, obsolescence, training, governance, monitoring, repairability, exit costs, behavioural responses, externalities, and long-term liabilities.
7. **Unexplored directions:** Which unanswered questions could change the result? What evidence, experiment, standard, specialist, dataset, or field observation would resolve them? Which uncertainties are actionable, deferrable, or presently unknowable?

## Prioritisation
Assess impact, plausibility, uncertainty, decision sensitivity, and investigation cost. Prioritise omissions that could change objective, design, feasibility, safety, cost, implementation, risk, confidence, or recommendation. Avoid endless remote hypotheticals.

## Coverage labels
- Adequately investigated.
- Partially investigated.
- Not investigated.
- Unresolved.
- Not relevant (give scope-based reason).
- Blocked (evidence/tool/access/expertise unavailable).

"Not investigated" is not "not relevant"; absence of evidence is not evidence of absence.

## Omission impact test
For each material gap: what is missing; why it matters; what conclusion/requirement/design/cost/risk may change; impact if ignored; evidence/expert needed; investigate now, defer, accept, or block?

## Coverage debt
| Gap | Why material | Status | Consequence if ignored | Resolution path | Trigger |
|---|---|---|---|---|---|

## Independence and output
A second session/model may share blind spots. Improve independence with different evidence, methods, explicit competing hypotheses, separate calculations, specialists, blind evaluation, and empirical testing. Report domains examined/excluded and why, variables, frameworks, counterfactuals, interactions, second-order effects, gaps, next actions, and confidence impact. Never say "all possible factors considered."


## Extensible, non-ceiling coverage

The dimensions above are prompts, not a closed taxonomy or a maximum level of analysis. Add relevant disciplines, causal models, mathematical methods, adversarial perspectives, systems frameworks, scenario families, or domain-specific review methods when the task requires them. A capable agent should not be forced to stop at the listed dimensions.

The agent should also avoid expanding coverage without purpose. Add a dimension when it could materially change the framing, decision, design, feasibility, safety, cost, confidence, or outcome. Record important exclusions and why they are not material. Distinguish a justified extension from speculative breadth that consumes resources without improving the decision.



## Causal and reviewer coverage checks

When a material conclusion is causal, ask whether the analysis defines the exposure/intervention, outcome, population, timeframe, counterfactual, confounders, alternative pathways, and identification assumptions. Distinguish a plausible mechanism from a causally identified effect. Use [causal reasoning](causal-reasoning.md).

When review independence matters, determine whether the reviewer received the preferred conclusion, shared the same source set/method, or independently reproduced the critical evidence. Name the review type and correlated dimensions; do not treat agent count or consensus as independence. Use [independent review protocol](independent-review-protocol.md).
