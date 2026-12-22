# AREP — Adaptive Research and Execution Protocol

A model-agnostic Agent Skill for rigorous research, multidisciplinary reasoning, product/system design, software and business-system development, implementation, red-team review, recovery, and verified delivery.

## One integrated system

AREP combines:
- An **eight-stage execution lifecycle** governing the complete task.
- A **five-stage deep-research cycle** embedded at discovery, investigation, synthesis, red-team, and final delivery.
- **Tool intelligence** to discover and use capabilities actually exposed by the host.
- **Resource control** to allocate depth, manage context/cost, and stop responsibly.
- **Adaptive multi-agent orchestration** across single-agent, flat, sequential, hierarchical, and hybrid teams, with explicit nested delegation contracts and aggregate resource controls.
- **Requirements traceability and change control**.
- Separate **verification** (did we build it right?) and **validation** (did we build the right thing?).
- **Recovery and rollback** for safe iterative building.
- **Capability-adaptive execution**: scaffolding where needed, no artificial ceiling on stronger agents.
- **Architectural integrity and controlled evolution**: criticism is investigated; material changes are tested against a preserved baseline.

AREP standardises quality obligations, not a fixed reasoning ceiling or rigid route through every task. Guided, Autonomous, and Hybrid modes control progression and approvals, not whether deep research occurs.

## Tool discovery

The skill inspects available native tools, MCP servers, connected apps, file/browser access, terminal/code execution, test runners, design/CAD/simulation, and specialist tools where exposed. It uses tools that materially benefit the task while respecting actual permissions and security boundaries.

A skill does not install tools, authenticate accounts, or grant permissions; the host/client supplies capabilities. See [tool discovery](references/tool-discovery-and-use.md).

## Quick start

1. Load [SKILL.md](SKILL.md) in a compatible agent.
2. State the objective and intended deliverable; specify Guided, Autonomous, or Hybrid if you have a preference.
3. AREP applies the integrated lifecycle and deep-research phases proportionately.
4. For sustained work, maintain [project state](templates/project-state.md), plus the resource, tool, traceability, delegation, and recovery templates as relevant.

The full copy-ready research prompts remain in [five-stage-deep-research.md](prompts/five-stage-deep-research.md). They are detailed prompt forms for the embedded research phases, not a competing workflow. Their Go pauses apply in Guided mode; Autonomous mode preserves the method but does not pause routinely.

## Repository structure

```text
SKILL.md
references/
  operating-modes.md
  eight-stage-methodology.md
  deep-reasoning-coverage.md
  evidence-and-confidence.md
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
prompts/
  five-stage-deep-research.md
templates/
  project-state.md
  tool-inventory.md
  requirements-register.md
  research-matrix.md
  stage-report.md
  final-delivery-report.md
  traceability-matrix.md
  delegation-contract.md
  orchestration-state.md
  resource-budget.md
  recovery-log.md
examples/
  integrated-build-walkthrough.md
  delegation-contract.example.json
schemas/
  delegation-contract.schema.json
scripts/
  validate_arep.py
evaluations/
  evaluation-framework.md
  test-scenarios.md
  quality-scorecard.md
.github/workflows/
  validate-arep.yml
```

## Quality dimensions

1. **Reasoning quality:** are claims and decisions defensible?
2. **Coverage quality:** were material dimensions and alternatives examined?
3. **Outcome quality:** does the result solve the real problem and meet acceptance criteria?

A polished output may fail any of these.

## Validation and current status

**AREP v0.6.0 — Orchestration Decision and Runtime Governance.** This revision adds a single-agent counterfactual before delegation, separates topology into control/dependency/concurrency/communication/authority dimensions, distinguishes declared/verified/enforced/audited permission controls and planned/observed/enforced resource limits, and specifies durable orchestration state, safe retries, idempotency/reconciliation, and authorised coordinator handover. It adds a JSON Schema delegation contract and illustrative instance, alongside v0.5's adaptive multi-agent architecture.

CI checks Agent Skills format, repository structure/local Markdown links, and validates the example delegation contract against its Draft 2020-12 JSON Schema using a pinned `jsonschema` validator. The Agent Skills reference CLI validates the portable skill format, not the quality of work produced by the skill.

AREP remains an Agent Skill and policy/contract specification, not a standalone orchestration runtime. Agent launching, identity, permission enforcement, budget enforcement, durable state, cancellation, idempotency, and auditability depend on host/runtime capabilities. The skill requires these to be inspected and accurately reported; it cannot create them.

Empirical validation of AREP's effect on model performance and multi-agent orchestration remains outstanding. The evaluation framework defines proposed comparisons; it is not evidence that AREP has already improved outcomes.

## Limitations

- Structured workflow cannot create underlying intelligence or guarantee frontier-equivalent performance; it is designed not to impose an artificial ceiling on capabilities an agent actually has.
- Separate sessions and agents may share model, source, method, or assumption blind spots; agent count is not independence.
- Nested orchestration depends on host/runtime support and is not granted by the skill itself.
- A delegation contract declares scope; it does not by itself enforce authorization or budgets.
- Resource telemetry, cancellation, fencing, durable state, idempotency and audit support vary by host; unknown capabilities must not be represented as guarantees.
- Self-critique is not independent verification.
- Tools only validate within their actual scope, inputs, assumptions, and environment.
- Simulation is not physical testing; a concept is not manufacturing validation or certification.
- Autonomous progression is not blanket permission for irreversible or external actions.

## License

No open-source license has been selected. Treat the repository as all rights reserved until a license is added.


<!-- AREP v0.7 research assurance work in progress. -->
