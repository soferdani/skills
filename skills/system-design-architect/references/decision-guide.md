# Decision guide

Walk this guide from top to bottom. For each item write **add** or **skip**, the reason, and the trigger that would change it. The thresholds are starting points, not facts. A measurement on the real system always wins.

## 1. Base shape

- **Default:** one deployable app (a modular monolith) + one managed Postgres.
- Organize the monolith in modules with clear borders (one folder per domain). This keeps a later split cheap.
- **Split out a service only when** one of these is true: a part needs a different deploy rhythm, a different team owns it, it needs very different scaling, or it needs isolation for security. "It is cleaner" is not a trigger.

## 2. Database model: relational or not

| Data looks like | Choose | Why |
|---|---|---|
| Records that refer to each other; you need joins, reports, constraints | **Postgres** (default) | Joins, transactions, constraints and mature tooling |
| Each record stands alone; access is always by one key; huge write volume | Key-value or document store (DynamoDB, MongoDB) | Simple lookups that scale out; you give up joins |
| Many-to-many links are the main question ("friends of friends", fraud rings) | Graph store, or Postgres with recursive queries first | Only when path queries are the core product |
| Semi-structured fields that vary per record | Postgres `jsonb` column | Keeps one database |

Postgres with `jsonb` covers most "we need flexible schema" cases. A second database type must have its own trigger.

## 3. Transactions and correctness (ACID)

**Add** when the product moves money, stock, seats, bookings, quotas, or anything two users can claim at once.

- Wrap each business action in one transaction.
- Use a unique constraint, a row lock (`SELECT ... FOR UPDATE`) or a version column to stop double claims.
- Give every write that a client can retry an **idempotency key**, so a retry does not charge twice.
- Write a test with two requests at the same time.

**Writes to outside systems** (a CRM, an email, a payment) have no shared transaction with your database. A crash between "write outside" and "record it" causes a duplicate on retry. Guard:

1. **Claim before act:** insert a row with a unique key (`flow + external id`) and status `claimed`, *before* the outside write.
2. **Leave a marker** in the outside system (for example the source message id in a hidden column). Before you create, search for the marker.
3. A claim that is old and not `done` goes to a human, never to an automatic retry.

## 4. Indexes

- Add an index for each of the top queries (by how often they run). Check each one with `EXPLAIN`.
- Each index costs disk space and slows every write to that table. Do not index "just in case".
- Trigger to revisit: a key query over ~100 ms, or a table that grows past a few million rows.

## 5. Storage engine (only for write-heavy or special loads)

- **B-tree engines** (Postgres, MySQL): good for read-heavy loads and updates in place. The default.
- **LSM-tree engines** (Cassandra, ScyllaDB, RocksDB-based stores): good for very high write rates of append-style data (events, logs, sensor data). Reads can cost more.
- Both rely on a **write-ahead log** to survive a crash. The design still needs backups and a tested restore.
- Trigger for LSM: sustained writes that one tuned Postgres cannot hold, measured, not guessed.

## 6. Cache

- **Skip** at first. Fix slow queries with indexes before you cache.
- **Add** (Redis or similar) when the same data is read again and again, and the database is busy with those reads, or a latency target is missed after indexing.
- Cost: stale data and invalidation bugs. Write down for each cached thing: the key, the time to live, and what clears it.

## 7. Background jobs and queues

- **Add a job queue** when a step is slow (more than ~1 second), calls an outside service, can fail and retry, or must smooth a spike (emails, PDFs, imports, AI calls, webhooks).
- Start with a queue backed by the database you already have (for example pg-boss or Graphile Worker for Node, or a Redis-backed queue if Redis is already there).
- **Event streaming (Kafka and similar)** only when several consumers need the same stream of events, or you must replay history. It is heavy to run.

## 8. Search

