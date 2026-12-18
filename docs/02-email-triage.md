# 02 — Email Triage

Email is where most VAs lose the most time. This lesson gives you a complete, offline-first system to automatically sort, prioritize, and draft replies — so you spend minutes instead of hours in the inbox.

## The Problem

A typical VA manages 2–5 client inboxes. Each day:

- 50–150 emails arrive across accounts
- 60% are newsletters, notifications, or low-priority
- 20% need a quick reply or delegation
- 15% need a thoughtful response
- 5% are urgent

You’re reading every single one, deciding manually, and typing replies. That’s 2–3 hours daily — time you could bill or use for higher-value work.

## The AI-Powered Solution

### Step 1: Set Up Local Email Processing

You don’t need to connect your real email to an AI. Instead, export a sample of 50–100 emails as `.eml` or `.txt` files, run them through a local model, and use the results to build rules you apply in Gmail/Outlook.

```bash
# Create a sample directory
mkdir -p email-samples/{urgent,needs-reply,delegate,archive}

# Put 10–15 sample emails in each folder (as .txt files)
# Example: email-samples/urgent/email-1.txt
```

### Step 2: Train Your Local Classifier

Use Ollama to classify emails by category. Run this once per category:

```bash
# Classify as urgent
ollama run phi "Classify this email as URGENT, NEEDS_REPLY, DELEGATE, or ARCHIVE. Reply with only the category name.

Subject: Server down — client site offline
Body: The production server for Acme Corp is returning 500 errors. Need immediate investigation.

Category:"

# Classify as needs-reply
ollama run phi "Classify this email as URGENT, NEEDS_REPLY, DELEGATE, or ARCHIVE. Reply with only the category name.

Subject: Meeting request for Thursday
Body: Hi, can we move Thursday's 2pm to 3pm? Let me know what works.

Category:"

# Classify as delegate
ollama run phi "Classify this email as URGENT, NEEDS_REPLY, DELEGATE, or ARCHIVE. Reply with only the category name.

Subject: Invoice #12345 for approval
Body: Please review and approve the attached invoice for Q1 marketing spend.

Category:"

# Classify as archive
ollama run phi "Classify this email as URGENT, NEEDS_REPLY, DELEGATE, or ARCHIVE. Reply with only the category name.

Subject: Weekly newsletter — AI Weekly
Body: This week in AI: new models, tools, and tutorials...

Category:"
```

The model will learn your patterns. After 20–30 examples per category, it classifies new emails accurately.

### Step 3: Build Gmail/Outlook Filters from AI Output

Take the classifications and create filters:

| Category | Gmail Filter | Action |
|----------|--------------|--------|
| URGENT | `subject:(urgent OR asap OR emergency)` | Label "Urgent", star, notify |
| NEEDS_REPLY | `from:clients has:attachment` | Label "Reply Needed", keep in inbox |
| DELEGATE | `subject:(invoice OR approval OR expense)` | Label "Delegate", forward to bookkeeper |
| ARCHIVE | `unsubscribe OR newsletter` | Label "Archive", skip inbox |

You only build these filters once. The AI did the hard thinking; you just implement the rules.

### Step 4: Auto-Draft Replies for Common Patterns

For emails that need a reply, use templates. The AI writes the first draft; you edit and send.

Create `reply-templates.md`:

```markdown
# Email Reply Templates

## Schedule Meeting
Subject: Re: [Original Subject]

Hi [Name],

Thanks for reaching out. I'm available [day] at [time] or [day] at [time]. Let me know what works and I'll send a calendar invite.

Best,
[Your Name]

---

## Acknowledge & Delegate
Subject: Re: [Original Subject]

Hi [Name],

Thanks for sending this over. I've forwarded it to [delegate name] who handles [topic]. They'll get back to you by [timeframe].

Best,
[Your Name]

---

## Standard "Received"
Subject: Re: [Original Subject]

Got it — thanks [Name]. I'll review and get back to you by [timeframe].

Best,
[Your Name]

---

## Decline Politely
Subject: Re: [Original Subject]

Hi [Name],

Thank you for thinking of me. I'm at capacity right now and can't take this on. I'd recommend [alternative person/resource].

Best,
[Your Name]
```

Save these as text snippets in Gmail (Templates) or Outlook (Quick Parts). Now you hit "Insert Template," fill 2–3 bracketed fields, and send.

### Step 5: Daily Triage Routine (5 Minutes)

Morning routine:

1. Open "Urgent" label — handle immediately (2 min)
2. Open "Reply Needed" — insert template, customize, send (2 min)
3. Open "Delegate" — verify forwarded, mark done (30 sec)
4. Archive "Archive" label in bulk (30 sec)

Total: ~5 minutes. The rest of your inbox time is gone.

## Advanced: Process New Email Types with AI

When a new email pattern emerges (e.g., a client starts sending a new type of request), don't guess the category. Feed 5 examples to the local model:

```bash
# Save 5 new examples to a file
cat > new-pattern.txt << 'EOF'
Example 1: ...
Example 2: ...
...
Example 5: ...
EOF

# Ask the model to create a filter rule
ollama run phi "Here are 5 examples of a new email pattern. Write a Gmail filter rule (search syntax) that would catch these. Include the label and action to apply.

Examples:
[content of new-pattern.txt]

Filter rule:"
```

Copy the output, create the filter in Gmail, and you're covered.

## Summary: Your Email Triage System

| Component | Tool | Time Invested Once | Daily Time Saved |
|-----------|------|-------------------|------------------|
| Classifier | Ollama (local) | 30 min | — |
| Filters | Gmail/Outlook | 20 min | — |
| Reply Templates | Gmail Templates / Outlook Quick Parts | 15 min | — |
| Daily Routine | You | — | 120+ min |

**Total setup**: ~65 minutes. **Daily savings**: 2+ hours. **Works offline**: Yes — the classifier runs on your laptop.

## Your Turn

1. Export 50 recent emails from your busiest inbox as `.txt` files
2. Sort them manually into 4 folders: urgent, needs-reply, delegate, archive
3. Run the Ollama classification commands for 20 emails per folder
4. Build the Gmail/Outlook filters based on the model's patterns
5. Create the 4 reply templates in your email client
6. Run the 5-minute daily routine for one week and track time saved

You now have an email triage system that thinks like you do — but never gets tired, never misses a category, and works even when the internet is down.