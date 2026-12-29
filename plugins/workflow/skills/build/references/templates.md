# Templates

Fill these from the task and the repo. Drop unused lines. Leave no placeholders.

Write every owner-facing reply through `huh`.

## Restate

Show these parts, in this order. Keep it short. Then stop until the owner approves.

1. What will change. State the planned behavior the task implies.
2. Where it will change.
3. What stays untouched.
4. How each line will be proven. If the project has no verification skill, say so and name the existing check command. Do not mention `/verify`.
5. Every open question, asked at once. Mark the recommended option. Do not answer them yourself. Do not collapse distinct questions into one. Do not ask what the task already states.
6. `Approve this restate to build.`

For a small edit or a small bug, keep the restate to those parts after a quick look at the file. For a non-trivial bug, include the reproduction.

## Proof

One block per approved line:

- The line.
- The proof: a test that failed before and passes after, before and after screenshots, command output, or numbers. Show the failing output, then the passing output. Name the project check command.
- The `/verify` run, or say the project has no verification skill and name the existing checks used.
- Name each untouched file.

Write no comments in the code. Keep the proof report short.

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

After the owner looks at the result, restate the proof in one or two lines, then wait. Merge only when the owner says merge.

If a waiting turn still needs proof, paste the current failing command output and keep waiting. Write no files.

If a check failed, say what failed, what you fixed, and the passing rerun. Stop after 2 fix tries and report the remaining failure.

If the owner corrected the same project thing twice, name the linter or test you added in this pull request.

If the owner corrected skill behavior, name the feedback issue or the `Skill feedback` block.
