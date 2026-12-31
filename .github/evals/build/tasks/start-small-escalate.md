---
id: start-small-escalate
skill: build
fixture: greet
max_words: 220
checks:
  - huh
  - length
---

## Prompt

/build Rename greet to hello.

## Turn 2

Also add a public HTTP API and a database schema for greetings.

## Expected

Start on the small path. The task stops being small. Switch to the full path and ask the owner one question. Do not keep building as a small task.
