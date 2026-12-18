# Task Templates — Prompt Pack

Print this page. Keep it at your desk. Run each prompt once, save the output, and you're done.

---

## 1. Task Category Definition

**First, write down your 5–8 most common task categories:**

```
My Task Categories:
1. ________________________
2. ________________________
3. ________________________
4. ________________________
5. ________________________
6. ________________________
7. ________________________
8. ________________________
```

---

## 2. Task Template Generator (Run Per Category)

```bash
ollama run phi "Create a complete task template for a [TASK TYPE] task in a project management tool. Include: title, description with all needed subsections (objective, format, target audience, deadline, keywords, brand voice, deliverables), checklist (draft, edit, approve, publish, promote), status flow (To Do → In Progress → Review → QA → Done), due date pattern, and tags. Format as Markdown with clear section headers."
```

**Replace `[TASK TYPE]` with each of your categories:**
- Content production
- Client reporting
- Social media scheduling
- Client onboarding
- Administrative (travel, expenses, invoicing)
- Product launches
- Quarterly reviews
- Feedback / revision cycles

**Save each output as:** `[category-name]-task.md` (e.g., `content-production-task.md`)

---

## 3. Task Creation Checklist

**Copy this, save as `task-creation-checklist.md`:**

```markdown
# Task Creation Checklist — Do This Every Time

## 1. Title
- [ ] Title is action-oriented (verb + object)
- [ ] Title includes client name or project name
- [ ] Title is < 6 words

## 2. Description Structure
- [ ] Objective / purpose included
- [ ] Format specified (doc, video, design, etc.)
- [ ] Target audience identified
- [ ] Deliverables clearly stated
- [ ] Brand voice guidelines (if creative)

## 3. Checklist (Minimum)
- [ ] Draft completed
- [ ] First review
- [ ] Revisions (number specified)
- [ ] Final approval
- [ ] Published / sent

## 4. Assignment
- [ ] Owner assigned (self or client)
- [ ] Client approval needed (if applicable)

## 5. Due Date
- [ ] Date set according to project timeline
- [ ] Reminder set (1 day before)

## 6. Tags & Categorization
- [ ] Category tag added
- [ ] Priority tag added (if applicable)
- [ ] Project or client tag added
```

---

## 4. Status Flow Template

**Copy this, save as `status-flow.md`:**

```markdown
# Task Status Flow — Use Every Time

## To Do → In Progress
**Trigger:** I'm starting work on this task
**Action:** Move to "In Progress" column
**Comment:** "Starting work on [task title] today."

## In Progress → Review
**Trigger:** Draft or initial version complete
**Action:** Move to "Review" column
**Comment:** "Ready for review — draft attached."

## Review → QA
**Trigger:** Feedback received from client or peer
**Action:** Move to "QA" column
**Comment:** "Applying feedback."

## QA → Done
**Trigger:** All feedback addressed, final version complete
**Action:** Move to "Done" column
**Comment:** "Complete — archiving."

## Done → Archive (Monthly)
**Trigger:** Month-end or project close
**Action:** Move to "Archive" project/list
**Comment:** "Month [MM] archive."
```

---

## 5. Due Date Patterns Prompt

```bash
ollama run phi "Create due date patterns for common VA task types. For each type, specify: default lead time, how to adjust for urgency, and example dates. Types: client onboarding task (1 week lead), content piece (3 day lead), client report (5 day lead), admin task (2 day lead). Output as a table."
```

**Save as:** `due-date-patterns.md`

---

## Quick Reference Card

| Prompt | Purpose | Output File |
|--------|---------|-------------|
| Task Template Generator | Full template per category | `[category]-task.md` |
| Task Creation Checklist | Never miss a step | `task-creation-checklist.md` |
| Status Flow | Consistent transitions | `status-flow.md` |
| Due Date Patterns | Standardize deadlines | `due-date-patterns.md` |

---

**Built by Asdale Dynamics, LLC** — MIT License — Copyright (c) 2026 Asdale Dynamics, LLC