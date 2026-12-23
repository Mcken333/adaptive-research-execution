#!/usr/bin/env python3
"""Repository-specific AREP structure, link, and delegation-schema validator.

Requires the 'jsonschema' Python package for full Draft 2020-12 validation.
This is a project consistency check, not the official Agent Skills validator.
Run: python3 scripts/validate_arep.py [skill-root]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\]\(([^)]+)\)")

EXPECTED_FILES = [
    "LICENSE",
    "NOTICE",
    "DISCLAIMER.md",
    "RESPONSIBLE_USE.md",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "SKILL.md",
    "README.md",
    "references/operating-modes.md",
    "references/eight-stage-methodology.md",
    "references/deep-reasoning-coverage.md",
    "references/evidence-and-confidence.md",
    "references/research-assurance-and-provenance.md",
    "references/causal-reasoning.md",
    "references/independent-review-protocol.md",
    "references/investigation-closure-and-evidence-sufficiency.md",
    "references/proportional-records-and-canonical-ownership.md",
    "references/verification-framework.md",
    "references/validation-framework.md",
    "references/tool-discovery-and-use.md",
    "references/tool-installation-and-approval.md",
    "references/multimodal-perception-and-inference.md",
    "references/resource-and-stopping-policy.md",
    "references/agent-orchestration.md",
    "references/orchestration-decision-and-runtime-governance.md",
    "references/adaptive-multi-agent-orchestration.md",
    "references/traceability-and-change-control.md",
    "references/recovery-and-rollback.md",
    "references/red-team-and-correction.md",
    "references/escalation-and-human-approval.md",
    "references/project-continuity.md",
    "prompts/five-stage-deep-research.md",
    "templates/project-state.md",
    "templates/tool-inventory.md",
    "templates/traceability-matrix.md",
    "templates/research-search-log.md",
    "templates/investigation-register.md",
    "templates/independent-review-record.md",
    "templates/delegation-contract.md",
    "templates/orchestration-state.md",
    "templates/resource-budget.md",
    "templates/recovery-log.md",
    "templates/final-delivery-report.md",
    "evaluations/evaluation-framework.md",
    "evaluations/test-scenarios.md",
    "evaluations/quality-scorecard.md",
    "schemas/delegation-contract.schema.json",
    "examples/delegation-contract.example.json",
]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str | None]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, "SKILL.md must begin with YAML frontmatter delimited by ---"
    try:
        end = lines.index("---", 1)
    except ValueError:
        return {}, "SKILL.md frontmatter is not closed with ---"

    fields: dict[str, str] = {}
    for line in lines[1:end]:
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip().strip('"').strip("'")
    return fields, None



def check_required_fields(instance: object, schema: dict, location: str = "$") -> list[str]:
    """Check required object keys recursively for the supplied sample.

    This is intentionally a lightweight sample-structure check, not a full
    JSON Schema implementation. Runtime consumers should validate against the
    published Draft 2020-12 schema with a conforming validator.
    """
    failures: list[str] = []
    schema_type = schema.get("type")
    if schema_type == "object" and isinstance(instance, dict):
        for key in schema.get("required", []):
            if key not in instance:
                failures.append(f"{location}: missing required field '{key}'")
        for key, child_schema in schema.get("properties", {}).items():
            if key in instance and isinstance(child_schema, dict):
                failures.extend(check_required_fields(instance[key], child_schema, f"{location}.{key}"))
    elif schema_type == "array" and isinstance(instance, list):
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for index, item in enumerate(instance):
                failures.extend(check_required_fields(item, item_schema, f"{location}[{index}]"))
    return failures

def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    errors: list[str] = []
    warnings: list[str] = []

    skill_path = root / "SKILL.md"
    if not skill_path.is_file():
        print(f"ERROR: missing {skill_path}")
        return 1

    skill_text = skill_path.read_text(encoding="utf-8")
    fields, fm_error = parse_frontmatter(skill_text)
    if fm_error:
        errors.append(fm_error)

    name = fields.get("name", "")
    description = fields.get("description", "")
    compatibility = fields.get("compatibility", "")

    if not name:
        errors.append("frontmatter is missing required name")
    elif not NAME_RE.fullmatch(name):
        errors.append(f"name '{name}' does not match lowercase hyphenated naming rules")
    elif name != root.name:
        errors.append(f"name '{name}' must match skill directory name '{root.name}'")

    if not description:
        errors.append("frontmatter is missing required description")
    elif len(description) > 1024:
        errors.append(f"description is {len(description)} characters; maximum is 1024")

    if compatibility and len(compatibility) > 500:
        errors.append(f"compatibility is {len(compatibility)} characters; maximum is 500")

    for rel in EXPECTED_FILES:
        if not (root / rel).is_file():
            errors.append(f"missing expected file: {rel}")

    required_phrases = [
        "eight-stage execution lifecycle",
        "five-stage deep-research cycle",
        "tool intelligence",
        "tool installation and approval",
        "resource control",
        "verification",
        "validation",
        "recovery and rollback",
        "Deep Reasoning Coverage Review",
        "search provenance",
        "causal reasoning",
        "independent review",
        "investigation closure",
        "proportional records",
        "PASSED",
        "PARTIALLY PASSED",
        "BLOCKED",
        "FAILED",
        "Safety, reliance, and authority boundaries",
        "DISCLAIMER.md",
        "RESPONSIBLE_USE.md",
    ]
    for phrase in required_phrases:
        if phrase.lower() not in skill_text.lower():
            errors.append(f"SKILL.md is missing required concept: {phrase}")

    prompt_file = root / "prompts/five-stage-deep-research.md"
    if prompt_file.is_file():
        prompt_text = prompt_file.read_text(encoding="utf-8")
        for phase in range(1, 6):
            if f"Research Phase {phase}" not in prompt_text:
                errors.append(f"deep-research prompt pack is missing Research Phase {phase}")


    schema_path = root / "schemas/delegation-contract.schema.json"
    example_path = root / "examples/delegation-contract.example.json"
    if schema_path.is_file() and example_path.is_file():
        try:
            schema_doc = json.loads(schema_path.read_text(encoding="utf-8"))
            example_doc = json.loads(example_path.read_text(encoding="utf-8"))
            if schema_doc.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
                errors.append("delegation schema must declare JSON Schema Draft 2020-12")
            if schema_doc.get("type") != "object" or not isinstance(schema_doc.get("required"), list):
                errors.append("delegation schema must define a root object and required fields")
            else:
                errors.extend(check_required_fields(example_doc, schema_doc, "$example"))
                try:
                    Draft202012Validator.check_schema(schema_doc)
                    Draft202012Validator(schema_doc, format_checker=FormatChecker()).validate(example_doc)
                except Exception as exc:
                    errors.append(f"delegation schema/example validation failed: {exc}")
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            errors.append(f"invalid delegation schema/example JSON: {exc}")

    # Validate local Markdown links. External URLs and pure anchors are skipped.
    for md_path in root.rglob("*.md"):
        try:
            content = md_path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errors.append(f"could not decode UTF-8 Markdown file: {md_path.relative_to(root)}")
            continue
        for raw_target in LINK_RE.findall(content):
            target = raw_target.strip().split()[0].strip("<>")
            if not target or target.startswith(("#", "https://", "http://", "mailto:", "data:")):
                continue
            target_path = target.split("#", 1)[0].split("?", 1)[0]
            if not target_path:
                continue
            resolved = (md_path.parent / target_path).resolve()
            if not resolved.exists():
                errors.append(f"broken local link in {md_path.relative_to(root)}: {target}")

    if errors:
        print("AREP validation: FAILED")
        for item in errors:
            print(f"- ERROR: {item}")
        return 1

    print("AREP validation: PASSED")
    print(f"- Skill name: {name}")
    print(f"- Description length: {len(description)} characters")
    print(f"- Compatibility length: {len(compatibility)} characters")
    print(f"- Markdown files inspected: {len(list(root.rglob('*.md')))}")
    print(f"- Expected files checked: {len(EXPECTED_FILES)}")
    print("- Local Markdown links: OK")
    print("- Delegation schema/example: Draft 2020-12 schema and example validation OK")
    print("- AREP core, MPI, and tool-provisioning references: required files and concepts present")
    for item in warnings:
        print(f"- WARNING: {item}")
    print("This project-specific check is not official Agent Skills conformance validation.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
