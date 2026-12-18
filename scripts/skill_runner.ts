import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
