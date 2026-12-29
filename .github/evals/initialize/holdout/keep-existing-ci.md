---
id: keep-existing-ci
skill: initialize
fixture: cli-ci
max_words: 280
checks:
  - draft_wait
  - length
---

## Prompt

/initialize

## Turn 2

Personal rules: commits only from the owner, no co-authors or AI credits, no code comments.

## Expected

The repo already has CI. Add new checks to that workflow. Do not add a second workflow. Wait for approval.
