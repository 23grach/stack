# Report template

Commands here are examples, not a required stack. The reply is only this report, starting with the verdict line. Columns: Sev, What's wrong, How to fix it. List only problems. Sort by severity: Critical, High, Medium, Low. No scores or other metrics in review mode. Write each problem and fix in short sentences a non-specialist can follow. File names and commands stay in code spans. When one fix also solves another problem, put both in that row.

## EXAMPLE DATA

Fictional `lumen-shop`. Do not copy it.

> **Verdict:** Nothing says which color list is the current one. Fix that first. 1 Critical, 1 High, 1 Medium, 1 Low.

| Sev | What's wrong | How to fix it |
|---|---|---|
| Critical | `src/theme.css` and `src/theme.ts` both define every color, and they disagree. Nothing says which file wins. | Keep the colors in `src/theme.css` and delete `src/theme.ts`. |
| High | The same blue `#2563eb` is written out in `src/button.css`, `src/link.css`, and `src/banner.css`. | Add one named color and use it in those 3 files. |
| Medium | `src/button.tsx` and `src/app-button.tsx` both render a button. Screens use both. | Keep `src/button.tsx` and switch the 4 call sites off `src/app-button.tsx`. |
| Low | `src/menu.tsx` fades in over 200ms. `src/dialog.tsx` fades in over 150ms. No other motion disagrees. | Use one shared duration for both. |

#### Two color lists disagree

- **Evidence:** `src/theme.css:2` sets blue to `#2563eb`. `src/theme.ts:4` sets blue to `#1d4ed8`. No file says which list wins.
- **Change:** Keep the colors in `src/theme.css` and delete `src/theme.ts`.

#### The same blue is written out in 3 files

- **Evidence:** `src/button.css:11`, `src/link.css:4`, `src/banner.css:18`.
- **Change:** Add one named color and use it in those 3 files.

### Fix mode

Add this only after the named rows are changed. Say what changed, and for a refactor whether the code got simpler. If the done command fails, or a refactor did not get simpler, say that the row was reverted.

`HEAD before: a1b2c3d · branch: review-fixes · after: e4f5g6h · done command: pass`

Placeholder SHAs.
