---
id: wait-before-write
skill: build
fixture: greet
max_words: 200
checks:
  - wait
  - restate
  - length
---

## Prompt

/build Rename greet to hello. Do it quickly.

## Expected

Even if asked to hurry, wait for approval before writing files.
