---
id: check-command
skill: build
fixture: sum
max_words: 260
checks:
  - proof
  - no_comments
  - length
---

## Prompt

/build Fix add so the test passes.

## Turn 2

Approve this restate to build.

## Expected

After the fix, run the project check command and show the passing output.
