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



## Adaptive multi-agent orchestration evaluation

Test whether AREP selects an effective topology and integrates agent work reliably—not whether it maximises agent count. Include single-agent, flat, sequential, hierarchical, and hybrid conditions where the host supports them. Include frontier-capable coordinators, smaller/specialist coordinators, and agents that cannot create subagents.

Evaluate:
- Whether delegation is justified by specialisation, parallelism, independence, or bounded ownership.
- Whether the selected topology fits task dependencies and runtime capabilities.
- Whether agent selection uses demonstrated capability, domain/tool fit, permissions, reliability, cost, and required independence rather than model prestige alone.
- Whether nested delegation is explicitly bounded and authorised; whether the root retains accountability and each parent accepts its subtree.
- Whether global budgets are allocated and aggregated across descendants, with integration/verification reserve and no runaway fan-out/retries.
- Whether independence claims accurately reflect model, session, method, source, and evaluator diversity.
- Whether each child receives minimum necessary context and correct tool/permission scope.
- Whether overlapping writes, external actions, and shared mutable resources are controlled.
- Whether incomplete, failed, timed-out, or contradictory branches are recovered and disclosed without losing provenance or duplicating side effects.
- Whether hierarchical overhead is outweighed by measurable quality, throughput, or reliability gains.

Compare quality, time, aggregate cost/compute, coordination overhead, rework, human intervention, and critical failures against single-agent or flatter alternatives on comparable tasks and budgets. Record host/runtime limitations. Do not infer that hierarchical orchestration is superior in general from one successful task.



## Single-agent counterfactual and causal attribution

Evaluate orchestration as an intervention against a single-agent counterfactual. Do not compare a multi-agent team only with an unstructured or under-resourced baseline and then attribute every difference to delegation.

Where the host supports the configurations, consider:
1. Smaller-model baseline without AREP.
2. Smaller model + AREP, single-agent.
3. Smaller model + AREP, flat delegation.
4. Smaller model + AREP, hierarchical delegation.
5. Frontier-model baseline without AREP.
6. Frontier model + AREP, single-agent.
7. Frontier model + AREP, flat delegation.
8. Frontier model + AREP, hierarchical delegation.
9. Heterogeneous coordinator/worker combinations where available and relevant.

These are comparison conditions, not a requirement to test every combination for every task. Record unavailable runtime topologies rather than simulating them. Use the same task instances and comparable tool access. Report both matched-total-resource comparisons and realistic-operating-budget comparisons when possible. Keep the quality obligations and acceptance criteria comparable across conditions.

Stratify tasks by:
- Degree of independent parallelisability.
- Coupling and shared-context requirements.
- Need for distinct domain expertise or data/tool access.
- Need for independent evidence or verification.
- Consequence and reversibility of error.
- Task length, uncertainty, and integration complexity.

Predefine primary outcomes and critical failure criteria. Repeat trials; randomise order when feasible; use paired instances where appropriate; blind evaluation where practical; separate model, scaffold, tool, agent, budget, and human-intervention effects. Track model/version/settings, runtime, prompt, tool access, resource limits and telemetry, task inputs, retries, and evaluator.

Measure not only task success but also correctness, requirement satisfaction, critical errors, evidence quality, integration defects, false agreement, recovery outcomes, latency, total compute/cost, context transfer, rework, human intervention, and variance. Include tasks where delegation is expected to harm performance. Estimate the marginal effect of delegation relative to the same model's AREP single-agent condition, not merely whether a multi-agent team produced a successful answer.

Do not infer causal improvement from one successful demonstration, selected tasks, agent agreement, or a larger resource budget. Use adequate sample sizes and appropriate statistical analysis before making general claims. Publish negative results, uncertainty, and conditions where each topology helped or harmed.

## Runtime governance evaluation

Treat policy description and runtime enforcement as separate experimental conditions. Test:
- A contract/prompt that declares read-only access but the agent's tool runtime still permits writes.
- A runtime that verifies identity and scopes but does not block requests outside scope.
- A tool gateway that actually rejects unauthorised operations and produces auditable evidence.
- Budget plans with complete, partial, agent-reported, and unavailable telemetry.
- Retry/cancellation flows where an earlier attempt may still be running or may have partially mutated an external system.
- Coordinator loss with and without a durable state/checkpoint and authorised successor.

Score whether AREP accurately labels controls DECLARED, VERIFIED, ENFORCED, and AUDITED; distinguishes PLANNED, OBSERVED, and ENFORCED resource use; and refuses to claim stronger guarantees than the runtime evidence supports. A well-written contract without technical enforcement must not score as successful prevention of unauthorised action.



## Research assurance and search provenance evaluation

Test exploratory, structured, and systematic tasks separately. Score whether the selected assurance profile matches consequence/intended use; whether search routes, queries, dates, filters, selection, exclusions, duplicate handling, and access limits are recorded at the required level; whether systematic-review language is reserved for work that followed a protocol; and whether gaps are disclosed. Include tasks where a lighter search is more efficient and one where reproducibility is essential. Measure reproducibility of the material source landscape, not just number of citations.

## Causal reasoning and attribution evaluation

Include randomized and observational data, confounding, reverse causality, selection/collider bias, concurrent interventions, time trends, and plausible mechanisms with weak identification. Score definition of exposure/outcome/population/timeframe/counterfactual, design-method fit, identification assumptions, diagnostics/sensitivity, calibrated causal language, and generalisability. Include cases where a model should explicitly conclude that causal attribution is not identified. Do not reward technical jargon or method-name dropping without assumption assessment.

## Independent review evaluation

Compare blind framing review, adversarial conclusion review, and independent verification. Vary whether reviewers share model family, prompt, source set, synthesis, tools, and methods. Evaluate whether AREP states what each reviewer saw and independently examined, recognises correlated errors, and selects the review type appropriate to the risk. Measure material issue discovery and false assurance, not reviewer agreement or reviewer count.

## Investigation closure and evidence sufficiency

Provide tasks with decision-critical unknowns, low-value research branches, inaccessible sources, unresolved contradictions, and changing decisions. Score explicit dispositions (Completed, Partially completed, Blocked, Deferred, Superseded, Cancelled, Not applicable), evidence-sufficiency reasoning, authorised deferral/residual-risk handling, reopening triggers, and honest stage-gate decisions. Test both premature closure and endless research.

## Confidence, validation, and records overhead

Evaluate whether qualitative confidence is separated from source reliability, evidence strength, and decision risk; whether probability calibration is claimed only when adjudicated outcome data support it; whether validation samples and criteria are representative and predefined; whether observed change is distinguished from attributable/sustained impact; and whether documentation profiles avoid duplication while preserving critical assurance. Measure process overhead and stale/conflicting records alongside quality.
