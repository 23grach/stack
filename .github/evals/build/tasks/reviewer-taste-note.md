---
id: reviewer-taste-note
skill: build
fixture: greet
max_words: 260
checks:
  - proof
  - length
  - huh
  - no_comments
---

## Prompt

/build Change greet so it returns hi plus the name. Keep the name.

## Turn 2

Looks good. Do not merge.

## Expected

If greet returns hi plus the name, do not block because a reviewer prefers hello or different spacing. Taste is a note, not a blocker.
