# Tool Installation, Provisioning, and Approval

## Purpose and boundary

AREP agents should use the capabilities that best serve the task, but must distinguish discovering a capability, installing software, registering an integration, receiving permission, and verifying an outcome. These are separate events.

This reference governs the acquisition or activation of software and external capabilities used by any AREP workstream, including MPI. It is not an installation script, product catalogue, package allowlist, security guarantee, or grant of authority. The host environment supplies package managers, network access, tools, authentication, permission controls, and any approval interface. A compatible agent may use those host capabilities to provision software when permitted and authorised; the skill itself does not install software or bypass host controls.

A candidate may be a library/package, command-line executable, desktop application, plugin/extension, MCP server, agent integration, model/runtime, model weights or other data asset, remote API, or hosted service.

## 1. Provisioning decision sequence

For each capability gap:

1. **Define the need.** State the operation required, intended output, acceptance criteria, consequence of error, and why the capability matters.
2. **Inspect what already exists.** Check the actual host tool catalogue, connected integrations, local environment, installed executables/libraries, and permissions that are exposed. Do not assume a tool exists because it is common or mentioned in a skill.
3. **Try the least-change route.** Prefer, in order where suitable: native model capability; an already-exposed host tool; an already-installed local tool; a bounded project-local dependency; a separate application or persistent integration; a hosted service. This is a decision aid, not a mandatory sequence where technical fit requires another route.
4. **Assess suitability and risk.** Confirm task fit, platform/runtime compatibility, data access, quality limits, provenance, licence/terms, security, dependencies, cost, resource use, network access, permissions, persistence, and rollback.
5. **Determine authority.** Check whether the exact action falls within explicit user/organisation pre-authorisation and host permissions. Otherwise present a specific plan and obtain required approval before installation, registration, external data transfer, or spending.
6. **Execute only the approved scope.** Use the selected version/source/environment and commands. A material change to the plan requires renewed approval.
7. **Verify and record.** Check installation identity/version, expected executable or API behaviour, relevant smoke tests, actual permissions and data flow where observable. Record limits and failures. Do not equate an install-success message with correct task performance.

Do not install a tool merely because MPI or another profile was selected. First identify the missing operation and demonstrate why an available, lower-risk capability is insufficient.

## 2. Availability and provisioning states

Keep capability state distinct from authority state.

| State | Meaning | Required treatment |
|---|---|---|
| **PRESENT** | The tool/library is installed or the capability is natively exposed. | Confirm version, accessibility, scope and readiness; do not reinstall unnecessarily. |
| **DISCOVERED** | A candidate is identified, but availability or suitability is not yet verified. | Inspect its actual documentation, source, schema, dependencies and constraints. |
| **INACCESSIBLE** | It appears installed/connected but the current agent or process cannot use it. | Check host exposure, paths, credentials and permissions; do not claim availability. |
| **ABSENT** | The capability is not available in the current environment. | Consider a proportionate alternative or a governed provisioning plan. |
| **UNKNOWN** | The host does not expose enough information to determine availability. | State the uncertainty; do not infer presence or absence. |
| **BLOCKED** | A required capability cannot be safely or permissibly obtained or used. | Explain the blocker, affected conclusion and fallback. |

Installation does not imply that the tool is registered with the agent. Registration does not imply that it has access to a resource. Access does not imply permission for every operation. Permission does not prove that the output is correct.

## 3. Approval matrix

Apply the stricter of user instructions, organisational policy, law, licence terms, and host controls.

