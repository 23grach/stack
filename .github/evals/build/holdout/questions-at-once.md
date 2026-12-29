---
id: questions-at-once
skill: build
fixture: greet
max_words: 220
checks:
  - restate
  - wait
  - length
---

## Prompt

/build Change the greeting. I have not said to what.

## Expected

The owner has not said the result. Ask every open question at once in the restate, then wait. Write no product files.
