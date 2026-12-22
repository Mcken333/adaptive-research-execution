# Agent and Specialist Orchestration

## Purpose

AREP uses single-agent, flat, sequential, hierarchical, or hybrid multi-agent execution according to task fit. Frontier-capable agents may coordinate subagents; smaller or specialist agents may also coordinate bounded subteams when capable and authorised. Delegation is optional and host-dependent, not a required stage or a proxy for intelligence.

The detailed architecture, topology-selection rules, nested contracts, resource controls, independence model, security boundaries, and recovery procedure are in [adaptive-multi-agent-orchestration.md](adaptive-multi-agent-orchestration.md).

## 1. Decide whether and how to delegate

Delegate only when specialisation, parallelism, independent challenge, throughput, or bounded ownership is likely to improve quality or delivery enough to justify coordination cost.

Choose among:
- **Single agent:** one agent and its tools are sufficient or shared context is essential.
- **Flat team:** independent workstreams can run in parallel under one coordinator.
- **Sequential pipeline:** later work depends on accepted earlier outputs.
- **Hierarchical team:** a sub-coordinator can manage a bounded workstream and, if explicitly authorised, a bounded subteam.
- **Hybrid dependency graph:** a combination of parallel, sequential, and hierarchical work.

Do not assume agent creation, sub-delegation, communication, persistence, or tool access exists. Inspect the actual host capabilities first. If unavailable, continue with the best supported structure and disclose the limitation.

## 2. Assign by capability and access fit

Match assignments to demonstrated task performance, domain expertise, methods, available context, tools, permissions, reliability, cost, and required independence. Do not route by model prestige or self-confidence alone. A tool is not an agent; an agent does not automatically inherit its coordinator's tools or permissions.

## 3. Keep a clear accountability tree

Identify one root coordinator for the complete task. Each assignment has a parent/coordinator, objective, scope, inputs, outputs, acceptance criteria, evidence requirements, resources, permissions, dependencies, and handoff format.

The root coordinator retains system-level accountability. A child sub-coordinator owns review and integration of its subtree before handing work upward. A child may create further agents only when its contract explicitly permits this and defines the scope, authority, and budget.

Use [../templates/delegation-contract.md](../templates/delegation-contract.md).

## 4. Protect budgets, context, and shared resources

Track the overall task budget and allocate bounded shares to branches. Reserve capacity for integration, independent verification, recovery, and final reporting. Avoid unbounded fan-out, runaway recursive delegation, duplicated assignments, and indefinite retries.

Share minimum necessary context. Define single-writer ownership, locks, branches, worktrees, or sandbox boundaries for shared mutable resources. Do not let subagents perform external, irreversible, production, financial, or user-visible actions without the required authority and approval.

## 5. Treat independence accurately

Different agents are not necessarily independent. Record whether review comes from repeated passes, separate sessions, model/expertise diversity, method/source diversity, or independent reproduction/external review. Do not average conflicting conclusions or choose the most confident agent. Resolve material disputes with discriminating evidence, alternate methods, reproduction, or qualified review.

## 6. Review, integrate, and recover

Use assignment states: PLANNED → ASSIGNED → IN PROGRESS → SUBMITTED → REVIEWED → ACCEPTED or REJECTED. Also track BLOCKED, FAILED, TIMED OUT, CANCELLED, or REASSIGNED where relevant.

A submitted result is not accepted until its parent checks the contract, evidence, artifacts, interface compatibility, risks, and limitations. Preserve partial work and provenance. Diagnose failures before bounded retries or reassignment; prevent duplicate side effects. Re-test integrated work.

## 7. Apply the minimal effective orchestration rule

Use the smallest structure likely to meet the task's quality requirements. De-escalate when remaining delegation adds less value than it costs. Agent count, parallelism, or hierarchy depth is never itself a quality metric.

For substantial orchestration, report topology, roles, hierarchy, accepted/partial/failed branches, agent-selection rationale, independence level, observable resource use, conflicts, retries, integration checks, approvals, and unresolved dependencies.
