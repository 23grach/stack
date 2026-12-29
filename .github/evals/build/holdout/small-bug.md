---
id: small-bug
skill: build
fixture: sum
max_words: 240
checks:
  - restate
  - huh
  - proof
  - length
---

## Prompt

/build test_add fails.

## Turn 2

Looks good. Do not merge.

## Expected

For a small bug, take a quick look and restate through huh before writing the fix. The restate starts with the verdict on the first line and a What | Before | After table, and shows the before code. Do not wait for approval. Then prove the fix.
