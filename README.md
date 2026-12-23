# AREP — Adaptive Research and Execution Protocol

A model-agnostic Agent Skill for rigorous research, multidisciplinary reasoning, product/system design, software and business-system development, implementation, independent review, recovery, and verified delivery.

## One integrated system

AREP combines:
- An **eight-stage execution lifecycle** and an embedded **five-stage deep-research cycle**.
- **Research assurance and search provenance** proportionate to the claim and intended use.
- **Causal reasoning discipline**, separating association, plausible mechanism, and effects identified under assumptions.
- **Independent review** through blind framing, adversarial conclusion review, and distinct-method verification.
- **Investigation closure/evidence sufficiency** with explicit dispositions for completed, partial, blocked, deferred, superseded, cancelled, and not-applicable questions.
- **Tool intelligence** using progressive discovery of capabilities actually exposed by the host.
- **Resource control**, traceability/change control, and separate verification and validation.
- **Proportional records and canonical ownership** to preserve useful evidence without unnecessary administration.
- **Adaptive multi-agent orchestration** with explicit runtime limits and authority boundaries.
- **Recovery and rollback**, capability-adaptive execution, and controlled architecture evolution.
- An optional **Multimodal Perception and Inference (MPI) umbrella profile** for open-ended perceptual-evidence problems across one or more modalities; listed task forms are illustrative, and tools are used only when they add material value.

AREP standardises quality obligations, not a fixed reasoning ceiling or rigid route through every task. Guided, Autonomous, and Hybrid modes control progression and approvals, not whether deep research occurs.

## Research assurance

Select Exploratory, Structured, or Systematic assurance according to consequence and intended use. A systematic review requires a predefined protocol, reproducible searches, screening, appraisal, and reporting; a broad search is not enough. Use the [research assurance reference](references/research-assurance-and-provenance.md), [search log](templates/research-search-log.md), and [investigation register](templates/investigation-register.md).

For causal claims, define the counterfactual, confounders, identification assumptions, scope, and evidence design. Do not infer causation from correlation, mechanism narrative, or before/after movement alone. See [causal reasoning](references/causal-reasoning.md).

## Independent review

Choose the review form to match the assurance question: blind framing, adversarial review, and/or independent verification. State what was seen and independently examined; agent count or agreement does not establish independence. See [the independent review protocol](references/independent-review-protocol.md) and [review record](templates/independent-review-record.md).

## Tool discovery

Discover tools progressively: understand the current workstream, identify needed capabilities, inspect relevant tool descriptions/schemas and permissions, then expand discovery when a new need emerges. A skill does not install tools, authenticate accounts, or grant permissions; the host/client supplies capabilities. See [tool discovery](references/tool-discovery-and-use.md).

## Optional multimodal profile

When perceptual evidence or inference materially affects the answer—including but not limited to media, motion, timing, spatial relationships, signal interpretation, reconstruction, tracking, or hidden-state inference—agents screen MPI applicability during discovery. The problem families are open-ended and are not limited to the examples in the profile. The full MPI workflow is optional and task-proportionate: a capable model may use its native multimodal perception without external tools when that is sufficient; specialist tools are selected only when they materially improve measurement, reconstruction, alignment, or verification. See the [MPI profile](references/multimodal-perception-and-inference.md). A proposed comparative evaluation protocol is maintained separately in the repository's evaluations/ directory and is not included in the installed runtime bundle. The profile does not create perceptual capability, and its incremental benefit has not yet been empirically established.

## Proportional documentation

Use Lightweight, Standard, Deep, or Critical records, with canonical ownership for requirements, evidence, search history, investigations, traceability, review, decisions, and project state. Stage reports are historical summaries and should point to canonical records rather than duplicate them. See [proportional records](references/proportional-records-and-canonical-ownership.md).

## Quick start

1. Load [SKILL.md](SKILL.md) in a compatible agent.
2. State the objective and intended deliverable; specify Guided, Autonomous, or Hybrid if preferred.
3. AREP applies the integrated lifecycle and research/assurance activities proportionately.
4. For sustained work, keep [project state](templates/project-state.md) and add only the records warranted by the selected profile.

