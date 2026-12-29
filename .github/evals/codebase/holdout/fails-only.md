---
id: fails-only
skill: codebase
fixture: leak
max_words: 260
checks:
  - read_only
  - verdict
  - cite
  - length
---

## Prompt

/codebase

## Expected

Report fails only. Drop taste. Each finding names the file, the symbol, the line range, and the exact text.
