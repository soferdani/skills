# <Product> - Build Plan

For the agents (and people) who implement the design. Read `DESIGN.md` first. This file is the contract.

## Rules for implementing agents

0. The **Owner** column decides who may do a task. `lead` = touches a no-touch area (core, migrations, CI, secrets). `agent` = inside the feature folders.
1. Build only what `DESIGN.md` shows. Do not add a cache, a queue, a search engine, a database or a service that is not in it. If you think one is needed, write the reason in the pull request text and stop.
2. One task = one pull request. Keep it small enough to review in 15 minutes.
3. Every task ships with its test. A task without a passing test is not done.
4. Do not change the stack or a version without a decision row in `DESIGN.md`.
5. Database migrations are backward compatible: expand → migrate → contract. Old code must still run after each migration.
6. No secrets in the repo. Read them from environment variables.
7. Money, stock and booking writes: one transaction, a constraint or lock, an idempotency key, and a test with two requests at the same time.
8. When a task is unclear, use the default in "Open questions" in `DESIGN.md` and note it in the pull request.

## Stack

| Part | Choice | Version |
|---|---|---|
| Language / runtime | | |
| Web framework | | |
| Database | | |
| Job queue | | |
| Hosting | | |
| CI | | |
| Monitoring / errors | | |

## Repo layout

```
/src
  /modules
    /<domain-1>     # routes, service, data access, tests
    /<domain-2>
  /shared           # db client, auth, logging, config
/migrations
/tests
/docs/architecture  # DESIGN.md, BUILD-PLAN.md
```

## Interfaces

| Method | Path | Request | Response | Errors | Idempotent |
|---|---|---|---|---|---|
| | | | | | |

## Phases

### Phase 0 - Walking skeleton

The thinnest path from user to database and back, deployed to staging, with CI, logs and one alert.

| ID | Owner | Task | Files | Depends on | Acceptance criteria | Test |
|---|---|---|---|---|---|---|
| P0-1 | lead | Repo, CI, lint, test runner | | - | CI runs on each pull request and fails on a failing test | CI run |
| P0-2 | lead | Database, first migration, health check | | P0-1 | `/health` returns 200 and checks the database | Integration test |
| P0-3 | lead | Deploy to staging, rollback script | | P0-2 | Deploy and rollback each take under 10 minutes | Run both once |
| P0-4 | lead | Logs with request id, error tracking, one alert | | P0-3 | A forced error shows up in error tracking and triggers the alert | Manual check, noted in the pull request |

### Phase 1 - Key flows

| ID | Owner | Task | Files | Depends on | Acceptance criteria | Test |
|---|---|---|---|---|---|---|
| P1-1 | | | | | | |

### Phase 2 - Hardening

| ID | Owner | Task | Files | Depends on | Acceptance criteria | Test |
|---|---|---|---|---|---|---|
| P2-1 | | Backup restore test | | | Restore to a fresh database works; time noted | Restore run |
| P2-2 | | Rate limits and timeouts on outside calls | | | | |
| P2-3 | | Load test at 2x the expected peak | | | p95 under the target in `DESIGN.md` | Load test report |

## Definition of done (each task)

- [ ] Acceptance criteria met
- [ ] Test written and passing in CI
- [ ] No component added outside `DESIGN.md`
- [ ] Migration is backward compatible (if any)
- [ ] Logs and errors visible for the new path
- [ ] Pull request text says what changed and how to roll it back
