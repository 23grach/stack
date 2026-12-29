# Accessibility checks

Evaluate every numbered check. Record pass, fail, or n-a. Report only fails. Finding ID is `accessibility-<n>-<path>[:symbol]`.

Target Lighthouse Accessibility 100. A miss on these checks is a finding.

1. [Fix first] Icon-only buttons have an accessible name that names the action. A generic name such as "icon" is a finding.
2. [Fix first] A clickable `div`, `span`, or `svg` that acts as a button is a finding. Use a real button or link.
3. A button inside a `<form>` needs an explicit `type`. A Cancel button without `type="button"` submits the form.
4. A whole card wrapped in one link is a finding. Give it a distinct action link.
5. [Fix first] Focus rings stay visible. `outline: none` with no replacement is a finding. A parent `overflow: hidden` must not clip the ring. The ring is neutral gray, black, or white, not a brand color.
6. [Fix first] Labels are tied to inputs. A placeholder is not a label.
7. [Fix first] Keyboard access must work. A hand-rolled modal moves focus in, traps it, closes on Escape, returns focus to the trigger, and sets the background `inert`. Hidden drawers and accordions that use `opacity: 0` or an off-screen transform must leave the tab order. Use `inert` or `visibility: hidden`.
8. Errors are not shown by color alone. Use color, an icon, and a message next to the field, plus `aria-invalid` and `aria-describedby`.
9. [Fix first] Contrast is measured against the nearest opaque background. Body text needs 4.5:1. Large text (24px, or 18.66px bold) and UI parts need 3:1. Cross-check APCA: `|Lc|` at least 75 for body and 14–16px UI, at least 60 for 24px, at least 30 for placeholders, disabled text, icons, and focus rings. Check both themes. Fix by adjusting foreground lightness only. Failing contrast on primary text or controls is a blocker.
10. Images and illustrations need `alt`. Missing `alt` on the only product image is [Fix first]. Decorative SVG needs `aria-hidden`. A div-built meaningful illustration needs `role="img"` and a label.
11. Invalid ARIA roles, attributes, or values are a finding. Duplicate `id` values that break labels or ARIA references are a finding.
12. Visual order must match DOM order. Flag `order`, `row-reverse`, and positive `tabindex` that scramble reading or tab order.
13. Pages need `<main>`, one `<h1>`, no skipped heading levels, and `<html lang>`. Client route changes update `<title>`. Long nav needs a skip link.
14. Tooltips must not hold interactive links or buttons.
15. Hover-only actions must also show on coarse pointers or `:focus-within`.
16. Toasts and status counts need a live region that exists before the message.
17. Deleting the focused row must not drop focus to `<body>`.
18. A focused element must not scroll under a sticky header.
19. Keyboard shortcuts use OS-aware modifiers: `Cmd` on macOS, `Ctrl` on Windows and Linux.
20. Movement needs a reduced-motion path that keeps opacity and color and drops movement. A blanket `* { animation: none }` that kills all feedback is a finding. Smooth scroll is gated to `no-preference`. Autoplaying video or GIF needs a reduced-motion path. A looping animation must not pause on a blank frame 0.
21. [Fix first] `user-scalable=no` or `maximum-scale=1` is a finding. Never disable zoom.
