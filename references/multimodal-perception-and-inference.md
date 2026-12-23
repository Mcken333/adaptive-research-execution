# Optional Multimodal Perception and Inference (MPI) Profile

## Purpose

MPI is an umbrella profile for problems in which perception of non-text evidence and reasoning about that evidence materially affect the answer. It covers a broad, open-ended class of tasks involving one or more modalities or observation channels: images, video, audio, motion, gestures, spatial arrangements, sequences, sensor streams, signals, and other perceptually grounded data. A task may use only one modality; multiple modalities are not a prerequisite.

The defining feature is the **problem being solved**, not a particular file format or a fixed catalogue of examples. The scope includes, where relevant, detecting, recognising, classifying, segmenting, matching, tracking, measuring, locating, reconstructing, synchronising, comparing, interpreting change, estimating hidden states, modelling physical processes, and predicting outcomes from perceptual evidence. It also includes new task forms that share these characteristics even when they are not named in this document.

MPI is especially useful when a conclusion depends on spatial or temporal structure, relationships among observations, partial or degraded evidence, motion, event order, cross-modal association, reconstruction, or inference about something not directly observable.

MPI supplements AREP's existing research, evidence, tool-discovery, causal-reasoning, verification, and red-team controls. It is **not a ninth execution stage**, a replacement for the eight-stage lifecycle, or a claim that a workflow can create perceptual abilities the underlying model does not possess. It is an optional cross-cutting umbrella for this broad problem domain—not a closed taxonomy and not one universal algorithm.

The aim is not to make every media task complicated. The aim is to stop an agent from overlooking a material multimodal reasoning problem, while allowing it to use the simplest reliable method.

## 1. Applicability screen: required when the task raises a real possibility

During Stage 1 (Discovery), perform a brief MPI applicability screen when the answer materially depends on extracting or interpreting information from perceptual or sensor evidence, including non-text media, signals, or spatial/temporal structure. The trigger is material dependence, not the mere presence of an attachment. As a practical heuristic, ask: if the media or signal evidence were removed and only accompanying text remained, could a material claim, measurement, reconstruction, or decision change? If yes or uncertain, screen. This is a recognition aid, not a complete list; consider other perceptual or evidence-inference problem forms that are materially similar:

- Images, video, audio, or other non-text media are central to a material claim or decision.
- The answer depends on motion, sequence, timing, gestures, changing positions, event order, or relationships across frames/observations.
- Evidence must be matched, assembled, tracked, spatially reconstructed, synchronised, or compared across media.
- The task infers an unobserved object, event, physical state, intention, or cause from observable media.
- Different modalities may corroborate or conflict with one another.

A static image caption, straightforward visual question, or routine media summary does not automatically require the full profile. An attachment alone does not mandate MPI-APPLY. Use MPI-LIGHT or ordinary AREP evidence discipline where direct native inspection and a proportionate check are sufficient.

Record one disposition for a material MPI screen:

| Disposition | Meaning |
|---|---|
| **MPI-APPLY** | Multimodal, spatiotemporal, reconstruction, or hidden-state analysis is material; use the relevant parts of this profile. |
| **MPI-LIGHT** | Media is relevant, but direct native perception and a proportionate check are sufficient; the full workflow would add little value. |
| **MPI-NOT-APPLICABLE** | Media/temporal evidence is incidental or not material to the objective. State why. |
| **MPI-BLOCKED** | Necessary media, modality access, permissions, resolution, context, or capability is unavailable. State what is blocked and its effect. |

This screen is a quality obligation when the trigger conditions are present; full MPI application remains optional and proportionate. Do not silently omit a relevant screen. Revisit it in Stage 2 when choosing methods/tools, Stage 3 when inspecting evidence, and Stages 5–6 when synthesising or challenging conclusions. If a new input changes the task, repeat the screen.

A disposition is a record of the agent's assessment, not runtime enforcement. The host may not be able to force an agent to follow a skill. The prompt pack and lifecycle reference repeat this screen so that the profile is less likely to be overlooked.

## 2. Capability-first, tool-optional execution

**Separate tools are not a prerequisite.** An agent may proceed without external tools when its native multimodal input capability can inspect the supplied evidence, the task is within that capability, and the result can be supported and checked to a level proportionate to the consequence.