- Start with Postgres full-text search or trigram matching.
- **Add a search engine** (Elasticsearch, OpenSearch, Meilisearch, Typesense) when users need ranking, typo tolerance or facets over many documents, and Postgres cannot meet the latency target. Keep Postgres as the source of truth and sync to the search engine.

## 9. Scaling out

In this order, and only on a measured trigger:

1. **Bigger database instance** - cheapest step, buys time.
2. **More app instances** behind a load balancer. Needs a stateless app: sessions in the database or a cookie, files in object storage.
3. **Read replicas** - when reads dominate and the primary is busy. Cost: replica lag. A user may not see their own write, so read-your-own-writes paths go to the primary.
4. **Cache** - see section 6.
5. **Partitioning / sharding** - last. Only when one primary cannot hold the writes or the data. Pick the shard key from the main access pattern (often the tenant or customer id). Cross-shard queries become hard.

## 10. Specialized stores

Add one only when the main database cannot do the job at the needed size:

| Need | Start with | Move to |
|---|---|---|
| Time series (metrics, sensors) | Postgres table with time index, or TimescaleDB | InfluxDB or similar |
| Analytics over large data | Postgres read replica or materialized views | ClickHouse or a warehouse (BigQuery, Snowflake) |
| Vector search for AI | `pgvector` | A dedicated vector store |
| Files and media | Object storage (S3-compatible) from day one | - |

## 11. How services talk

- Inside a monolith: function calls. The cheapest and safest.
- Public API: **REST + JSON**, with a written contract (OpenAPI). The default.
- Internal service-to-service at high volume, or strict typed contracts: **gRPC + Protobuf**.
- Events on a stream: a schema format with versions (Avro or Protobuf with a schema registry).
- **Work that does not need an answer now goes through a queue**, not a direct call.
- Change APIs in a backward-compatible way: add fields, never rename or remove without a version.

## 12. Why systems break, and the guard for each

| Failure | Guard |
|---|---|
| Hardware or cloud zone fails | Managed database with automated failover from Tier 1; backups with a tested restore |
| Software bug | Tests in CI; staging; small releases |
| Human error (a bad config, a wrong delete) | Infrastructure as code; least-privilege access; soft delete for key data; point-in-time recovery |
| AI-written code | Small pull requests; tests required; human or second-agent review; the build plan forbids components outside the design |
| Outside service is slow or down | Timeouts, retries with backoff, a circuit breaker, a queue in front |
| Traffic spike or abuse | Rate limits; a CDN; autoscaling for the stateless app |
| The scheduler or job runner stops | A watchdog **outside** the system (a dead-man's switch that alerts when the pings stop). A system cannot report its own death |

## 13. Ship safely

- Environments: local → staging (same shape as production, smaller) → production.
- Release behind **feature flags** or as a **gradual rollout** (a small share of users first).
- **Rollback in under 10 minutes**: redeploy the previous version. Database migrations must be backward compatible (expand, migrate, contract) so the old code still runs.
- **Monitoring** from day one: latency, traffic, errors, saturation, with one alert for each. Logs with a request id. Error tracking.

## 14. Plan limits (free and entry plans)

Small products hit plan limits long before they hit load. Read them from the vendor page on the day. Never quote them from memory.

| Limit | Typical effect | Guard |
|---|---|---|
| Database size cap | writes fail or the database goes read-only | retention or roll-up jobs; alert at 70% |
| Pause when idle | the app is down after a quiet week | a scheduled job keeps it active, plus the outside watchdog |
| No automatic backups | a bad day loses everything | your own nightly dump, encrypted, plus a monthly restore test |
| Number of schedules or cron jobs | new flows cannot get a schedule | one dispatcher schedule that fans out |
| Included credits or minutes | jobs stop when the credit runs out | an alert at 80% of the credit |
| Non-commercial terms (some free hosting) | a client product breaks the terms | the paid plan from the first paying client |
| Number of projects | no separate staging database | a staging tenant + shadow mode, written down as a known gap |

Write the upgrade trigger for each limit in the "Scale-up triggers" table.