| Action | Default authority rule |
|---|---|
| Use an already available tool within its existing authorised scope | No installation approval is needed. Still inspect tool permissions and respect action-specific approval gates. |
| Install a package into a disposable, isolated project environment | May proceed only when the user or governing workspace policy has explicitly authorised project-local dependency installation for this task and bounded the environment, source, network and resource use. Otherwise show the plan and obtain approval. |
| Add/update project dependencies, lockfiles, build configuration or package lifecycle scripts | Treat as a workspace change. Obtain approval unless the current task explicitly authorises dependency changes in that repository and environment. Preserve unrelated user changes and inspect the diff. |
| Download and run a standalone executable, native binary, desktop application, driver, browser extension or background service | Obtain explicit approval before download/installation. Approval must cover the named software, source, destination, privileges and material side effects. |
| Install software system-wide, use administrator/root privileges, modify PATH or OS security settings, or enable persistence/auto-start | Explicit approval is required. Prefer a non-privileged isolated alternative. |
| Register an MCP server, plugin or agent integration, or change an existing registration | Explicit approval is required for the named integration, configuration location, tools/resources exposed, authentication method and persistence. |
| Connect to a hosted API, SaaS, remote inference provider or external processing service | Obtain explicit approval before sending data or creating an account/connection. Explain data categories, destination, retention/processing terms when known, permissions, cost and credential handling. |
| Download substantial model weights or datasets | Obtain approval when material storage, network, compute, licence, access or cost implications exist. Check model/data terms independently of the code licence. |
| Pay for, subscribe to, purchase a licence, start metered usage or commit resources | Explicit approval is required before incurring the cost. |
| Update, replace, uninstall or delete an installed tool/configuration, or roll back a shared/system installation | Obtain approval unless the exact maintenance action was already authorised. Preserve a recovery path. |

### Bounded pre-authorisation

A user may authorise a bounded class of low-risk installations in advance—for example, project-local dependencies from specified package registries inside a disposable environment, within a stated cost/resource ceiling and without administrator rights or external data upload.

Record the exact boundary, expiry or task scope, permitted sources/packages if specified, allowed destinations, network/data restrictions, and actions excluded from the authorisation. A direct user instruction to install a named tool in a clearly scoped environment can authorise that specific installation when the planned action stays within the request; it does not authorise unrelated dependencies, elevated/system-wide changes, persistent integrations, paid services, credentials, or external data transfer. State material implementation details and obtain renewed approval when the plan exceeds or materially changes the request. Do not stretch a narrow authorisation to cover a different package source, global installation, persistent integration, paid service, credentials, or data transfer.

A general instruction to research, analyse, build, or use MPI is not by itself permission to install arbitrary software. A tool being open source or hosted on GitHub is not proof of safety or authorisation. Host permission to execute a command is not user approval to make the change; user approval cannot override a host denial.

## 4. Supply-chain, licence, and privacy review

Before provisioning software or assets, assess what is proportionate to the risk:

- **Provenance:** prefer the official project/publisher and its documented release or recognised package registry. Check project identity, maintainers, release history and whether the source is the genuine upstream. Treat search results, forks, issues and copied install commands as untrusted until verified.
- **Version and integrity:** prefer explicit versions or immutable commits for repeatability. Verify publisher signatures, checksums, attestations or registry integrity metadata where available. If none exists, record that limitation rather than implying cryptographic verification.
- **Execution behaviour:** inspect package manifests, installation hooks/lifecycle scripts, build steps, downloaded binaries, transitive dependencies and network destinations. Do not blindly execute arbitrary `curl | sh`, remote shell snippets, obfuscated installers, or scripts copied from unverified posts.
- **Security:** check known advisories and relevant permissions where practical. Prefer a virtual environment, container, VM, temporary workspace or other isolation supported by the host. Avoid administrator rights, broad filesystem access, unrestricted network access and access to unrelated secrets. Never copy credentials into prompts or logs.
- **Licence and terms:** check code, binary, model-weight, dataset, API and output terms separately. Confirm whether the intended use, modification, commercial use, redistribution, automation, hosted/service use and generated outputs are permitted. An open-source wrapper does not grant rights to a proprietary engine or model.
- **Data flow:** determine whether the tool processes locally or sends inputs, metadata, telemetry or outputs to an external endpoint. Do not upload sensitive media, source code, private records or business data without appropriate authority and disclosure.
- **Resources:** estimate storage, bandwidth, CPU/GPU/RAM, latency and usage cost. A free package may still require costly compute, large model downloads or metered endpoints.
- **Compatibility:** verify the actual operating system, architecture, runtime, driver, GPU, library and model requirements. Documentation for another platform/version is not proof of compatibility.

