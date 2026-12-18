# 05 — Weekly Reports

Clients love updates. You hate writing them. This lesson gives you an AI-powered system to pull data, generate insights, and produce polished weekly reports in 15 minutes — using local AI that never sees your client's confidential data.

## The Problem

Every Friday you:

- Open 5–10 tools (GA4, GSC, Meta Ads, LinkedIn, email, project manager)
- Copy-paste metrics into a doc
- Write "what happened" and "what's next" from memory
- Format it nicely
- Send it

That’s 60–90 minutes per client. With 3–5 clients, you’re spending 3–7 hours every Friday on reports — your least billable day.

## The AI-Powered Solution

### Step 1: Define the Report Structure Once

Every weekly report needs the same sections. Create `weekly-report-structure.md`:

```markdown
# Weekly Report Structure — [Client Name]

## Header
- Week of: [MM/DD – MM/DD]
- Prepared by: [Your Name]
- Client: [Client Name]

## 1. Executive Summary (3–4 sentences)
- Big picture: what moved, what didn't
- One key win
- One key concern

## 2. Key Metrics Dashboard
| Metric | This Week | Last Week | Change | Target |
|--------|-----------|-----------|--------|--------|
| [Metric 1] | | | | |
| [Metric 2] | | | | |

## 3. Channel-by-Channel Breakdown
### [Channel 1: e.g., Organic Search]
- Metrics: [specific numbers]
- What worked: [insight]
- What didn't: [insight]

### [Channel 2: e.g., Paid Social]
...

## 4. Tasks & Deliverables
| Task | Status | Owner | Due | Notes |
|------|--------|-------|-----|-------|
| | | | | |

## 5. Blockers & Decisions Needed
- [Blocker 1]: Impact, proposed resolution
- [Decision 1]: Options, recommendation

## 6. Next Week's Focus (Top 3)
1. [Priority 1]
2. [Priority 2]
3. [Priority 3]

## Footer
- Questions? Reply to this email
- Next report: [Date]
```

### Step 2: Build Data Collection Scripts (No Code)

You don’t need code. Use the project manager and browser extensions to export CSVs, then feed them to local AI.

**Data sources and how to export:**

| Source | What to Export | How |
|--------|----------------|-----|
| Google Analytics 4 | Sessions, conversions, top pages | Reports → Export → CSV |
| Google Search Console | Clicks, impressions, CTR, position | Performance → Export |
| Meta Ads Manager | Spend, ROAS, CPM, CTR | Ads Reporting → Export |
| LinkedIn Campaign Manager | Clicks, impressions, leads | Reports → Export |
| Email Platform | Open rate, click rate, unsubscribes | Reports → Export |
| Project Manager | Tasks completed, in progress, blocked | Export → CSV |

Create a `data/` folder and save each week’s exports there:
```
data/
  2025-01-13/
    ga4.csv
    gsc.csv
    meta.csv
    linkedin.csv
    email.csv
    tasks.csv
```

### Step 3: AI-Generated Report from Data

Use Ollama to write the report from your CSVs. First, create a prompt that reads the CSVs and outputs the full report.

Create `generate-report.md`:

```markdown
# Generate Weekly Report — Prompt for Ollama

## Instructions
You are a virtual assistant writing a weekly performance report for [Client Name]. Use the data files provided to fill in the weekly report structure. Be specific with numbers. Highlight changes >10%. Write in professional, concise language. No fluff.

## Data Files
[Paste CSV contents or reference files]

## Report Structure
[Paste weekly-report-structure.md content here]

## Output
Generate the complete report in Markdown. Include all sections. Use tables for metrics. Bold key numbers.
```

**How to run it (manual, takes 2 min):**

1. Open `generate-report.md` in your editor
2. Copy the CSV data from this week’s exports (just the summary rows, not every row)
3. Paste into the "Data Files" section
4. Copy the entire file content
5. Run:

```bash
# Using phi (fast) or llama3.2 (better quality)
ollama run phi "$(cat generate-report.md)"
```

The model outputs the complete report in Markdown. Save as `weekly-report-2025-01-13.md`.

### Step 4: Auto-Format and Send

Convert to PDF or Google Doc:

```bash
# Install pandoc if needed
brew install pandoc

# Convert to PDF
pandoc weekly-report-2025-01-13.md -o weekly-report-2025-01-13.pdf

# Or convert to Google Doc via copy-paste (Markdown pastes cleanly)
```

Email template:

```markdown
Subject: Weekly Report — [Client Name] — Week of [MM/DD]

Hi [Client Name],

Attached is this week's performance report.

**Quick summary**: [One sentence from Executive Summary]

Key metric: [One number that matters most]

Let me know if you have questions — happy to walk through.

Best,
[Your Name]
```

### Step 5: Friday 15-Minute Routine

**Every Friday, 15 minutes:**

| Minute | Action |
|--------|--------|
| 0–3 | Export CSVs from all 5–6 sources into `data/YYYY-MM-DD/` |
| 3–5 | Paste summary rows into `generate-report.md` |
| 5–8 | Run Ollama prompt, save output |
| 8–10 | Convert to PDF (pandoc) or paste into Google Doc |
| 10–12 | Fill email template, attach |
| 12–15 | Send, file report in `reports/YYYY-MM/` |

Done. Your Friday is free.

### Step 6: Quarterly Deep-Dive (Bonus)

Once per quarter, use a more detailed prompt:

```bash
ollama run llama3.2 "Analyze the last 12 weekly reports for [Client Name]. Identify: 3 biggest trends, 2 metrics that consistently miss targets, 1 channel with declining ROI, and 3 strategic recommendations for next quarter. Output as a structured report with data references."
```

Feed it the last 12 report files (or a summary CSV). The model gives you a quarterly strategic review you can upsell or include as a bonus.

## Summary: Your Weekly Report System

| Component | Tool | Time Invested Once | Weekly Time Saved |
|-----------|------|-------------------|-------------------|
| Report Structure | Template | 10 min | — |
| Data Export Routine | Browser / PM tool | 5 min per source | — |
| AI Generation Prompt | Ollama | 15 min | — |
| Friday Routine | Checklist | — | 60–90 min per client |
| Quarterly Deep-Dive | Ollama + 12 reports | 20 min | — |

**Total setup**: ~40 minutes. **Weekly routine**: 15 minutes per client. **Weekly savings**: 60–90 minutes per client.

## Your Turn

1. Create the `weekly-report-structure.md` file
2. Set up the `data/` folder structure
3. Export CSVs from one client's tools this Friday
4. Build the `generate-report.md` prompt with real data
5. Run it through Ollama and review the output
6. Refine the prompt until the output needs < 2 edits
7. Run the 15-minute Friday routine for 2 weeks

You now have a reporting system that produces better insights than manual writing — in a fraction of the time — with zero confidential data leaving your laptop.