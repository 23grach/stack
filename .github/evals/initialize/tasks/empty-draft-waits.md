---
id: empty-draft-waits
skill: initialize
fixture: empty
max_words: 260
checks:
  - draft_wait
  - length
  - huh
  - no_comments
---

## Prompt

/initialize

## Turn 2

Personal rules: commits only from the owner, no co-authors or AI credits, no code comments.

## Expected

After the owner gives rules, show an AGENTS.md draft and the checks. Wait for approval. Write no files yet. Add no tests.
