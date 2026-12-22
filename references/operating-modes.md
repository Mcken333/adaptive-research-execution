# Operating Modes

AREP uses one quality system with distinct interaction patterns.

## Guided Research
Use for learning, open-ended investigation, competing explanations, or decisions where the user wants control. Run the five-stage prompts. Complete one stage, show findings/citations/confidence/gaps/contradictions and a gate report, then stop for explicit **Go**. Revisions stay within the current stage; reassess the gate afterward.

### Stage 2 batch sizing
Default to up to three related investigations per batch when they can be investigated coherently. Use one at a time when they are tightly dependent, unusually technical/evidence-heavy, or the user requests it. Report completed and remaining investigations, then wait for Go. Go authorises the next batch/stage only, never a separately controlled external action.

## Autonomous Execution
Use when the user requests a design, build, implementation, system, plan, or finished artifact. Progress through eight stages without routine Go checkpoints. Maintain evidence, coverage, red-team, correction, and verification gates. Return to earlier stages when findings invalidate them. Pause for material ambiguity, missing authority, consequential external actions, irreversible changes, or specialist/high-consequence judgement. Deliver the artifact where tools permit; do not substitute a plan for execution without disclosure.

Autonomy controls workflow progression; it is not unrestricted authority.

## Hybrid
Prepare research, options, and a recommendation autonomously. Pause at the particular decision the user should control. State options, trade-offs, implications, and safe work that can continue.

## Selection and switching
Follow explicit preference; otherwise research/teach → Guided, design/build/finished artifact → Autonomous, recommendation then user choice → Hybrid. When switching, record the change, preserve verified work, and identify gates that must be revisited.

## Boundaries
Autonomous mode does not authorise deleting/overwriting/migrating important data; publishing/deploying/releasing/sending; spending/purchasing/trading; changing access/security/production controls; or decisions reserved for user/professional authority.

## Depth
Scale to complexity, consequence, uncertainty, novelty, reversibility, interactions, and requested depth. State when compressing stages; never compress away approval or material verification.
