# Escalation and Human Approval

## Escalation triggers
Escalate when repeated attempts make no progress; critical evidence is unavailable; authoritative sources materially conflict; missing information could reverse the recommendation; consequential calculations cannot be checked; task exceeds available model/tool/domain capability; qualified legal, medical, financial, safety, security, engineering, or regulatory judgement is required; a test environment is unavailable; critical red-team findings remain open; or the next step needs user authority.

## Narrow escalation options
1. Retrieve authoritative evidence.
2. Use a calculator, script, database, test runner, simulator, or formal tool.
3. Ask a specialist model/reviewer to examine one bounded question.
4. Consult a qualified domain expert.
5. Ask the user to resolve a material requirement or authority question.
6. Mark BLOCKED if responsible progress is not possible.

Define the precise question, expected output, and acceptance criteria before delegating. More agents are not automatically better.

## Do not rely only on model self-assessment
Use external triggers: repeated failed checks, unresolved contradictions, missing evidence, unsupported claims, inability to verify, high-impact unknowns, or failure to meet acceptance criteria. A stronger model may help, but is not proof.

## Human approval gates
Require explicit approval before irreversible/destructive changes; external publication/deployment/release; sending communications or submissions; spending/purchasing/trading/committing resources; changing access/security/credentials/production controls; or decisions reserved for the user or qualified professional. Autonomous mode is not blanket permission.

## Installation, integration, and external-service approval

Tool installation is a distinct authority decision, not an automatic consequence of tool discovery or MPI applicability. Before installing packages, downloading/running executables, installing desktop/system software, changing browser extensions, registering MCP servers or agent plugins, downloading material model assets, or connecting hosted services, apply [tool installation and approval](tool-installation-and-approval.md).

A bounded user/organisation pre-authorisation may permit low-risk project-local dependency installation within its exact environment, source, network, cost, and action limits. Do not infer such permission from a general request to research, analyse, or build. Explicit approval is the default for privileged/system-wide installation, persistent integrations, external data transfer, paid/metered services, or material changes to access and security. User approval does not override host denial or missing runtime capability.

## Pause report
State task, precise blocker, why it matters, completed/verified work, unverified items, options/trade-offs, exact evidence/decision/approval needed, and safe work that can continue. Continue independent reversible low-risk work where useful; mark dependencies clearly.


## Resource exhaustion and stopping
Use [resource-and-stopping-policy.md](resource-and-stopping-policy.md). Reaching a budget/deadline means disclose what remains, rank deferred work, and deliver a scoped partial result where possible. It is not permission to omit critical safeguards or fabricate completion.

## Delegation boundaries
Use [agent-orchestration.md](agent-orchestration.md) and the detailed [adaptive multi-agent orchestration architecture](adaptive-multi-agent-orchestration.md). A specialist's or sub-coordinator's access and authority are not inherited from the coordinator. A child may create further agents only when its assignment explicitly permits sub-delegation and defines the allowed scope, permissions, and resource ceiling. Bound read/write scopes at every level; inspect outputs; require parent acceptance and root-level integration. Never delegate consequential actions without explicit authority.

## Recovery boundaries
Use [recovery-and-rollback.md](recovery-and-rollback.md). Preserve evidence and the last known good state. Get approval before destructive restoration, external rollback, data changes, or production actions. If recovery is uncertain, contain and pause rather than guessing.


## Runtime enforcement versus declared permission

A delegation contract or model instruction declares an intended boundary; it does not enforce that boundary. For material permissions, record whether the control is DECLARED, VERIFIED, ENFORCED, and/or AUDITED, and identify the actual runtime enforcement point. Never claim enforcement because an agent agreed to follow a prompt.

A child may receive only the intersection of its parent's authorised scope, its explicit delegated scope, and the capabilities granted to that child by the host. Permissions must narrow at each delegation level. If the runtime cannot enforce a boundary needed for safe execution, restrict available tools/data, prefer read-only or human-mediated work, and do not permit consequential actions that cannot be safely authorised. See [orchestration decision and runtime governance](orchestration-decision-and-runtime-governance.md).
