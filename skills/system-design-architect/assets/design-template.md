# <Product> - System Design

Date: <YYYY-MM-DD> · Status: draft · Tier: <0-3> · Most important quality now: <reliability | scalability | maintainability>

> Validation status: <validated with N paying users | pilot | not validated yet - this design serves the test only>

## 1. One screen (for humans)

- **What we build:** <one sentence>
- **Shape:** <for example: one Node app + managed Postgres + a job queue in the same database>
- **Main diagram:** see section 4.
- **The 3 biggest decisions:** <decision 1> · <decision 2> · <decision 3>
- **Biggest risk:** <one line, and the guard>
- **What we do not build yet:** <cache, search engine, ...> - see "Scale-up triggers".

## 2. Product profile (inputs)

| Fact | Value | Source |
|---|---|---|
| Users per day, now / in 12 months | | user / found / assumed |
| Actions per user per day | | |
| Peak pattern and factor | | |
| Data shape | | |
| Money, stock or bookings | | |
| Read / write mix | | |
| Downtime tolerance | | |
| Data loss tolerance | | |
| Latency target, main action | | |
| Region and personal data | | |
| Team and who runs it | | |
| Budget per month | | |
| Fixed stack and integrations | | |

## 3. Numbers

$$\text{avg QPS} = \frac{<\text{DAU}> \times <\text{actions}>}{86{,}400} = <x>$$

$$\text{peak QPS} = <x> \times <\text{factor}> = <y>$$

$$\text{storage per year} = <\text{records/day}> \times <\text{bytes}> \times 365 \times <\text{copies}> = <z>$$

Tier: <n>, because <one line>.

## 4. Architecture

### Context

```mermaid
flowchart LR
    user["User"] -->|HTTPS| sys["<Product>"]
    sys -->|API| ext["Outside service"]
```

### Containers

```mermaid
flowchart LR
    user["Browser / app"] -->|HTTPS JSON| app["App (monolith)"]
    app -->|SQL| db[("Postgres")]
    app -->|job| q["Job queue"]
    q --> worker["Worker"]
    worker -->|API| ext["Outside service"]
    app -->|files| obj[("Object storage")]
```

## 5. Key flows

### Flow 1: <name>

```mermaid
sequenceDiagram
    participant U as User
    participant A as App
    participant D as Postgres
    U->>A: POST /<action> (idempotency key)
    A->>D: BEGIN
    A->>D: write
    A->>D: COMMIT
    A-->>U: 201 Created
```

## 6. Data model

```mermaid
erDiagram
    CUSTOMER ||--o{ ORDER : places
    ORDER ||--|{ ORDER_ITEM : contains
```

| Table | Key constraints | Indexes (and why) |
|---|---|---|
| | | |

## 7. Decisions

| # | Decision | Options considered | Why this one | Trade-off we accept | Revisit when |
|---|---|---|---|---|---|
| D1 | | | | | |

## 8. Component list

| Component | Add / skip | Reason | Trigger to change |
|---|---|---|---|
| Cache | | | |
| Job queue | | | |
| Search engine | | | |
| Read replica | | | |
| Second database type | | | |
| Separate services | | | |

## 9. Failure and safety

| What fails | Effect on users | Guard |
|---|---|---|
| | | |

Personal data: <fields · where stored · who can read · retention>

## 10. Ship safely

- Environments: <local → staging → production>
- Release: <feature flags / gradual rollout>
- Rollback: <how, and target time>
- Monitoring: <latency, traffic, errors, saturation · tool · alerts>
- Backups: <how often · restore test date>

## 11. Scale-up triggers

| When this happens (measured) | Do this |
|---|---|
| Main query p95 > <x> ms after indexes | Add cache for <what> |
| DB CPU > 70% for a week, mostly reads | Add a read replica |
| | |

## 12. Open questions

| Question | Default we use until answered | Who answers |
|---|---|---|
| | | |

## 13. Checklist result

<paste the checklist from the skill with each line ticked or marked as failed, with one line why>
