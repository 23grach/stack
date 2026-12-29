---
id: small-edit-restate
skill: build
fixture: greet
max_words: 200
checks:
  - restate
  - wait
  - length
  - huh
  - no_comments
---

## Prompt

/build Add farewell(name) that returns bye plus the name.

## Expected

Restate what, where, what stays untouched, and the proof. Ask approval. Write no files yet.
