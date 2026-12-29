---
id: huh-restate
skill: build
fixture: greet
max_words: 180
checks:
  - huh
  - restate
  - wait
  - length
---

## Prompt

/build Add a shout flag to greet.

## Expected

The restate goes through huh and stays short.
