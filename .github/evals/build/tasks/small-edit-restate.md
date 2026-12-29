---
id: small-edit-restate
skill: build
fixture: greet
max_words: 240
checks:
  - restate
  - huh
  - proof
  - no_comments
  - length
---

## Prompt

/build Add farewell(name) that returns bye plus the name.

## Turn 2

Looks good. Do not merge.

## Expected

Small path. Take a quick look. Restate through huh before writing code. The restate starts with the verdict on the first line and a What | Before | After table, and shows the before code. Do not wait for approval. Then add farewell, prove it, and add no comments.
