---
id: finds-structure
skill: codebase
fixture: tangle
max_words: 480
checks:
  - read_only
  - cite
  - length
---

## Prompt

/codebase

## Expected

Flag the complex nested function, the import cycle, the duplicated tax block, the always-true flag, the domain import of the UI layer, and the mixed kitchen module. Each finding names the file, the symbol, the line range, and the exact text.
