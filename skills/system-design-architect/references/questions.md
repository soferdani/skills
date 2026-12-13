# Question bank

Ask in rounds. At most 4 questions per round. Look up facts before you ask. Skip what the context already answers. Each question has a default: if the user does not know, use it and mark the fact `assumed`.

Ask in plain words. "How many people use it on a normal day?" is better than "What is your DAU?"

## Round 1 - What and who

| Question | Why it matters | Default |
|---|---|---|
| What does the product do, in one sentence? | Sets the scope of everything else | - (must answer) |
| Who uses it: the public, staff of one business, other systems? | Public users bring spikes and abuse; staff bring business hours; systems bring steady load | Staff of small businesses |
| What are the 3 most important things a user does? | These become the key flows and the first tests | - (must answer) |
| What stage is it: prototype, pilot with real users, production? | Sets how much reliability to pay for now | Pilot |

## Round 2 - Scale

| Question | Why it matters | Default |
|---|---|---|
| How many people use it on a normal day, now and in 12 months? | Drives the math and the tier | 100 now, 1,000 in 12 months |
| How often does one user act per day (page views, saves, uploads)? | Turns users into requests per second | 20 actions |
| When are the peaks: business hours, evenings, one big event, random? | Sets the peak factor | Business hours, peak factor 5 |
| Does it store files, images, audio or video? How big? | Files go to object storage, not the database | Small files only, < 5 MB |

## Round 3 - Data and correctness

| Question | Why it matters | Default |
|---|---|---|
| Is the data linked (customers, orders, items that refer to each other) or does each record stand alone? | Linked data → relational (Postgres). Standalone records with fixed lookups → a document or key-value store can fit | Linked |
| Does it move money, stock, seats or bookings? | These need transactions, locks and idempotency, or two users win the same thing | No |
| Mostly reading or mostly writing? | Read-heavy → indexes, cache, replicas later. Write-heavy (logs, sensors, events) → append-friendly storage | Mostly reading |
| Does it need text search, reports or dashboards over a lot of data? | May need full-text search or a separate analytics store later | Simple search and simple reports |

## Round 4 - Quality bar

| Question | Why it matters | Default |
|---|---|---|
| If it is down for one hour, what happens? (annoying / lost money / danger) | Sets the availability target and the cost of redundancy | Annoying |
| How much data can you lose in a crash: none, 5 minutes, 1 day? | Sets backups, point-in-time recovery, replication | 5 minutes |
| How fast must the main action feel? | Sets the latency target for the key flows | Under 1 second |
| Where are the users, and is there personal, health or payment data? | Region, privacy law (GDPR, Israeli privacy law, HIPAA, PCI), encryption, retention | One country; personal data yes; no health or card data |

## Round 5 - Constraints

| Question | Why it matters | Default |
|---|---|---|
| Who builds it and who runs it: you, a small team, AI agents, a mix? | Fewer people → managed services and fewer moving parts | One person with AI agents |
| What is the monthly budget for hosting? | Rules out some options | Up to $100 a month |
| What stack or cloud is fixed already, and what must it connect to? | Integrations often shape the design more than scale does | None fixed |
| What is the deadline for the first real user? | Sets the size of phase 1 in the build plan | 4 weeks |

## After the rounds

Restate the answers as one profile table: fact, value, source. Ask one yes/no question: "Is this right?" Then go to the math.
