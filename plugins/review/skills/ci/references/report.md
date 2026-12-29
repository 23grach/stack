# CI report

The final reply is the report. No emoji.

## Baseline

One row per job. Times are p50, with p95 beside them when history exists.

| Job | Wait | Setup | Run | p50 / p95 |
|---|---|---|---|---|
| install | 12s | 40s | 8s | 60s / 95s |

Name the critical path, the cache hit rate, and the sample size under the table. Local timings say `local`.

## Ranked fixes

Biggest expected time save first. Each row has estimated savings, effort, and risk.

| # | Fix | Saves | Effort | Risk |
|---|---|---|---|---|
| 1 | Cache the dependency install | 40s p50 setup | Low | Low |

Mark a savings number as an estimate when it is not measured.

## Owner approval

Separate list. Include paid services, secrets, account or runner changes, and coverage changes. Skip the list when empty.

## Done

Every finding cites measured numbers or is marked as an estimate.
