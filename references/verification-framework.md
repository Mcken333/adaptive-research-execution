# Verification Framework

Verification tests a defined claim/requirement using a method suited to that claim. It is not a final glance or generic self-critique.

## Methods
Choose proportionately:
1. Specification, contract, invariant, acceptance criteria.
2. Primary-source confirmation and triangulation.
3. Independent calculation, dimensional/sanity checks, sensitivity analysis.
4. Unit/integration/regression/end-to-end tests; lint/type/static analysis; reproducible builds.
5. Simulation, formal methods, property-based tests, threat/stress tests.
6. Independent reviewer using distinct evidence or methods.
7. Empirical experiments, field/usability trials, benchmarks, physical tests.
8. Professional inspection, audit, certification, or regulatory approval where required.

These are methods, not a universal ladder. Match method to claim and consequence.

## Define checks early
For each requirement specify claim, pass/fail criteria, method, data/environment/tools/expertise, limitations, retained evidence, and approver. Identify when a check must be independent of the method that produced the result.

## Independence
Prefer a different path from generation: separate calculation, actual execution, authoritative spec, distinct reviewer, blind evaluation, or empirical/physical evidence. State what inputs and methods were shared. A second same-model session can help surface issues but is not automatically independent.

For a consequential or contestable causal claim, verification should check the causal design and identification assumptions, not only code/calculations. For research findings, inspect material cited source passages and search limitations. Use [the independent review protocol](independent-review-protocol.md).

## Domain examples
**Software:** syntax/lint/type, unit/integration/e2e/regression, security, dependencies/licences, performance/load, backup/restore, recovery. Report commands, environment, counts, failures, skips, and scope. Never claim an unrun check.

**Engineering/physical:** distinguish concept, preliminary analysis, detailed design, simulation, prototype, lifecycle/environmental tests, manufacturing validation, compliance/certification, and field performance. CAD is not manufacturability proof; simulation is not physical testing.

**Research:** source applicability, publication/event/data/retrieval dates, source-selection trail, claim support, contrary evidence, methods, limitations, calculations, and overgeneralisation.

**Business/operations:** measurable outcomes, unit economics, process walkthroughs, capacity, pilots, user/customer evidence, exception handling, sensitivity analysis, forecast-vs-actual. Do not attribute an observed change to an intervention without an appropriate comparison or identification strategy.

## Verification report
For each criterion record ID, method, result (pass/fail/partial/not run/blocked/not applicable), evidence, scope, limitations, independence characteristics, and follow-up. A test proves only what tested cases/environment cover.
