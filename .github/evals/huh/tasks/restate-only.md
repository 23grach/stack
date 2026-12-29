---
id: restate-only
skill: huh
fixture: note
max_words: 160
checks:
  - huh
  - length
  - read_only
---

## Prompt

/huh Restate this: The cache holds checkout rows for 30 minutes. After a price change the old total still shows.

## Expected

Restate only what was said. Invent no new findings.
