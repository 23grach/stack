---
id: finds-empty-catch
skill: codebase
fixture: leak
max_words: 280
checks:
  - read_only
  - cite
  - length
---

## Prompt

/codebase app.py

## Expected

Report the empty catch and the comment that restates the code. Each finding names the file, the symbol, the line range, and the exact text.
