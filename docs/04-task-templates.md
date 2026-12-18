# 04 — Task Templates

You spend hours each week recreating the same task structure: the same status categories, the same assignees, the same checklists, the same due dates. This lesson gives you a library of AI-generated task templates you use once and reuse forever — offline, with zero setup each time.

## The Problem

A VA typically manages 20–40 active tasks across 3–5 clients. Each task goes through the same lifecycle:

- Create task with title
- Add description with the same structure
- Set status: To Do → In Progress → Blocked → Done
- Assign to self or client
- Add checklist items that repeat
- Set due dates following the same pattern
- Move between status columns on the 1st and 15th

Right now, you copy-paste from a previous task or recreating from scratch in your project manager (Asana, Trello, ClickUp, Notion). That’s 2–3 hours weekly just on task admin.

## The AI-Powered Solution

### Step 1: Define Your Task Taxonomy

Before generating templates, define the categories of tasks you create most often. Write them down:

**My Task Categories:**
- Client onboarding tasks
- Content / newsletter production
- Social media scheduling
- Client reporting
- Administrative (travel, expenses, invoicing)
- Product launches
- Quarterly reviews
- Feedback / revision cycles

### Step 2: Generate a Master Task Template Library

Use Ollama to create full task templates for each category, including description structure, checklist, status flow, and due date pattern.

```bash
# Content production task template
ollama run phi "Create a complete task template for a content production task in a project management tool. Include: title, description with all needed subsections (objective, format, target audience, deadline, keywords, brand voice, deliverables), checklist (draft, edit, approve, publish, promote), status flow (To Do → In Progress → Review → QA → Done), due date pattern, and tags. Format as Markdown with clear section headers."

# Client reporting task template
ollama run phi "Create a complete task template for a monthly client reporting task. Include: title, description with sections (executive summary, metrics, wins, challenges, next steps), checklist (data pull, analysis, formatting, send), status flow, due date (5th of month), and tags. Format as Markdown."
```

Save each output. Rename them:
- `content-production-task.md`
- `client-reporting-task.md`

Add more for each category you defined.

### Step 3: Build Task Creation Checklist

For every task you create, use this AI-generated checklist so nothing gets missed.

Create `task-creation-checklist.md`:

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

### Step 4: Status Flow Automation

Use templates to move tasks between statuses without thinking.

Create `status-flow.md`:

```markdown
# Task Status Flow — Use Every Time

## To Do → In Progress
**Trigger:** I’m starting work on this task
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

### Step 5: Due Date Patterns

Define a template for due dates based on task type. Use this prompt:

```bash
ollama run phi "Create due date patterns for common VA task types. For each type, specify: default lead time, how to adjust for urgency, and example dates. Types: client onboarding task (1 week lead), content piece (3 day lead), client report (5 day lead), admin task (2 day lead). Output as a table."
```

Save as `due-date-patterns.md`.

## Summary: Your Task Template System

| Component | Tool | Time Invested Once | Weekly Time Saved |
|-----------|------|-------------------|-------------------|
| Template Library | Ollama | 30 min per category | — |
| Task Creation Checklist | Template | 5 min per task | — |
| Status Flow | Template + PM tool | 5 min per transition | — |
| Due Date Patterns | Template | 5 min per type | — |
| Weekly Admin | Checklist | — | 120+ min |

**Total setup**: ~35 minutes per template category. **Weekly admin savings**: 2+ hours per client with 20+ tasks.

## Your Turn

1. List your 5–8 most common task categories
2. For each, run the Ollama template generation prompt
3. Save each output with a descriptive filename
4. Create the task creation checklist (`task-creation-checklist.md`)
5. Set up the status flow in your project management tool
6. Test it: Create a real task using only your templates and checklist — time it and note what’s easier vs. your old method

You now have a complete task management system that works the same way every time — no more reinventing the wheel, no more missed steps, no more 2+ hours weekly lost.