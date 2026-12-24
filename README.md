# Stack

Skills for AI coding agents.

Stack is a growing set of skills you can add to any coding agent, like Claude Code, Cursor or Codex. Each skill teaches the agent one job it can do well in your project. Every skill is one folder with a plain markdown file, so it isn't tied to any one tool.

## Features

- Adds focused, ready-made jobs to your coding agent.
- Works with any agent that reads skill folders.
- Installs and updates with one command.
- Plain markdown you can read and change.

## Skills

- [review-codebase](plugins/review/skills/review-codebase/SKILL.md) checks agent-readiness and refactoring quality, and tells you what to fix.
- [review-design-system](plugins/review/skills/review-design-system/SKILL.md) checks tokens, components, motion, and shared UI logic, and tells you what to standardize.
- [review-repository](plugins/review/skills/review-repository/SKILL.md) brings a GitHub repo's README, description, topics, and license to one plain layout, checks features, settings, and templates, and finds leftovers to clean up.
- [huh](plugins/writing/skills/huh/SKILL.md) turns audits, research reports, and dense replies into plain language, using a simple table or short bullet points.

## Install

```
npx skills add 23grach/stack
```

## How to use

1. Ask your agent for the job by the skill's name, like "Review this repo with review-codebase."
2. The agent follows the skill and gives you the result.
