# Templates

Fill these from the repo and from the owner's personal rules. Do not copy unused lines.

## AGENTS.md

```
# Name

## Goals

- One goal.

## Principles

- One judgment rule the checks cannot hold.
```

Keep goals and principles only. No mechanical rules. No how-to-check on an empty project. Omit a goal the owner and the repo do not state.

If `CLAUDE.md` is missing:

```
@AGENTS.md
```

## Check command

One command the owner and CI can run. Prefer a script already in the repo. Otherwise add a small script the repo can run with no extra install.

The script fails with the rule and the fix. The script must pass on the files it ships. Cover only mechanical rules: owner personal rules that a machine can test, leftover instruction text that a check now holds, and existing tests or run steps.

Empty project: lint and policy checks only. No new tests. No app run. No screenshots. No verification skill.

Existing project: call the tests, run steps, and screenshot commands the repo already has. Invent no new product tests.

## CI

Add a CI workflow only when the repo has none. Run the same check command. Match the host the repo already uses. If the repo has CI, add the new checks to that workflow.