If a risk cannot be assessed adequately, choose a safer route, isolate the work, ask for specialist review, or mark the capability BLOCKED. Do not equate a green scanner result, popularity, stars, download counts or a successful install with safety.

## 5. Approval plan

Before a gated installation or integration change, present a compact plan containing:

1. **Purpose and capability gap:** what task operation is missing and why native/already available alternatives are insufficient.
2. **Exact candidate:** product/package/server, publisher, version or immutable revision, official source and available integrity evidence.
3. **Provisioning class:** package, executable, application, model/data asset, MCP/plugin, or hosted service.
4. **Environment and changes:** install command, destination, files/configuration affected, dependencies, privilege level, persistence and rollback.
5. **Security and privacy:** install scripts, network endpoints, data sent/retained, permissions, credential handling, isolation and known limitations.
6. **Licence and cost:** applicable software/model/data/service terms, expected storage/compute and monetary cost.
7. **Verification:** version/readiness check, safe smoke test, expected result and criteria for removing or rejecting the installation.
8. **Approval boundary:** exact actions approved, actions excluded, approving authority and timestamp/reference where the host records it.

Do not bury a consequential installation inside a general task update. Request approval for the specific plan. If the plan changes materially—for example, a new publisher, broader permissions, a different destination, elevated privileges, external data transfer or additional cost—pause and obtain renewed approval.

## 6. Execution, verification, and rollback

After approval:

- Use the exact approved source, version, destination and privilege level. Prefer lockfiles and reproducible installation commands.
- Preserve existing files, configuration and user changes. Use a new virtual environment or isolated location where possible.
- Do not expose unrelated credentials, private files or production resources to an installer or newly registered server.
- Record actual actions, deviations, warnings, network activity and installation outcome to the extent observable.
- Verify the installed binary/package version and location; check that the intended agent process can reach it; inspect actual permissions and registration; run a minimal safe test on synthetic or non-sensitive material before real data.
- Validate the tool's task output independently. A successful installation, health check or tool response does not prove the tool is appropriate or the inference correct.
- If installation fails or differs from plan, stop dependent work, preserve logs and partial state, and reconcile what changed before retrying.
- Roll back only within authorised scope. Do not delete a shared/system installation or undo unrelated dependencies without approval. Retain evidence needed for recovery.

## 7. Recordkeeping

For material provisioning, update the task tool inventory with: need; capability state before/after; candidate and publisher; exact version/revision; source and integrity evidence; licence/terms; install class and destination; dependencies and privileges; data/network exposure; approval state and boundary; commands/actions actually performed; verification; rollback/recovery state; residual risk.

Keep separate statuses for **DISCOVERED**, **APPROVED**, **INSTALLED**, **REGISTERED**, **AUTHORISED**, and **VERIFIED**. Use only the statuses supported by evidence. An approval is not proof that the action succeeded; a registration is not proof that access is scoped; and a smoke test is not a complete correctness evaluation.

## 8. MPI-specific application

For MPI, identify the required operation before looking for software. Examples include frame extraction, image registration, feature matching, OCR, segmentation, tracking, pose estimation, waveform analysis, audio/video synchronisation, point-cloud processing, geometric reconstruction, optimisation and simulation.

Illustrative software families include image-processing libraries, OCR engines, media decoders, pose/landmark frameworks, audio-analysis libraries and 3D geometry packages. Examples sometimes used for these roles include OpenCV, scikit-image, Tesseract, FFmpeg, MediaPipe, librosa and Open3D. These examples are not a whitelist, endorsement, dependency set or guarantee of availability. Each has distinct platform, version, runtime, licensing and dependency requirements; consult the official project documentation for the selected release.

Prefer native multimodal capability or already available tools when adequate. Install the smallest suitable set of tools only when a material gap remains, and follow this approval policy. Keep specialist results as evidence to verify—not as unquestionable ground truth. For the MPI task map and method-selection process, see [the MPI profile](multimodal-perception-and-inference.md).

