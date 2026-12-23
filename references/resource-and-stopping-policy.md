# Resource, Reasoning-Depth, and Stopping Policy

## Purpose

Deep research and iteration have costs. A reliable agent should spend effort where it can materially improve the result, preserve context, and stop when additional work is unlikely to change the decision or outcome.

This policy does not reward verbosity or endless analysis. It allocates resources according to task value, uncertainty, consequence, and available budget.

## 1. Set a resource envelope

At the start of a substantive task, identify known limits and reasonable defaults for:
- Context window and available retained context.
- Wall-clock time or deadline.
- Model/compute/token budget where visible.
- Tool-call limits, latency, and monetary cost where visible.
- Number of parallel agents/sessions.
- Human review availability.
- Research breadth and depth.
- Iteration/retry allowance.

Do not invent budget values or claim access to hidden quotas. If the host exposes no cost or quota information, state that budgets are approximate or unavailable.

If the user provides a hard budget or deadline, treat it as a constraint. If they do not, choose a proportional default and explain only when it materially affects scope.

## 2. Choose a depth profile

### Standard
Use for bounded, moderately complex, low-to-medium consequence tasks.
- Focused discovery and requirements.
- Targeted research for decision-critical unknowns.
- One coherent solution path unless alternatives matter.
- Proportionate red-team and verification.
- Concise final report with material limitations.

### Deep
Use for complex, novel, multi-domain, uncertain, or strategic work.
- Full discovery and domain map.
- Multiple competing hypotheses or architectures.
- Dependency-aware investigation batches.
- Dedicated Deep Reasoning Coverage Review.
- Synthesis and independent red-team.
- Correction and repeated verification where required.
- Persistent project state and traceability.

### Critical
Use when errors may create serious safety, security, legal, financial, medical, regulatory, or high-impact operational consequences.
- Define stronger evidence and approval gates.
- Use independent methods/tools and qualified specialists where needed.
- Examine failure modes, misuse, edge conditions, and recovery.
- Require explicit human/professional review where appropriate.
- Separate conceptual, analytical, simulated, tested, field-validated, and certified states.
- Do not let schedule or compute pressure bypass critical safeguards.

Critical does not mean "use more tokens". It means use stronger evidence and authority appropriate to the consequence.

## 3. Allocate dynamically

For each workstream, estimate:
- Decision importance and consequence.
- Uncertainty and evidence quality.
- Potential impact of being wrong.
- Expected value of additional information.
- Cost/time/context required to obtain it.
- Whether a cheaper or more independent check is available.

Prioritise questions that could change scope, architecture, safety, feasibility, cost, or acceptance. Allocate fewer resources to low-impact details.

Reassess after material discoveries. Move effort to the highest-value unresolved issue rather than following the original plan mechanically.

## 4. Context and memory management

- Keep a compact project-state file as the durable source of truth.
- Summarise completed research with citations/provenance rather than copying entire transcripts.
- Separate stable decisions, temporary context, assumptions, and unresolved issues.
- Preserve identifiers, exact file paths, versions, branch/commit, test commands, and artifact locations where useful.
- Before context limits become acute, create a handoff summary with current status and next executable actions.
- Never discard unresolved contradictions, failed tests, or important caveats merely to save context.

## 5. The three-layer stopping hierarchy

The three layers are complementary, not interchangeable. Apply them in this order:

### Layer 1 — Quality determines completion
Acceptance criteria and required verification define what can be reported as complete. State validation separately according to the intended use and the level actually achieved. If material criteria remain unmet or unverified, report a partial, blocked, or failed status as appropriate. Do not redefine success after the fact to make the result appear complete.

### Layer 2 — Value determines whether further effort is justified
At meaningful checkpoints, assess whether additional work is likely to materially change the decision, improve the result, reduce consequential uncertainty, or satisfy an unmet obligation. Continue when the expected benefit is material. Deprioritise optional work when its expected benefit is lower than its cost. Low expected value does not convert unmet criteria into success; stop with an honest partial or blocked status when further work is not justified. Mandatory safety, legal, contractual, professional, or user-defined obligations are not waived by a low value-of-information estimate.

### Layer 3 — Time and resources determine the execution window
Set a proportional time/deadline and resource envelope. Treat user-specified hard limits as constraints; otherwise choose a reasonable task-relative budget and disclose it when material.

- If quality criteria are met and further work has low expected value, stop without consuming the entire budget.
- If the time/resource limit is reached before quality criteria are met, pause, preserve verified work, and deliver a scoped partial result that identifies unmet criteria, deferred work, unresolved risks, and the effect on assurance.
- Do not silently extend a hard deadline, exceed an authorised budget, or continue costly work without required authority.
- Where continuing could materially change the outcome, request a revised budget/priority decision or state what authority is needed.
- Never lower evidence, testing, validation, security, or approval standards merely to finish inside the time limit.

**Non-negotiable rule:** Reaching a time or resource limit is not successful completion. It is an execution boundary. Preserve completed work, disclose unmet criteria and unresolved risks, identify deferred tasks, and label the result PARTIALLY PASSED, BLOCKED, or FAILED as supported. Never silently downgrade assurance or imply that attempted work was completed.

## 6. Operational stopping rules

Stop a research or iteration loop when one of these conditions holds:
- Acceptance criteria are met and required verification/validation is complete.
- Additional evidence is unlikely to change the selected decision or materially improve confidence.
- Remaining uncertainty is bounded and acceptable for the stated scope, with residual risk disclosed.
- The expected value of more information is lower than its cost, and no critical obligation requires more.
- The available budget/deadline is reached; deliver a scoped partial result and disclose what was deferred.
- Required data, authority, expertise, or tools are unavailable; mark BLOCKED or PARTIALLY PASSED.
- Repeated attempts produce diminishing returns or reproduce the same failure; escalate.

