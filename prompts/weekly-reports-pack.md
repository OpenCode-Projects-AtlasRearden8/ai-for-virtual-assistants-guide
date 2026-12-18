# Weekly Reports — Prompt Pack

Print this page. Keep it at your desk. Run each prompt once, save the output, and you're done.

---

## 1. Weekly Report Structure Template

**Copy this, save as `weekly-report-structure.md`:**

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
---

## 2. AI Generation Prompt

```bash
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

**Instructions:**
1. Save the prompt above as `generate-report.md`
2. This Friday, export CSVs from your tools into a `data/` folder
3. Paste the summary rows into the "Data Files" section
4. Run: `ollama run phi "$(cat generate-report.md)"`
5. Save the output as `weekly-report-[date].md`

---

## 3. Pandoc PDF Conversion

```bash
# Install pandoc if needed
brew install pandoc

# Convert to PDF
pandoc weekly-report-2025-01-13.md -o weekly-report-2025-01-13.pdf
```

---

## 4. Email Send Template

```
Subject: Weekly Report — [Client Name] — Week of [MM/DD]

Hi [Client Name],

Attached is this week's performance report.

**Quick summary**: [One sentence from Executive Summary]

Key metric: [One number that matters most]

Let me know if you have questions — happy to walk through.

Best,
[Your Name]
```

---

## 5. Quarterly Deep-Dive Prompt

```bash
ollama run llama3.2 "Analyze the last 12 weekly reports for [Client Name]. Identify: 3 biggest trends, 2 metrics that consistently miss targets, 1 channel with declining ROI, and 3 strategic recommendations for next quarter. Output as a structured report with data references."
```

**Instructions:**
1. Gather the last 12 weekly report files (from `reports/YYYY-MM/`)
2. Run the prompt above
3. Save the quarterly review as `quarterly-review-[quarter].md`

---

## Quick Reference Card

| Prompt | Purpose | Output File |
|--------|---------|-------------|
| Report Structure Template | Report skeleton | `weekly-report-structure.md` |
| AI Generation Prompt | Full report generation | `generate-report.md` |
| Pandoc PDF | Printable reports | `weekly-report-[date].pdf` |
| Email Send Template | Ready-to-send emails | email template |
| Quarterly Deep-Dive | Strategic insights | `quarterly-review-[quarter].md` |

---

**Built by Asdale Dynamics, LLC** — MIT License — Copyright (c) 2026 Asdale Dynamics, LLC