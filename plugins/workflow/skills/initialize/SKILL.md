---
name: initialize
description: Asks the owner for personal rules, then drafts a short AGENTS.md and checks. A later run updates only what changed.
argument-hint: "[path]"
---

# Initialize

Minimum owner involvement. The only owner stop is approving the draft.

Ask the project owner for their personal rules. Never hardcode them. This skill is public. Examples of personal rules: commits only from them, no co-authors or AI credits, no code comments. Do not draft until the owner answers. Never invent personal rules or product goals. Install nothing until they answer.

Mechanical rules go into linters, checks, and CI. Never into `AGENTS.md`. A repeated correction becomes a linter or test, never text. Use one short `AGENTS.md` line only when a check cannot be written because the rule needs judgment.

Install only tools the repo is missing, and only ones that fit the repo language and stack. Never add a tool from another language. Never touch or duplicate existing tests or CI. On a later run, install no linters.

Do not commit, push, or open a pull request unless the owner asks.

Everything this skill says to the owner goes through `huh`: the personal-rules question, the change question, the draft approval, and any owner-facing report. Find the `huh` skill on disk and follow it. In this repo it is `../../../writing/skills/huh/SKILL.md`. After install, look in other installed skill folders or a writing plugin. Do not repeat `huh` rules here.

Keep every owner-facing reply inside the task length limit.

Load `references/draft.md`, `references/templates.md`, and `references/linters.md`.

## Later run

Treat the project as already initialized only when `AGENTS.md` already lists goals and principles from a prior run. A stub file, or one that only holds mechanical rules, is not initialized.

1. Read the existing `AGENTS.md`, goals, and principles.
2. Ask in one message what changed. Name `AGENTS.md`. Invent nothing. Write no files.
3. After the owner answers, show What | Before | After through `huh`. Wait for approval.
4. After approval, change only what changed. A dropped rule removes its check. Leave every other goal, principle, and check as it is. Install no linters.

## Empty project

Treat the project as empty when it has no application code.

1. Ask the owner for personal rules if this chat does not already have them.
2. Draft a short `AGENTS.md` with goals and principles only. Judgment only. Take goals from the owner or the repo.
3. Turn mechanical rules into policy checks plus CI. Install no language linter. There is no stack yet.
4. Invent no tests. There is no how-to-check yet. Do not create a verification skill.

## Existing project

1. Read the code and existing checks. Detect the language and the tools already configured.
2. Ask the owner for personal rules if this chat does not already have them.
3. Keep checks, tests, CI, and linters that already exist. Install only missing linters that fit this stack.
4. Move remaining text rules into those linters and checks, then delete the text.
5. Add existing tests, run steps, and screenshots to the check command where the app already runs.
6. Invent no new product tests.

## Draft

Show the `AGENTS.md` draft and the checks you would add. Write that reply through `huh`. Wait for the owner to approve the draft once.

## Apply

After approval, write the files. Keep `AGENTS.md` short. If `CLAUDE.md` is missing, add one line that loads `AGENTS.md`. Do not add vendor-only files unless the repo already uses them.
