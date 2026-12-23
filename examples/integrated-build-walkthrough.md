# Example: AREP Applied to a Product-Design Request

This is an illustrative workflow, not a claim that a real product was engineered or tested. It demonstrates how the eight-stage execution lifecycle and five-stage research method work together.

## User request
"Design a compact adjustable workshop lamp that is durable, easy to maintain, affordable to manufacture, and suitable for repeated daily use."

Assume the user wants a complete design proposal and has not requested Go checkpoints. AREP selects **Autonomous Execution**.

## Before work: discover tools
The agent inspects the actual host tool catalog. Suppose it finds:
- File/document access for maintaining the brief and design records.
- Web/browser retrieval for standards, component specifications, and materials information.
- A CAD/design tool.
- A spreadsheet or calculation environment.
- A simulation tool, with its domain and limitations documented.

It records which tools are actually available, which require authentication, and which actions are read-only versus mutating. It does not assume that CAD or simulation exists just because the example names it. If no CAD or simulation tool is exposed, it discloses the limitation and produces only the deliverables possible in that environment.

## Execution Stage 1 — Discovery (Research Phase 1)
Clarify the intended users, work environment, size/weight expectations, light output, adjustability, power source, budget target, service life, repair expectations, manufacturing context, and relevant electrical/safety requirements.

Map possible domains:
- Human factors and ergonomics.
- Mechanical design and fatigue.
- Electrical and thermal design.
- Materials and manufacturing.
- Repairability and lifecycle cost.
- Safety and applicable standards.
- Procurement and supply-chain constraints.

Identify hidden constraints such as tipping, pinch points, cable routing, heat accumulation, fastener loosening, dust exposure, replacement-part availability, and cleaning.

Deliver a requirements register and research questions. Do not invent a numerical target when the user has not supplied one; mark it as an assumption to resolve or a parameter to propose.

## Execution Stage 2 — Planning and tool orchestration
Break the work into requirements, illumination, mechanical structure, electrical/thermal, materials/manufacturing, serviceability, cost, and verification workstreams.

Build a dependency map. For example, arm geometry affects stability, reach, fatigue loads, and material choice.

Map tools to work:
- Browser/research tools for primary sources and manufacturer datasheets.
- Calculator/spreadsheet/Python for estimates and sensitivity analysis.
- CAD for editable geometry if available.
- FEA or other engineering simulation only if an appropriate tool and input data exist.
- File tools to preserve requirements, sources, decisions, and design artifacts.

Record tool limitations and required expert review. Do not invoke an irrelevant tool simply because it is available.

## Execution Stage 3 — Investigation (Research Phase 2)
Investigate material design questions:
- What load cases are appropriate for normal use and foreseeable misuse?
- What factors control tipping and stability?
- What thermal limits apply to the selected electrical and lighting components?
- Which materials and manufacturing processes fit the volume, cost, durability, and repair targets?
- What standards or local requirements apply?

Compare alternatives and examine source quality, methods, dates, scope, and assumptions. Calculate preliminary ranges only with stated assumptions. Keep sourced specifications distinct from design estimates.

If a new question could change a major design choice, add it to the investigation queue and research it before locking the design.

## Execution Stage 4 — Solution development
Develop candidate configurations and compare them against the requirements. Use the CAD tool for a model only if it is actually available and the output format is appropriate. Use calculations and simulations within their valid scope.

Keep versions and decision records. Distinguish concept drawings from detailed engineering and production documentation.

## Execution Stage 5 — Synthesis (Research Phase 3) and integration
Integrate mechanical, electrical, thermal, manufacturing, maintenance, and cost considerations.

Check interfaces:
- Does the arm geometry maintain stability throughout its adjustment range?
- Does the cable route remain safe through movement?
- Can heat dissipate in the proposed enclosure?
- Can fasteners and replaceable parts be accessed?
- Do manufacturing tolerances affect fit or stability?

Explain trade-offs and unresolved evidence. A part that works in isolation may fail as part of the assembled product.

## Execution Stage 6 — Red Team (Research Phase 4)
Use a reviewer/tool/method that is meaningfully different where available. Ask it to challenge:
- Stability under off-centre loading.
- Fatigue and wear.
- Pinch and entanglement hazards.
- Heat, electrical safety, and cable damage.
- Manufacturing tolerances and assembly sequence.
- Repairability and spare-part availability.
- Dust, spills, and likely workshop misuse.
- Missing standards, tests, or user requirements.

Run a fresh Deep Reasoning Coverage Review. Rank findings by impact and likelihood; do not claim a simulation proves physical safety.

## Execution Stage 7 — Correction
Correct design choices or reopen research where red-team findings reveal invalid assumptions. Update CAD/calculations where available, then rerun affected checks. If physical tests or certified review are unavailable, keep those items explicitly open.

## Execution Stage 8 — Final synthesis (Research Phase 5), verification, and delivery
Deliver:
- Requirements and traceability.
- Selected concept and alternatives considered.
- Drawings/model/files actually created.
- Materials/manufacturing proposal and assumptions.
- Preliminary calculations and sources.
- Verification performed and not performed.
- Risks, coverage gaps, tests and expert approvals still required.
- Cost model with assumptions, not a promised production cost.
- Completion status.

The output might be a **preliminary design package**, not a production-ready certified lamp. Its status must reflect the evidence and tests actually available.

## What this example demonstrates
The research phases are not parked beside the build. Discovery shapes requirements; investigation informs decisions; synthesis integrates domains; red teaming finds omissions; final synthesis communicates the verified state. The tool layer helps the agent retrieve, calculate, create, and test—but the availability and validity of each tool must be checked at runtime.


---

## Additional operational controls demonstrated

### Resource profile
Before deep work, classify this as **Deep** because it spans mechanical, electrical, manufacturing, and user-safety dimensions. Record known time/tool limits; do not invent hidden limits. Focus research on uncertainties that can alter geometry, stability, thermal design, materials, cost, and safety. Defer low-impact aesthetic refinements if the budget is constrained, and disclose that trade-off.

### Requirements traceability
Give requirements stable IDs (for example R-001 for stability, R-002 for adjustability, R-003 for illumination, R-004 for serviceability). Link each to evidence, design decisions, CAD/analysis artifacts, verification tests, and user/operational validation.

### Specialist delegation
If the environment exposes specialists, a coordinator may delegate a bounded materials review or thermal review. Each assignment has defined inputs, read/write permissions, output, evidence, acceptance criteria, and handoff. The coordinator reconciles conflicts and integrates only accepted work. If specialist agents are unavailable, the primary agent completes the work or records a gap.

### Verification versus validation
Verification might check dimensions, calculated stability margins, thermal limits, assembly interfaces, and specified electrical behaviour. Validation asks whether intended users can position, use, clean, maintain, and safely operate the lamp in representative workshop conditions. Passing one does not establish the other.

### Recovery
Before modifying existing CAD or source files, record a baseline and preserve the prior version. Work in a separate branch or versioned copy. If a change breaks fit or stability, stop compounding changes, preserve the failing state, return to the last known good model or make a controlled correction, and rerun affected calculations/tests. Production or destructive actions require explicit authority.

This remains an illustrative workflow, not a validated engineering design.
