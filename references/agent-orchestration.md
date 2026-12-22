# Agent and Specialist Orchestration

## Purpose

Use multiple agents only when bounded specialisation, parallelism, or a genuinely different review method is likely to improve results enough to justify coordination cost. One primary agent is the default.

More agents do not automatically mean more intelligence, independence, or correctness.

## 1. When to delegate

Delegate when:
- Workstreams are separable and can progress in parallel.
- A specialist capability or domain perspective is useful.
- An independent review could expose correlated errors.
- A bounded task can be specified and evaluated clearly.

Do not delegate when:
- The task is small or tightly coupled.
- Context transfer would cost more than the work.
- Multiple agents would edit the same files/resources concurrently.
- The host does not expose agent/subagent capabilities.
- The task requires authority or access the subagent does not have.

## 2. Coordinator responsibilities

The primary agent remains accountable for the whole result. It must:
- Own the objective, requirements, architecture, priorities, and acceptance criteria.
- Divide work into bounded assignments.
- Provide only necessary context and approved artifacts.
- Set dependencies, deadlines/budget, and permitted actions.
- Track assignments and status.
- Integrate outputs and resolve conflicts.
- Independently check material claims and changes.
- Ensure one coherent project state and decision log.

Delegation does not transfer final accountability.

## 3. Delegation contract

Every assignment should specify:
1. **ID and role:** unique work item and expected expertise.
2. **Objective:** exact question or deliverable.
3. **Context:** relevant facts, requirements, decisions, evidence, and links.
4. **Scope:** included and excluded work.
5. **Inputs:** files, data, interfaces, versions, or sources.
6. **Constraints:** security, privacy, budget, time, style, and technical boundaries.
7. **Permissions:** read-only or explicitly authorised write scope.
8. **Deliverable format:** report, patch, code, test, source matrix, calculation, or design.
9. **Acceptance criteria:** how the primary agent will assess completion.
10. **Evidence:** sources, commands, tests, calculations, assumptions, and limitations.
11. **Dependencies:** prerequisite work and integration points.
12. **Handoff:** changed files/resources, commit/branch or artifact references, unresolved questions.

Use [../templates/delegation-contract.md](../templates/delegation-contract.md).

## 4. Parallelism and shared resources

- Parallelise independent research or isolated components.
- Keep shared files, branches, databases, accounts, and deployment resources under a single-writer or explicit locking policy.
- Avoid concurrent edits to the same file unless the environment supports safe branch/worktree isolation.
- Define interfaces before parallel implementation.
- Use branches, isolated worktrees, copies, or sandboxing where appropriate.
- Merge/integrate only after reviewing diffs and running relevant tests.
- Do not let subagents commit, push, deploy, delete, or change external state without the required authority.

## 5. Independence and disagreement

Treat agent reports as hypotheses or work products, not facts. Different sessions of the same model may share training, sources, assumptions, and blind spots.

For disagreement:
1. State the precise point of disagreement.
2. Compare evidence, methods, assumptions, and task scope.
3. Identify whether the disagreement is factual, methodological, architectural, or preferential.
4. Seek discriminating evidence or an independent calculation.
5. Record the resolution and residual uncertainty.
6. Escalate unresolved high-impact disputes.

Never average conflicting answers or choose the most confident agent by default.

## 6. Output integration and acceptance

The coordinator must:
- Check deliverables against assignment contracts.
- Inspect code changes and actual artifacts.
- Reproduce or review tests and calculations where practical.
- Check cross-workstream consistency and interfaces.
- Attribute claims to evidence.
- Reject incomplete or out-of-scope work.
- Update requirements traceability and project state.

## 7. Agent lifecycle

Use clear states: PLANNED → ASSIGNED → IN PROGRESS → SUBMITTED → REVIEWED → ACCEPTED or REJECTED. A submitted result is not accepted until the coordinator reviews it. Record retries and reasons.

## 8. Minimal delegation rule

Use the fewest agents needed. If one agent can complete a task reliably with available tools, do not create a multi-agent structure just to appear sophisticated.
