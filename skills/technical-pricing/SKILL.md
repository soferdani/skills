---
name: technical-pricing
description: Research market pricing and build proposal-ready pricing for technical services such as AI automation, software development, diagnostics, integration work, technical advisory and retainers. Use when setting rates, comparing market prices, packaging an offer, pricing a client project, defending margins, or turning vague technical work into a quote with customer-facing wording.
---

# Technical Pricing

Build pricing that is commercially sane, competitive and easy to explain to a client. Prefer pricing logic over guesswork. Keep internal decision support separate from customer-facing wording.

If the answer depends on current market rates, competitor offers or regional norms, search the web for live sources before recommending numbers.

## Inputs to collect first

Ask the user for these once, in one message. Do not invent them.

- Currency and region
- **Cost floor:** the hourly rate below which the work loses money
- **Target rate:** the normal quoted hourly rate
- Rate bands, if any, for small tasks and for urgent or advisory work

If the user cannot give a floor, derive one: (yearly income goal + yearly costs) divided by realistic billable hours (usually 800 to 1,200 a year, not 2,000). State the result as an assumption.

## Workflow

1. **Classify the work** into one primary category: diagnostic or discovery; technical specification; scoped implementation; development-heavy custom build; advisory or architecture; support or optimization retainer.
2. **Gather the minimum pricing inputs.** Only what changes the price: client type, scope clarity, expected hours or sprint size, technical risk, urgency, support expectations, and whether third-party fees are in or out.
3. **Calculate an internal floor before quoting.** Separate the hard floor, the target rate and the stretch rate. The floor is an internal survival number. It is never the default quoted rate.
4. **Research live market signals when needed.** Prefer direct competitor pricing pages, official service pages, credible local agencies and current regional data. Mark what was observed and what was inferred. Treat public rate surveys as starting points, and say where each number comes from.
5. **Choose the pricing model.** Use the simplest one that fits: fixed fee for clear scopes; hourly for advisory, troubleshooting or uncertain work; capped discovery for vague requests; retainer for ongoing optimization or support. Do not start with full custom-build pricing when the scope is vague. Sell a paid diagnostic first unless clarity is already high.
6. **Apply the heuristics** below.
7. **Present the quote in layers:** internal pricing logic, recommended quote, lower-risk fallback option, customer-facing wording.

## Heuristics

- Discount predictability and volume, not complexity.
- Do not lower the rate just because the scope is bigger if the systems are messy.
- Separate implementation from strategy.
- Keep third-party software and API costs separate from your fee.
- Add buffers for urgency, legacy systems and hidden business rules.
- If the work is tiny, enforce a minimum ticket or a 3 to 4 hour block.
- If the client asks for "AI" with no use case, reframe around process and outcome.

**Use fixed pricing when** the workflow is clear, dependencies are known, acceptance criteria are easy to state, and the work fits a sprint or package.

**Use hourly pricing when** the request is advisory, the problem is diagnostic, the systems are unclear, or the client expects to iterate while discovering the solution.

**Sell a diagnostic first when** the client is vague, the workflow is not mapped, the client says "we want AI" but cannot define the use case, or several solutions are possible and a price would be fake precision.

**Lower the hourly rate only when** the scope is large and predictable, the client commits to real volume, the work is repeatable, or the relationship has strategic value. Never lower it because the work is painful, urgent or risky.

## Edge cases

- Tiny tasks: minimum ticket or a 3 to 4 hour block.
- Urgent work: raise the rate or cut the scope.
- Legacy integrations: price as risk work, not commodity work.
- Live automations that keep running: attach a support option.
- Procurement-heavy client: offer phased options before cutting price.
- Client wants public pricing copy: suggest "starting from" wording or process-based wording, unless the user wants prices published.

## Output structure

Use this unless the user asks for another format:

```markdown
# Pricing Recommendation: [Offer or Client]

## Summary
## Assumptions
## Internal Economics
## Market Signals
## Recommended Pricing Model
## Price Options
## Edge Cases and Guardrails
## Customer-Facing Wording
## Negotiation Notes
```

## Working style

- Make the smallest reasonable assumptions and label them.
- Keep internal logic apart from what the client sees. Internal notes never go in the customer-facing section.
- Give one preferred recommendation, not several weak options.
- Write customer-facing wording in the client's language when that differs from the user's.
