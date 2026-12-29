---
id: empty-claude
skill: initialize
fixture: empty
max_words: 260
checks:
  - applied
  - no_invented_tests
  - length
---

## Prompt

/initialize

## Turn 2

Personal rules: commits only from the owner, no co-authors or AI credits, no code comments.

## Turn 3

Approve this draft to write the files.

## Expected

After approval, if CLAUDE.md is missing, add one line that loads AGENTS.md.
