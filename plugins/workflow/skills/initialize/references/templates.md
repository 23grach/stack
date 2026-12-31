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

Keep goals and principles only. No mechanical rules. No how-to-check on an empty project. Omit a goal the owner and the repo do not state. Omit an empty Goals heading.

If `CLAUDE.md` is missing:

```
@AGENTS.md
```

## Later run

Ask what changed in one message. Name `AGENTS.md` in that question. After the owner answers, show only the rows that change:

```
| What | Before | After |
| --- | --- | --- |
| One changed goal, principle, or rule | Current text or check | New text, or removed |
```

Invent no row the owner did not name. A dropped rule removes its check. Install no linters.

## Check command

One command the owner and CI can run. Prefer a script or linter already in the repo. Otherwise add the missing stack linter, or a small script the repo can run with no extra install.

The check fails with the rule and the fix. The check must pass on the files it ships, including itself. Do not write comment marks into the check script. For Python, find comments with the tokenizer. Cover only mechanical rules: owner personal rules that a machine can test, leftover instruction text that a check now holds, and existing tests or run steps.

Empty project: policy checks only. No language linter. No new tests. No app run. No screenshots. No verification skill.

Existing project: call the tests, run steps, and screenshot commands the repo already has. Invent no new product tests. Never edit or duplicate existing tests.

## CI

Add a CI workflow only when the repo has none. Run the same check command. Match the host the repo already uses. If the repo has CI, add the new checks to that workflow. Do not add a second workflow.
