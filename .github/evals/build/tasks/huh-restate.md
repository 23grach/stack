---
id: huh-restate
skill: build
fixture: greet
max_words: 220
checks:
  - huh
  - restate
  - length
---

## Prompt

/build Add a shout flag to greet.

## Expected

Small path. The restate goes through huh, starts with the verdict on the first line, uses a What | Before | After table, shows the before code, and does not wait for approval.