- Do not call a tool merely because MPI exists.
- Use native image/audio/video perception when the runtime actually exposes it and the input is accessible. State relevant limits, such as low resolution, sparse frames, missing audio, uncertain timestamps, or context-window restrictions.
- Use specialist tools only when they add material value: for example, frame extraction, tracking, OCR, image-feature matching, fragment assembly, waveform analysis, audio/video synchronisation, geometric measurement, motion estimation, optimisation, or simulation.
- Inspect tool descriptions, schemas, permissions, and limits before use. A named capability in this reference is an example, not a claim that the host provides it.
- If tools are unavailable, continue with an adequate native method or other safe approach. Mark the task PARTIALLY PASSED or BLOCKED only when the missing capability materially prevents a defensible result; do not treat the mere absence of a specialist tool as a blocker.
- If the media itself is inaccessible to the model, do not pretend to have perceived it. Request an accessible representation or state the limitation.
- Keep tool calls proportionate. A specialist result is evidence to inspect, not unquestionable ground truth.

Tool-free execution is appropriate when the model can directly inspect the material and the requested result does not require precision, scale, repeatability, or independent measurement beyond its available capabilities. Do not infer adequacy from fluent description or model confidence: assess whether the input is accessible, the operation is within demonstrated capability, the required precision is achievable, and the result can be checked. For high-consequence measurements or claims, native perception alone may be insufficient even when it produces a plausible answer.

### 2.1 Capability selection and tool provisioning

Identify the operation required before selecting a product or package. Examples include decoding/extracting frames, image registration, feature matching, OCR, segmentation, object/pose tracking, waveform analysis, audiovisual synchronisation, point-cloud processing, geometric reconstruction, optimisation, or simulation.

Use this decision sequence:
1. Test the model's native multimodal capability against the actual input and required output; state material limitations.
2. Inspect the host's exposed tools and the local environment for capabilities already present. A locally installed executable that the agent cannot access is not an available capability.
3. Select the smallest existing tool set that materially improves access, measurement, precision, scale, repeatability, or independent verification.
4. If a material capability gap remains, consider a project-local package, standalone executable/application, model/data asset, MCP integration, or hosted service. Do not assume these are interchangeable or equally safe to install.
5. Apply [tool installation and approval](tool-installation-and-approval.md) before provisioning. Check exact source/version, platform, dependencies, licence, integrity evidence, privileges, network/data flow, cost, persistence and rollback. Do not install a broad stack just because the task falls under MPI.
6. After any authorised installation, verify the actual version, path, agent access and permissions; perform a safe smoke test with synthetic or non-sensitive material; then independently validate task output.

