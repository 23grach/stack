# Linters

Detect the stack from marker files. Detect tools already configured from their config files, lockfiles, and scripts. Prefer a lint script the repo already has.

Install only tools the repo is missing, and only ones that fit the detected language. Keep a linter the repo already uses. Do not add a second linter for the same language. Do not add unused-code, copy-paste, or other extra scanners. Never add a tool from another language.

| Marker | Default linter if missing | Already configured when |
| --- | --- | --- |
| `package.json` | Biome. Keep ESLint if that is what the repo uses. | `biome.json`, `eslint.config.*`, `.eslintrc*` |
| `pyproject.toml`, `setup.py`, `requirements.txt`, or `.py` files | Ruff | `ruff.toml`, `.ruff.toml`, `[tool.ruff]` |
| `go.mod` | golangci-lint | `.golangci.yml`, `.golangci.yaml` |
| `Cargo.toml` | Clippy | `clippy.toml`, `.clippy.toml`, or a Clippy step already in CI |

Empty project: install none of these. Later run: install none of these.

Put mechanical rules in that linter's config. Each failure names the fix. Keep existing tests and CI. Add a CI workflow only when the repo has none. If CI exists, add the new checks to that workflow. If a dropped rule is the only job of a check, remove that check. Keep a script that still runs tests or other rules.

Enable the existing linter rule that flags a non-exhaustive switch or match over variants. Enable the existing linter rule that flags an unclosed file, connection, timer, or subscription, including on the error path.

When the owner's rules include a no-comments rule, configure that linter to ban comments except linter directives and license headers. Do not put that rule in `AGENTS.md`.
