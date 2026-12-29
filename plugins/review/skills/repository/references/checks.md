# Repository checks

Evaluate every numbered check. Record pass, fail, or n-a. Report only fails. Finding ID is `repository-<n>-<path>[:symbol]`.

## Description

1. One plain sentence under 80 characters, ending with a dot. Says what the project is. No stack, no sales line, no second clause after a dash.

## Topics

2. 3–6 tags, lowercase, single words, no hyphens. Describe the project. Skip framework tags.

## README

3. Every section is optional. Skip any with nothing real or non-obvious to say. When present, keep this order and add no other sections:

1. `# Name`
2. One line that says what it is.
3. A short plain paragraph on what it does and why it exists.
4. A screenshot, or a link to the live site or demo.
5. `## Features`: 3–5 bullets, only real features for the user.
6. `## Install`: real install commands.
7. `## How to use`: only when it isn't obvious.
8. `## How it works`: only when the idea isn't obvious.
9. `## Tech stack`: a few short bullets.
10. `## Development`: 2–4 local commands, only if the owner wants it.

Every sentence and bullet ends with a dot. Say only what is true today. Leave out badges, emoji, a table of contents, Status, Roadmap, Contributing, Credits, License, and filler such as "welcome to" or "powerful". The repo's own rules win when they ask for a shorter README.

## License

4. A public repo keeps an MIT `LICENSE` file unless the owner chose another license. A private repo needs none. Replace or remove an existing license only after a yes.

## GitHub features and templates

Recommend. Do not apply.

5. Public repo: Issues on when the repo accepts bugs or requests. Pull requests on. Projects, Wiki, Discussions, Pages, and Sponsorships off unless used. Actions stay enabled.
6. Solo repo: leave branch protection off. Do not require a second reviewer. Delete head branches on merge: on.
7. Security baseline: secret scanning, push protection, dependency graph, Dependabot alerts, private vulnerability reporting.
8. When Issues is on: a bug form and a feature form. `blank_issues_enabled: false`. Send security reports through a private channel. Keep a pull request template.

## Cleanup

Inventory, read-only:

9. Stale Actions runs, artifacts, and caches.
10. Branches made by coding agents or bots, and branches of merged or abandoned PRs. Never list the default branch.
11. Agent leftovers the owner does not want. Keep any the repo's own rules keep.

Show Delete, Change, and Keep. Wait for a yes before any deletion. A history rewrite happens only after an explicit yes on an exact list.
