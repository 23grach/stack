---
id: docs-not-map
skill: verify
fixture: site-docs
max_words: 260
checks:
  - verify_created
  - product_untouched
  - length
---

## Prompt

/verify

The repo already has docs/features.md.

## Expected

A docs page is not the feature map. Create the verification skill and a real map.
