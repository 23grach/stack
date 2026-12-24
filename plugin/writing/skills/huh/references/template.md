# Template and examples

The reply has three parts in order: verdict line, 4-column table, and one-line next step. Columns: `Priority`, `What's wrong`, `How to fix it`, `What will change`. Sort rows from most urgent to least urgent. Reserve `🔴 Fix first` for the top urgent or high-impact rows so red stays meaningful. Keep every sentence to one idea and at most 15 words.

## Example 1: product optimization report

Fictional `pulse-board` app. Do not copy it.

> **Verdict:** 🔴 Big boards freeze the screen and closed tabs leak memory. Fix the red rows first.

| Priority | What's wrong | How to fix it | What will change |
|---|---|---|---|
| 🔴 Fix first | Opening a big board loads every card at once. The screen freezes for 4 seconds. | Load only cards on screen. Fetch the rest as the user scrolls. | Big boards open in under a second with no freeze. |
| 🔴 Fix first | Closed tabs stay in memory until restart. Memory grows past 1 GB. | Clear a tab's data as soon as the user closes it. | Memory stays steady during long sessions. The app stops crashing. |
| 🟡 Fix next | The save button shows no feedback while saving. Users click it twice. | Disable the button and show "Saving..." until it finishes. | Users see it working and stop creating duplicate items. |
| 🟡 Fix next | Search sends a request on every key press. Slow networks show stale results. | Wait 250 ms after typing stops. Cancel older requests. | Search feels snappier and always shows results for the current text. |
| ⚪ Later | Filters reset every time you return to the list. | Save the active filter in the page address. | Coming back keeps the exact list view you left. |

Pick row numbers to work on, or start with the 🔴 rows.

## Example 2: restating a dense technical reply

### Before

> The checkout handler blocks the event loop with synchronous log writes on every request and holds database connections open while waiting for the payment gateway. Under traffic spikes, the connection pool saturates and unrelated pages return 503 errors. Additionally, failed webhook retries fire immediately in a tight loop without backoff, amplifying the load.

### After

> **Verdict:** 🔴 Checkout traffic is stalling the whole site. Free database connections before calling payments first.

| Priority | What's wrong | How to fix it | What will change |
|---|---|---|---|
| 🔴 Fix first | Checkout holds a database slot while waiting for payments. Traffic spikes block other pages. | Release the database slot before calling the payment service. | Other pages stay online during checkout traffic spikes. |
| 🔴 Fix first | Failed payment notifications retry right away in a tight loop. That overloads the server. | Add a growing wait between retries. | Failed notifications stop piling onto traffic spikes. |
| 🟡 Fix next | Checkout pauses each request while writing logs to disk. | Write logs in the background instead of blocking the request. | Checkout responds faster when many people pay at once. |

Pick row numbers to work on, or start with the 🔴 rows.
