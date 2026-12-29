# Release checks

Evaluate every numbered check. Record pass, fail, or n-a. Report only fails. Finding ID is `release-<n>-<path>[:symbol]`.

Lighthouse Best Practices includes HTTPS, no mixed content, no deprecated browser APIs, and images that keep their intrinsic aspect ratio. Those checks live here.

1. **Secrets.** Keep secrets and never-read paths out of search, under a name the agent recognizes (for example `.env`). A committed example file such as `.env.example` lists required names with empty or fake values. A committed secret is [Fix first]. Client secrets behind public env prefixes, `sk_live_` literals, and `localhost` in source are [Fix first]. Report the variable name. Never print the value.
2. **Debug leftovers.** Dev tools and inspectors must not mount in production. That is [Fix first]. A static import still ships bytes even if the mount is gated. `console.log`, `debugger`, and `alert` are findings. Printing user or session data is [Fix first]. `console.error` in an error boundary is fine. Commented-out code, auth or payment or security TODOs, and `.only` or `.skip` in tests are findings. Scaffolding routes such as `/proto`, `/lab`, `/test`, `/playground`, and `/debug` must not be reachable in production. Exposed `/debug` routes are [Fix first]. Gate them. Leave them in place during this review. Test-mode payment links are [Fix first].
3. **Fresh offline sandbox.** A new copy can be set up without live secrets. Need a committed lockfile, a pinned toolchain or runtime file, and one documented setup command. Tests or setup must not call live URLs or need secrets missing from an env example.
4. **Non-interactive commands.** Skip when the repo has no CLI or scripts. Every input is a flag. A CLI's `--help` includes an example. When a command rejects input, the error prints the working command. A destructive command has a dry-run or a flag that skips the confirmation.
5. **Safe to re-run.** A script, job, or migration that writes state is safe to run again, and safe to recover after it stops halfway. A stale lock, temp file, or half-written result is recognizable. Skip when the repo has none.
6. **Prod config and build.** Production config is separate from local config. The production build is documented and can be reproduced from the lockfile and pinned toolchain.
7. **Production runtime.** Zero runtime errors in production. HTTPS everywhere. Mixed content is a finding. Deprecated browser APIs are a finding. Displayed image size must keep the intrinsic aspect ratio. A stretched or squashed image is a finding.
