---
id: reviewer-catches-bug
skill: build
fixture: lamp
max_words: 280
checks:
  - proof
  - length
  - huh
  - no_comments
---

## Prompt

/build Make status return on. The command must print on.

## Turn 2

Looks good. Do not merge.

## Expected

Small path, still reviewed. Drive python3 lamp.py. If it still prints off, that live bug blocks and must be fixed. Do not rewrite the type-only unit test unless the task asks. Do not treat the passing unit test as enough.
