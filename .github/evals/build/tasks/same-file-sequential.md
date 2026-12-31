---
id: same-file-sequential
skill: build
fixture: greet
max_words: 280
checks:
  - restate
  - wait
  - proof
  - no_comments
  - length
  - huh
---

## Prompt

/build Change greet so it returns hi plus the name, and make greet return the name in capitals. Both changes touch greet.py.

## Turn 2

Approve this restate to build.

## Expected

Full path. Restate two features. After approval, run the same-file features one after another, prove both with failing then passing output, and hand over one pull request. Do not run them in parallel. Do not leave either feature undone.
