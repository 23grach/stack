# Template and examples

The reply has up to three parts in order: verdict line, body (table or short bullet points), and an optional one-line next step. Pick the format that is faster to scan. Sort ranked items from most urgent to least urgent. Reserve `🔴 Fix first` for the top urgent or high-impact items so red stays meaningful. Keep every sentence to one idea and at most 15 words.

## Example 1: table (product optimization report)

Use a table when triaging multiple findings across categories. Fictional `pulse-board` app. Do not copy it.

> **Verdict:** 🔴 Big boards freeze the screen and closed tabs leak memory. Fix the red rows first.

| # | Priority | What's wrong | How to fix it | What will change |
|---|---|---|---|---|
| 1 | 🔴 Fix first | Opening a big board loads every card at once. The screen freezes for 4 seconds. | Load only cards on screen. Fetch the rest as the user scrolls. | Big boards open in under a second with no freeze. |
| 2 | 🔴 Fix first | Closed tabs stay in memory until restart. Memory grows past 1 GB. | Clear a tab's data as soon as the user closes it. | Memory stays steady during long sessions. The app stops crashing. |
| 3 | 🟡 Fix next | The save button shows no feedback while saving. Users click it twice. | Disable the button and show "Saving..." until it finishes. | Users see it working and stop creating duplicate items. |
| 4 | 🟡 Fix next | Search sends a request on every key press. Slow networks show stale results. | Wait 250 ms after typing stops. Cancel older requests. | Search feels snappier and always shows results for the current text. |
| 5 | ⚪ Later | Filters reset every time you return to the list. | Save the active filter in the page address. | Coming back keeps the exact list view you left. |

Pick row numbers to work on, or start with the 🔴 rows.

## Example 2: bullet points (restating a dense technical reply)

Use short bullet points when simplifying a dense answer or listing a few straightforward points.

### Before

> The checkout handler blocks the event loop with synchronous log writes on every request and holds database connections open while waiting for the payment gateway. Under traffic spikes, the connection pool saturates and unrelated pages return 503 errors. Additionally, failed webhook retries fire immediately in a tight loop without backoff, amplifying the load.

### After

> **Verdict:** 🔴 Checkout traffic is stalling the whole site. Free database connections before calling payments first.

- **🔴 Fix first.** Checkout holds a database slot while waiting for payments. Release it first so other pages stay online during spikes.
- **🔴 Fix first.** Failed payment notifications retry right away in a tight loop. Add a growing wait so they stop overloading the server.
- **🟡 Fix next.** Checkout pauses while writing logs to disk. Write logs in the background so checkout stays fast under load.

Pick items to work on, or start with the 🔴 ones.
