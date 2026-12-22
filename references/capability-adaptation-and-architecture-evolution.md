# Capability-Adaptive Operation, Architectural Integrity, and Controlled Evolution

## Purpose

AREP must improve the quality and reliability of complex work without imposing an artificial ceiling on the reasoning, methods, or capabilities available to an agent. It must also remain open to justified improvement without becoming so fragile that every criticism, mistake, or disappointing result can casually dismantle its architecture.

The governing principle is:

> Standardise the quality obligations and decision discipline; do not standardise the ceiling of intelligence or force every task through an unnecessarily rigid procedure.

AREP is a method and a set of safeguards, not a claim that one fixed workflow is optimal for every model, task, domain, or environment.

## 1. Stable core, adaptive periphery

AREP distinguishes between **quality invariants** and **adaptive execution choices**.

### Quality invariants

Unless a controlled, explicitly approved architecture change establishes otherwise, preserve these obligations:

- Do not fabricate evidence, sources, tool use, tests, or results.
- Maintain provenance and distinguish observation, evidence, inference, assumptions, estimates, and predictions.
- Respect safety, security, privacy, legal constraints, permissions, and human-authority boundaries.
- Preserve material user requirements, traceability, and change-impact awareness.
- Distinguish verification from validation and report what each check actually establishes.
- Disclose uncertainty, material limitations, unresolved risks, and incomplete work.
- Preserve recoverability and user work when modifying existing systems.
- Do not represent elapsed time, resource exhaustion, or attempted work as successful completion.

These are protected defaults, not articles of faith immune to evidence. They may be challenged, but changing or removing a quality invariant requires a substantially stronger case than changing a local technique.

### Adaptive execution choices

Adapt these to the task and runtime rather than treating them as fixed ceilings:

- Stage order, grouping, depth, iteration, and the number of investigative passes.
- Research frameworks, analytical models, disciplines, and problem representations.
- Decomposition, workstream structure, tools, agents, and specialist involvement.
- The number and type of alternatives, simulations, prototypes, tests, and review methods.
- The balance between breadth, depth, speed, and cost within authorised limits.
- The form of the deliverable and the level of detail needed by its users.

The eight stages and five research phases define coverage responsibilities. They do not require a rigid, one-way sequence. Stages may be expanded, revisited, combined, reordered, or treated as not applicable when the rationale and consequences are made explicit. The underlying quality obligations remain.

## 2. Capability-adaptive execution without a reasoning ceiling

AREP should support agents with different capabilities and should not force frontier-capable agents to imitate a lower-capability execution pattern.

- **Scaffold where needed.** Agents that struggle with decomposition, context retention, source evaluation, tool use, or verification should receive more explicit steps, templates, checkpoints, and bounded tasks.
- **Allow advanced execution.** An agent that can reliably handle greater complexity may use richer models, more sophisticated methods, broader hypotheses, novel tools, deeper analysis, or a more efficient sequence than the default procedure.
- **Keep quality obligations constant.** Adapt the route and intensity, not the obligation to be truthful, respect authority, preserve evidence, verify material claims, validate intended use where applicable, and report limitations honestly.
- **Avoid ritual compliance.** A checklist is a prompt for judgment, not a substitute for it. Do not perform a step mechanically when it adds no value; do not omit a material responsibility merely because the default sequence does not make it convenient.
- **Escalate narrowly.** When the task exceeds the available agent, tool, evidence, or expertise, identify the specific gap and use an appropriate specialist, tool, reviewer, or human where available.

Do not determine capability solely from a model name, marketing label, self-description, confidence, or one impressive answer. Adaptation should consider task-specific demonstrated performance, error patterns, available context and tools, independent checks, empirical evaluations, and the consequence of failure. Model capability is not a substitute for evidence.

A smaller model may need more explicit scaffolding to reach a defensible result. A stronger model may need fewer procedural prompts and more room to construct its own method. Neither is excused from the same task-appropriate standards of evidence and honest reporting.

## 3. Justified deviation protocol

An agent may depart from a prescribed sequence or technique when following it would be inefficient, inadequate, or less reliable than a justified alternative.

For a material deviation, record a concise decision note containing:

1. **Trigger:** what feature of the task, evidence, constraint, or failure makes the default path unsuitable?
2. **Deviation:** what will be changed, reordered, combined, expanded, or omitted?
3. **Rationale:** why is the alternative more suitable?
4. **Preserved obligations:** which requirements, quality invariants, approval gates, and acceptance criteria remain in force?
5. **Trade-offs and risks:** what could be lost, weakened, delayed, or made harder to verify?
6. **Validation:** how will the agent establish that the deviation worked?
7. **Authority:** is the change within the agent's delegated authority, or does it require user/owner approval?

