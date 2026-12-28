# Design checks

## Shared system

1. **Shared values.** Colors, spacing, type sizes, corner radii, shadows, and layer order live on one shared list. A value used the same way in two or more places belongs on that list. Each role has one name. When the app has a dark theme, each of those names has a dark value. `z-index: 9999` or a value outside the scale is a finding.
2. **One component per job.** Two components that do the same job should be one. Use the shared component instead of restyling a raw element. The same idea uses the same prop names. Shared hover, focus, disabled, loading, error, and empty looks live on the shared component.
3. **Shared motion tokens.** Durations, easing curves, and spring settings live on one shared list. Similar interactions move the same way.
4. **Shared interaction logic.** Overlay open and close, click outside, and theme writes belong in one module. A component that only draws does not fetch data or decide business rules.
5. **One current copy.** The shared list is written once. Delete old components left beside the current one. A lint or type check blocks a new hardcoded color, spacing value, or type size.

## UI craft

- Type sizes come from the scale.
- Body line length stays between 45 and 75 characters. About 65 is the target.
- Body leading stays between 1.5 and 1.6.
- Headings use `text-wrap: balance`. Paragraphs use `text-wrap: pretty`.
- `font-synthesis: none` is set.
- Ship `woff2`. Do not ship `.ttf` or `.otf` for the web.
- At most 3 typefaces.
- Body text is at least 16px. Dense UI text is at least 14px.
- Copy uses `…` rather than `...`, curly quotes in prose, and no hardcoded uppercase in markup.
- Font smoothing is antialiased.
- Keep the page scrollbar unless the product needs a replacement.
- Icons sit on center within about 2px.
- One primary action per view.
- Spacing comes from the scale.
- Report AI-design tells as one cluster when several appear together: unchosen indigo or violet, stacked gradients or gradient text, dark-and-neon costume, generic centered hero with a pill badge and gradient orb, cream-and-serif template, generic 3-card icon grid or pre-sized bento, glass over a flat background, emoji as icons or sparkles for AI, border plus shadow plus ring plus gradient on one card, every section fading in on scroll, generic headline, no real product screenshot.

## Theming

- A single-theme app sets `color-scheme`. A light-only app still sets `light dark` only when it supports both.
- Half-built dark mode is a finding. If `dark:` classes are reachable by the OS or a toggle, mark it [Fix first] and ask a human to finish dark mode or turn it off.
- On a dark surface with L at or below 0.25, neutral body text wants L at or above 0.85.
- Hardcoded `bg-white`, hex colors, SVG `fill="#000"`, or a baked-in dark logo fail on the other theme.
- Shadows that vanish in dark mode collapse to about an 8% white ring. Image outlines are 10% black in light mode and 10% white in dark mode.
- Transparent PNGs and diagrams must work on both themes.
- Third-party widgets need a theme: code blocks, payment, auth, chat, maps, CAPTCHA.
- `::selection` stays readable. Autofill must not paint a pale background on a dark field. The favicon must stay visible on a dark tab bar.
- Nested radii are concentric: inner radius equals outer radius minus padding.
- Gradients must not band. Theme-specific fade masks must match the surface.
- Theme or sidebar state must not flash the wrong theme on reload.
