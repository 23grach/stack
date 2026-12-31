# Stack

```
npx skills add 23grach/stack
```

## Skills

### Writing

- [huh](plugins/writing/skills/huh/SKILL.md) turns audits, research reports, and dense replies into plain language.

### Review

- [audit](plugins/review/skills/audit/SKILL.md) runs the applicable aspect skills and merges one plain-language report. Optional `code` or `design` limits the pass to that zone.
- [ci](plugins/review/skills/ci/SKILL.md) reviews CI wait, install, and run time, then ranks speed fixes by savings, effort, and risk.
- [codebase](plugins/review/skills/codebase/SKILL.md) reviews codebase quality and AI-native readiness.
- [design](plugins/review/skills/design/SKILL.md) reviews tokens, components, UI craft, and theming.
- [accessibility](plugins/review/skills/accessibility/SKILL.md) reviews keyboard access, screen readers, focus, contrast, and reduced motion.
- [performance](plugins/review/skills/performance/SKILL.md) reviews runtime cost, loading, bundles, layout shift, and backend hot paths.
- [motion](plugins/review/skills/motion/SKILL.md) reviews motion design, interruption, and interaction timing.
- [ux](plugins/review/skills/ux/SKILL.md) reviews touch, viewport, form fields, copy, loading and error screens, and worst-case data.
- [seo](plugins/review/skills/seo/SKILL.md) reviews public pages, metadata, sharing, icons, and the launch path.
- [release](plugins/review/skills/release/SKILL.md) reviews secrets, debug leftovers, install steps, scripts, and production builds.
- [security](plugins/review/skills/security/SKILL.md) reviews application and API security, access control, and trust boundaries.
- [repository](plugins/review/skills/repository/SKILL.md) drafts GitHub README, metadata, license, features, and leftover cleanup.

### Workflow

- [initialize](plugins/workflow/skills/initialize/SKILL.md) asks the owner for personal rules, drafts a short AGENTS.md plus checks, and on a later run updates only what changed.
- [verify](plugins/workflow/skills/verify/SKILL.md) creates a project-local verification skill and feature map when they are missing, or adds only what is missing, then runs verification once.
- [build](plugins/workflow/skills/build/SKILL.md) restates a change, waits for one approval, builds it, proves each approved line, and hands over a pull request.