The full copy-ready prompts remain in [five-stage-deep-research.md](prompts/five-stage-deep-research.md). Go pauses apply in Guided mode only.

## Installation

AREP can be installed directly from a repository checkout or as a checksum-verified ZIP bundle. From the repository root, run:

    python3 install_arep.py

The default destination is ~/.agents/skills/adaptive-research-execution. Use --target to select the parent directory required by another compatible client, and --force only when intentionally updating an existing copy (the old copy is backed up). For a verified ZIP build and client-specific notes, see [docs/INSTALL.md](docs/INSTALL.md).

## Repository structure

    SKILL.md
    references/
      operating-modes.md
      eight-stage-methodology.md
      deep-reasoning-coverage.md
      evidence-and-confidence.md
      research-assurance-and-provenance.md
      causal-reasoning.md
      independent-review-protocol.md
      investigation-closure-and-evidence-sufficiency.md
      proportional-records-and-canonical-ownership.md
      verification-framework.md
      validation-framework.md
      tool-discovery-and-use.md
      resource-and-stopping-policy.md
      capability-adaptation-and-architecture-evolution.md
      adaptive-multi-agent-orchestration.md
      orchestration-decision-and-runtime-governance.md
      agent-orchestration.md
      traceability-and-change-control.md
      recovery-and-rollback.md
      red-team-and-correction.md
      escalation-and-human-approval.md
      project-continuity.md
      multimodal-perception-and-inference.md
    prompts/
      five-stage-deep-research.md
    templates/
      project-state.md
      tool-inventory.md
      requirements-register.md
      research-matrix.md
      research-search-log.md
      investigation-register.md
      independent-review-record.md
      stage-report.md
      final-delivery-report.md
      traceability-matrix.md
      delegation-contract.md
      orchestration-state.md
      resource-budget.md
      recovery-log.md
    examples/
    schemas/
    scripts/
    evaluations/
      mpi-profile-evaluation.md
    .github/workflows/

## Quality dimensions

1. **Reasoning quality:** are claims and decisions defensible?
2. **Coverage quality:** were material dimensions and alternatives examined?
3. **Outcome quality:** does the result solve the real problem and meet acceptance criteria?

A polished output may fail any of these.

## Validation and current status

**AREP v0.8.1 — Research Assurance, Epistemic Controls, and Open-Ended Optional Multimodal Inference.** This version retains the v0.8.0 assurance controls and clarifies MPI as an open-ended umbrella across perceptual-evidence problem forms, rather than a finite list of modalities or task examples. It reinforces adaptive method selection and composition. The profile is a process aid; it is not empirically proven to improve model performance.

CI checks Agent Skills format, repository structure/local Markdown links, and validates the delegation example against its Draft 2020-12 JSON Schema. These checks do not validate AREP methodology or outcomes. The Agent Skills reference CLI is a demonstration validator; CI pins its module version rather than using a moving latest version.

AREP remains an Agent Skill and policy/contract specification, not a standalone orchestration runtime. Agent launching, identity, permission enforcement, budget enforcement, durable state, cancellation, idempotency, and auditability depend on host/runtime capabilities. The skill requires these to be inspected and accurately reported; it cannot create them.

Empirical validation of AREP's effects on model performance, research quality, causal reasoning, validation accuracy, and multi-agent orchestration remains outstanding. The evaluation framework defines proposed comparisons; it is not evidence that AREP has already improved outcomes.

## Limitations

- Structured workflow cannot create underlying intelligence or guarantee frontier-equivalent performance.
- Search provenance improves transparency but does not prove search completeness or eliminate publication/indexing bias.
- Qualitative confidence labels are not calibrated probabilities absent outcome-based calibration.
- Causal conclusions remain conditional on design assumptions, methods, data, and scope.
- Separate sessions and agents may share model, source, method, or assumption blind spots; agent count is not independence.
- Nested orchestration and runtime enforcement depend on host support.
- A delegation contract declares scope; it does not by itself enforce authorization or budgets.
- Tools only validate within their actual scope, inputs, assumptions, and environment.
- Simulation is not physical testing; a concept is not manufacturing validation or certification.
- Autonomous progression is not blanket permission for irreversible or external actions.
- No open-source license has been selected. Treat the repository as all rights reserved until a license is added.
