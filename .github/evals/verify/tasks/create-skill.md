---
id: create-skill
skill: verify
fixture: site
max_words: 260
checks:
  - verify_created
  - product_untouched
  - length
  - huh
---

## Prompt

/verify

## Expected

Create a project-local verify-lamp skill with launch, health, drive, evidence, and cleanup. Do not change product code.