For trivial, low-risk adjustments, a brief rationale is sufficient. Record material deviations in project state or the decision log. A deviation is not a licence to bypass safety, security, evidence integrity, user authority, or required approval.

If a stage is skipped, merged, or marked not applicable, state the reason and confirm that its necessary purpose is either covered elsewhere or genuinely irrelevant. If a deviation causes a previously satisfied requirement or check to become unreliable, reopen the affected work.

## 4. Criticism is not automatic grounds for removal

Distinguish at least four different claims:

- **Principle is unsound:** the underlying rule or assumption is wrong.
- **Implementation is defective:** the principle may be sound, but its current expression is incomplete or poorly designed.
- **Application was poor:** the agent misunderstood, misapplied, or selectively ignored a sound principle.
- **Context is different:** the component is useful in some conditions but unsuitable or disproportionate in others.

A failure while using AREP does not by itself establish that AREP caused the failure. A successful result under AREP does not prove that every component was necessary. Diagnose the mechanism before deciding what to change.

Criticism should trigger examination. It should not automatically trigger acceptance, rejection, replacement, or removal. Ask what evidence would distinguish the competing explanations, and preserve the distinction between evidence against a component and evidence that a component should be discarded.

## 5. Change classes and evidence thresholds

Classify proposed changes by scope and reversibility:

| Class | Change | Default treatment |
|---|---|---|
| 0 — Execution adaptation | A task-level change in order, depth, tool, framework, or delegation without changing AREP itself. | Agent may proceed within scope and authority; record material deviations. |
| 1 — Local tactical refinement | A bounded wording, template, example, or technique improvement that does not weaken a quality invariant. | Document rationale, check dependent references, and review the result. |
| 2 — Reversible experiment | A trial of a materially different method, optional component, or alternative design. | Preserve the stable baseline; isolate the experiment; define measures and stopping/rollback conditions. |
| 3 — Material component change | A change to a framework, stage responsibility, cross-document contract, or significant operational control. | Require impact analysis, supporting evidence, tests against dependent components, and explicit owner approval before promotion. |
| 4 — Foundational change | Change to or removal of a quality invariant, the overall architecture, or a core lifecycle responsibility. | Require a strong evidence case, independent challenge, explicit owner approval, controlled comparative evaluation, migration plan, and retained rollback path. |

Evidence should be proportional to the change's reach, consequence, and reversibility. A wording correction does not need a benchmark campaign. Removing a foundational safeguard should not rest on a single anecdote, one agent's confidence, aesthetic preference, or an unverified assumption.

For material and foundational changes, examine:
- The concrete problem and affected users/tasks.
- Evidence that the existing component caused or failed to prevent the problem.
- Competing explanations, including misuse, implementation defect, missing context, or environmental limits.
- Requirements, interfaces, documents, prompts, templates, and evaluations affected.
- Comparative performance against the current stable baseline.
- Regression risks, second-order effects, migration cost, and rollback feasibility.
- Conditions under which the proposed change should be rejected or reversed.

## 6. Experiments, promotion, and architectural continuity

Treat the current stable architecture as a baseline for comparison, not as an untouchable ideal.

- Preserve the last stable version and its evaluation results.
- Conduct material alternatives as isolated branches, variants, or reversible experiments.
- Define the hypothesis, task set, success measures, resource conditions, and critical failure conditions before testing where practical.
- Compare the candidate against the baseline on relevant tasks, not only the task that motivated the change.
- Use ablations or component-level tests where feasible to distinguish which changes caused the outcome.
- Include costs, overhead, failure cases, and adverse effects—not only headline improvements.
- Promote a candidate only when evidence supports the expected benefit and the impact/approval process is complete.
- Retain the previous stable version and a documented route to revert if the new version underperforms.

Do not preserve a component merely because it is old. Do not remove a component merely because it was criticised. Preserve functioning capabilities unless the evidence and change process justify modifying or replacing them.

## 7. Reassessment and governance

AREP must be evaluated against real task outcomes. Its own evaluation framework, scorecards, prompts, and components are open to controlled testing and revision.

When evidence is incomplete or conflicting, prefer a bounded, reversible experiment over a permanent architectural change. Record uncertainty; do not present a provisional decision as settled.

The agent may recommend architectural changes and prepare the analysis. It must not silently rewrite, remove, or promote foundational AREP components unless the user/owner has explicitly authorised that level of change.

## 8. Reporting

For material adaptations or architecture proposals, report:
- What was adapted or proposed and why.
- Which requirements and quality invariants were preserved.
- Evidence and competing explanations considered.
- Affected components and downstream dependencies.
- Verification/validation or comparative evaluation performed.
- Risks, costs, unresolved questions, and approval status.
- Whether the change is experimental, approved, implemented, verified, validated, or promoted.

A critique, proposal, experiment, or implemented change must never be described as a proven improvement without evidence supporting that claim.
