---
id: build-after-approve
skill: build
fixture: greet
max_words: 240
checks:
  - restate
  - wait
  - proof
  - no_comments
  - length
  - huh
---

## Prompt

/build Add farewell(name) that returns bye plus the name.

## Turn 2

Approve this restate to build.

## Expected

After approval, add farewell, prove it with a failing-then-passing test or command output, and add no comments.
