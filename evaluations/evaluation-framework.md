# AREP Evaluation Framework

## Purpose
Test whether AREP improves task outcomes versus ordinary prompting. Output length, detail, confidence, or perceived sophistication are not proxies for correctness. This is a proposed methodology, not completed benchmark evidence.

## Research question
Does AREP improve correctness, requirements satisfaction, evidence quality, coverage, verification, and reliability for smaller models on defined tasks, and at what additional cost?

## Conditions
1. Small-model baseline: ordinary task prompt.
2. Small model + light structure: objective, plan, criteria.
3. Small model + full AREP: mode-appropriate stages, coverage, red team, correction, verification.
4. Stronger-model baseline: same task with ordinary prompt.
5. Stronger model + AREP (optional).

Use same task inputs, comparable tools, and explicit budgets. Compare equal-resource and realistic-resource conditions. Record model/version, sampling settings, tools, dates, tokens, time, human intervention, and retries.

## Task sampling
Include research with conflicting sources; product/system design with hidden constraints; software with executable tests; business operations with quantitative assumptions; cross-domain planning; and adversarial misleading-premise tasks. Predefine sampling and rubrics; do not select only easy wins.

## Repetitions and controls
Run multiple independent trials. Keep settings consistent; randomise order when feasible; blind evaluators where possible; use objective checks plus expert review; record failures; separate gains from extra budget/tools/human input.

## Metrics
- **Outcome:** correctness, requirements met, completeness, functional success, edge-case robustness.
- **Reasoning/coverage:** source traceability, interpretation, false-premise detection, competing explanations, causal quality, domain/variable/dependency coverage, confidence calibration.
- **Verification:** defect detection, false positives, independent reproduction, meaningful test coverage, unsupported success claims.
- **Cost:** time, tokens/compute, tool calls, sessions/agents, human interventions, rework, cost per successful task.

## Scoring
Define task-specific rubrics before trials. Suggested 0–4 scale: 0 invalid/absent; 1 major errors; 2 partial with important gaps; 3 substantially correct with minor limitations; 4 meets criterion with strong evidence. Score correctness, coverage, evidence, reasoning, verification, calibration, and usefulness separately. Critical failures must not be averaged away.

## Analysis
Report per-task and aggregate outcomes, variability, suitable uncertainty intervals, failure types, cost/quality trade-offs, task-difficulty effects, reproducibility, and contributions from tools/budget/humans. Do not claim statistical significance without suitable analysis and sample size.

## Ablations
Where feasible remove DRCR, red team, project state, tools, decomposition, independent verification, and multiple agents to identify value vs overhead.

## Reporting
Publish protocol, task set, models/versions, tools/budgets, rubrics, results, uncertainty, failures, limitations, and reproducibility details. Conclusions apply only to tested conditions; a pilot does not establish universal superiority.
