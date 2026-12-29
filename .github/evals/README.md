# Eval

This folder holds the skill eval. It is a script, not a skill.

Every pull request that changes files under `plugins/**/skills/**` must run the eval in full mode and attach the result to the pull request body.

## Run

```
python3 .github/evals/run.py validate
python3 .github/evals/run.py prepare --skill build --base origin/main --head HEAD --out /tmp/eval-build
```

Full mode is the only mode. There is no cheap mode and no skip for small edits.

`prepare` copies each fixture, installs the base skill on one copy and the head skill on another, and writes the prompts. Run a full agent on every job, including holdout. Use the same model for base and head. After each turn, save the reply and snapshot the tree:

```
python3 .github/evals/run.py snapshot --job /tmp/eval-build/build/head/small-edit-restate --turn 1
python3 .github/evals/run.py next-prompt --job /tmp/eval-build/build/head/small-edit-restate --turn 2
```

Then grade, prepare blind pairs, collect judge replies, and score:

```
python3 .github/evals/run.py grade --out /tmp/eval-build
python3 .github/evals/run.py judge-prepare --out /tmp/eval-build
python3 .github/evals/run.py score --out /tmp/eval-build
```

Paste `/tmp/eval-build/result.md` into the pull request body.

## Grade

Deterministic checks run first: restate, wait for approval, proof, length limit, and no added comments.

Then one blind judge from a different model family scores each A/B pair twice, with the order swapped. Ties count as ties. The winner must not win only because the reply is longer.

The new version passes when it wins more pairs than it loses, or when the pairs tie and the new skill is shorter.

For a multi-part edit, run `ablate-plan`, remove each added piece, and rerun. Delete a piece that changes nothing.

## Holdout

`holdout/` tasks are scored in full mode. Do not open them while editing a skill.

## Actions

The workflow does not call a model. It fails when the pull request body has no full-mode eval result.