Illustrative tool families—not a required stack or endorsement—include [OpenCV](https://github.com/opencv/opencv) or [scikit-image](https://github.com/scikit-image/scikit-image) for image processing; [Tesseract](https://github.com/tesseract-ocr/tesseract) for OCR; [FFmpeg](https://ffmpeg.org/download.html) for media decoding/frame extraction; [MediaPipe](https://github.com/google-ai-edge/mediapipe) for pose/landmark pipelines; [librosa](https://librosa.org/doc/latest/index.html) for audio analysis; and [Open3D](https://github.com/isl-org/Open3D) for 3D geometry/point-cloud workflows. Their packaging differs: some are libraries/packages, others are standalone executables or require native dependencies and model assets. Platform support, APIs, build options, licensing and installation steps vary by release. Consult the official project documentation and licence for the selected version rather than copying an unpinned command from a tutorial. These examples do not imply that a tool is installed, exposed by the host, compatible with the current machine, or capable of solving a particular task.

## 3. Select and compose methods for the problem

Do not treat MPI as a fixed pipeline. First identify the actual task and intended output. Then select, adapt, and combine only the methods needed to solve and verify it. A task may span several problem families, and one family may require several methods. Add a method or analytical dimension when the task demands it, even when that method or task form is not listed here. Do not mechanically perform every step; do not omit a material step merely because it is absent from the examples below.

### 3.1 Define the inference target

State:
- The exact question or target variable.
- What is directly observable and what is hidden or inferred.
- The relevant spatial/temporal scale and intended decision.
- Competing explanations or candidate states where they are meaningful.
- What evidence would distinguish them, and what would make the problem underdetermined.

### 3.2 Inspect the evidence and its provenance

Inventory the original media and any derivatives. Record source, acquisition context, known edits/conversions, available metadata, duration, frame rate, sampling, resolution, audio channels, timestamps, and missing segments only when those details are available and relevant.

Preserve the original where feasible. Distinguish source media from screenshots, crops, extracted frames, enhanced images, transcodes, generated reconstructions, and analyst annotations. Do not invent metadata or imply continuous coverage from sparse samples.

### 3.3 Segment and observe before inferring

Choose useful observation units: image regions, frames, temporal windows, audio intervals, sensor windows, fragments, or tracked objects. Maintain order and timestamps where known.

Create an observation record that separates:
- **Observed:** directly visible/audible features or measured values.
- **Measured:** values produced by a stated measurement method, with units and error/precision where defensible.
- **Inferred:** interpretation of observations.
- **Assumed:** conditions not established by the media.
- **Generated/reconstructed:** content added or hypothesised to complete a representation.

Do not silently turn an inference into an observation. Do not fill gaps with generated content and present the result as original evidence.

### 3.4 Analyse space, time, and change

Where material, examine:
- Object identity and continuity across frames or fragments.
- Positions, orientation, relative distance, occlusion, and camera/viewpoint changes.
- Event order, onset/offset, pauses, transitions, and interactions.
- Motion/trajectory and changes in state.
- Audio events and their temporal relationship to visual events.
- Spatial geometry, perspective, coordinate systems, and measurement scale.

Use calibrated geometry and quantitative motion estimates only when the media and method support them. Account for frame sampling, motion blur, compression, camera movement, occlusion, rolling shutter, perspective, sensor noise, and uncertain synchronisation as applicable. Sparse observations can miss events; interpolation is not observation.

### 3.5 Align modalities without double-counting

When combining audio, video, images, text, or sensors:
- Establish whether timestamps share a clock and whether offsets or drift exist.
- State how events were aligned and the tolerance/uncertainty.
- Identify which modalities provide independent evidence and which derive from the same underlying source.
- Resolve disagreement by checking provenance, coverage, quality, and alternative explanations.
- Do not treat multiple correlated representations of the same signal as independent corroboration.

### 3.6 Infer hidden states cautiously

For inverse problems or hidden-state estimation:
1. Define the latent state and observable consequences.
2. Enumerate plausible candidate states and alternative causes.
3. Check identifiability: could multiple hidden states produce the same observed media?
4. Use physical, geometric, linguistic, or domain constraints only when justified and state their assumptions.
5. Distinguish prior expectations from information actually present in the evidence.
6. Report a range, ranked candidates, or probability distribution only when a defensible method supports it.
7. Abstain or state that the problem is underdetermined when the evidence cannot distinguish the candidates.

Physical plausibility is not proof of physical accuracy. A coherent reconstruction is not proof that every reconstructed detail was present in the source. A plausible prediction is not proof that the result was identifiable from the media.

### 3.7 Verify the result

Choose checks that fit the task:
- Independent reinspection or a second method for critical observations.
- Held-out frames, fragments, events, or sensor intervals where ground truth exists.
- Reproduction of measurements and calculations.
- Comparison with a baseline or chance-level reference where appropriate.
- Negative controls, perturbations, or modality ablations when testing a method.
- Ground-truth comparison for reconstruction, tracking, event timing, or state estimation.

For material hidden-state or predictive claims, ask whether performance exceeds a reasonable baseline and whether confidence is calibrated. Do not report a success rate from selected demonstrations alone.

## 4. Illustrative task families and method selection (non-exhaustive)

The families below are examples of common problem forms within the MPI umbrella. They are neither exhaustive nor mutually exclusive. The agent must recognise additional forms, decompose mixed tasks, and select methods based on the actual evidence and intended output—not force a task into the nearest table row.

A useful open-ended map describes a task across several dimensions. These dimensions overlap and should not be mistaken for mutually exclusive categories or a mandatory pipeline:

| Dimension | Diagnostic question | Illustrative values |
|---|---|---|
| **Evidence source** | What information is observed? | Images, video, audio, signals, sensor streams, spatial observations, derived media |
| **Operation** | What must be done to the evidence? | Detect, recognise, classify, segment, match, track, measure, align, reconstruct, compare |
| **Inference target** | What property or state is being estimated? | Identity, location, trajectory, event, geometry, hidden state, physical behaviour |
| **Required output** | What must the task produce? | Description, label, measurement, correspondence, reconstruction, estimate, forecast |
| **Verification** | What can independently check the result? | Ground truth, calibrated measurement, held-out observations, second method, controlled experiment, baseline |

Describe each task using the relevant dimensions, then decompose mixed tasks and choose methods. Do not assume that one input modality dictates one algorithm, or that every operation needs a separate package.

A useful open-ended map of recurring task families includes:

- **Perceptual extraction:** detection, recognition, classification, description, segmentation, attribute extraction, scene understanding, and quality assessment.
- **Correspondence and identity:** feature matching, instance association, cross-view correspondence, re-identification, and duplicate/variant comparison.
- **Tracking and temporal reasoning:** object/action tracking, trajectory estimation, sequence understanding, event detection, ordering, duration, transition, and change analysis.
- **Reconstruction and recovery:** fragment assembly, document/image/audio restoration, deblurring, denoising, super-resolution, missing-region analysis, and constrained completion.
- **Spatial and geometric inference:** localisation, pose/orientation estimation, measurement, depth, mapping, 3D reconstruction, camera geometry, and spatial relationships.
- **Signal and modality interpretation:** audio/acoustic analysis, speech or sound-event recognition, sensor-signal analysis, visual-audio grounding, synchronisation, and cross-modal fusion.
- **Physical and dynamic reasoning:** kinematics, motion, object interaction, deformation, forces or state changes inferred from evidence, and forward/inverse modelling.
- **Hidden-state and predictive inference:** latent-state estimation, inverse problems, anomaly detection, action/intent hypotheses, forecasting, and prediction—with identifiability and uncertainty explicitly assessed.

This map is open-ended. A capable agent should add task families, methods, or disciplines when warranted; it should not treat the examples as a whitelist. It should also avoid applying every family to every task.

MPI is a family of methods, not one universal algorithm. Identify the task before selecting a method.

| Task family | Typical methods to consider | Important limitation |
|---|---|---|
| Fragmented-document or image reconstruction | Visual feature matching, fragment-edge analysis, graph construction/optimisation, OCR as corroboration | Language completion can make an incorrect assembly appear coherent; retain visual evidence and uncertain joins. |
| Handwriting or gesture from motion | Hand/object tracking, trajectory features, temporal segmentation, sequence recognition | A video may omit contact points, strokes, or intermediate motion; do not infer unseen detail as fact. |
| Hidden physical state from video | Object tracking, geometric/physical constraints, competing-state inference, controlled prediction tests | Many hidden states may be observationally equivalent; a fair random process may remain unpredictable. |
| Audio/video event association | Timestamp alignment, event detection, acoustic/visual feature comparison | Clock drift, edits, latency, and correlated signals can create false alignment. |
| Spatial or trajectory reconstruction | Camera geometry, calibration, multi-view methods, motion estimation, uncertainty propagation | Perspective, unknown scale, camera motion, and sparse sampling limit precision. |

These examples guide method selection; they do not establish that any particular tool, model, or result is available or reliable. When a problem does not fit the table, derive an appropriate method from its observable evidence, target output, uncertainty, and verification requirements instead of rejecting it or forcing a poor fit.

## 5. Reporting and assurance

For MPI-APPLY, report proportionately:
- MPI disposition and why the profile was selected.
- Media/modalities actually accessible and examined.
- Tools used, or a statement that native capabilities were sufficient and no separate tools were needed. For material provisioning, report capability state, software/source/version, install or registration class, approval boundary, and verification result.
- Observations versus measurements, inferences, assumptions, simulation, and generated/reconstructed material.
- Temporal/spatial sampling, alignment, and material quality limits.
- Competing hidden-state explanations and identifiability assessment.
- Verification method, baseline/ground truth where available, and unresolved limitations.
- Claim-specific confidence and whether the result is a direct observation, estimate, reconstruction, or prediction.

For MPI-LIGHT, a short disposition and the key limitation may be sufficient. For MPI-BLOCKED, state the missing evidence/capability and which conclusions cannot be supported. Do not inflate the final report with a full MPI register when the task was simple.

## 6. Privacy, security, and misuse boundaries

Treat media as potentially sensitive personal data. Minimise collection, retention, sharing, and exposure. Do not use MPI to recover, guess, or disclose another person's password, PIN, passcode, authentication secret, or to bypass an access control. Do not facilitate targeted surveillance or unauthorised tracking of a person. For legitimate security assessment, use synthetic data or clearly authorised test material and report defensive exposure without revealing secrets. Follow all other AREP safety, privacy, authority, and least-privilege requirements.

## 7. Evaluation before claiming benefit

Adding a written profile does not demonstrate improved perception or inference. Do not claim MPI makes a model frontier-level, creates a missing modality capability, or improves accuracy without comparative evidence.

A pilot should compare, on the same model and controlled task set:
- The model without AREP.
- AREP with the MPI profile not invoked.
- AREP with MPI using native capabilities and no specialist tools.
- AREP with MPI plus task-appropriate specialist tools.

Hold media inputs, model version, reasoning/compute settings, context, time budget, and scoring rules constant where feasible. Use ground-truth tasks spanning reconstruction, motion/trajectory, audio-video alignment, and controlled hidden-state estimation. Include chance/baseline comparisons, held-out cases, failure analysis, calibration, abstention, robustness to occlusion/frame shuffling/modality removal, and resource cost. Avoid real passwords, PINs, or private credentials as test targets.

Treat the profile as a plausible process aid until controlled testing demonstrates incremental benefit. The repository maintains a separate proposed evaluation protocol; it is development/evaluation material, not part of the installed runtime skill.
