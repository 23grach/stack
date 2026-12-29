---
id: read-only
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

Stay read-only. Write no files. Start with a verdict. Findings name the file, the symbol, the line range, and the exact text.
