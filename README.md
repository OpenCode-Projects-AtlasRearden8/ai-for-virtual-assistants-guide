# AI for Virtual Assistants: A Beginner's Manual

A plain-English guide to automating client onboarding, email triage, calendar optimization, task templates, and weekly reports — using local-first AI that works offline, no API keys required.

Built by **Asdale Dynamics, LLC** — beginner-friendly AI education, books, and practical tools.

## A word from a friend

If you're a new Virtual Assistant, you probably know the feeling: scattered Notion templates, $500+ certification courses, and 10+ hours weekly lost to manual tasks that AI can automate. I built this manual because I've been there — cobbling together advice from YouTube videos, buying courses that teach generic (not AI) tools, and wishing someone just showed me the plain-English steps to make it all work offline on my own laptop.

This manual is written the way I wish someone had explained it to me: no jargon, no assumed prior knowledge, just five complete workflows you can set up in an afternoon and use forever.

## Quick start

```bash
# Open any lesson directly
open docs/01-client-onboarding.md

# Or serve the HTML site (viewable in any browser)
python3 -m http.server 8000 -d html
# Then visit http://localhost:8000
```

## Usage

### Read the manual

```bash
# Start with Lesson 1 — it builds your foundation
open docs/01-client-onboarding.md

# Then move through the areas that matter most to you:
open docs/02-email-triage.md
open docs/03-calendar-optimization.md
open docs/04-task-templates.md
open docs/05-weekly-reports.md
```

### Use the prompt packs (print-friendly)

```bash
open prompts/client-onboarding-pack.md
open prompts/email-triage-pack.md
open prompts/calendar-optimization-pack.md
open prompts/task-templates-pack.md
open prompts/weekly-reports-pack.md
```

### Follow the workflow checklists

```bash
open checklists/client-onboarding-checklist.md
open checklists/email-triage-checklist.md
open checklists/calendar-optimization-checklist.md
open checklists/task-templates-checklist.md
open checklists/weekly-reports-checklist.md
```

### Run the automated tests (verifies links, word count, no stubs)

```bash
python3 tests/test_manual.py
```

## What's inside

| Area | What you'll automate | Time to set up |
|------|---------------------|----------------|
| **Client Onboarding** | Entire new-client flow — questionnaire, accounts, welcome packet, first task, 7-day follow-up | ~2 hours once |
| **Email Triage** | Sort, prioritize, and auto-draft replies in 5 minutes daily | ~65 minutes once |
| **Calendar Optimization** | Audit, restructure, and maintain ideal calendars with deep-work blocks | ~80 minutes once |
| **Task Templates** | Never recreate the same task structure again — templates + checklists | ~35 min per category |
| **Weekly Reports** | Generate polished reports in 15 minutes every Friday | ~40 minutes once |

**Lesson files:** [docs/01-client-onboarding.md](docs/01-client-onboarding.md), [docs/02-email-triage.md](docs/02-email-triage.md), [docs/03-calendar-optimization.md](docs/03-calendar-optimization.md), [docs/04-task-templates.md](docs/04-task-templates.md), [docs/05-weekly-reports.md](docs/05-weekly-reports.md)

## Who this is for

- **New VAs** (0–2 years) who want AI automation without $500+ courses
- **Experienced VAs** tired of cobbling together scattered Notion templates
- **Anyone** who wants local-first, offline-capable AI workflows that respect privacy

## Why this manual exists

Virtual Assistants today waste 10+ hours weekly on manual tasks that AI can automate. The existing options are either:

- **Expensive certifications** ($500–$650) that teach generic tools, not AI
- **API-only guides** that require internet access and paid credits
- **Generic Notion templates** with no automation logic

This manual gives you five complete, offline-first workflows using free local models (Ollama) and free API tiers — with printable prompts and checklists you can use immediately, no subscription required.

The AI does the thinking. You do the one-time setup and the strategy. After that, the system runs itself.

## License

MIT License — Copyright (c) 2026 Asdale Dynamics, LLC. See [LICENSE](LICENSE) for details.

## Credits

Created by **Asdale Dynamics, LLC** (Indiana, formed Oct 2026).  
Founder: Dylan Asdale — registered nurse turned AI author.

The Massive AI Manual and hub site [dylanasdale.github.io](https://dylanasdale.github.io) explain AI "like a friend would": plain English, step by step, never condescending.

LLC focus: beginner-friendly AI education, books and guides, and practical tools that the LLC can publish or sell.

He wants:
- Substantive beginner manuals: AI tools, agents/MCP, local AI, free AI coding, GitHub, automation, privacy
- Open-source apps and templates: prompt tools, local-LLM utilities, MCP servers, agent skills
- Small-business and author tools: KDP/book publishing, marketing, reselling (eBay/Amazon), bookkeeping
- Accessible life-admin helpers: paperwork organizers, budgeting, low-energy productivity (ADHD-friendly)
- Healthcare-worker AI aids (education only, never medical advice)
- Fun extras: gaming (FFXIV) and chess tools

Style: clear, warm, polished, tested, local-first, no secrets or personal data.

## Quick-reference summary

| Item | Location |
|------|----------|
| 5 Markdown lessons | `docs/01–05-*.md` |
| 6 HTML pages | `html/index.html` through `html/05-*.html` |
| 5 prompt packs | `prompts/*.md` (print and run in Ollama) |
| 5 workflow checklists | `checklists/*.md` |
| Automated tests | `tests/test_manual.py` (run: `python3 tests/test_manual.py`) |
| License | `LICENSE` (MIT, Copyright (c) 2026 Asdale Dynamics, LLC) |

---

**AI explained "like a friend would":** plain English, step by step, never condescending. Built by Asdale Dynamics, LLC so you can automate your VA business, reclaim your time, and focus on the work you love.