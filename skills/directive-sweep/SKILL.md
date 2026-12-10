---
name: directive-sweep
description: Finds instructions the user wrote inside their notes as "@claude" mentions, executes the ones not yet handled, and marks each one done with a callout. Use when the user says "sweep", "run my directives", "check my notes for @claude", or wants to work through inline instructions left in markdown notes.
---

# Directive Sweep

The user writes instructions to the agent inside their notes. A line with an @-mention of the agent is a **directive**. The instruction runs from the mention to the end of its paragraph. This skill finds the unhandled ones, does them, and marks them done.

Example of a directive inside a note:

```markdown
Met Priya about the pilot. @claude draft a one-page summary of what we agreed.
```

## Settings (edit for your setup)

- **Mention handle:** `@claude`. Match it loosely: any @-mention starting `@cl` followed by `a` or `u` (typos like `@cluade` or `@claud` count). Judge each hit in context.
- **Scope:** the whole notes folder, every time. Do not limit by modified date. Done-markers make a rescan free.
- **Skip:** `.git`, trash folders, archives, and any folder holding your own rules or docs about this convention (they contain the mention as an example).
- **Optional argument:** a folder path to narrow the sweep.

## 1. Find the mentions

```
grep -ril "@cl[au]" --include="*.md" . --exclude-dir=.git --exclude-dir=.trash --exclude-dir=archive
```

## 2. Find the unhandled ones

A mention clearly addressed to the agent is a directive. Code samples, email addresses and documentation about the convention are not.

A mention that already has a done-callout directly under it is **handled. Never run it again.** Everything else is live.

## 3. Execute

For each live directive:

- **Content work only.** Create, enrich or file notes, research, summarize, draft to a file. A directive that asks to change the system itself (automations, rules, folder structure, templates) gets a reply callout saying it needs a written proposal first. Offer to draft that proposal. Do not make the change.
- **Never rewrite the user's sentences.** Only append below them.
- Append the result **directly under the directive line**, using one of these:

```markdown
> [!tip] Claude: done (YYYY-MM-DD)
> One line: the result, and where the output lives.
```

```markdown
> [!warning] Claude: need input
> One line: what is unclear.
```

- If the directive is unclear, ask in the chat too. This is an interactive session.
- Read the date from the system clock. Never guess it.
- If there are more than about 8 live directives, list them first and confirm scope with the user.

## 4. Report

End with a short summary: directives found, executed, and waiting for input, one line each with the note name.

## Why done-markers

The callout is the only state. There is no database and no log file. Because a handled directive is visibly marked in the note itself, you can run the sweep as often as you like, from any machine, with any agent.
