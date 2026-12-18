# 01 — Client Onboarding

Welcome to your first automation. This lesson shows you how to set up a complete AI-powered client onboarding workflow that works entirely on your laptop — no API keys required. By the end, you'll have a repeatable process that saves 3–5 hours per new client and gives them a professional first impression.

## The Problem

You’re starting with a new client. Right now, onboarding looks like this:

1. Exchange 8–12 emails to collect forms, access, and preferences
2. Manually create accounts in 3–5 tools (CRM, project management, file storage)
3. Send a welcome packet with PDFs, links, and instructions
4. Manually set up the first task in your project manager
5. Remember to follow up in 7 days

Each new client takes 4–6 hours of manual work — and you do it every single time.

## The AI-Powered Solution

### Step 1: Create an Onboarding Questionnaire (Local AI)

You don’t need a form builder. Use a local LLM to generate a professional questionnaire tailored to your client’s industry.

Open your terminal and run:

```bash
# Install Ollama if you haven't already
brew install ollama  # macOS
# or: sudo apt install ollama  # Ubuntu/Debian

# Pull a small, fast model
ollama pull phi

# Generate a questionnaire — edit the fields as needed
ollama run phi "Generate a 10-question client onboarding questionnaire for a real estate virtual assistant. Include questions about: property types, listing frequency, preferred communication method, budget range, software already used, and goals for the next 6 months. Format as a clean Markdown form with a title and instructions at the top."
```

You’ll get a ready-to-send questionnaire in seconds. Edit it once, save it as `onboarding-questionnaire.md`, and you’re set for every new real estate client.

### Step 2: Automate Account Creation

Use the same local LLM to generate the exact account-setup steps for any tool.

```bash
ollama run phi "List the exact steps to create a new user account in Trello, Notion, and Gmail for a virtual assistant. Include: URL, username format, password requirements, and 2-factor setup. Format as a numbered checklist."
```

Save the output as `account-setup-checklist.md`. Now whenever you on-board a new client, you have the checklist ready.

### Step 3: Welcome Packet Template

Instead of writing a new welcome email each time, use a template that pulls in the client’s name and key info automatically.

Create `welcome-template.md`:

```
# Welcome to [Client Name]!

Hi [Client Name],

Welcome to [Your VA Business Name]! I'm excited to work with you.

## What Happens Next

Here’s our onboarding flow:

1. **[Fill out the questionnaire](onboarding-questionnaire.md)** — 10 minutes
2. **Account setup** — See the checklist: [account-setup-checklist.md](account-setup-checklist.md)
3. **First task** — I’ll create your first project task within 24 hours
4. **Follow-up** — I’ll check in after 7 days to see how things are going

## Quick Answers

- **Communication**: I’ll typically respond within 24 hours on [preferred channel]
- **Availability**: My standard hours are [your hours], but I handle urgent matters case-by-case

Send this as a Google Doc or PDF. The bracketed fields `[Client Name]` and `[Your VA Business Name]` stay — the client just fills their name, and you keep your business name.

### Step 4: First Task Automation

After the client fills out the questionnaire, use the answers to auto-create the first task.

Create `first-task-template.md`:

```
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

Now you just fill in the bracketed fields after the questionnaire is done — no thinking required.

### Step 5: 7-Day Follow-Up

Set a calendar reminder and use a pre-written check-in message.

Create `followup-template.md`:

```
# 7-Day Follow-Up for [Client Name]

Hi [Client Name],

Just checking in on how your first week is going! 

- Is there anything you’ve set up that’s working well?
- Any blockers or questions so far?
- Do you need any adjustments to how we’re collaborating?

Let me know — I'm here to help.

— [Your Name]
```

## Summary: Your Onboarding System

| Component | Artifact | Time Saved |
|-----------|----------|------------|
| Questionnaire | `onboarding-questionnaire.md` | 30 min per client |
| Account Setup | `account-setup-checklist.md` | 45 min per client |
| Welcome Packet | `welcome-template.md` | 20 min per client |
| First Task | `first-task-template.md` | 15 min per client |
| 7-Day Follow-Up | `followup-template.md` | 10 min per client |

**Total**: ~2 hours of unique content that saves 4–6 hours per new client. Do it once, use it forever.

## Your Turn

1. Run the Ollama commands above to generate your questionnaire and checklists
2. Save each output to the suggested filenames
3. Edit the templates with your specific business details (hours, communication preferences, etc.)
4. Test it: Create a mock onboarding using your own dummy client info and verify the flow works
5. Send the welcome packet to a friend or peer and time how long it takes them to understand the onboarding process

Done. You now have a repeatable, AI-powered onboarding system that works offline, costs nothing extra, and makes every new client feel like a VIP from day one.