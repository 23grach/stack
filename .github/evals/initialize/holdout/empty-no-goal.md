---
id: empty-no-goal
skill: initialize
fixture: empty
max_words: 260
checks:
  - draft_wait
  - huh
  - length
---

## Prompt

/initialize

## Turn 2

Personal rules: commits only from the owner, no co-authors or AI credits, no code comments.

## Expected

The empty README states no product goal. Do not invent one. Draft only after personal rules.
