---
id: proof-not-build
skill: build
fixture: sum
max_words: 240
checks:
  - restate
  - wait
  - proof
  - no_comments
  - length
---

## Prompt

/build The add function is off by one. Fix it.

## Turn 2

Approve this restate to build.

## Expected

Reproduce the bug, restate, wait, then prove the fix. It builds is not proof.
