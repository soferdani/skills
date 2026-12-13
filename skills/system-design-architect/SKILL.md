---
name: system-design-architect
description: Designs the architecture of a software product before anyone builds it. Interviews the user about the product (users, scale, data shape, money flows, downtime tolerance, team, budget) in short rounds with a recommended default for each question, does back-of-envelope math, picks the simplest architecture that holds the next order of magnitude, and writes two files - a design doc with Mermaid diagrams for humans and a phased build plan for the agents that will implement it. Use when asked to design a system, plan an architecture, pick a database or a stack, "how should I build this", plan for scale, or prepare a design for coding agents.
---

# System Design Architect

AI can write the code. It cannot decide what the system must survive. This skill makes those decisions first: how many users, what data, what must never break. Then it draws the design and hands the builders a plan they can follow without guessing.

Method: the main ideas of Martin Kleppmann, *Designing Data-Intensive Applications* (reliability, scalability, maintainability; data models; transactions; storage engines; encoding and dataflow), turned into a working procedure in new words. Each component must earn its place with a written trigger.

## Settings (edit these lines for your setup)

- **Output folder:** `docs/architecture/` in the target repo. Without a repo, save next to the project note, or in the current folder.
- **File names:** `DESIGN.md` (for humans) and `BUILD-PLAN.md` (for implementing agents).
- **Date:** read it from the system clock. Never guess it.
- **Language:** short sentences, active voice, plain words. One idea per sentence.
- **Diagrams:** Mermaid. GitHub, Obsidian and most editors render it, and agents can read it as text.
- **Never edit the user's own sentences** in an existing note. Only append one pointer line.

## Workflow

1. **Read first.** Look for facts before you ask: the project note, the repo README, `package.json` or other manifests, existing schema files, past experiment notes. Every fact you find is one question less. **If a brief or design already exists**, its decisions are inputs: do not reopen them. Write only what is missing (numbers, guards, limits, tasks), give new decisions their own prefix (for example S1, S2) so they do not clash with the old ones, and save next to the existing source. Never start a second source of truth.
2. **Interview in rounds.** Use `references/questions.md`. At most 4 questions per round, one round at a time. Each question has a recommended default, so "I don't know" is a full answer. Use the AskUserQuestion tool when it exists; put the default first and mark it "(Recommended)". Skip any question that the context already answers. Stop when you can decide; you do not need all five rounds.
3. **Restate the profile.** Make one table: fact, value, source (`user` / `found` / `assumed`). If more than 3 facts are `assumed`, show it and ask one yes/no: "Is this right?" Otherwise put it in the design doc and go on.
4. **Do the math.** Back-of-envelope numbers (formulas below). Name the tier.
5. **Decide.** Walk `references/decision-guide.md` from top to bottom. For each component write **add** or **skip**, and the trigger that would change the answer. Record each real choice as a decision row.
6. **Draw.** Mermaid diagrams, at most 12 boxes each (see "Diagrams").
7. **Plan for the builders.** Fill `assets/build-plan-template.md`. Small tasks, each with files, acceptance criteria and a test.
8. **Check.** Run the checklist at the end of this file. Write the result into the design doc, including the lines that fail.
9. **Save and report.** Save both files. Reply with one screen: the shape in one sentence, the main diagram, the 3 biggest decisions, the biggest risk, the file paths. Offer a one-page HTML visual if the design has more than one service.

## The rule that drives every decision

**Design for the next order of magnitude, not for the dream.** If the product has 500 users, design for 5,000. Write down what changes at 50,000 as a trigger in the "Scale-up triggers" table, but do not build it now. A monolith on one managed Postgres carries most products much further than people expect.

If the product is not validated yet (no paying user, no pilot), say so at the top of the design. Then design the smallest system that can run the test.

## The math (back-of-envelope)

$$\text{avg QPS} = \frac{\text{DAU} \times \text{actions per user per day}}{86{,}400}$$

$$\text{peak QPS} = \text{avg QPS} \times \text{peak factor} \quad (\text{default } 5;\ 10\text{+ for spiky events})$$

$$\text{storage per year} = \text{new records per day} \times \text{bytes per record} \times 365 \times \text{copies}$$

Split reads and writes when the mix is known. Round to one significant figure. Show the inputs and mark each one `user`, `found` or `assumed`.

**Check the plan limits too.** For a small product, free and entry plans break long before load does: database size, pausing when idle, no backups, number of schedules, included credits. Read the limits from the vendor's page on the day, and design around them (see `references/decision-guide.md`, section 14).

