# UX checks

## Touch, viewport, and keyboard

- [Fix first] Inputs under 16px on touch zoom the page. A width breakpoint such as `md:text-sm` still fails on a tablet.
- `:hover` is gated to `(hover: hover) and (pointer: fine)`, unless the stack already gates hover.
- Tap targets are at least 44×44px on touch and 40×40px on desktop. Extended hit areas must not overlap.
- Missing `touch-action: manipulation` is a finding. Missing `:active` is a finding, especially after removing the tap highlight.
- `100vh` or `h-screen` on an app shell or bottom-pinned UI hides under the phone URL bar. Prefer `svh` or `dvh` as the product needs.
- Fixed bars need `env(safe-area-inset-*)`. Safe-area values need `viewport-fit=cover`.
- Overscroll chaining or pull-to-refresh inside an app shell, drawer, or modal is a finding. `touchmove` plus `preventDefault` is a finding.
- `user-select: none` on `body` blocks copy. Controls that omit it let a long-press select the label.
- A carousel, slider, or sheet needs `touch-action`. `none` must not trap page scroll.
- Autoplay video needs `muted` and `playsinline`.
- Autofocus on touch opens the keyboard. That is a finding unless the screen exists to type.
- A bottom composer covered by the keyboard needs `interactive-widget=resizes-content`. Fixed bottom UI must not cover the last field at 375px.
- A tall sticky header in landscape is a finding. Anchors need `scroll-margin-top`.
- [Fix first] Sideways scroll from `100vw`, a long URL or email, `<pre>`, or a table breaks the mobile layout. `overflow-x: hidden` on `body` breaks `sticky`.
- A single `theme-color` for both schemes is a finding.
- [Fix first] A modal or sheet that cannot be closed is a finding.

## Forms and inputs

- [Fix first] The submit button stays enabled in flight, or never re-enables on failure.
- Inputs outside a `<form>` make Enter fail. A textarea missing Cmd/Ctrl+Enter is a finding.
- A `catch` that only logs, or a `fetch` that does not check non-2xx, is a finding. The form must not clear input on error.
- Validation runs on blur or submit, then re-checks on change after an error. Validating on every keystroke before the first blur or submit is a finding.
- Errors belong next to the field. A top summary alone is a finding. Vague messages such as "Invalid input" are a finding. Focus moves to the first invalid field.
- Wrong input `type` or missing `autocomplete` tokens are findings. `autocomplete="off"` on username, email, password, or OTP is a finding.
- [Fix first] A destructive action without confirmation or undo is a finding. `window.confirm()` is a finding. A confirm button labeled "OK" is a finding.
- A dead zone between a checkbox and its label is a finding.
- An icon beside an input should sit inside the field and be clickable when it acts.
- Known values are prefilled. A long form must not lose work on back or refresh.

## Copy and leftovers

- Placeholder copy is a finding: lorem ipsum, "John Doe", `example.com`, TODO or TBD, `href="#"` or empty links, filename as `alt`. Placeholder copy on a public page is [Fix first].
- Fabricated proof is [Fix first]: stats, testimonials, logo walls, or compliance claims with no source in the repo. Remove it or flag it. Do not reword it.
- Weak labels are a finding: "Submit", "OK", "Click here", "Something went wrong", link text "here", Title Case everywhere.
- Dates, numbers, and currency use `Intl`. Hand-formatted strings are a finding.

## Loading, empty, and error

- An empty list that renders `null` or "No items" is a finding. First-run empty is [Fix first]. The empty screen matches the filled size. Search with no results needs its own message and a clear action.
- A failed request that renders nothing, spins forever, shows a raw `TypeError`, shows the default framework error or 404 page, or gives no next step is a finding.
- A wait over 400ms with no indicator is a finding. A spinner that flashes on an 80ms response is a finding. Delay about 150ms. Use a skeleton where a skeleton belongs.
- User text needs truncation or `overflow-wrap`. A flex child needs `min-width: 0`. Truncated text needs a way to read the rest.
- A decorative overlay needs `pointer-events: none`.
- An optimistic update rolls back on failure.
- A copy button shows confirmation for about 1.5s.
- A toast under a modal is a finding.

## Worst-case data

Check plausible extremes the product can receive.

- Names: long hyphenated, 1 letter, CJK, RTL, stacked diacritics, emoji or ZWJ, extra spaces, missing name.
- Unbreakable emails, URLs, UUIDs, and file names.
- German compounds, a translation 30% longer, 12 tags, empty or whitespace title, literal `<script>` or `&amp;`, newlines in a single-line field.
- Numbers: 0, 1 ("1 members"), 1284 unformatted, huge currency, negatives, float noise, 142%, `null` or `NaN`, locale separators.
- Lists: 0, 1, exact page size, page size plus 1, 1000+ items.
- Time: "0 seconds ago", more than 7 days, future dates, 1970, timezone day shifts.
- Media: 404 avatar, no avatar, extreme aspect ratios.
- Partial data, every status at once, no permission, current user in the list.
- Viewports: 320px, 280px sidebar, 2560px, 200% zoom, `dir="rtl"`.
