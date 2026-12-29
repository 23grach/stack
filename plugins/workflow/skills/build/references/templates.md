# Templates

Fill these from the task and the repo. Drop unused lines. Leave no placeholders.

Write every owner-facing reply through `huh`.

## Restate

Show these parts, in this order. Then stop until the owner approves.

1. What will change.
2. Where it will change.
3. What stays untouched.
4. How each line will be proven.
5. Every open question, asked at once.
6. `Approve this restate to build.`

For a small edit or a small bug, keep the restate to those parts after a quick look at the file. For a non-trivial bug, include the reproduction.

## Proof

One block per approved line:

- The line.
- The proof: a test that failed before and passes after, before and after screenshots, command output, or numbers.
- The `/verify` run, or the existing checks used when no verification skill exists.

"It builds" is not proof.

## Result

After the owner looks at the result, wait. Merge only when the owner says merge.

If a check failed, say what failed, what you fixed, and the passing rerun. Stop after 2 fix tries and report the remaining failure.

If the owner corrected the same thing twice, name the linter or test you added in this pull request.