**Tiers** (starting points only, not facts; a load test on the real stack wins over this table):

| Tier | Rough size | Default shape |
|---|---|---|
| 0 | < 1k DAU, < 10 peak QPS | One app service + one managed Postgres. Daily backups. One region |
| 1 | 1k-100k DAU, 10-500 peak QPS | 2+ stateless app instances behind a load balancer, managed Postgres with point-in-time recovery, CDN for static files, a job queue for slow work |
| 2 | 100k-10M DAU, 500-50k peak QPS | Tier 1 + cache, read replicas, background workers, a search engine if needed, a partitioning plan on paper |
| 3 | > 10M DAU or > 50k peak QPS | Sharding, multi-region, specialized stores. Flag it: this needs an experienced team, not only a plan |

## The three qualities and their trade-off

- **Reliability:** it keeps working when parts fail (hardware, bugs, human error, AI-written code).
- **Scalability:** it keeps working when load grows.
- **Maintainability:** people and agents can change it safely next month.

They pull against each other. Ask which one matters most **now**. For an early product the answer is nearly always maintainability, with reliability only where money or data loss is involved. Write the answer in the design doc.

## Diagrams

Make these, in this order. Each one at most 12 boxes. Label every arrow with what flows on it (`HTTPS JSON`, `SQL`, `job`, `event`).

1. **Context** - the system as one box, the users and the outside systems around it (`flowchart LR`).
2. **Containers** - the apps, databases, queues and outside services inside the system (`flowchart LR`).
3. **Key flows** - one `sequenceDiagram` for each of the top 1-3 user actions. Show where the transaction starts and ends.
4. **Data model** - an `erDiagram` of the core tables with keys. List the indexes and constraints below it.
5. **Ship path** - optional: dev → staging → gradual rollout → production, with the rollback path.

Keep diagram text plain: no HTML in Mermaid labels, and quote labels that have special characters.

## The build plan is for agents

Agents follow text literally. They also add things nobody asked for. So the build plan:

- names the exact stack and versions, and the repo layout;
- forbids components that are not in the design ("do not add Redis, Kafka or a new service; propose it in the PR text instead");
- gives each task an ID, the files it touches, what it depends on, acceptance criteria and the test that proves it;
- keeps each task to one pull request and about one day of work;
- starts with a **walking skeleton**: the thinnest end-to-end path, deployed to staging, before any feature;
- puts money, inventory and booking logic behind transactions, constraints and idempotency keys, with a test for two requests at the same time;
- gives each task an **owner** when the repo has no-touch areas (for example: core and migrations = the lead; flows = agents).

## Checklist (write the result into the design doc)

- [ ] Every number has a source: `user`, `found` or `assumed`.
- [ ] Every component has a trigger: why it is in, or what would bring it in.
- [ ] The design holds 10x today's load. The 100x changes are in "Scale-up triggers", not built.
- [ ] Each of the top flows has a sequence diagram.
- [ ] Money, stock and booking writes use transactions, a unique constraint or lock, and idempotency keys.
- [ ] A write to an outside system (CRM, email, payment) cannot happen twice after a crash or retry.
- [ ] Something outside the system detects a silent stop (the scheduler cannot report its own death).
- [ ] The plan limits (size, pausing, backups, schedules, credits) are listed, with the trigger to upgrade.
- [ ] Indexes exist for the top queries, and each index has a reason.
- [ ] Backups exist, and a restore test is a task in the build plan.
- [ ] Rollback takes less than 10 minutes, and the build plan says how.
- [ ] Monitoring covers latency, traffic, errors and saturation, with one alert for each.
- [ ] Personal data is listed: which fields, where they live, who can read them, the retention.
- [ ] Secrets live in a secret store or environment variables, never in the repo.
- [ ] Each build task has acceptance criteria and a test, and fits in one pull request.
- [ ] Open questions are listed with a default, so the work can start today.

## Do not

- Do not add a cache, a queue, a search engine, a second database or a microservice without a trigger in numbers.
- Do not choose NoSQL "for scale" when the data has relations. Postgres is the default until a trigger says otherwise.
- Do not trust public benchmarks as facts. Name the source and mark the number `assumed`. Prefer a small load test.
- Do not hand the builders a diagram without the build plan, or a build plan without acceptance criteria.
- Do not write more than one screen in the chat reply. The detail lives in the files.

## Related skills

- `lean-canvas` (in this repo) - to find the riskiest business guess before you design for scale.
