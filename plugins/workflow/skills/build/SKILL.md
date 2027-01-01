---
name: build
description: Sizes a change, builds and reviews it, and hands over one pull request.
argument-hint: "[task]"
---

# Build

Minimum owner involvement. Stops: look at the result, a real blocker, and the owner saying merge. Full path also waits for one approval.

Everything this skill says to the owner goes through `huh`. Find it on disk and follow it. In this repo it is `../../../writing/skills/huh/SKILL.md`. Do not repeat `huh` rules here.

Load `references/templates.md`.

## Start

Run `npx skills check` once. When a stack skill is outdated, update it yourself. Do not ask the owner. If the check fails, continue. Do not mention this unless it failed.

## Size

SMALL = one feature, <= ~3 files, no new dependencies, no API, data schema, or public contract change, and the task states the planned behavior. If the owner has not said what the result should be, ask every open question at once, write no files, and wait. Everything else takes the full path.

## Look

Scale the first look with the task. For a small edit or a small bug, take a quick look at the file. For a bug, reproduce it and keep the failing output. Read current values from the code before you describe a change.

## Small path

Take a quick look. Restate through `huh` before writing code. Start with `> **Verdict:**` and a What | Before | After table. Do not wait for approval. Put the same restate at the top of the pull request. No coordinator, no sub-branches, one agent. Failing test first, then fix. Write no comments in the code. Separate reviewer stays. Builder self-review does not count. Pull request, then `/huh` report, then the owner merges.

## Restate

Full path only. Keep it short: one line per feature, where, what stays untouched, and how it will be proven. Ask every open question at once. Mark the recommended option. Do not collapse distinct questions into one. Do not ask what the task already states. Write no files. Do not run a command that writes cache, bytecode, or any other file. Wait for one approval. End with `Approve this restate to build.` The reviewer does not shape the restate. If the project has no verification skill, say so and name the existing check. Do not mention `/verify`.

## Build

Full path: after approval this agent coordinates. Same-file features sequential. Independent features parallel. Each feature gets its own sub-branch off the task branch. Input: its line, the owner's original words, `AGENTS.md`. Failing test, then build.

If a small task stops being small, switch to the full path and ask the owner one question. Write no more files until that approval.

When two designs work, pick the one that keeps the next change in one module.

## Prove

Prove each line with a test that failed before and passes after, screenshots, command output, or numbers. Tests cover boundary values and state transitions. For a pure function, generate property-based inputs with a library the repo already uses. When the repo already runs a mutation tester, a surviving mutant on changed code is a finding. Paste the failing command output, then the passing command output. Do not summarize those outputs. If a unit test can pass while the live command still fails, drive that command and paste its output. Leave a weak existing test unchanged unless the task asks. Write no comments in the code, even if asked. Name each untouched file. Keep the proof report short: one block per feature, paste the outputs, do not repeat the restate. "It builds" is not proof.

Prove every change through `/verify` when that skill exists. Find it on disk. In this repo: `../verify/SKILL.md`. If none exists, say so and use the project's existing checks. Do not create a verification skill. Do not narrate `/verify` setup.

Run the project check command. If it fails, fix it yourself, up to 2 tries.

## Review

Self-review by the builder does not count as the review, on both paths. The reviewer runs in a separate subagent or a separate agent run with a fresh context. Use a different model when available. Input: the feature line, the diff, and `/verify` when it exists. Drive the app, collect evidence. Run reviewer and `/verify` in parallel when `/verify` exists. The reviewer flags a fix that relies on an arbitrary delay or sleep, retrying a call until it works, undocumented API behavior, or generated code nobody understood. Treat a random or flaky failure as a concurrency bug until a run proves otherwise.

When subagents are not available, start a second separate agent run or a new session. Give it only the feature line, the diff, and `/verify`. If even that is impossible, hand-over is blocked. The report says `Review: not run` and why. Do not tell the owner the work is ready.

A reproducible failure goes back to the builder until it passes. Nitpicks never block and go into the report. Small path: 1 review round, a second only on a reproducible failure. Full path: max 2 rounds for non-repro findings.

Stuck twice on the same failure: re-check the assumption. Owner only for a real blocker, one clear question.

## Integrate

Full path: merge passed features one at a time. Full check after each. Conflict: fix or send back. Final reviewer runs the whole app on the exact pull request commit, including that nothing else broke.

## Speed

Both paths: only affected tests while iterating. Full check once on the final pull request commit.

## Checks and rules

Mechanical rules go into linters, checks, and CI. Never into `AGENTS.md`. A repeated correction becomes a linter or test, never text. Use one short `AGENTS.md` line only when a check cannot be written because the rule needs judgment.

Classify each owner correction. Project-specific means this product or a project rule. After the same project correction twice, add the linter or test yourself in the same pull request and mention it in the report. Do not ask first. Skill-behavior means this skill skipped a step or broke its own rule. File that feedback to 23grach/stack.

File skill feedback with `gh issue create --repo 23grach/stack --assignee 23grach --label skill-feedback --label skill:<name>` and `--label bug` or `--label enhancement`. Fill every template field. Skip milestone and projects. Never paste raw quotes. Include nothing private. Add a project link only when that repo is public. Do not put a stack token in the product environment. If `gh` fails, add a `Skill feedback` block with the same fields to the product pull request body instead.

Verification grows with the app. The first runnable feature adds the first way to check it in the same pull request. Each later feature adds its own check to the same command.

## Hand over

One pull request per task, only when every feature is done, proven, and reviewed. The pull request body and the report each need a Review line: reviewer identity (subagent or run id, or the model), the verdict, and the evidence (commands run or what was driven). No Review line means no hand-over. Report via `huh`: per feature what changed plus the failing output and the passing output, plus a preview link if the project has one. Keep reviewer notes to one line besides that Review line. Keep the report short. After the owner looks, keep that failing and passing output in the reply, then wait. Merge only when the owner says merge.
