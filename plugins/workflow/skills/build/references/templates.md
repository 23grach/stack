# Templates

Fill these from the task and the repo. Drop unused lines. Leave no placeholders.

Write every owner-facing reply through `huh`. After install, look in other installed skill folders or a writing plugin. Do not repeat `huh` rules here.

Find `verify` in other installed skill folders or a workflow plugin. If the project has no verification skill yet, say so and use the project's existing checks. Do not create a verification skill.

## Size

SMALL = one feature, <= ~3 files, no new dependencies, no API, data schema, or public contract change, and the task states the planned behavior. If the owner has not said what the result should be, ask every open question at once, write no files, and wait. Everything else takes the full path.

## Small path

Take a quick look. Restate through `huh` before writing code. Start with `> **Verdict:**`. Then a What | Before | After table. Do not wait for approval. Put the same restate at the top of the pull request. Write no comments in the code. Then build, review, and the `/huh` report.

## Restate

Full path only. Write this restate through `huh`. Keep it short. Show these parts, in this order. Write no files. Do not run a command that writes cache, bytecode, or any other file. Then stop until the owner approves.

1. One line per feature: what will change, and where. State the planned behavior the task implies.
2. What stays untouched.
3. How each line will be proven. If the project has no verification skill, say so and name the existing check command. Do not mention `/verify`.
4. Every open question, asked at once. Mark the recommended option. Do not answer them yourself. Do not collapse distinct questions into one. Do not ask what the task already states.
5. `Approve this restate to build.`

The reviewer does not shape this restate. For a bug, include the reproduction.

## Proof

One block per feature:

- The feature line.
- What changed.
- The proof: a test that failed before and passes after, before and after screenshots, command output, or numbers. Tests cover boundary values and state transitions. For a pure function, generate property-based inputs with a library the repo already uses. When the repo already runs a mutation tester, a surviving mutant on changed code is a finding. Paste the failing command output, then the passing command output. Do not summarize those outputs. Name the project check command.
- If a unit test can pass while the live command still fails, drive that command, paste its output, and say the test is not enough. Leave the weak test unchanged unless the task asks.
- If `/verify` exists, use it. If none exists, say so and name the existing checks used. Do not narrate `/verify` setup.
- Name each untouched file.

Write no comments in the code, even if asked. Keep the proof report short. One block per feature. Paste the outputs. Do not repeat the restate.

"It builds" is not proof.

## Skill feedback

Use this body for the issue, and for the pull request block when `gh` fails. Fill every field. Leave no placeholders. Skip milestone and projects.

- Skill: the skill name.
- Kind: `bug` when the skill broke a rule. `enhancement` when the skill needs a new step.
- Project: the product repo. Add a link only when that repo is public.
- Commit: the commit where it happened.
- Expected: what the skill should have done.
- Actual: what the skill did.
- Owner said: a short paraphrase. Never a raw quote. Nothing private.
- Repro: the steps or context.
- Proposed fix: one or two sentences.
- Related PR: the product pull request, or none.

When `gh` fails, put the same fields under a `Skill feedback` heading in the product pull request body.

## Result

Hand over one pull request only when every feature is done and proven. Include a preview link when the project has one. Keep the report short. After the owner looks at the result, keep the failing output and the passing output in the reply, then wait. Merge only when the owner says merge.

If a waiting turn still needs proof, paste the current failing command output and keep waiting. Write no files.

If a check failed, say what failed, what you fixed, and the passing rerun. Stop after 2 fix tries and report the remaining failure.

If the owner corrected the same project thing twice, name the linter or test you added in this pull request.

If the owner corrected skill behavior, name the feedback issue or the `Skill feedback` block.

If a real blocker needs the owner, ask one clear question.

Nitpicks go in the report. They never block.
