# Motion checks

Evaluate every numbered check. Record pass, fail, or n-a. Report only fails. Finding ID is `motion-<n>-<path>[:symbol]`.

## Should it move

1. Motion on keyboard actions or 100+/day actions is a finding. Delaying input is [Fix first].
2. A fading highlight that follows arrow keys or the cursor is a finding.
3. Staggered menu items on daily-use UI are a finding.
4. "Delight" motion on daily-use UI is a finding.

## Easing and duration

5. `ease-in` on entrance, hover, or press is a finding. A subtle exit of 150ms or less may use it.
6. `linear` on non-constant motion is a finding. A spinner may use `linear`.
7. Symmetric `ease-in-out` on a user tap is a finding.
8. Product UI motion over 300ms needs a reason.
9. Budgets: press about 150ms, hover 100–150ms, tooltip 125–200ms, dropdown 150–250ms, modal or drawer 200–300ms, page 300–400ms.
10. Exit is 20–30% faster than entrance.

## Physicality

11. Entering from `scale(0)` is a finding. Start at 0.95, or 0.97 for a small element, plus opacity. Travel 8–16px unless the element comes from off-screen.
12. A popover scales from the trigger. A centered modal is exempt.
13. Press scale below 0.95 is a finding. Hover scale above about 2% is a finding.
14. Hover lift on the hovered element itself causes a flicker loop.
15. A fixed pixel translate on a variable-size element is a finding.

## Interruption

16. `@keyframes` on toggles, drawers, toasts, or accordions is a finding.
17. Changing `key` must not restart the animation.
18. An `isAnimating` guard or a disabled trigger that blocks input is a finding.
19. `mode="wait"` that makes the new motion wait for the old is a finding.
20. A closing overlay must not catch clicks.
21. A stale timeout or `animationend` after quick toggles is a finding.
22. A drawer that stops dead when grabbed is a finding.
23. Interrupt tests: about 30% and 70%, 5 toggles per second, Escape halfway, click behind a closing overlay.

## Springs, exits, and cohesion

24. Bounce on press-to-close or a dashboard defaults to 0.
25. Enter animated plus instant vanish is a finding. `exit` without presence handling is a finding. A presence child needs a `key`. Resting UI must not animate on load.
26. Modal and backdrop timing must match. Exit goes the right direction. Back and Next must not use the same direction. A thumbnail must not vanish while fullscreen fades in. Parent entrance plus staggered children is a finding. Uniform stagger, more than 80ms per item, or more than 400ms total is a finding. A full-width slide in a small container is a finding.
27. Hold-to-confirm is asymmetric: fill about 2s linear, drain about 200ms ease-out.
28. Layout animation must not distort a non-px `border-radius`. SVG `transform-origin` must not stay at the viewBox default when the shape needs another origin.
29. Marketing scroll reveals must not hide the copy if the observer misses. An auto-carousel needs pause. An intro must not replay on every nav.

## Interaction timing and physics

30. The first tooltip waits 500ms. Later tooltips are instant until 300ms after the last closes. Instant tooltips do not fade. Avoid a per-tooltip 0ms provider.
31. Hover opens: submenu 100ms, nav menu 200ms, hover card 600ms open and about 300ms close, tooltip instant close.
32. Dead strips between toolbar buttons, a submenu missing a safe triangle, and unbridged hover gaps are findings.
33. Drag threshold is 10px on touch and 2px on mouse. Drag must not start from text selection. A drag that ends on a button must not click it. Suppress clicks about 300ms. A flick that ends on an input must not focus it. Suppress focus about 200ms.
34. Press shows on `pointerdown` and acts on release. Scroll must cancel press. Touch list rows wait about 100ms before pressed. Long press is 500ms with 10px wobble tolerance.
35. Rubber-band tension at slider or sheet limits. No sloppy elastic drag.
36. Release checks distance and velocity. Toast: 45px or 0.11 px/ms. Sheet: 25% or 0.4 px/ms. Resting about 90ms before release uses distance only. Pulling back 10px cancels. Disable drag momentum for slotted snaps.
37. Toast timers are 4000ms, or 6000ms with an action. They pause on hover, press, focus, and a hidden tab, then resume the remainder.
38. Escape or outside click closes only the topmost layer. A press that starts inside a popover does not dismiss it.
39. Enter is ignored during IME composition. One trackpad swipe does not skip multiple carousel slides. A held stepper repeats: first, then 400ms, then every 60ms.
40. An idle cursor must not steal keyboard list highlight. Hovering the last item must not scroll the list.
