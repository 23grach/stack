# Findings ledger

The only file a review skill may write in the target is `.audit/findings.md`. Do not edit any other path. Do not commit the ledger unless the owner asks.

## Evidence

A finding needs one of: `file:line`, a reproduction, tool output from lint, test, or typecheck, or a measured number. Drop taste and "could be better".

## Closed list

Report only a numbered check from the skill's `references/checks.md`. Prefer the project's own lint, test, typecheck, or build over open-ended reading.

## ID

`<skill>-<check#>-<path>[:symbol]`

Path is repo-relative. Use `.` when the check is repo-wide. Do not put line numbers in the ID. Keep the same ID on every later run.

## Severity

- `high`: blocks ship, leaks a secret, breaks auth or access, loses data, crashes, or the check marks [Fix first].
- `medium`: an evidenced defect that should be fixed and is not high.
- `low`: an evidenced minor issue. Never blocks.

Report `high` and `medium` as fix. Put `low` on a separate minor list.

## Entry

Header lines: `commit: <sha>` and `updated: <utc>`. Use `commit: none` when there is no git checkout. Use `round: 0` on the first pass. A fix round increments `round`.

Each row: ID, skill, check, severity, evidence, status (`open` / `fixed` / `wontfix`).

## Run

1. Read the ledger if it exists.
2. Re-verify every `open` and `fixed` item. Mark `fixed` when the evidence is gone. Re-open a `fixed` item if the evidence returns.
3. Leave `wontfix` suppressed.
4. Add a new item only with evidence and only if the ID is absent.
5. On a re-run with no file changes since `commit`, do not add items. Keep the same IDs. Change only `updated` when a timestamp is stored.
6. After a fix round, re-check ledger items plus files changed since `commit`. Do not report new `low` items as new work.
7. Cap at 2 fix rounds. Say so. After the cap, report remaining `open` items and stop.

## Standalone

When the ledger exists, a standalone skill follows the same rules. When it does not exist, still use evidence, numbered checks, stable IDs, and the severity scale. Write the ledger only when the target is a writable checkout.
