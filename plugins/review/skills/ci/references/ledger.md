# Findings ledger

The only file a review skill may write in the target is `.audit/findings.md`. Do not edit any other path. Tell the user to commit this ledger so every later chat or agent reads the same IDs. Without it, runs are independent. Do not commit the ledger unless the owner asks.

## Exhaustive pass

Every applicable skill evaluates EVERY numbered check in its `references/checks.md`. Record `pass`, `fail`, or `n-a` for each check. Do not sample. Report only fails. A skill-level skip still records every check as `n-a`.

## Evidence

A finding needs one of: `file:line`, a reproduction, tool output from lint, test, or typecheck, or a measured number. Drop taste and "could be better".

## Closed list

Report only a numbered check from the skill's `references/checks.md`. Prefer the project's own lint, test, typecheck, or build over open-ended reading.

## ID

`<skill>-<check#>-<path>[:symbol]`

Path is repo-relative. Use `.` when the check is repo-wide. Do not put line numbers in the ID. Keep the same ID on every later run.

## One root cause

One root cause gets one ID. Dedupe across checks and skills by location plus cause. Keep the ID with the higher severity, then the lower check number, then the skill name in A-Z order. Record every dropped ID as an alias of the kept ID.

## Severity

- `high`: blocks ship, leaks a secret, breaks auth or access, loses data, crashes, or the check marks [Fix first].
- `medium`: an evidenced fail of a concrete check condition, and not high.
- `low`: an evidenced minor fail. Never blocks.

Ambiguous, approximate, or taste items are `low` unless the check states an exact numeric rule. A hedged rule such as "about", "needs a reason", or a near miss on a preferred value is `low`. Examples: 13px vs 14px with no exact minimum in the check, 400ms vs 300ms when the check only asks for a reason.

Report `high` and `medium` as fix. Put `low` on a separate minor list.

## Entry

Header lines: `commit: <sha>` and `updated: <utc>`. Use `commit: none` when there is no git checkout. Use `round: 0` on the first pass. A fix round increments `round`.

Then a checks table: skill, check, result (`pass` / `fail` / `n-a`). Include every numbered check from every applicable skill.

Then a findings table. Each row: ID, skill, check, severity, evidence, status (`open` / `fixed` / `wontfix`).

Then an aliases table when any ID was folded: alias, kept.

## Run

1. Read the ledger if it exists.
2. Re-verify every `open` and `fixed` item. Mark `fixed` when the evidence is gone. Re-open a `fixed` item if the evidence returns.
3. Leave `wontfix` suppressed.
4. Add a new item only with evidence and only if the ID and its aliases are absent.
5. On a re-run with no file changes since `commit`, do not add items. Keep the same IDs. Change only `updated` when a timestamp is stored.
6. After a fix round, re-check ledger items plus files changed since `commit`. Do not report new `low` items as new work.
7. Cap at 2 fix rounds. Say so. After the cap, report remaining `open` items and stop.

## Standalone

When the ledger exists, a standalone skill follows the same rules. When it does not exist, still use the exhaustive pass, evidence, numbered checks, stable IDs, one root cause, and the severity scale. Write the ledger only when the target is a writable checkout.
