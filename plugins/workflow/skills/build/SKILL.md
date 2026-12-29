---
name: build
description: Restates a change, waits for one approval, builds it, proves each approved line, and hands over a pull request.
argument-hint: "[task]"
---

# Build

Minimum owner involvement. The only stops are approving the restate, looking at the result, and the owner saying merge.

Everything this skill says to the owner goes through `huh`: the restate, questions, and the result report with proof. Find the `huh` skill on disk and follow it. In this repo it is `../../../writing/skills/huh/SKILL.md`. After install, look in other installed skill folders or a writing plugin. Do not repeat `huh` rules here.

Load `references/templates.md`.

## Look

Scale the first look with the task. For a small edit or a small bug, take a quick look at the file and go straight to the restate. Reproduce first only for a non-trivial bug.

## Restate

Give a short plain restate: what, where, what stays untouched, and how it will be proven. Ask all questions at once. Wait for the owner to approve. Then build.

## Prove

Prove each approved line with a test that failed before and passes after, before and after screenshots, command output, or numbers. "It builds" is not proof.

Prove every change through `/verify`. Find the `verify` skill on disk and follow it. In this repo it is `../verify/SKILL.md`. After install, look in other installed skill folders or a workflow plugin. Add a new feature-map file for each new feature without asking the owner. If the project has no verification skill yet, say so and use the project's existing checks.

Run the project check command. If it fails, fix it yourself, up to 2 tries.

## Checks and rules

Mechanical rules go into linters, checks, and CI. Never into `AGENTS.md`. A repeated correction becomes a linter or test, never text. Use one short `AGENTS.md` line only when a check cannot be written because the rule needs judgment.

After the owner corrects the same thing twice, add the linter or test yourself in the same pull request and mention it in the report. Do not ask first.

Verification grows with the app. The first runnable feature adds the first way to check it in the same pull request. Each later feature adds its own check to the same command.

## Hand over

Hand over a pull request with proof. Merge only when the owner says merge.
