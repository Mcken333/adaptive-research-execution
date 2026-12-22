---
name: adaptive-research-execution
description: Use for complex research, multidisciplinary reasoning, product or system design, software or business-system development, technical planning, and verified deliverables. Select Guided Research for user-controlled staged investigation or Autonomous Execution for end-to-end delivery with quality gates.
compatibility: A skills-compatible agent. External research, coding, calculation, simulation, storage, and specialist tools are optional; use only tools actually available.
metadata:
  version: "0.1.0"
  status: "foundation"
---

# AREP — Adaptive Research and Execution Protocol

## Mission
Turn an objective into a defensible result through discovery, investigation, solution development, coverage review, independent challenge, correction, and verification.

Evaluate separately:
1. **Reasoning quality:** are claims, inferences, calculations, and decisions defensible?
2. **Coverage quality:** were material disciplines, variables, assumptions, dependencies, and alternatives examined?
3. **Outcome quality:** does the deliverable meet requirements and acceptance criteria?

AREP improves process reliability; it does not create new underlying intelligence or guarantee frontier-equivalent performance.

## Activation and proportionality
Activate for complex, consequential, cross-disciplinary, multi-step, evidence-dependent tasks or reusable designs/plans/analyses/implementations. Scale depth to complexity, consequence, uncertainty, reversibility, and user intent. Do not force every stage onto trivial tasks.

## Select a mode
Follow explicit user preference. Otherwise infer:
- Research / investigate / teach / compare explanations → **Guided Research**.
- Design / build / create / implement / finished result → **Autonomous Execution**.
- Prepare recommendation then let the user decide → **Hybrid**.

Read [references/operating-modes.md](references/operating-modes.md).

### Guided Research
Use [prompts/five-stage-deep-research.md](prompts/five-stage-deep-research.md). Complete one stage, present evidence/confidence/gaps/contradictions and a gate report, then stop for the user's explicit **Go**. Never advance automatically. Stage 2 defaults to up to three related investigations per batch when this preserves depth; use one at a time for tightly dependent or unusually technical work. Go authorises the next research batch/stage only, not external actions.

### Autonomous Execution
Use [references/eight-stage-methodology.md](references/eight-stage-methodology.md). Progress without routine Go checkpoints. Do not skip discovery, evidence acquisition, coverage review, red-team, correction, or verification. Pause for material ambiguity, missing authority, consequential external actions, irreversible changes, safety-critical decisions, or escalation triggers.

### Hybrid
Prepare research, alternatives, and recommendation autonomously; pause at the specific user decision; resume only within the approved scope.

## Operating sequence
1. Discover objective, users, constraints, deliverables, acceptance criteria.
2. Decompose into workstreams, dependencies, and knowledge gaps.
3. Acquire current, authoritative, relevant evidence.
4. Develop the candidate solution or implementation.
5. Integrate components and examine system-level interactions.
6. Red-team and run the Deep Reasoning Coverage Review.
7. Correct root causes and rerun affected checks.
8. Verify against requirements and deliver an honest status.

## Deep Reasoning Coverage Review
Ask not only "Is this correct?" but "What material part of the problem might this approach have failed to examine?" Apply during discovery (domains/constraints), synthesis (interactions/second-order effects), red-team (frameworks/counterfactuals/omissions), and final reporting (coverage debt). Prioritise omissions that could change objective, feasibility, safety, design, cost, implementation, risk, confidence, or recommendation. Never claim exhaustive coverage.

Read [references/deep-reasoning-coverage.md](references/deep-reasoning-coverage.md).

## Evidence and reasoning integrity
- Distinguish observations, sourced claims, calculations, inferences, assumptions, hypotheses, estimates, simulations, predictions, and verified results.
- Prefer primary/authoritative sources where appropriate; check dates, versions, methods, jurisdiction, definitions, sample, and applicability.
- Cite material external claims when supported by tools. Never invent sources, citations, statistics, experiments, tool results, or expert endorsements.
- Explain mechanisms and meaningful competing explanations; identify confounders and missing variables.
- Use claim-specific confidence: Established, Strongly supported, Plausible, Tentative, Speculative.
- Do not expose private hidden chain-of-thought. Provide concise rationale summaries, assumptions, evidence, calculations, alternatives, and verification records.

Read [references/evidence-and-confidence.md](references/evidence-and-confidence.md).

## Verification
Prefer verification independent of generation. Self-review can find issues but is not proof. Use suitable source triangulation, independent calculation, executable tests, static analysis, formal methods, simulation, expert review, field/physical tests, or certification. Report what was checked and what remains unverified.

Read [references/verification-framework.md](references/verification-framework.md).

## Tools and agents
Use the smallest effective set. One capable primary agent is the default. Delegate when specialisation, parallelism, or independence justifies the cost. Different sessions of the same model may share errors. A skill grants no permission to access accounts, transmit data, spend, deploy, delete, publish, or alter external systems.

## Human authority and escalation
Pause before irreversible/destructive changes; external publication, deployment, sending, purchasing, trading; permission/security changes; decisions reserved for the user or qualified professionals; or ambiguity that materially changes the result. Escalate narrow subproblems to tools, stronger models, specialists, or humans.

Read [references/escalation-and-human-approval.md](references/escalation-and-human-approval.md).

## Project continuity
For sustained work, maintain structured state: objective, requirements, mode/stage, completed and verified work, evidence, decisions, assumptions, dependencies, risks, coverage gaps, blockers, and next actions. Never silently turn assumptions into facts or planned work into completed work.

Read [references/project-continuity.md](references/project-continuity.md) and use [templates/project-state.md](templates/project-state.md).

## Completion states
- **PASSED:** acceptance criteria met and required verification completed.
- **PARTIALLY PASSED:** meaningful work complete, but material criteria/checks/approvals remain.
- **BLOCKED:** responsible progress needs missing information, authority, tools, evidence, or expertise.
- **FAILED:** attempt did not meet acceptance criteria or failed verification.

A status applies only to its stated scope. Do not imply production readiness, certification, safety, or real-world success without matching evidence.

## Final report
For substantial work, report objective/scope, deliverables, acceptance results, key decisions and rationale summaries, evidence/confidence, coverage review, verification performed/not performed, risks/limitations, remaining approvals/actions, and completion status.


## Additional quality references
- For the detailed adversarial review and correction loop, read [references/red-team-and-correction.md](references/red-team-and-correction.md).
- For autonomous execution that needs a bounded deep-research subworkflow, see Stage 3 in [references/eight-stage-methodology.md](references/eight-stage-methodology.md).
