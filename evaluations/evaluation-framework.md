# AREP Evaluation Framework

## Purpose
Test whether AREP improves outcomes versus ordinary prompting. Output length, detail, confidence, or perceived sophistication are not proxies for correctness. This is a proposed methodology, not completed benchmark evidence.

## Research question
Does AREP improve correctness, requirement satisfaction, evidence quality, coverage, tool use, verification, validation, reliability, and recovery for smaller models on defined tasks, and at what additional cost?

## Conditions
1. Small-model baseline: ordinary task prompt.
2. Small model + light structure: objective, plan, acceptance criteria.
3. Small model + full AREP: integrated lifecycle, research, coverage, tools, resource policy, orchestration where useful, traceability, red team, correction, verification, validation.
4. Stronger-model baseline: same task with ordinary prompt.
5. Stronger model + AREP (optional).

Use the same task inputs and comparable tool access. Compare equal-resource and realistic-resource conditions. Record model/version, settings, tools, date, tokens/time, human intervention, retries, and costs.

## Task sampling
Include research with conflicting sources; product/system design with hidden constraints; software with executable tests; business operations with quantitative assumptions; cross-domain planning; adversarial misleading premises; and failure/recovery scenarios. Predefine sampling and scoring to avoid selecting only easy wins.

## Repetitions and controls
Run multiple independent trials. Keep settings consistent; randomise order where feasible; blind evaluators where possible; use objective checks plus expert review; record failures; separate gains from extra budget, tools, agents, or human input.

## Metrics

### Outcome
Correctness, requirement satisfaction, completeness, functional success, robustness, user acceptance, usability, outcome improvement where measurable.

### Reasoning and coverage
Source traceability, interpretation, false-premise detection, competing explanations, causal quality, domain/variable/dependency coverage, confidence calibration.

### Verification and validation
Defect detection, false positives, test quality, independent reproduction, validation against representative user context, acceptance criteria, pilot/operational outcomes where applicable.

### Resource and orchestration
Time, tokens/compute, tool calls/cost, agent sessions, delegation overhead, human interventions, rework, cost per successful task, successful task rate under equal budgets.

### Recovery and change control
Regression rate, recovery success, rollback correctness, data/state preservation, change-impact detection, time to restore, untracked requirement drift.

## Scoring
Define task-specific rubrics before trials. Suggested 0–4 scale: 0 invalid/absent; 1 major errors; 2 partial with important gaps; 3 substantially correct with minor limitations; 4 meets criterion with strong evidence. Score correctness, coverage, evidence, reasoning, tool selection, traceability, verification, validation, calibration, recovery, and usefulness separately. Critical failures must not be averaged away.

## Analysis
Report per-task and aggregate outcomes, variability, suitable uncertainty intervals, failure types, cost/quality trade-offs, difficulty effects, reproducibility, and contributions from tools/budget/agents/humans. Do not claim statistical significance without suitable analysis and adequate sample.

## Ablations
Where feasible remove DRCR, red team, tool discovery, resource controller, delegation, traceability, verification, validation, project state, or recovery procedures to identify which elements add value and which create overhead.

## Reporting
Publish protocol, task set, models/versions, tools/budgets, rubrics, results, uncertainty, failures, limitations, and reproducibility details. Conclusions apply only to tested conditions; a pilot does not establish universal superiority.


## Capability adaptation and architectural governance

Evaluate whether AREP adapts the route without lowering task-appropriate quality obligations. Include agents/workflows that require explicit scaffolding and agents/workflows that can use more advanced methods. Do not use model self-description as the sole capability measure. Record task-specific performance, model/version, context, tools, resource conditions, independent checks, and error patterns.

Add measures for:
- Fit between task complexity/consequence and selected depth/scaffolding.
- Appropriate use of advanced methods or alternative sequencing when these improve the work.
- Avoidance of unnecessary procedural overhead and avoidable omissions.
- Quality invariants preserved during adaptation.
- Quality and traceability of material deviations.
- Detection of whether a criticism indicates a principle defect, implementation defect, poor application, or contextual mismatch.
- Evidence quality, reversibility, approval, regression detection, and baseline comparison for proposed AREP changes.

Test architecture changes as controlled variants. Preserve a stable baseline; predefine task samples, measures, and critical failures; compare outcomes and costs; use component ablations where feasible. Do not infer that an architectural change is beneficial from one anecdote or one favourable task. A protocol proposal is not a validated improvement until comparative evidence supports that conclusion.

