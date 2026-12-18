# Weekly Reports — Workflow Checklist

Print this page. Check off each item as you complete it.

---

## Phase 1: Setup (Do Once — 40 minutes)

- [ ] Copy Weekly Report Structure → save as `weekly-report-structure.md`
- [ ] Copy AI Generation Prompt → save as `generate-report.md`
- [ ] Set up `data/` folder structure on your laptop
- [ ] Install pandoc for PDF conversion
- [ ] Fill in your client names and preferred metrics in templates

---

## Phase 2: Data Export (Every Friday — 3 minutes)

- [ ] Create folder: `data/YYYY-MM-DD/`
- [ ] Export GA4 data → save as `ga4.csv`
- [ ] Export GSC data → save as `gsc.csv`
- [ ] Export Meta Ads data → save as `meta.csv`
- [ ] Export LinkedIn Campaign data → save as `linkedin.csv`
- [ ] Export Email Platform data → save as `email.csv`
- [ ] Export Project Manager data → save as `tasks.csv`

---

## Phase 3: Generate Report (Every Friday — 3 minutes)

- [ ] Paste CSV summary rows into `generate-report.md` Data Files section
- [ ] Paste `weekly-report-structure.md` into Report Structure section
- [ ] Run: `ollama run phi "$(cat generate-report.md)"`
- [ ] Save output as `weekly-report-[date].md`
- [ ] Review output — needs < 2 edits? If more, refine prompt

---

## Phase 4: Format & Send (Every Friday — 9 minutes)

- [ ] Convert to PDF: `pandoc weekly-report-[date].md -o weekly-report-[date].pdf`
- [ ] OR paste into Google Doc for sharing
- [ ] Fill email template with client name and week dates
- [ ] Attach PDF / share Google Doc link
- [ ] Send email
- [ ] File report in `reports/YYYY-MM/`

---

## Phase 5: Quarterly Deep-Dive (Once per quarter — 20 minutes)

- [ ] Gather last 12 weekly report files
- [ ] Run Quarterly Deep-Dive prompt with Ollama
- [ ] Save output as `quarterly-review-[quarter].md`
- [ ] Present to client as strategic upsell or bonus deliverable

---

## Maintenance (Monthly — 5 minutes)

- [ ] Check report structure still meets client needs
- [ ] Verify all data sources still export correctly
- [ ] Refine generation prompt based on client feedback
- [ ] Archive old reports > 1 year old
- [ ] Track time saved vs. manual reporting

---

**Built by Asdale Dynamics, LLC** — MIT License — Copyright (c) 2026 Asdale Dynamics, LLC