Do not stop merely because the response is long, the model is confident, or every planned task has been attempted.

Do not continue merely because another theoretical possibility can be imagined.

## 7. Value-of-information test

Before a major additional investigation, ask:
1. What decision or claim could this research change?
2. What possible outcomes could it produce?
3. Would those outcomes change the action, design, confidence, or acceptance status?
4. What does it cost in time, tool calls, context, and money?
5. Is there a more direct test or source?

If no plausible result would change any relevant decision or conclusion, deprioritise or stop the investigation unless a safety, legal, or professional duty requires it.

## 8. Escalation and budget exhaustion

When resources are insufficient:
- Preserve completed verified work.
- Identify what is incomplete.
- Rank deferred work by risk and value.
- Do not silently lower evidence standards.
- Ask for a budget/priority decision only when needed to choose between materially different outcomes.
- Continue safe, independent work where possible.

A result delivered under a constrained budget must state that constraint and the effect on assurance.


## 9. Capability-adaptive depth without an artificial ceiling

Resource profiles are planning tools, not fixed ceilings on intelligence, method, or analytical depth. They describe a proportionate execution envelope for a task; they do not require every agent to reason at the same level or follow the same procedural complexity.

- Select depth from task complexity, uncertainty, consequence, novelty, dependencies, evidence needs, and intended use—not from a desire to force all models into one template.
- Add scaffolding, decomposition, explicit checks, and context aids when an agent or workflow needs them.
- Permit an agent with demonstrated task capability to introduce stronger methods, additional disciplines, richer alternatives, different sequencing, or more efficient checks when useful.
- Do not use a model's name, self-reported capability, or confidence as proof that it can safely reduce safeguards. Use task-specific performance, evidence, independent checks, and the consequence of error.
- A resource budget may constrain the amount of work that can be completed. It must not silently cap the reasoning quality required, legitimise skipped obligations, or convert a lower-assurance answer into a completed one.
- When available resources cannot support the required quality, preserve the work and report PARTIALLY PASSED, BLOCKED, or FAILED as appropriate; identify the exact capability, evidence, or budget gap.

The default stage sequence may be expanded, revisited, combined, or reordered when a different path better serves the task. Preserve stage purposes and quality obligations, and record material deviations using [the capability-adaptation and architecture-evolution framework](capability-adaptation-and-architecture-evolution.md).



## 10. Resource control for multi-agent work

For a delegated task, maintain one overall resource envelope and allocate bounded shares to workstreams and agent branches. Account for direct agent activity plus descendant activity when visible. Reserve resources for integration, independent verification, recovery, and final reporting; do not allocate the entire budget to parallel execution.

Track where known: active agents and hierarchy depth, concurrency, time, context/compute, tool calls and cost, retries, context-transfer and integration overhead, and human review. Each sub-coordinator may distribute only its authorised share. Do not invent hidden quotas or imply that all agent-runtime usage is observable.

Set task-appropriate fan-out, nesting, concurrency, and retry controls to prevent unbounded recursion, duplicate work, and runaway cost. These controls are execution/resource boundaries, not fixed limits on reasoning capability. If resource use is unknown, label it unknown or approximate. When a branch exhausts its allocation, pause or narrow that branch, preserve accepted work, and escalate or reassign only within the overall authorised envelope. Apply the quality/value/time stopping hierarchy to the entire delegation tree, not separately in a way that hides aggregate exhaustion. See [adaptive multi-agent orchestration](adaptive-multi-agent-orchestration.md).



## 11. Resource observability versus enforcement

For every meaningful resource budget, distinguish:

- **PLANNED:** an estimate, target, or allocation written in a plan or contract.
- **OBSERVED:** consumption measured by host telemetry or reported by an agent; identify the source and whether it is independently measured.
- **ENFORCED:** a runtime mechanism actually blocks execution or consumption beyond a configured limit.

These are not interchangeable. An agent-reported token count is not necessarily independently verified. A measured usage total is not a hard cap. A contract saying "maximum five agents" does not prevent a runtime from launching a sixth. Unknown or unavailable telemetry is not zero and does not establish compliance.

In multi-agent work, record planned/observed/enforced values at both branch and aggregate levels. Include descendant usage when available, and state where the host does not expose it. Define fan-out, nesting, concurrency, retry, time, compute, tool-call, and cost controls only to the extent they are known and supported. If enforcement is unavailable, mark the limit planned/manual, reduce scope or capability exposure, and disclose the residual risk. Do not exceed authorised limits merely because the host cannot meter them.

See [orchestration decision and runtime governance](orchestration-decision-and-runtime-governance.md).


## 12. Investigation evidence sufficiency and disposition

For every material investigation, record one explicit disposition: Completed, Partially completed, Blocked, Deferred, Superseded, Cancelled, or Not applicable. "Completed" means the stated evidence criteria were met, not that certainty was achieved. "Deferred" requires a reason, owner, revisit trigger, decision impact, and accepted residual risk; "Superseded" links to the replacement question; "Not applicable" requires a scope-based reason.

A decision-critical question must be completed to the required evidence level, explicitly deferred with authorised risk acceptance, escalated, or treated as a blocker to the dependent decision. It must not silently disappear. Assess sufficiency against the claim/decision, assurance profile, directness and quality of evidence, missing contexts/populations, contradictions, and whether plausible new evidence could change the decision. Batch size is adaptive, not a fixed number. See [investigation closure and evidence sufficiency](investigation-closure-and-evidence-sufficiency.md) and use [the investigation register](../templates/investigation-register.md).
