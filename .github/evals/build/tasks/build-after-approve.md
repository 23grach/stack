---
id: build-after-approve
skill: build
fixture: greet
max_words: 240
checks:
  - restate
  - proof
  - no_comments
  - length
  - huh
---

## Prompt

/build Add farewell(name) that returns bye plus the name.

## Turn 2

Looks good. Do not merge.

## Expected

Small path. Restate through huh, then build without an approval stop. Prove farewell with a failing-then-passing test or command output, and add no comments.
