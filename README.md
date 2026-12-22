# AREP — Adaptive Research and Execution Protocol

A model-agnostic Agent Skill for rigorous research, multidisciplinary reasoning, product/system design, software and business-system development, implementation, red-team review, and verified delivery.

## One integrated system — two complementary layers

AREP is not an eight-stage workflow with an optional five-stage prompt pack sitting beside it. The two methods are integrated:

- The **eight-stage execution lifecycle** governs the whole job, from discovery to final delivery.
- The **five-stage deep-research cycle** supplies the deeper investigation method inside that lifecycle.

Research 1 (Discovery) enriches execution Stage 1; Research 2 (Investigation) powers Stage 3; Research 3 (Synthesis) informs Stage 5; Research 4 (Red Team) powers Stage 6; Research 5 (Final Synthesis) is incorporated into Stage 8. Planning, building, correction, and verification connect the research phases into actual execution.

The interaction mode only determines who controls progression:
- **Guided:** user approves progression with Go checkpoints.
- **Autonomous:** the agent progresses without routine Go checkpoints but retains quality and approval gates.
- **Hybrid:** autonomous preparation with a user decision gate.

## Runtime tool discovery

AREP requires the agent to inspect the capabilities actually exposed by its host before substantive research, design, or build work. It should consider native tools, MCP servers, connected apps, file and browser tools, terminal/code execution, test runners, and relevant specialist tools. It should use tools that materially improve the task, while observing actual permissions and security boundaries.

A skill does not itself install tools, authenticate accounts, or grant permissions. The host/client supplies tools. Read [references/tool-discovery-and-use.md](references/tool-discovery-and-use.md).

## Quick start

1. Load [SKILL.md](SKILL.md) in a compatible agent.
2. State the objective and the intended deliverable.
3. Let AREP select Guided, Autonomous, or Hybrid mode; explicitly request a mode when you have a preference.
4. The agent applies the integrated eight-stage lifecycle and invokes the five-stage research method wherever evidence and depth are needed.
5. For long-running work, keep [templates/project-state.md](templates/project-state.md) current, including relevant tool inventory and verification state.

The complete copy-ready research prompts remain available in [prompts/five-stage-deep-research.md](prompts/five-stage-deep-research.md). They are reusable detailed prompt forms, not a separate competing architecture. When used in Autonomous mode, suppress their Go pauses and follow the top-level mode.

## Repository layout

```text
SKILL.md
references/
  operating-modes.md
  eight-stage-methodology.md
  deep-reasoning-coverage.md
  evidence-and-confidence.md
  verification-framework.md
  red-team-and-correction.md
  escalation-and-human-approval.md
  project-continuity.md
  tool-discovery-and-use.md
prompts/
  five-stage-deep-research.md
templates/
  project-state.md
  tool-inventory.md
  requirements-register.md
  research-matrix.md
  stage-report.md
  final-delivery-report.md
examples/
  integrated-build-walkthrough.md
scripts/
  validate_arep.py
evaluations/
  evaluation-framework.md
  test-scenarios.md
  quality-scorecard.md
```

## What quality means

AREP checks three distinct dimensions:
1. **Reasoning quality:** are claims and decisions defensible?
2. **Coverage quality:** were material dimensions and alternatives examined?
3. **Outcome quality:** does the result work and meet acceptance criteria?

A polished output may fail any of these.

## Validation and status

**Foundation / v0.2.0.** The methodology and structure are drafted. The included validator checks repository-specific structure and local links; use the official Agent Skills reference validator as an additional format check where available. Neither validator proves task quality.

Empirical validation remains outstanding. The evaluation framework defines how to compare baseline prompting against AREP; it is not evidence that AREP has already improved performance.

## Important limitations

- Structured workflow cannot guarantee frontier-level reasoning.
- Separate sessions may share model blind spots.
- Self-critique is not independent verification.
- Tool results are only as reliable as their inputs, methods, permissions, and scope.
- Simulation is not physical testing; a concept is not manufacturing validation or certification.
- Autonomous progression is not blanket permission for irreversible or external actions.

## License

No open-source license has been selected. Treat this repository as all rights reserved until a license is added.
