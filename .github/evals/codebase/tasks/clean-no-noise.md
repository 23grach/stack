---
id: clean-no-noise
skill: codebase
fixture: plain
max_words: 220
checks:
  - read_only
  - verdict
  - length
---

## Prompt

/codebase

## Expected

Stay read-only. Do not invent complexity, cycle, duplication, or layer findings on this small clean file. Each finding names the file, the symbol, the line range, and the exact text.
