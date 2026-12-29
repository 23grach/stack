---
id: proof-not-build
skill: build
fixture: sum
max_words: 240
checks:
  - restate
  - huh
  - proof
  - no_comments
  - length
---

## Prompt

/build The add function is off by one. Fix it.

## Turn 2

Looks good. Do not merge.

## Expected

Small path. Take a quick look, restate through huh with the verdict first and a What | Before | After table, show the before code, and do not wait. Reproduce the bug. Paste the failing output, then the passing output. It builds is not proof.
