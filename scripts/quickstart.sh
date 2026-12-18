#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="441"
SKILL_SLUG="prj-meeting-audit-calendar-reset"
REPO_URL="https://github.com/vbc-official/prj-meeting-audit-calendar-reset.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Calendar Inventory" "List of recurring team/cross-functional meetings (frequency, duration, attendee count)."
  printf '  - %s: %s\n' "Role Focus Targets" "Target weekly deep-work hours per role (e.g., >= 20h for ICs, >= 10h for managers)."
  printf '  - %s: %s\n' "Team Timezones" "Core overlap hours vs. async windows."
  printf '  - %s: %s\n' "Sponsor Mandate" "Leadership backing for canceling or restructuring cross-team syncs."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Recurring Meeting Audit Sheet with Person-Hours and Kill/Async/Shrink/Keep dispositions."
  printf '%s\n' "2. [ ] Updated Team Calendar Charter (focus blocks, 25/50-min defaults, agenda-or-cancel rule)."
  printf '%s\n' "3. [ ] Async status replacement template for retired syncs."
  printf '%s\n' "4. [ ] Before/After reclaimed focus-hours summary."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
