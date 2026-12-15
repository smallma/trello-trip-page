# Itinerary JSON

Start with [English](../examples/en.json), [正體中文](../examples/zh-Hant.json) or [日本語](../examples/ja.json). Each fixture describes the same fictional trip. A travel assistant or a human prepares this intermediate file from cards and research.

| Field | Meaning |
| --- | --- |
| `id` | Stable trip key using letters A–Z, digits, underscores or hyphens. Use an unrelated public slug. |
| `lang` | `en`, `zh-Hant` (default) or `ja`. Controls headings, weekday labels and document language. Supply your own translated content. |
| `title`, `timeNote` | Page heading and a short statement of local time, research date and unresolved assumptions. |
| `days[]` | One or more unique dates in ascending order. Add empty travel days explicitly. |
| `days[].date`, `city`, `summary` | ISO date, place or route and the reminder visible before expanding. |
| `days[].items[]` | Each activity has `time`, `title` and `points` (an array of strings). A time can be a label like “After check-in”. |
| `items[].guide` | Optional object with `tip`, `title`, `story` and a single `source`. |
| `days[].climate` | Optional seasonal reference with station, period and units. |
| `days[].sources[]` | Each link, including a guide source, uses `label` and an HTTP(S) `url`. Use an empty array if no sources exist. |
| `checks[]` | Entries contain a unique stable `id`, `when` and `text`. An empty array hides this section. |

Every displayed string and URL becomes public when the page is shared. Source links need a connection. Checklist progress stays in the current browser's storage for that origin, trip and item ID. Keep IDs stable for equivalent tasks and assign a new ID when the task changes materially.
