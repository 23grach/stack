# Stack

Skills live under `plugins/<plugin>/skills/<skill-name>/` (`SKILL.md` plus optional `references/`). The repo root holds only `README.md`, `LICENSE`, `AGENTS.md`, `CLAUDE.md` (which loads this file), `skills.sh.json`, `.gitattributes`, `.claude-plugin/`, `.cursor-plugin/`, `plugins/`, and `.github/`.

## Rules

- Agent-agnostic plain markdown skills. No vendor-only features.
- Keep `SKILL.md` slim and light on tokens. Put templates, examples, and long checklists in `references/`.
- Keep rules and examples stack-agnostic so any codebase can use them.
- Keep `README.md` minimal (`# Stack`, `npx skills add 23grach/stack`, brief skill list).
- No comments in YAML or config files.
- Optional standard or Claude Code frontmatter fields (`disable-model-invocation`, `argument-hint`, `disallowed-tools`) are allowed when they degrade cleanly on other agents.
- Every pull request that changes skill files must run `.github/evals` in full mode and attach the result to the pull request body.

## Commits

- A commit title is a short imperative under 65 characters, with no conventional-commit prefix (`feat:`, `fix:`, etc.) and no trailing period.
- A blank line follows, then one or two plain sentences on what changed in the code.
- Commits and pull requests carry no co-author trailers and no AI, Claude, or bot credits.
- Pull request titles and descriptions follow the same format.
