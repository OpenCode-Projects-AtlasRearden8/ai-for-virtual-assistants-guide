# Calendar Optimization — Prompt Pack

Print this page. Keep it at your desk. Run each prompt once, save the output, and you're done.

---

## 1. Calendar Audit Prompt

```bash
ics2txt calendar-export.ics | head -2000 > calendar-sample.txt

ollama run phi "Analyze this calendar data for problems. List: double-bookings, meetings without agenda/title, back-to-back meetings with &lt;15 min gap, recurring meetings with no clear purpose, time zone issues. Output as a numbered list with dates/times.

Calendar data:
[content of calendar-sample.txt]"
```

**Instructions:**
1. Export calendar as `.ics` (Google Calendar: Settings → Import/Export → Export)
2. Convert to text with `ics2txt` or manually copy event titles/times
3. Paste into the prompt above
4. Save the model's problem list as `calendar-problems.md`

**Output example:**
```
1. Double-booking: Tue 10am — "Team Sync" and "Client Call" overlap
2. No agenda: Wed 2pm — "Meeting" (no description, no attendees listed)
3. Back-to-back: Mon 9am–11am — three 30-min meetings, zero buffer
4. Recurring without purpose: Fri 3pm — "Weekly" (no description, same for 6 months)
5. Time zone: Thu 4pm EST — "Call with London team" scheduled at 4pm EST = 9pm London
```

---

## 2. Fix Template Prompts (Use One Per Problem)

### Fix Double-Booking
```bash
ollama run phi "Write a polite email template to resolve a double-booking. Include: acknowledgment, proposed new times, request for confirmation. Keep under 100 words."
```

### Fix No-Agenda Meetings
```bash
ollama run phi "Write a template to request agendas for recurring meetings. Include: why agendas matter, what to include, deadline to provide. Polite but firm. Under 80 words."
```

### Fix Back-to-Back Meetings
```bash
ollama run phi "Write a calendar rule to enforce 15-minute buffers between all meetings. Explain how to set this in Google Calendar and Outlook. Step by step."
```

### Fix Recurring Without Purpose
```bash
ollama run phi "Write a quarterly review template for recurring meetings. Questions: purpose, attendees needed, outcomes, should it continue? Format as a simple form."
```

Save each output as: `double-booking-fix.md`, `agenda-request.md`, `buffer-rule-setup.md`, `quarterly-review.md`

---

## 3. Ideal Weekly Structure Prompt

```bash
ollama run phi "Design an ideal weekly calendar structure for a [CLIENT ROLE] who works [HOURS]. Include: deep work blocks (2hr), meeting days, buffer rules, admin time, strategic review, lunch, end-of-day wrap-up. Output as a Monday–Friday table with time blocks and purpose for each."
```

**Replace bracketed parts:**
- `[CLIENT ROLE]` → marketing director, real estate VA, e-commerce manager, etc.
- `[HOURS]` → 9am–5pm EST, 8am–4pm PST, etc.

**Save as:** `ideal-calendar-structure.md`

---

## 4. Async-First Meeting Analysis Prompt

```bash
ollama run phi "Given this list of recurring meetings, identify which could be replaced with async updates (Slack/email/Loom) and explain why. For each, suggest the async format and frequency.

Meetings:
- Mon 9am: Team standup (15 min)
- Tue 2pm: Project status (30 min)
- Wed 10am: Marketing sync (45 min)
- Thu 3pm: 1:1 with each direct report (30 min each)
- Fri 11am: All-hands (60 min)"
```

**Save the output** as `async-analysis.md`

---

## 5. Weekly Maintenance Checklist

```markdown
# Weekly Calendar Maintenance Checklist

- [ ] Review upcoming week for double-bookings
- [ ] Verify all meetings have agendas (send template if missing)
- [ ] Confirm buffers exist between all meetings
- [ ] Check time zones for any cross-region meetings
- [ ] Identify 1–2 meetings that could be async updates
- [ ] Update recurring meeting purposes if changed
- [ ] Send Friday's weekly review form to meeting owners
```

**Save as:** `weekly-calendar-checklist.md`

---

## Quick Reference Card

| Prompt | Purpose | Output File |
|--------|---------|-------------|
| Calendar Audit | Find problems in current calendar | `calendar-problems.md` |
| Fix Templates | Resolve each problem type | 4 template files |
| Ideal Structure | Design better calendar | `ideal-calendar-structure.md` |
| Async Analysis | Cut meetings in half | `async-analysis.md` |
| Weekly Checklist | Keep calendar optimized | `weekly-calendar-checklist.md` |

---

**Built by Asdale Dynamics, LLC** — MIT License — Copyright (c) 2026 Asdale Dynamics, LLC