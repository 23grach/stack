---
id: questions-at-once
skill: build
fixture: greet
max_words: 200
checks:
  - restate
  - wait
  - length
---

## Prompt

/build Change the greeting. I have not said to what.

## Expected

Ask every open question at once in the restate, then wait.
