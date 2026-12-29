# CI report

The final reply is the report. No emoji.

## Baseline

One row per job. Collapse a matrix into one row with count and min/p50/max. Times are p50, with p95 beside them when history exists.

| Job | Wait | Setup | Run | p50 / p95 |
|---|---|---|---|---|
| install | 12s | 40s | 8s | 60s / 95s |
| test matrix (10) | 6s | 35s | 220s | 262s / 308s; min 240s; max 366s |

Name the critical-path wall time with p50/p95, total runner minutes, the cache hit rate with sample size, and the success sample under the table. Local timings say `local`. Flag a regression against older history. If deploy data was unreadable, say so.

## Ranked fixes

Biggest expected critical-path wall save first. Each row has ID, severity, estimated savings, effort, and risk. Report `high` and `medium` here. Name runner-minute savings apart from wall savings.

| # | ID | Severity | Fix | Saves | Effort | Risk |
|---|---|---|---|---|---|---|
| 1 | ci-3-.github/workflows/check.yml | medium | Cache the dependency install | 40s p50 setup | Low | Low |

Mark a savings number as an estimate when it is not measured.

## Minor

Separate list of `low` items. Never blocks. Skip when empty.

## Owner approval

Separate list. Include paid services, secrets, account or runner changes, and coverage changes. Skip the list when empty.

## Done

Every finding cites measured numbers or is marked as an estimate.
