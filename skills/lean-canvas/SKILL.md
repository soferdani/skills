---
name: lean-canvas
description: Builds a Lean Canvas for a business, offer or idea from the notes you already have. Nine blocks written as testable guesses, one customer segment per canvas, each line marked proven, signal or guess, and the riskiest guess turned into a cheap test. Use when asked for a lean canvas, a one-page business model, or to "canvas" a venture, an offer or a persona.
---

# Lean Canvas

A Lean Canvas is one page with nine blocks. It shows a business as a list of guesses, not as a plan. The value is not the filled page. The value is to see which guess is weakest and to test that one first.

Method: Ash Maurya, *Running Lean*. The Lean Canvas itself is his adaptation of Alexander Osterwalder's Business Model Canvas. This skill is a working procedure around his method, written in new words.

## Settings (edit these two lines for your setup)

- **Output folder:** `./` (where the canvas note is saved; use an inbox or review folder if you have one)
- **Date:** read the date from the system clock. Never guess it.

## Workflow

1. **Read first.** Read the base note, then the notes around it: personas, pricing, leads, past experiments. Build the canvas from what the notes know. Ask the user only for a block the notes cannot fill, at most three questions.
2. **Choose one segment.** One canvas describes one customer segment. If there are several candidates, build the canvas for the lead one and name the others in one line.
3. **Fill the nine blocks** in the order below. Mark each line with its evidence.
4. **Run the checklist.** Write the result into the note, including the lines that fail.
5. **Name the riskiest guess** and design the cheapest test for it.
6. **Save** the note and add one line to the base note that points to it. Never edit the user's own sentences in the base note; only append.

## Evidence marks

Each line gets one mark and names the source of its evidence.

| Mark | Meaning |
|---|---|
| proven | Real behavior: someone paid, signed, replied, or said it in a recorded call |
| signal | Small or indirect data: one reply, an estimate, a desk search |
| guess | Nobody outside the business has confirmed it |

Each number names its source. A public benchmark or market report is "signal" at best, never "proven". An estimate made by the agent is a guess or a signal, and the note says "estimate".

## The nine blocks (fill in this order)

| # | Block | The question | Limits |
|---|---|---|---|
| 1 | **Customer segment** | Who exactly? One person with one job | Named early adopters: aim for 5 real names. Fewer than 5: write the count |
| 2 | **Problem** | Which problems does this person have? | 3 at most. Each with **today's alternative** ("they live with it" is an answer) |
| 3 | **Unique value proposition** | Why is this different and worth attention? | One sentence: outcome + segment + what is different. No hype words |
| 4 | **Solution** | The smallest thing that solves each problem | 3 features at most. The rest is backlog |
| 5 | **Channels** | How does this person hear about it? | Only channels you can test in 4 weeks. Give the real numbers so far |
| 6 | **Revenue** | What do they pay, and how often? | See "Service business" below |
| 7 | **Cost** | What does one delivery and one sale cost? | See "Service business" below |
| 8 | **Key metrics** | Which numbers show the business is alive? | 3 at most. Real behavior only (paid, renewed, referred). Add a "not a metric" line |
| 9 | **Unfair advantage** | What can a rival not copy or buy? | Counts: insider access, an audience, data nobody else has, a name the buyers already trust. Does not count: hard work, a good team, being first, "AI", a lower price. If there is none, write **none yet** and one line on how to build one |

Customer and Problem are filled together. If the solution was written first, check that each feature maps to one of the three problems. Cut the features that do not.

## Service business

Many small businesses sell a service with a monthly fee, not software. Fill blocks 6 and 7 like this:

- **Revenue:** price of the first step, the monthly fee and its unit, and which prices a real customer has heard. A price no customer has heard is a guess.
- **Ceiling check:** number of customers in the segment times the monthly fee. Compare it with the owner's income goal, if the notes state one. State the inputs. If the customer count is unknown, say so. That is a finding.
- **Cost:** owner's days for one delivery, partner share, tools, and the cost of one sale in hours or messages (for example: 12 emails for 1 call).
- Do not ask for LTV, CAC or MRR unless the base note already uses them.

## Checklist (run before saving, write the result into the note)

- [ ] One segment, named. Not "businesses", not "everyone"
- [ ] 3 problems at most, each with today's alternative
- [ ] 5 named early adopters (or the real count)
- [ ] The value sentence names the outcome, the segment and the difference
- [ ] 3 features at most, each mapped to a problem
- [ ] At least one channel is testable in 4 weeks
- [ ] At least one price was said to a real customer
- [ ] 3 metrics at most, all real behavior
- [ ] Unfair advantage is honest ("none yet" passes; a generic moat fails)
- [ ] Each guess has an evidence mark
- [ ] The riskiest guess has a test with a metric, a threshold and a deadline

A failed line is not a reason to stop. It is a finding. Write it down.

## The riskiest guess

List the guesses the whole canvas rests on. Pick one. When two look equal, use this order:

1. Does this person have this problem, and does it hurt enough? (blocks 1 and 2)
2. Will they pay this price? (block 6)
3. Can you reach them? (block 5)
4. Can you deliver it and keep money? (blocks 4 and 7)

Then design the cheapest test: interviews, a batch of messages, a landing page, or a hand-delivered version of the service. Set the metric and the pass/fail threshold **before** the run. The metric must be real behavior (paid, replied, booked), not a vanity count. Build the test artifact itself (the message drafts, the page, the form), so the user's remaining step is send-sized: "send this to these 5 people".

If an experiment for this guess already exists, link it. Never move its threshold or deadline.

Name the second riskiest guess in one line. Do not build a test for it.

## Output file

Save to `{output folder}/{Business or offer} - Lean Canvas - {segment} ({YYYY-MM-DD}).md`.

```markdown
---
type: research
created: YYYY-MM-DD
tags: [lean-canvas, ai-draft]
source: lean-canvas skill, run on [base note]
---

# Lean Canvas: [Business], [segment]

**What the canvas shows** (3 or 4 lines, the result first)

## The picture
[the grid below]

## The blocks
[one short table per block: line, mark, source]

## Checklist
[the list above, ticked or failed, with the real counts]

## The riskiest guess
[the guess, why this one, the test, the metric and threshold, the second riskiest in one line]

## Your turn
[at most 3 send-sized lines]
```

**The picture.** Put the canvas grid at the top as an HTML table. Keep each cell to 3 short lines with its mark. Details go in the block tables below.

```html
<table>
<tr>
<td rowspan="2" width="20%"><b>2 · Problem</b><br>...</td>
<td width="20%"><b>4 · Solution</b><br>...</td>
<td rowspan="2" width="20%"><b>3 · Value proposition</b><br>...</td>
<td width="20%"><b>9 · Unfair advantage</b><br>...</td>
<td rowspan="2" width="20%"><b>1 · Customer segment</b><br>...</td>
</tr>
<tr>
<td><b>8 · Key metrics</b><br>...</td>
<td><b>5 · Channels</b><br>...</td>
</tr>
<tr>
<td colspan="2"><b>7 · Cost</b><br>...</td>
<td colspan="3"><b>6 · Revenue</b><br>...</td>
</tr>
</table>
```

## Rules

- One screen for the picture. No strategy essay around it.
- Short sentences, plain words.
- A canvas goes stale when a test comes back. On a rerun, update the existing canvas and add a dated line. Do not create a second canvas for the same segment.
- Advisory, never blocking. The canvas does not stop a build. It shows where the build rests on a guess.
