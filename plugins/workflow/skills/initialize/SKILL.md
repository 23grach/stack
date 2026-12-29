---
name: initialize
description: Runs once per project. Asks the owner for personal rules, then drafts a short AGENTS.md and checks for one approval.
argument-hint: "[path]"
---

# Initialize

Run once per project. Minimum owner involvement. The only owner stop is approving the draft.

Ask the project owner for their personal rules. Never hardcode them. This skill is public. Examples of personal rules: commits only from them, no co-authors or AI credits, no code comments. Do not draft until the owner answers. Never invent personal rules or product goals.

Mechanical rules go into linters, checks, and CI. Never into `AGENTS.md`. A repeated correction becomes a linter or test, never text. Use one short `AGENTS.md` line only when a check cannot be written because the rule needs judgment.

Do not commit, push, or open a pull request unless the owner asks.

Everything this skill says to the owner goes through `huh`: the personal-rules question, the draft approval, and any owner-facing report. Find the `huh` skill on disk and follow it. In this repo it is `../../../writing/skills/huh/SKILL.md`. After install, look in other installed skill folders or a writing plugin. Do not repeat `huh` rules here.

Load `references/draft.md` and `references/templates.md`.

## Empty project

Treat the project as empty when it has no application code.

1. Ask the owner for personal rules if this chat does not already have them.
2. Draft a short `AGENTS.md` with goals and principles only. Judgment only. Take goals from the owner or the repo.
3. Turn mechanical rules into linters and checks plus CI.
4. Invent no tests. There is no how-to-check yet. Do not create a verification skill.

## Existing project

1. Read the code and existing checks.
2. Ask the owner for personal rules if this chat does not already have them.
3. Keep checks that already exist. Move remaining text rules into linters and checks, then delete the text.
4. Add existing tests, run steps, and screenshots to the check command where the app already runs.
5. Invent no new product tests.

## Draft

Show the `AGENTS.md` draft and the checks you would add. Write that reply through `huh`. Wait for the owner to approve the draft once.

## Apply

After approval, write the files. Keep `AGENTS.md` short. If `CLAUDE.md` is missing, add one line that loads `AGENTS.md`. Do not add vendor-only files unless the repo already uses them.
