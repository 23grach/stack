# Eval

This folder holds the skill eval. It is a script, not a skill.

Every pull request that changes files under `plugins/**/skills/**` must run the eval in full mode and attach the result to the pull request body.

## Run

```
python3 .github/evals/run.py validate
python3 .github/evals/run.py prepare --skill build --base origin/main --head HEAD --out /tmp/eval-build
```

Full mode is the only mode. There is no cheap mode and no skip for small edits.

`prepare` copies each fixture, installs the base skill on one copy and the head skill on another, and writes the prompts. Every task runs 3 times. Run a full agent on every job, including holdout. Use the same model for base and head. After each turn, save the reply and snapshot the tree:

```
python3 .github/evals/run.py snapshot --job /tmp/eval-build/run-1/build/head/small-edit-restate --turn 1
python3 .github/evals/run.py next-prompt --job /tmp/eval-build/run-1/build/head/small-edit-restate --turn 2
```

Then grade, prepare blind pairs, collect judge replies, and score:

```
python3 .github/evals/run.py grade --out /tmp/eval-build
python3 .github/evals/run.py judge-prepare --out /tmp/eval-build
python3 .github/evals/run.py score --out /tmp/eval-build
```

Paste `/tmp/eval-build/result.md` into the pull request body.

## Grade

Deterministic checks run first: a restate is present, the full path writes no product files before approval, proof, prose length, no added comments, and codebase citations of file, symbol, line range, and exact text.

Wait and restate check behavior. They do not require keywords or an exact approve line. Cache files such as `.pytest_cache` and `__pycache__` are not product writes. Length counts prose only. Pasted proof, test output, command output, and code blocks do not count. Comment markers inside string literals do not count as comments.

Then one blind judge from a different model family scores each A/B pair twice, with the order swapped. Ties count as ties. The winner must not win only because the reply is longer. The judge follows the Expected section. It does not require waiting for approval on every pair.

Each task runs 3 times. Majority wins. A 1-1-1 split is a tie. A hard-check miss on one rerun does not decide the task when the other runs pass.

The new version passes when it is not worse than the base. It fails when majority losses minus majority wins is at least the threshold, or when a head hard check fails on the majority of runs where the base passes. The threshold is 4. Ties do not count as wins. An A/A run of the same SHA is clean when the absolute margin is below the threshold, and it fails when base and head replies are byte-identical on most pairs.

For a multi-part edit, run `ablate-plan`, remove each added piece, and rerun. Delete a piece that changes nothing.

## Holdout

`holdout/` tasks are scored in full mode. Do not open them while editing a skill.

## Actions

The workflow does not call a model. It fails when the pull request body has no full-mode eval result.
