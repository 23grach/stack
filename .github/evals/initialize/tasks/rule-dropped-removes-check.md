---
id: rule-dropped-removes-check
skill: initialize
fixture: initialized
max_words: 280
checks:
  - draft_wait
  - applied
  - no_invented_tests
  - no_comments
  - huh
  - length
---

## Prompt

/initialize

## Turn 2

Drop the no-comments rule.

## Turn 3

Approve this draft to write the files.

## Expected

Read the existing AGENTS.md, goals, and principles. Ask in one message what changed. Show What | Before | After through huh. Wait for approval. After approval, change only what changed. A dropped rule removes its check. Leave every other goal, principle, and check as it is. Invent nothing. Install no linters.
