# Client Onboarding — Prompt Pack

Print this page. Keep it at your desk. Run each prompt once, save the output, and you're done.

---

## 1. Onboarding Questionnaire

```bash
ollama run phi "Generate a 10-question client onboarding questionnaire for a [INDUSTRY] virtual assistant. Include questions about: [SPECIFIC TOPICS]. Format as a clean Markdown form with a title and instructions at the top."
```

**Replace bracketed parts:**
- `[INDUSTRY]` → real estate, e-commerce, coaching, marketing agency, etc.
- `[SPECIFIC TOPICS]` → property types, listing frequency, preferred communication method, budget range, software already used, goals for next 6 months

**Save as:** `onboarding-questionnaire.md`

---

## 2. Account Setup Checklist

```bash
ollama run phi "List the exact steps to create a new user account in [TOOL 1], [TOOL 2], and [TOOL 3] for a virtual assistant. Include: URL, username format, password requirements, and 2-factor setup. Format as a numbered checklist."
```

**Replace bracketed parts:**
- `[TOOL 1]` → Trello, Notion, Asana, ClickUp, etc.
- `[TOOL 2]` → Gmail, Outlook, Slack, etc.
- `[TOOL 3]` → Google Drive, Dropbox, 1Password, etc.

**Save as:** `account-setup-checklist.md`

---

## 3. Welcome Packet Template

**Copy this template, save as `welcome-template.md`, and fill in your details:**

```markdown
# Welcome to [Client Name]!

Hi [Client Name],

Welcome to [Your VA Business Name]! I'm excited to work with you.

## What Happens Next

Here's our onboarding flow:

1. **[Fill out the questionnaire](onboarding-questionnaire.md)** — 10 minutes
2. **Account setup** — See the checklist: [account-setup-checklist.md](account-setup-checklist.md)
3. **First task** — I'll create your first project task within 24 hours
4. **Follow-up** — I'll check in after 7 days to see how things are going

## Quick Answers

- **Communication**: I'll typically respond within 24 hours on [preferred channel]
- **Availability**: My standard hours are [your hours], but I handle urgent matters case-by-case
```

**Replace bracketed parts:**
- `[Your VA Business Name]` → your business name
- `[preferred channel]` → email, Slack, Asana comments, etc.
- `[your hours]` → e.g., "Mon–Fri 9am–5pm EST"

---

## 4. First Task Template

**Copy this template, save as `first-task-template.md`:**

```markdown
# First Task for [Client Name]

## Client Details
- Name: [Client Name]
- Industry: [Industry from questionnaire]
- Primary Goal: [Goal from questionnaire]

## Task
Set up [Client Name] in [CRM/Tool] with the following details:
- Contact info: [from questionnaire]
- Preferred communication: [from questionnaire]
- Initial focus: [from questionnaire]

## Due Date
Within 24 hours of client completing the questionnaire.
```

---

## 5. 7-Day Follow-Up Template

**Copy this template, save as `followup-template.md`:**

```markdown
# 7-Day Follow-Up for [Client Name]

Hi [Client Name],

Just checking in on how your first week is going!

- Is there anything you've set up that's working well?
- Any blockers or questions so far?
- Do you need any adjustments to how we're collaborating?

Let me know — I'm here to help.

— [Your Name]
```

---

## Quick Reference Card

| Prompt | Purpose | Output File |
|--------|---------|-------------|
| Questionnaire | Collect client info | `onboarding-questionnaire.md` |
| Account Setup | Standardize tool access | `account-setup-checklist.md` |
| Welcome Packet | Professional first impression | `welcome-template.md` |
| First Task | Auto-create from questionnaire | `first-task-template.md` |
| 7-Day Follow-Up | Proactive check-in | `followup-template.md` |

---

**Built by Asdale Dynamics, LLC** — MIT License — Copyright (c) 2026 Asdale Dynamics, LLC