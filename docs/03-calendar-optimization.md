# 03 — Calendar Optimization

Your clients' calendars are chaos: double-bookings, no buffer time, meetings without agendas, and zero strategic focus blocks. This lesson gives you a complete system to audit, restructure, and maintain optimized calendars — using local AI to do the heavy analysis.

## The Problem

A typical client has:

- 15–25 meetings per week
- 3–5 double-bookings per month
- Zero buffer between meetings
- No recurring "deep work" blocks
- Meetings without agendas or outcomes
- Time zones ignored for remote teams

You’re manually fixing conflicts, sending "please add agenda" emails, and reshuffling when things break. That’s 3–5 hours weekly per client.

## The AI-Powered Solution

### Step 1: Export and Audit the Calendar

Export the client's calendar as `.ics` (Google Calendar: Settings → Import/Export → Export) or `.csv` (Outlook: File → Open & Export → Import/Export).

Save as `calendar-export.ics`.

### Step 2: Run Local Analysis

Use Ollama to analyze the export for patterns and problems.

```bash
# Extract first 50 events as text (you may need to convert .ics to .txt first)
# On macOS/Linux:
ics2txt calendar-export.ics | head -2000 > calendar-sample.txt

# Analyze for problems
ollama run phi "Analyze this calendar data for problems. List: double-bookings, meetings without agenda/title, back-to-back meetings with <15 min gap, recurring meetings with no clear purpose, time zone issues. Output as a numbered list with dates/times.

Calendar data:
[content of calendar-sample.txt]"
```

The model returns a prioritized problem list. Example output:

```
1. Double-booking: Tue 10am — "Team Sync" and "Client Call" overlap
2. No agenda: Wed 2pm — "Meeting" (no description, no attendees listed)
3. Back-to-back: Mon 9am–11am — three 30-min meetings, zero buffer
4. Recurring without purpose: Fri 3pm — "Weekly" (no description, same for 6 months)
5. Time zone: Thu 4pm EST — "Call with London team" scheduled at 4pm EST = 9pm London
```

### Step 3: Generate Fixes for Each Problem

For each problem type, ask the model for a fix template.

```bash
# Fix double-booking
ollama run phi "Write a polite email template to resolve a double-booking. Include: acknowledgment, proposed new times, request for confirmation. Keep under 100 words."

# Fix no-agenda meetings
ollama run phi "Write a template to request agendas for recurring meetings. Include: why agendas matter, what to include, deadline to provide. Polite but firm. Under 80 words."

# Fix back-to-back meetings
ollama run phi "Write a calendar rule to enforce 15-minute buffers between all meetings. Explain how to set this in Google Calendar and Outlook. Step by step."

# Fix recurring without purpose
ollama run phi "Write a quarterly review template for recurring meetings. Questions: purpose, attendees needed, outcomes, should it continue? Format as a simple form."
```

Save each output as a template file:
- `double-booking-fix.md`
- `agenda-request.md`
- `buffer-rule-setup.md`
- `quarterly-review.md`

### Step 4: Build the Optimized Calendar Structure

Don't just fix problems — rebuild the calendar with intention.

Use this prompt to generate an ideal weekly structure:

```bash
ollama run phi "Design an ideal weekly calendar structure for a [client role, e.g., 'marketing director'] who works [hours, e.g., '9am–5pm EST']. Include: deep work blocks (2hr), meeting days, buffer rules, admin time, strategic review, lunch, end-of-day wrap-up. Output as a Monday–Friday table with time blocks and purpose for each."
```

Example output:

| Time | Mon | Tue | Wed | Thu | Fri |
|------|-----|-----|-----|-----|-----|
| 8:30–9:00 | Admin/Email | Admin/Email | Admin/Email | Admin/Email | Admin/Email |
| 9:00–11:00 | **Deep Work** | **Deep Work** | **Deep Work** | **Deep Work** | **Deep Work** |
| 11:00–11:15 | Buffer | Buffer | Buffer | Buffer | Buffer |
| 11:15–12:30 | Meetings | Meetings | Meetings | Meetings | Weekly Review |
| 12:30–1:15 | Lunch | Lunch | Lunch | Lunch | Lunch |
| 1:15–2:45 | Meetings | Meetings | **Deep Work** | Meetings | Planning |
| 2:45–3:00 | Buffer | Buffer | Buffer | Buffer | Buffer |
| 3:00–4:30 | Meetings | **Deep Work** | Meetings | **Deep Work** | Buffer/Admin |
| 4:30–5:00 | Wrap-up | Wrap-up | Wrap-up | Wrap-up | Wrap-up |

Present this to the client as a proposal. Most say yes immediately.

### Step 5: Implement and Maintain

**Implementation (one-time, 60–90 min):**

1. Create recurring "Deep Work" blocks in the calendar (client does this, you guide)
2. Set default 15-min buffer in Google Calendar (Settings → Event settings → Add buffer) or Outlook (File → Options → Calendar → Default reminders)
3. Apply the quarterly review template to every recurring meeting
4. Send agenda-request template to meeting organizers

**Maintenance (weekly, 15 min):**

Run this checklist every Monday:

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

### Step 6: Async-First Meeting Reduction

Use AI to identify meetings that could be async updates.

```bash
ollama run phi "Given this list of recurring meetings, identify which could be replaced with async updates (Slack/email/Loom) and explain why. For each, suggest the async format and frequency.

Meetings:
- Mon 9am: Team standup (15 min)
- Tue 2pm: Project status (30 min)
- Wed 10am: Marketing sync (45 min)
- Thu 3pm: 1:1 with each direct report (30 min each)
- Fri 11am: All-hands (60 min)"
```

The model will flag status updates and syncs as async candidates. Present the analysis to the client — they often cut 30–50% of meeting time this way.

## Summary: Your Calendar Optimization System

| Component | Tool | Time Invested Once | Weekly Time Saved |
|-----------|------|-------------------|-------------------|
| Audit Script | Ollama + ics2txt | 20 min | — |
| Fix Templates | Ollama | 15 min | — |
| Ideal Structure | Ollama | 10 min | — |
| Quarterly Review | Template | 5 min per meeting | — |
| Weekly Maintenance | Checklist | — | 15 min |
| Async Conversion | Ollama + client buy-in | 30 min | 2–4 hrs |

**Total setup**: ~80 minutes. **Weekly maintenance**: 15 minutes. **Weekly savings**: 2–4 hours per client.

## Your Turn

1. Export your own calendar (or a test calendar) as `.ics`
2. Convert to text and run the audit prompt
3. Generate fix templates for each problem type found
4. Create an ideal weekly structure for your role
5. Implement buffers and recurring deep-work blocks
6. Run the weekly maintenance checklist for 2 weeks

You now have a calendar system that runs itself — with AI doing the analysis, you doing the strategy, and the client getting 5+ hours back every week.