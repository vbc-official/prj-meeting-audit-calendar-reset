# Auditing Recurring Meetings to Reclaim Deep Focus Hours (Kiểm toán lịch họp định kỳ để giành lại giờ làm việc tập trung sâu)

> **Category / Danh mục:** Operations, Projects & Leadership | **Repository:** `vbc-official/prj-meeting-audit-calendar-reset` | **License:** MIT

- **EN:** Audits team and leadership calendars to eliminate low-value recurring meetings, shrink oversized invite lists, enforce async alternatives, and restore protected deep-work blocks.
- **VI:** **Kiểm toán lịch họp định kỳ để giành lại giờ làm việc tập trung sâu** - Rà soát lịch họp của nhóm và lãnh đạo nhằm loại bỏ các cuộc họp định kỳ ít giá trị, thu gọn danh sách người tham dự, chuyển sang async và bảo vệ khung giờ Deep Work.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Auditing Recurring Meetings to Reclaim Deep Focus Hours** (**Kiểm toán lịch họp định kỳ để giành lại giờ làm việc tập trung sâu**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Individual contributors or managers report spending 20+ hours/week in meetings with no time for execution.
- Calendars are clogged with legacy recurring syncs whose original purpose or attendees have drifted.
- Instituting company-wide 'No-Meeting Days' or quarterly calendar bankruptcy resets.

**Sample Prompts (EN / VI):**
- *"Use `prj-meeting-audit-calendar-reset` to execute Auditing Recurring Meetings to Reclaim Deep Focus Hours for my current project."*
- *"Áp dụng skill `prj-meeting-audit-calendar-reset` (Kiểm toán lịch họp định kỳ để giành lại giờ làm việc tập trung sâu) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Auditing Recurring Meetings to Reclaim Deep Focus Hours."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Every recurring meeting is a recurring payroll expense: require an explicit owner, written agenda, and quarterly renewal.
- Default to async updates for information sharing; reserve live time strictly for debate, decisions, and alignment.
- Invitees who only need outcomes belong on the written notes distribution list, not in the calendar invite.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Calendar Inventory** | List of recurring team/cross-functional meetings (frequency, duration, attendee count). |
| **Role Focus Targets** | Target weekly deep-work hours per role (e.g., >= 20h for ICs, >= 10h for managers). |
| **Team Timezones** | Core overlap hours vs. async windows. |
| **Sponsor Mandate** | Leadership backing for canceling or restructuring cross-team syncs. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Calendar Inventory": "<List of recurring team/cross-functional meetings>",
  "Role Focus Targets": "<Target weekly deep-work hours per role (e.g., >=>",
  "Team Timezones": "<Core overlap hours vs. async windows.>",
  "Sponsor Mandate": "<Leadership backing for canceling or restructurin>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Inventory and Cost Every Recurring Meeting
  - Export all recurring meetings over a 2-week sample and calculate weekly person-hours consumed (Duration x Attendees).
  - Tag each meeting's primary type: Status Readout, Decision/Debate, Brainstorm, or 1:1/Coaching.

### Step 2: Apply the Kill, Async, Shrink, or Keep Filter
  - Kill meetings with no clear owner, no recent decisions, or redundant overlap with another sync.
  - Convert pure Status Readouts to async written/video updates; shrink remaining meetings from 60/30 min to 45/25 min.

### Step 3: Right-Size Attendee Lists Using Roles
  - Separate Required Decision-Makers/Contributors (<= 6-8 people) from Optional/Informed stakeholders.
  - Route Informed stakeholders to a 3-bullet post-meeting summary.

### Step 4: Install Protected Focus Blocks and Meeting Hygiene
  - Establish 1-2 No-Internal-Meeting blocks or days per week across the team.
  - Enforce 'No Agenda 24h Prior = Auto-Cancel' and require a written Goal + Decision Log in every invite.

### Step 5: Measure Reclaimed Hours and Set Quarterly Sunset
  - Quantify total weekly person-hours reclaimed and verify IC/manager deep-work targets are met.
  - Set an automatic 90-day expiration date on all new recurring calendar invites.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Meeting Cost Formula: Weekly Person-Hours = Sum(Meeting Duration Hours x Attendee Count x Weekly Frequency).
- Two-Pizza Decision Rule: keep decision meetings to <= 7 active participants; larger groups belong in town-halls or async RFCs.
- 25/50 Minute Default: schedule 25-min or 50-min blocks to leave buffer time between calls.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Declaring 'No-Meeting Wednesdays' without canceling any meetings, which just crams the same load into Tuesday/Thursday.
- [!] Inviting 15 people 'just for visibility' instead of sending a 2-minute written recap.
- [!] Letting canceled meetings creep back onto the calendar within 30 days because no expiration rule exists.

### Verification Checklist
- [ ] Recurring Meeting Audit Sheet with Person-Hours and Kill/Async/Shrink/Keep dispositions.
- [ ] Updated Team Calendar Charter (focus blocks, 25/50-min defaults, agenda-or-cancel rule).
- [ ] Async status replacement template for retired syncs.
- [ ] Before/After reclaimed focus-hours summary.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/prj-meeting-audit-calendar-reset.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\prj-meeting-audit-calendar-reset` (Windows) or `~/.gemini/config/plugins/prj-meeting-audit-calendar-reset` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/prj-meeting-audit-calendar-reset/` into `.agents/skills/prj-meeting-audit-calendar-reset` or `.claude/skills/prj-meeting-audit-calendar-reset`.

### Repository Layout / Cấu trúc tệp
```text
prj-meeting-audit-calendar-reset/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/prj-meeting-audit-calendar-reset/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
