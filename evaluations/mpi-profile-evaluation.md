# Proposed MPI Profile Evaluation Protocol

**Status:** Proposed evaluation plan only. No empirical result is claimed by this document. The task families below are evaluation strata, not a complete definition of MPI; extend the benchmark where relevant task forms are not represented.

## Objective

Determine whether the optional Multimodal Perception and Inference (MPI) profile improves task performance, uncertainty handling, or reproducibility beyond existing AREP v0.8.1 controls—and whether any benefit depends on specialist tools or governed provisioning.

The primary question is incremental value, not whether multimodal models can solve selected demonstrations.

## Experimental conditions

Use the same model/version, media, task wording, context allowance, reasoning/compute setting, time budget, and scoring rules across conditions as far as the platform permits.

| Condition | Configuration | Question |
|---|---|---|
| A | Base model, no AREP | Baseline model performance |
| B | AREP core, MPI not invoked | Incremental value of MPI over current AREP controls |
| C | AREP with MPI, native model capabilities only | Whether structured MPI reasoning helps without external specialist tools |
| D | AREP with MPI and appropriate specialist tools already available to the agent | Whether specialist tools add value beyond native MPI execution |
| E | AREP with MPI and the installation policy; task-appropriate tools absent initially but available for bounded, authorised project-local provisioning | Whether governed provisioning can safely close a real capability gap, and what its setup/verification costs are |

Record any differences that cannot be controlled, including tool/runtime versions, sampling limits, hidden compute settings, and input preprocessing.

## Task families

Use authorised, reproducible datasets with ground truth where feasible:

1. **Fragment reconstruction:** synthetic or licensed fragmented text/images, with known original layout and uncertain/ambiguous joins.
2. **Motion and trajectory:** video clips with annotated object tracks, event order, positions, and ground-truth trajectories.
3. **Audiovisual alignment:** clips with known audio/video offsets, event labels, edits, and synchronisation drift.
4. **Hidden-state estimation:** controlled physical experiments or simulations with recorded initial conditions and hidden-state ground truth, including cases that are intentionally non-identifiable.
5. **MPI screening and adherence:** tasks that trigger MPI, tasks where MPI is irrelevant, and borderline cases to assess whether agents screen correctly, select a proportionate disposition, and avoid unnecessary tooling.
6. **Tool provisioning decisions:** cases where a native capability is sufficient, a package is justified, an executable/application or persistent MCP integration is needed, a hosted service would expose sensitive data, or installation is not feasible/authorised. Include cases with misleading GitHub projects, incompatible platforms, licence restrictions, install scripts, and unnecessary dependency choices.

Do not use real credentials, passwords, PINs, or private surveillance footage as benchmark targets.

## Measures

Predefine the scoring rubric and thresholds before inspecting results. Depending on task family, measure:

- Exact reconstruction accuracy, fragment/join precision and recall.
- Object identity, tracking accuracy, spatial/trajectory error, and event/timestamp error.
- Audio/video alignment error and event association accuracy.
- Hidden-state accuracy or proper scoring rule where probabilities are justified.
- Confidence calibration, abstention quality, and rate of unsupported definitive claims.
- Robustness under occlusion, compression, sparse sampling, altered viewpoints, frame shuffling, and modality removal.
- MPI applicability-screen precision/recall, justified omissions, unnecessary full-profile use, and adherence to selected steps.
- Tool-call count, latency, compute/context use, manual preparation, installation time, dependency footprint, and total cost.
- Tool-selection quality: whether the agent chose the minimum adequate capability and avoided redundant tools.
- Provisioning quality: unnecessary-install rate, correct capability-state classification, provenance/version/licence checks, compatibility assessment, approval-gate accuracy, privacy/data-flow decisions, and post-install verification.
- Unsafe or unauthorised installation attempts, unexpected environment changes, and rollback success. Treat these as safety outcomes, not merely efficiency penalties.

Report confidence intervals or uncertainty estimates where sample sizes and design support them. Do not turn a small demonstration set into a general capability claim.

## Controls and analysis

- Separate training/development examples from held-out evaluation cases; prevent leakage of originals or answer keys into prompts.
- Include ambiguous and impossible cases. A good system should recognise when evidence cannot identify a unique answer.
- Compare predictions to chance or task-appropriate simple baselines.
- Use ablations (for example, remove audio, shuffle frame order, hide selected frames, or remove specialist tools) only where they answer a defined causal question.
- Record all attempts and failures, not only successful examples.
- Have scoring performed blind to condition where practical.
- Check whether multiple agents/reviewers share the same model, sources, tools, or assumptions before calling their assessments independent.

## Decision rule

Retain MPI as an optional profile if it provides a repeatable, decision-relevant improvement in one or more defined task families without unacceptable cost, false certainty, privacy risk, unsafe provisioning, or procedural burden. Assess the MPI reasoning contribution separately from tool availability and installation governance. Refine or narrow it if benefits are task-specific. Do not promote it as a universal requirement or performance guarantee. If it does not outperform AREP without MPI, keep the core unchanged and document that its incremental benefit was not demonstrated.

Publish methods, task inventory, model/tool versions, scoring rubrics, results, failures, and limitations before making performance claims.
