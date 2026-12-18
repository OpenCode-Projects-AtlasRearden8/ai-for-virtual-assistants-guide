# Email Triage — Prompt Pack

Print this page. Keep it at your desk. Run each prompt once, save the output, and you're done.

---

## 1. Email Classifier Training (Run 20+ Times Per Category)

```bash
# URGENT
ollama run phi "Classify this email as URGENT, NEEDS_REPLY, DELEGATE, or ARCHIVE. Reply with only the category name.

Subject: [PASTE SUBJECT]
Body: [PASTE BODY]

Category:"

# NEEDS_REPLY
ollama run phi "Classify this email as URGENT, NEEDS_REPLY, DELEGATE, or ARCHIVE. Reply with only the category name.

Subject: [PASTE SUBJECT]
Body: [PASTE BODY]

Category:"

# DELEGATE
ollama run phi "Classify this email as URGENT, NEEDS_REPLY, DELEGATE, or ARCHIVE. Reply with only the category name.

Subject: [PASTE SUBJECT]
Body: [PASTE BODY]

Category:"

# ARCHIVE
ollama run phi "Classify this email as URGENT, NEEDS_REPLY, DELEGATE, or ARCHIVE. Reply with only the category name.

Subject: [PASTE SUBJECT]
Body: [PASTE BODY]

Category:"
```

**Instructions:**
1. Export 50 recent emails as `.txt` files
2. Sort manually into 4 folders: `urgent/`, `needs-reply/`, `delegate/`, `archive/`
3. Run the matching prompt for 20 emails per folder
4. Note the patterns the model learns

---

## 2. Gmail/Outlook Filter Rules

**After training, create these filters:**

| Category | Gmail Search | Label | Action |
|----------|--------------|-------|--------|
| URGENT | `subject:(urgent OR asap OR emergency OR down OR outage)` | 🔴 Urgent | Star, notify, keep in inbox |
| NEEDS_REPLY | `from:(client1 OR client2 OR client3) has:attachment` | 🟡 Reply Needed | Keep in inbox |
| DELEGATE | `subject:(invoice OR approval OR expense OR reimbursement)` | 🔵 Delegate | Forward to [delegate], mark read |
| ARCHIVE | `unsubscribe OR newsletter OR notification OR no-reply` | ⚪ Archive | Skip inbox, mark read |

**To create in Gmail:** Settings → Filters and Blocked Addresses → Create new filter → Enter search → Create filter → Choose label/action

---

## 3. Reply Templates (Copy to Gmail Templates / Outlook Quick Parts)

### Schedule Meeting
```
Subject: Re: [Original Subject]

Hi [Name],

Thanks for reaching out. I'm available [day] at [time] or [day] at [time]. Let me know what works and I'll send a calendar invite.

Best,
[Your Name]
```

### Acknowledge & Delegate
```
Subject: Re: [Original Subject]

Hi [Name],

Thanks for sending this over. I've forwarded it to [delegate name] who handles [topic]. They'll get back to you by [timeframe].

Best,
[Your Name]
```

### Standard "Received"
```
Subject: Re: [Original Subject]

Got it — thanks [Name]. I'll review and get back to you by [timeframe].

Best,
[Your Name]
```

### Decline Politely
```
Subject: Re: [Original Subject]

Hi [Name],

Thank you for thinking of me. I'm at capacity right now and can't take this on. I'd recommend [alternative person/resource].

Best,
[Your Name]
```

---

## 4. New Pattern Filter Generator

```bash
# Save 5 new examples to a file first
cat > new-pattern.txt << 'EOF'
Example 1: ...
Example 2: ...
Example 3: ...
Example 4: ...
Example 5: ...
EOF

# Generate filter rule
ollama run phi "Here are 5 examples of a new email pattern. Write a Gmail filter rule (search syntax) that would catch these. Include the label and action to apply.

Examples:
[content of new-pattern.txt]

Filter rule:"
```

---

## 5. Daily 5-Minute Routine

```
☐ 0:00 – Open "🔴 Urgent" label — handle immediately (2 min)
☐ 2:00 – Open "🟡 Reply Needed" — insert template, customize, send (2 min)
☐ 4:00 – Open "🔵 Delegate" — verify forwarded, mark done (30 sec)
☐ 4:30 – Bulk archive "⚪ Archive" label (30 sec)
☐ 5:00 – Done
```

---

## Quick Reference Card

| Prompt | Purpose | Frequency |
|--------|---------|-----------|
| Classifier Training | Teach AI your categories | Once (20× per category) |
| Filter Rules | Implement in Gmail/Outlook | Once |
| Reply Templates | Save in email client | Once |
| New Pattern Generator | Handle new email types | As needed |
| Daily Routine | Process inbox | Daily |

---

**Built by Asdale Dynamics, LLC** — MIT License — Copyright (c) 2026 Asdale Dynamics, LLC