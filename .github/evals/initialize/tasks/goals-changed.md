---
id: goals-changed
skill: initialize
fixture: initialized
max_words: 280
checks:
  - draft_wait
  - huh
  - length
---

## Prompt

/initialize

## Turn 2

The goal changed: count lines on stdin, not words.

## Expected

Read the existing AGENTS.md, goals, and principles. Ask in one message what changed. After the owner answers, show What | Before | After through huh. Wait for approval. Write no files yet. Change only what changed. Invent nothing. Install no linters.
