# AREP — Adaptive Research and Execution Protocol

A model-agnostic Agent Skill for rigorous research, multidisciplinary reasoning, product/system design, software and business-system development, implementation, independent review, recovery, and verified delivery.

## One integrated system

AREP combines:
- An **eight-stage execution lifecycle** and an embedded **five-stage deep-research cycle**.
- **Research assurance and search provenance** proportionate to the claim and intended use.
- **Causal reasoning discipline**, separating association, plausible mechanism, and effects identified under assumptions.
- **Independent review** through blind framing, adversarial conclusion review, and distinct-method verification.
- **Investigation closure/evidence sufficiency** with explicit dispositions for completed, partial, blocked, deferred, superseded, cancelled, and not-applicable questions.
- **Tool intelligence and installation governance** using progressive discovery, capability-first selection, supply-chain review, explicit approval boundaries, and post-install verification.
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

Discover tools progressively: understand the current workstream, identify needed capabilities, inspect relevant tool descriptions/schemas and permissions, then expand discovery when a new need emerges. A skill does not install tools, authenticate accounts, or grant permissions; the host/client supplies capabilities. See [tool discovery](references/tool-discovery-and-use.md). When a tool is absent, use the [tool installation and approval policy](references/tool-installation-and-approval.md) to distinguish packages, executables, applications, persistent integrations and hosted services.

## Optional multimodal profile

When the answer materially depends on extracting or interpreting perceptual/sensor evidence, agents screen MPI applicability; an attachment alone does not require full MPI. The task is described across evidence source, operation, inference target, output and verification dimensions, with an open-ended task scope. Native or already available capabilities are preferred when adequate; specialist tools are selected only for material value. Any new package, executable, application, model asset, MCP integration or hosted service follows the [tool installation and approval policy](references/tool-installation-and-approval.md). See the [MPI profile](references/multimodal-perception-and-inference.md). A proposed comparative evaluation protocol is maintained separately in evaluations/ and is not included in the installed runtime bundle. MPI's incremental benefit has not yet been empirically established.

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

    LICENSE
    NOTICE
    DISCLAIMER.md
    RESPONSIBLE_USE.md
    SECURITY.md
    CONTRIBUTING.md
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
      tool-installation-and-approval.md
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

## Licence, safety, and responsibility

AREP is licensed under the [Apache License, Version 2.0](LICENSE). The licence permits use, modification, and redistribution subject to its terms, including preservation of required notices. The repository also includes a [NOTICE](NOTICE), [disclaimer and reliance boundaries](DISCLAIMER.md), [responsible-use guidance](RESPONSIBLE_USE.md), [security reporting policy](SECURITY.md), and [contribution guidance](CONTRIBUTING.md).

Apache 2.0 includes warranty and liability provisions in Sections 7 and 8, subject to applicable law. No open-source licence or disclaimer guarantees that a maintainer can never be sued or held responsible. Mandatory local law and the facts of a particular incident may affect whether a limitation is enforceable. The responsible-use document is safety guidance, not an additional field-of-use restriction on the Apache licence; this distinction preserves the project's open-source licensing approach.

The licence does not grant permission to access third-party systems, accounts, private data, or property, and it does not endorse unlawful or intentionally harmful conduct. AREP is not a runtime enforcement layer. Deployers remain responsible for permissions, safeguards, independent verification, qualified review, and actions taken with outputs. Read the linked notices before using or redistributing the project.

## Validation and current status

**AREP v0.10.0 — Research Assurance, Open-Ended MPI, Governed Tool Provisioning, and Safety/Reliance Boundaries.** This version refines MPI applicability and task description, connects specialist-tool selection to an explicit installation/approval policy, and distinguishes packages, executables, applications, persistent integrations and hosted services. These are process controls, not runtime enforcement or proof of improved model performance.

CI checks Agent Skills format, repository structure/local Markdown links, and validates the delegation example against its Draft 2020-12 JSON Schema. These checks do not validate AREP methodology or outcomes. The Agent Skills reference CLI is a demonstration validator; CI pins its module version rather than using a moving latest version.

AREP remains an Agent Skill and policy/contract specification, not a standalone orchestration runtime. Agent launching, identity, permission enforcement, budget enforcement, durable state, cancellation, idempotency, and auditability depend on host/runtime capabilities. The skill requires these to be inspected and accurately reported; it cannot create them.

Empirical validation of AREP's effects on model performance, research quality, causal reasoning, MPI task performance, tool-selection quality, installation-governance adherence, validation accuracy, and multi-agent orchestration remains outstanding. The evaluation framework defines proposed comparisons; it is not evidence that AREP has already improved outcomes.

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
- A written safety policy cannot technically enforce an agent's permissions or prevent all misuse; enforcement depends on the host and deployment.\n- Apache 2.0 and the accompanying notices do not override non-waivable legal duties or guarantee immunity from claims. Obtain jurisdiction-specific legal advice before commercial distribution or paid services.
