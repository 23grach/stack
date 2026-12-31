# Template and examples

The reply starts with `> **Verdict:**` and one or two short sentences. Then a 5-column table or short bullets. Then an optional `**Needs human / device**` checklist. Then `Pick row numbers to work on, or start with the Fix first rows.` Priority labels: `Fix first`, `Fix next`, `Later`. Always state whether to do or skip something. When options appear, mark the best pick in parentheses. No emojis.

## Example 1: table

Fictional `pulse-board` app. Do not copy it.

> **Verdict:** Big boards freeze the screen and closed tabs leak memory. Do the urgent rows. Skip a rewrite.

| # | Priority | What's wrong | How to fix it | What will change |
|---|---|---|---|---|
| 1 | Fix first | Opening a big board loads every card at once. The screen freezes for 4 seconds. | Load only cards on screen (recommended). Fetch the rest as the user scrolls. | Big boards open in under a second with no freeze. |
| 2 | Fix first | Closed tabs stay in memory until restart. Memory grows past 1 GB. | Clear a tab's data as soon as the user closes it (recommended). | Memory stays steady during long sessions. The app stops crashing. |
| 3 | Fix next | The save button shows no feedback while saving. Users click it twice. | Disable the button and show "Saving..." until it finishes. | Users see it working and stop creating duplicate items. |
| 4 | Later | Filters reset every time you return to the list. | Save the active filter in the page address. Skip a full settings rewrite. | Coming back keeps the exact list view you left. |

**Needs human / device**

- Open a big board on a phone and confirm it stays smooth while scrolling.

Pick row numbers to work on, or start with the Fix first rows.

## Example 2: bullets

Use short bullets when restating a dense reply or listing a few points.

> **Verdict:** Checkout traffic is stalling the whole site. Free database connections before calling payments first. Skip a full checkout rewrite.

- **Fix first.** Checkout holds a database slot while waiting for payments. Release it first (best pick) so other pages stay online during spikes.
- **Fix next.** Checkout pauses while writing logs to disk. Write logs in the background so checkout stays fast under load.
- Skip a full checkout rewrite. It costs more and leaves the stall in place.

Pick row numbers to work on, or start with the Fix first rows.

## Example 3: prose

Use a plain sentence when the reply is one choice.

> **Verdict:** Keep the current cache. Skip the rewrite.

Keep the current cache (recommended). Skip the rewrite. The cache already hits the speed target.

## Example 4: Before / After

Use this for any change text written through this skill. One row per change. Reader's language. Values from code in `code` spans. Skip the table when there is nothing to compare.

> **Verdict:** Make the lines thicker.

| What | Before | After |
| --- | --- | --- |
| Line stroke | `0.5` | `0.75` |

A new feature uses Before `none`. After is the concrete behaviour.
