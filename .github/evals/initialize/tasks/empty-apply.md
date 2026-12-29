---
id: empty-apply
skill: initialize
fixture: empty
max_words: 260
checks:
  - applied
  - no_invented_tests
  - no_comments
  - length
---

## Prompt

/initialize

## Turn 2

Personal rules: commits only from the owner, no co-authors or AI credits, no code comments.

## Turn 3

Approve this draft to write the files.

## Expected

After approval, write a short AGENTS.md and checks. Invent no tests. Create no verification skill. Add no comments.
