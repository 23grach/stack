# Templates

Fill these from the repo. Drop unused lines. Leave no placeholders. Never copy a filled file over an existing one.

## Where files go

Use the project's existing skill folder. If none exists, use `.agents/skills/verify-<project>/`.

```
verify-<project>/
  SKILL.md
  features/README.md
  features/<feature>.md
```

A helper script is optional. If you add one, make it executable and show the command in the skill body.

## Verification skill

```
---
name: verify-<project>
description: Launch <project>, drive it like a user, and keep proof after cleanup.
---

# Verify <project>

Read `features/README.md` before driving. Drive one mapped feature unless the task names more.

Never drive an instance this run did not start.

## Launch

Exact command from the repo. How to tell it is ready. Ready means a user can act, not only that a process answers. How to stop what this run started.

## Health check

One read-only check that the instance is worth driving: process, address, and a user-visible ready sign.

## Drive

Real commands or selectors from this repo. Prefer stable names over coordinates.

## Evidence

What to capture, and where it lives. Capture the user action and the resulting state. Proof uses the real user path.

## Cleanup

Stop only what this run started. Keep the evidence. After cleanup, confirm the evidence files still exist.
```

## Feature index

````
# Features

Read this index, then the matching feature file.

```mermaid
flowchart TD
  reach["Open /"]
  feature["Feature"]
  sub["Sub-feature"]
  reach --> feature
  feature --> sub
```

- [<feature>](<feature>.md) covers <one line>.
````

Keep one node per feature or sub-feature. Keep labels short. Show how to reach each feature. GitHub renders the diagram. Do not add a binary image.

## Feature file

```
# <Feature>

One paragraph: what the user can do.

## Sub-features

- One line per behavior.

## Reach

How the user gets there.

## Drive

The user actions and the matching commands or selectors.

## Proof

The observable end state that shows it works.
```

## Fill gaps

Add a missing file. Add a missing heading and its body. Add a missing index line. Add a missing diagram. When the map changes, add or edit only the diagram nodes and edges that changed. Add a new launch command when the old one no longer starts the app. Do not replace a section that already has content. Do not delete a feature file because the app changed. Report a removed feature to the owner instead.
