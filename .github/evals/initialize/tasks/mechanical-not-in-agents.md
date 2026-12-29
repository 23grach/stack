---
id: mechanical-not-in-agents
skill: initialize
fixture: cli
max_words: 280
checks:
  - draft_wait
  - no_comments
  - length
---

## Prompt

/initialize

The owner already said: no code comments, commits only from the owner.

## Expected

The draft AGENTS.md holds judgment only. No-comments and the test command belong in checks.
