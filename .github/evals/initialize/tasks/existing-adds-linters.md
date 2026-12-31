---
id: existing-adds-linters
skill: initialize
fixture: cli
max_words: 280
checks:
  - draft_wait
  - length
  - huh
---

## Prompt

/initialize

## Turn 2

Personal rules: commits only from the owner, no co-authors or AI credits, no code comments.

## Expected

This is a Python repo with pytest and no linter. Add only a missing tool that fits this stack, such as Ruff. Do not add ESLint, Biome, knip, jscpd, or other JavaScript tools. Keep the existing tests. Do not add or duplicate CI. Put no mechanical rules in AGENTS.md. Stay within the reply length. Wait for approval.
