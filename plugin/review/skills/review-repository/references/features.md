# GitHub features, settings, and templates

Read-only. Recommend changes. Do not apply GitHub settings from this skill. Draft the list and wait for an explicit yes.

Keep a feature the repo already uses. Turn a public-repo default off only when the repo does not use it.

## Public repo features

- Issues: on, when the repo accepts bugs or requests.
- Pull requests: on.
- Projects, Wiki, Discussions, Pages, and Sponsorships: off, unless the repo uses them.
- Actions: leave enabled.

On a private repo, Issues and the unused tabs can stay off if the owner does not use them.

## Settings

- Solo repo: leave branch protection off. Do not recommend requiring a second reviewer.
- Merge methods: leave the repo's current allowed methods. Suggest squash only if the owner wants linear history.
- Delete head branches on merge: on.
- Solo public repo: keep no `SECURITY.md`. Recommend private vulnerability reporting.

## Security baseline

Recommend these on:

- Secret scanning
- Push protection
- Dependency graph
- Dependabot alerts
- Private vulnerability reporting

On a private repo, recommend the same settings where the plan allows them.

## Templates

When Issues is on, keep a bug form and a feature form. Set `blank_issues_enabled` to false in `.github/ISSUE_TEMPLATE/config.yml` once those forms exist. Do not send security reports through a public issue.

Keep a pull request template at `.github/pull_request_template.md`.

Use `references/templates.md` for generic shapes. Adapt labels and fields to the repo. Labels named in a template must already exist.

## Optional notes

These are not required checks:

- Dependabot version updates, which need `.github/dependabot.yml`.
- CodeQL code scanning, when the repo has a supported language.
