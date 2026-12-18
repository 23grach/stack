# Template shapes

Generic forms for other repos. Adapt names, labels, and fields to the repo. Do not add comments in YAML.

## Bug report

`.github/ISSUE_TEMPLATE/bug_report.yml`

```yaml
name: Bug report
description: Report a problem
labels: ["bug"]
body:
  - type: textarea
    id: what-happened
    attributes:
      label: What happened?
      description: What you saw, and what you expected instead.
    validations:
      required: true
  - type: textarea
    id: reproduce
    attributes:
      label: How to reproduce
      description: Steps that trigger the issue.
    validations:
      required: false
  - type: textarea
    id: environment
    attributes:
      label: Environment
      description: Version, OS, or other details, if they matter.
    validations:
      required: false
```

## Feature request

`.github/ISSUE_TEMPLATE/feature_request.yml`

```yaml
name: Feature request
description: Suggest a change
labels: ["enhancement"]
body:
  - type: textarea
    id: problem
    attributes:
      label: What problem does this solve?
      description: The workflow you want, and what gets in the way today.
    validations:
      required: true
  - type: textarea
    id: proposal
    attributes:
      label: Suggested change
      description: How you expect it to work, if you have an idea in mind.
    validations:
      required: false
```

## Template chooser

`.github/ISSUE_TEMPLATE/config.yml`

```yaml
blank_issues_enabled: false
contact_links:
  - name: Security report
    url: https://github.com/OWNER/REPO/security/advisories/new
    about: Report a vulnerability privately. Do not open a public issue.
```

Replace `OWNER/REPO`. Drop `contact_links` if private vulnerability reporting is off.

## Pull request template

`.github/pull_request_template.md`

```markdown
## What changed

## Why
```
