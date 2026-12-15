# soferdani/skills

Six small skills and one rules template for people who run AI agents on a markdown notes vault, including an Obsidian Canvas board builder.

## Add it

| Where | How |
|---|---|
| Claude Code | `/plugin marketplace add soferdani/skills` then `/plugin install soferdani-skills@soferdani-skills` |
| Manual | Copy `skills/<name>` into `~/.claude/skills/` |
| Other assistants | Paste the `SKILL.md` as instructions or a system prompt |

## What is inside

| Skill | What it does | When to use it |
|---|---|---|
| `lean-canvas` | Builds a one-page Lean Canvas where every line is marked proven, signal or guess, then designs the cheapest test for the riskiest guess | You have a business idea or offer and want to know which part to test first |
| `technical-pricing` | Turns vague technical work into a quote: cost floor, pricing model, price options, wording for the client | You must price a project, a retainer or a diagnostic |
| `people-coach` | Picks 2 or 3 Dale Carnegie principles and writes the exact words to say, plus the sentence to avoid | You must give feedback or have a hard conversation soon |
| `directive-sweep` | Finds `@claude` instructions you wrote inside notes, does them, marks each one done with a callout | You leave instructions for the agent in your notes |
| `system-design-architect` | Asks short questions about the product (users, data, money, downtime, team), does the math, and writes a design doc with Mermaid diagrams plus a step-by-step build plan for coding agents | You are about to build an app, or hand one to AI agents, and want the design decided first |
| `obsidian-canvas` | Builds Obsidian Canvas boards (`.canvas`, JSON Canvas) — project boards, mind maps, idea maps — with live notes, images and color-coded zones, checks the file for broken links and overlaps, and can export one image for Apple Freeform | You want a visual overview of a project in Obsidian without arranging cards by hand |

There is also `templates/AGENT_RULES.template.md`. It holds hard rules, a degraded mode for weaker models, and a recovery guide for an agent that works in a git-backed notes vault. Copy it to your vault root and fill in the settings.

## See one run

You run a 10-person web agency. You say:

```
Use lean-canvas on my idea: a fixed-price monthly site-care plan for dental clinics.
```

The skill reads your notes, picks one segment, and returns something like this (trimmed):

```
Lean Canvas: Site-care plan, owner-run dental clinics (1 to 3 chairs)

2 Problem
  - Site breaks or goes stale; nobody owns it (today: the owner's nephew)  [signal]
  - Booking form sends leads to a dead inbox (today: they never notice)     [guess]
6 Revenue
  - Setup 600, then 120 a month. Heard by 0 real customers.                 [guess]
  - Ceiling: 40 clinics x 120 = 4,800 a month. Clinic count is unknown.     [guess]
9 Unfair advantage
  - none yet. Build one: partner with a dental supply rep.

Riskiest guess: owners will pay a monthly fee for something they do not feel hurting.
Cheapest test: send 10 owners a free "your form is dead" check by email.
Metric: replies asking for the fix.   Pass: 3 of 10.   Deadline: 3 weeks.
Your turn: send the drafted email to the 10 names in the list.
```

Nothing is built yet. You have one guess to test and one email to send.

## Why these exist

One person built these while running agents daily on a markdown notes vault. Each skill earned its place by being used. The rules template comes from the times an agent did too much, or nothing at all. The Lean Canvas follows Ash Maurya's method. The people coach follows Dale Carnegie's principles. The pricing skill was written with a skill-creator tool and then edited by hand through real quotes. The system design skill follows the main ideas of Martin Kleppmann's *Designing Data-Intensive Applications*.

## License

MIT. See `LICENSE`.

By Dani Sofer. More at https://www.soferdani.com
