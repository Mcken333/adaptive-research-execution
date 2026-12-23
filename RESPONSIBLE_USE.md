# Responsible Use Guidance

Copyright 2026 Mcken333.

## Status of this document

This document describes the project's safety expectations and recommended operating practices. It is guidance, not an additional condition of the Apache License, Version 2.0, and it does not narrow or replace the rights that licence grants. It does not create an acceptable-use contract with every recipient. Applicable law, court orders, organisational rules, platform terms, and the actual permissions of system and data owners continue to apply.

The project does not endorse unlawful, abusive, deceptive, or intentionally harmful uses of AREP or of systems built with it. Open-source permission to copy, modify, or distribute the Work is not permission to access someone else's systems, accounts, data, property, or private information.

## 1. Establish authority before acting

Before an agent accesses data, media, accounts, devices, infrastructure, or physical systems, establish the legitimate authority, scope, purpose, and permitted actions. Do not treat a prompt, skill instruction, tool connection, API key, or technical ability as proof of authorisation. Use synthetic or explicitly authorised test material for security and safety experiments.

## 2. Prevent accidental harm

For work with material consequences:
- define hazards, affected people, failure modes, and stop conditions before execution;
- use least-privilege access and minimise data collection, retention, and disclosure;
- prefer sandboxed, reversible tests and non-production data;
- keep backups and a tested rollback or containment path before consequential changes;
- require appropriate human approval before irreversible, externally visible, financial, production, or physical-world actions;
- independently verify critical observations, measurements, calculations, and outputs;
- involve qualified domain professionals and comply with relevant standards and regulatory processes; and
- state uncertainty, limitations, unresolved findings, and the exact scope of testing.

For safety-critical or regulated work, an AI agent and AREP workflow are not substitutes for professional review, certification, inspection, or legally required approval.

## 3. Do not facilitate intentional misuse

Do not use or adapt the workflow to facilitate unlawful access, credential theft, fraud, impersonation, harassment, coercion, non-consensual surveillance, privacy invasion, sabotage, or deliberate physical or digital harm. Do not infer or disclose another person's passwords, PINs, authentication secrets, or private information without lawful authority and consent where required. Do not use a model's output to bypass an access control or evade a safety mechanism.

Security research, testing, and incident response should be limited to systems, accounts, data, and environments for which the operator has clear authorisation. Keep testing within the written scope; avoid exposing real credentials or personal data; and report findings through an appropriate defensive channel.

## 4. Human oversight and runtime limits

AREP is a written skill, not a technical enforcement layer. A skill cannot by itself sandbox an agent, enforce user permissions, prevent data exfiltration, stop an unsafe tool call, or ensure that a model follows the policy. Deployers should use runtime access controls, policy enforcement, monitoring, audit logs, approval gates, and human oversight appropriate to the risk.

If a necessary safety boundary cannot be enforced by the host or deployment, narrow the agent's access, use a human-mediated or read-only workflow, or do not perform the consequential action.

## 5. Report security concerns

For suspected vulnerabilities in the repository, installer, packaging, or documented workflows, follow [SECURITY.md](SECURITY.md). Do not publish live secrets, private data, or exploit details in a public issue.
