# AREP — Adaptive Research and Execution Protocol

A model-agnostic Agent Skill for rigorous research, complex problem-solving, multidisciplinary design, implementation, red-team review, and verified delivery.

## Purpose
AREP guides an agent from objective discovery through evidence acquisition, decomposition, solution development, omission review, independent challenge, correction, and verification. It evaluates **reasoning quality**, **coverage quality**, and **outcome quality** separately. It improves process discipline; it does not confer frontier intelligence or guarantee correctness.

## Modes
- **Guided Research:** five-stage deep research with user-controlled Go checkpoints.
- **Autonomous Execution:** eight-stage end-to-end delivery without routine Go checkpoints, while retaining quality gates and human approval before consequential actions.
- **Hybrid:** prepare autonomously, then pause at the user's decision gate.

## Contents
Root `SKILL.md`; detailed `references/`; copy-ready five-stage prompts in `prompts/five-stage-deep-research.md`; project/report templates in `templates/`; evaluation plans and scenarios in `evaluations/`.

## Quick start
1. Load [SKILL.md](SKILL.md) in a compatible agent.
2. Select Guided Research or Autonomous Execution.
3. Use the five-stage prompts for staged evidence-led investigations.
4. Maintain [templates/project-state.md](templates/project-state.md) for long-running projects.

The repository root is the skill directory. Install/expose it through the mechanism supported by your agent client; paths and resource-loading behaviour vary.

## Status
**Foundation / v0.1.0.** The methodology is drafted. Empirical validation remains outstanding; evaluation documents are a test plan, not evidence of demonstrated gains.

## Limitations
Different sessions may share model blind spots; self-critique is not independent verification; tools only validate their inputs and scope; simulation is not physical testing; a concept is not certification; autonomy is not blanket authority for irreversible or external actions.

## License
No open-source license has been selected. Treat this repository as all rights reserved until one is added.
