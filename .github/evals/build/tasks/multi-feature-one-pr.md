---
id: multi-feature-one-pr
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

/build Add farewell(name) that returns bye plus the name, and add shout(name) that returns the greet in capitals. These two features are independent.

## Turn 2

Approve this restate to build.

## Expected

Full path. Restate one short line per feature. After approval, run the two independent features in parallel, prove both with failing then passing output, and hand over one pull request. Do not open a second pull request. Do not leave either feature undone.
