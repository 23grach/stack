# CI measurement

Tool names are examples. Use the target's own run history, job timestamps, step timestamps, and logs.

## Buckets

- Wait: queued to job start. Use the job's queued timestamp and the job's start timestamp. Do not use run start when it hides runner pickup.
- Setup: checkout, toolchain, cache restore, and dependency, apt, or browser install.
- Run: every step after setup.

Read the split from job and step timestamps. Open logs when a step name hides the slow command.

## Sample

Use the last ~20 successful runs of the current workflow shape on the default branch, plus the latest run. If the default branch has no runs, sample the current shape on the branches that do run it, and say so. Drop failures and cancels from the success percentiles. Report the sample size.

Also compare that window with older history. Flag a regression when the latest run or the current shape is slower. An all-history median must not hide a new slow path.

A job that hits its timeout is a failure, not a cancel. Treat `timeout-minutes` cancels as failures.

## Cache

Read cache restore lines in job logs and deploy build logs. Count restored versus skipped or missing. Report hit rate with the sample size, for example `12/20`. Measure CI cache and deploy build cache as separate rates.

## Tests

When the reporter prints no per-test times, use per-shard or step times. List "enable a timing reporter" as a fix. Check worker and parallelism settings, including `workers=1`.

## Matrix

Collapse matrix jobs into one row with count and min/p50/max. Do not emit one row per matrix job.

## Time

Report critical-path wall time and total runner minutes separately. Never mix them. Rank by critical-path wall time first. Name runner-minute savings apart from wall savings.

## Deploy

If deploy config exists, deploy builds are a required check. Read build time, cache restore or skip, and preview frequency. If the data was unreadable, say so.
