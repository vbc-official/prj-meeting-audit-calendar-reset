#!/usr/bin/env python3
"""Python runner and input validator for prj-meeting-audit-calendar-reset."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "441",
  "slug": "prj-meeting-audit-calendar-reset",
  "title": "Auditing Recurring Meetings to Reclaim Deep Focus Hours",
  "description": "Audits team and leadership calendars to eliminate low-value recurring meetings, shrink oversized invite lists, enforce async alternatives, and restore protected deep-work blocks.",
  "category": "Operations, Projects & Leadership",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Calendar Inventory",
      "detail": "List of recurring team/cross-functional meetings (frequency, duration, attendee count)."
    },
    {
      "field": "Role Focus Targets",
      "detail": "Target weekly deep-work hours per role (e.g., >= 20h for ICs, >= 10h for managers)."
    },
    {
      "field": "Team Timezones",
      "detail": "Core overlap hours vs. async windows."
    },
    {
      "field": "Sponsor Mandate",
      "detail": "Leadership backing for canceling or restructuring cross-team syncs."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Inventory and Cost Every Recurring Meeting",
      "actions": [
        "Export all recurring meetings over a 2-week sample and calculate weekly person-hours consumed (Duration x Attendees).",
        "Tag each meeting's primary type: Status Readout, Decision/Debate, Brainstorm, or 1:1/Coaching."
      ]
    },
    {
      "stepTitle": "Apply the Kill, Async, Shrink, or Keep Filter",
      "actions": [
        "Kill meetings with no clear owner, no recent decisions, or redundant overlap with another sync.",
        "Convert pure Status Readouts to async written/video updates; shrink remaining meetings from 60/30 min to 45/25 min."
      ]
    },
    {
      "stepTitle": "Right-Size Attendee Lists Using Roles",
      "actions": [
        "Separate Required Decision-Makers/Contributors (<= 6-8 people) from Optional/Informed stakeholders.",
        "Route Informed stakeholders to a 3-bullet post-meeting summary."
      ]
    },
    {
      "stepTitle": "Install Protected Focus Blocks and Meeting Hygiene",
      "actions": [
        "Establish 1-2 No-Internal-Meeting blocks or days per week across the team.",
        "Enforce 'No Agenda 24h Prior = Auto-Cancel' and require a written Goal + Decision Log in every invite."
      ]
    },
    {
      "stepTitle": "Measure Reclaimed Hours and Set Quarterly Sunset",
      "actions": [
        "Quantify total weekly person-hours reclaimed and verify IC/manager deep-work targets are met.",
        "Set an automatic 90-day expiration date on all new recurring calendar invites."
      ]
    }
  ],
  "rules": [
    "Meeting Cost Formula: Weekly Person-Hours = Sum(Meeting Duration Hours x Attendee Count x Weekly Frequency).",
    "Two-Pizza Decision Rule: keep decision meetings to <= 7 active participants; larger groups belong in town-halls or async RFCs.",
    "25/50 Minute Default: schedule 25-min or 50-min blocks to leave buffer time between calls."
  ],
  "pitfalls": [
    "Declaring 'No-Meeting Wednesdays' without canceling any meetings, which just crams the same load into Tuesday/Thursday.",
    "Inviting 15 people 'just for visibility' instead of sending a 2-minute written recap.",
    "Letting canceled meetings creep back onto the calendar within 30 days because no expiration rule exists."
  ],
  "checklist": [
    "Recurring Meeting Audit Sheet with Person-Hours and Kill/Async/Shrink/Keep dispositions.",
    "Updated Team Calendar Charter (focus blocks, 25/50-min defaults, agenda-or-cancel rule).",
    "Async status replacement template for retired syncs.",
    "Before/After reclaimed focus-hours summary."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
