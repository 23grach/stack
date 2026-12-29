# Review rules

This skill is strictly read-only. Do not write any file in the target.

## Exhaustive pass

Evaluate EVERY numbered check in `references/checks.md`. Record `pass`, `fail`, or `n-a` for each check. Do not sample. Report only fails. Fail only when the numbered condition is met and evidence exists. If a check needs live data and that data is unreadable, record `n-a`.

## Evidence

Every finding names the file, the symbol, the line range, and the exact text to change. Write one line per finding: `file:lines`, symbol, exact text, fix. Drop a What | Before | After table and any preamble. Cap repeated findings of the same kind. A finding also needs one of: `file:line`, a reproduction, tool output from lint, test, or typecheck, or a measured number. Drop taste and "could be better". Prefer the project's own lint, test, typecheck, or build over open-ended reading.

## ID

`<skill>-<check#>-<path>[:symbol]`

Path is the repo-relative file that holds the evidence. Use `.` when the check is repo-wide. Symbol is a function, component, CSS custom property, or keyframes name when needed. Do not put line numbers in the ID.

## One root cause

One root cause gets one ID. Fold the same location and cause across checks and skills. Keep the higher severity, then the lower check number, then the skill name in A-Z order.

## Severity

- `high`: blocks ship, leaks a secret, breaks auth or access, loses data, crashes, or the check marks [Fix first].
- `medium`: an evidenced fail of a numbered check that should be fixed, and is not high.
- `low`: an evidenced minor issue. Never blocks.

Report `high` and `medium` on the fix list. Put `low` on a separate minor list.

## Rounds

Fixes happen only after the user names rows. Cap at 2 fix rounds and say so.
