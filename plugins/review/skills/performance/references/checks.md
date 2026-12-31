# Performance checks

Evaluate every numbered check. Record pass, fail, or n-a. Report only fails. Finding ID is `performance-<n>-<path>[:symbol]`.

Skip UI-only checks when the target has no UI.

Maximize performance without touching the visual output. Prefer an engineering fix that keeps the rendered result identical. Do not recommend cutting animations, simplifying design, removing visual details, or lowering visual quality. If a fix would visibly change appearance, flag that tradeoff instead of proposing a silent visual downgrade.

## Lighthouse Performance 100

Target 100 on mobile and desktop. Hit these without changing the visual output:

1. TBT under 200ms. INP at most 200ms.
2. LCP at most 2.5s. About 1s is the 100 target.
3. CLS 0.
4. FCP at most 1.8s.
5. Speed Index at most 3.4s.

A miss is a finding. Fix with engineering that keeps the rendered result identical. Do not drop motion, simplify design, or lower visual quality to chase the score. If a metric can only improve by a visible change, flag that tradeoff.

## Backend and CLI

6. N+1 database or API query loops are a finding.
7. Unbounded database or memory reads without pagination or streaming are a finding.
8. Synchronous or blocking I/O on a hot request path is a finding.
9. Uncached repeated expensive work is a finding.

## Transitions and animations

10. Flag `transition: all`, `transition-all`, and a bare `transition`.
11. Do not animate `width`, `height`, `margin`, `padding`, `top`, or `left`. Animating those on a frequent interaction is [Fix first].
12. Continuous or large-area `box-shadow`, `border-radius`, or `color` animations are a finding.
13. [Fix first] `setState` in scroll, drag, pointer-move, or rAF handlers is layout thrashing.
14. rAF motion must not run during nav or hydration.
15. Old motion-library `x` / `y` / `scale` values that run on the main thread are a finding.
16. An inherited CSS variable on a parent must not drive children transforms.
17. `blur()` above 20px on animated elements is a finding. `backdrop-filter` on a full-screen overlay or a sticky header over a long page is a finding. Keep the same look with a cheaper technique. Keep the effect.
18. Indiscriminate `will-change`, including `all` or layout props, is a finding.

## Lists, assets, and bundles

19. Unbounded lists, or more than 200 rows without virtualization or paging, are a finding. An unbounded list is [Fix first].
20. Off-screen or hidden-tab loops, video, canvas, and polling are a finding.
21. Above-the-fold fonts are preloaded with `crossorigin`. Unused weights stay out.
22. [Fix first] Render-blocking oversized assets on initial load are a finding. Load the hero image with the first paint. Mark only the hero image `priority`. Below-the-fold images load later. Photos over 300KB, thumbnails that load full uploads, and upscaled rasters are findings. Serve the right size and format while keeping the same on-screen look. If compression would visibly change the image, flag that tradeoff.
23. Search is debounced about 300ms and drops stale responses.
24. Scroll listeners are passive. Debounce or throttle `resize` and other high-frequency listeners.
25. Heavy libraries, editors, and full icon packs must not import in the root layout.
26. Static pages must not fetch per request. A cookie read must not opt a marketing layout out of static render.
27. A theme switch must not animate every color independently.
28. Static assets are cacheable. Unchanged data is not refetched on every visit without a reason.

## Layout shift

Check cold load, a slow network, 390px, and 1440px. A fix must reserve the final size. Hiding or fading the jump is not a fix.

29. Web font swap metrics mismatch, un-preloaded display or bold fonts, `font-display: block`, and icon fonts that pop in.
30. [Fix first] Images, video, iframes, user uploads, avatars, fill images, inline SVGs, embeds, and carousels need reserved dimensions. Unreserved media that causes severe layout shift is a blocker.
31. Conditional async blocks inserted after load, a spinner smaller than the list, a filter or page that clears the list to a spinner, `fallback={null}`, lazy chunks without a placeholder, auto-layout table reflow, and late header counts.
32. Skeletons sized to `font-size` instead of `line-height`, wrong row count or spacing, and optional lines.
33. Changing digits that are not tabular, unreserved count width, a button that resizes on label or spinner change, and bold-on-hover.
34. Borders that appear only on hover, focus, or selection. Errors that push the submit button. "Copied" that pushes the button. Toasts in document flow.
35. Scrollbar shift of about 15px. Use `scrollbar-gutter: stable`. Dialog scroll-lock shift. Banners that push the page.
36. `dvh` resizing mid-scroll. Use `svh`.
37. Hydration swaps: "Sign in" to avatar, `localStorage` sidebar, `useMediaQuery` layout, `if (!mounted) return null`, locale or timezone date length shifts, FOUC.
38. Copy inserted above the reader, chat prepend jumping scroll, broken `#anchor` or back scroll restoration.
39. Ad, chat, or consent widgets, or sticky header height changes.

The Layout Instability API misses transforms, cross-origin iframes, and in-place text width shifts. A clean CLS score is not proof those are fine.

## Concurrency and complexity

40. Independent async requests run in parallel.
41. Shared mutable data is checked for lost updates. Shared mutable state that two tasks can write is a finding unless one owner serializes access.
42. Nested loops over the same data, or repeated lookups in an array that should be a map or set, are a finding.
