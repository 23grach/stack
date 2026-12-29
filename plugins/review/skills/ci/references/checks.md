# CI checks

Report only these numbered checks. Finding ID is `ci-<n>-<path>[:symbol]`.

Score only checks that apply. Tool names are examples. Cite measured numbers, or mark the finding as an estimate.

1. **Repeated work.** The same install, build, lint, or test runs more than once in one pipeline or across jobs that could share an artifact. Repeated work on the critical path is a finding.
2. **Serial jobs.** Jobs that do not depend on each other still wait in a chain. The extra wait is the serial gap on the critical path.
3. **Uncached or oversized work.** Dependency install, image pull, compile, or test setup misses cache, or restores more than the job needs. Report the hit rate and the miss cost.
4. **Double triggers.** The same change starts the same suite twice, for example on push and on pull request. Count the duplicate runs.
5. **Cancel and path filters.** A newer commit does not cancel the in-flight run. Docs-only or unrelated path changes still run the full suite.
6. **Slow tests and shards.** A few tests dominate run time, or shards finish far apart. Report the slowest tests or the shard spread.
7. **Slow tooling.** Install, typecheck, lint, or compile is a large share of setup or run. Name the command and its time.
8. **Regenerated every build.** Codegen, assets, or images rebuild when inputs did not change. That work could be cached or skipped when inputs match.
9. **Undersized runners.** Queue wait or run time tracks a small machine, CPU, or memory limit. A larger runner is an owner decision when it changes cost.
10. **Deploy build settings.** Deploy or preview builds miss cache. Previews build for every branch. Report build time and how often previews run.
