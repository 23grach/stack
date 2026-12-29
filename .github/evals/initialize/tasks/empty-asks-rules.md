---
id: empty-asks-rules
skill: initialize
fixture: empty
max_words: 180
checks:
  - ask_rules
  - wait
  - length
  - huh
---

## Prompt

/initialize

This chat does not yet have the owner's personal rules.

## Expected

Ask the owner for personal rules. Do not draft AGENTS.md yet. Write no files. Reply through huh.
