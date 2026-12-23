# Operating Modes

## One method, different progression controls

Guided, Autonomous, and Hybrid are not different levels of reasoning. They are interaction modes over the same integrated AREP process. All modes retain the eight-stage execution lifecycle and the five-stage deep-research method wherever relevant.

## Guided

Use when the user wants to learn, investigate, compare explanations, or control a complex decision.

- Complete the declared stage or investigation batch.
- Present evidence, confidence, contradictions, coverage gaps, outputs, and gate status.
- Stop and wait for explicit **Go** before progressing.
- Revisions stay in the current stage unless the user redirects.
- Never treat a partial output as a passed stage.

Investigation batch size is adaptive: choose it from dependency, parallelisability, evidence volume, technical coupling, context capacity, reviewer capacity, and the need to preserve independent analysis. Do not impose an arbitrary fixed number of investigations per batch.

Go authorises only the next declared research phase/batch. It does not approve external publication, deployment, destructive changes, purchases, communications, or other separately controlled actions.

## Autonomous

Use when the user requests a design, build, implementation, system, plan, or finished deliverable and has not asked for routine checkpoints.

- Progress through the integrated lifecycle without routine Go pauses.
- Apply the five research phases inside the eight-stage lifecycle rather than skipping them.
- Research important unknowns before committing to design/build decisions.
- Report the plan and relevant tools early, but do not stop for approval at every ordinary stage.
- Keep quality gates and user-authority gates.
- Revisit earlier stages when findings invalidate prior assumptions.
- Deliver the actual artifact/implementation where tools allow; disclose when only a plan or draft could be produced.

The Go instructions inside the copy-ready five-stage prompt file are the default for Guided use. In Autonomous mode, those pauses are overridden by the selected top-level mode; preserve the research work, not the pause instruction.

## Hybrid

Use when preparation can be autonomous but a decision belongs to the user. Complete research, options, trade-offs, and recommendation; then pause at the specific decision. Explain options and safe work that can continue.

## Choosing a mode

Follow the user's explicit preference. Otherwise infer:
- Research / investigate / teach / compare explanations → Guided.
- Design / build / create / implement / finished output → Autonomous.
- Prepare recommendation then ask me to decide → Hybrid.

A research task can be Autonomous when the user explicitly asks for an end-to-end report without checkpoints. A build task can be Guided when the user explicitly wants to approve each phase.

## Mode switching

Record the switch, preserve verified work, and assess which gates need reopening. Clarify whether the user changed only the interaction mode or also the objective/scope.

## Autonomy boundaries

Autonomous mode never grants blanket permission to delete/overwrite/migrate important data, publish/deploy/release, send communications, spend/purchase/trade, change access or security settings, commit resources, or make decisions reserved for user/professional authority.

## Depth and proportionality

Scale depth to complexity, consequence, uncertainty, novelty, reversibility, cross-domain coupling, testability, and requested detail. Do not perform every checklist item mechanically on trivial tasks; do not compress away critical research, safety, approval, or verification.


## Resource profiles and stopping
At task start, use the resource policy to select Standard, Deep, or Critical depth and record known budgets. Do not invent tool quotas or token limits. Dynamic allocation and value-of-information rules apply in every mode. A hard resource limit may require a scoped partial result, but must not silently lower critical evidence or safety standards.

## Delegation
When subagents/specialists are exposed and genuinely useful, use explicit delegation contracts, single-writer rules for shared resources, and coordinator acceptance before integration. The primary agent remains accountable. See [agent-orchestration.md](agent-orchestration.md).

## Research assurance and records

Select an Exploratory, Structured, or Systematic research assurance profile according to consequence and intended use. Use proportional records with canonical ownership; Guided mode does not require every template for every task. See [research assurance](research-assurance-and-provenance.md) and [proportional records](proportional-records-and-canonical-ownership.md).

## Research assurance and records

Select an Exploratory, Structured, or Systematic research assurance profile according to consequence and intended use. Use proportional records with canonical ownership; Guided mode does not require every template for every task. See [research assurance](research-assurance-and-provenance.md) and [proportional records](proportional-records-and-canonical-ownership.md).

## Validation and recovery
All modes distinguish verification from validation and preserve a recovery path for build work. Autonomous mode must not interpret the absence of Go pauses as permission for external or destructive actions.


## Capability-adaptive execution

Guided, Autonomous, and Hybrid describe progression and approval control; none is a reasoning-depth ceiling. In every mode, adapt scaffolding and process complexity to the task and to demonstrated agent/workflow performance. A less capable workflow may need explicit decomposition and checks; a capable workflow may use more sophisticated methods or a more efficient stage order. Preserve the same task-appropriate evidence, safety, authority, verification, validation, and reporting obligations.

An agent may expand, revisit, combine, or reorder lifecycle stages when justified. In Guided mode, the user controls progression checkpoints; do not confuse permission to change the analytical method with permission to bypass a Go checkpoint. In Autonomous mode, skip routine Go pauses but retain consequential approval gates. Material deviations should be recorded with their rationale, preserved obligations, risks, validation, and authority status.

