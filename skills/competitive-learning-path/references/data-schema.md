# Learning path data file

One JSON file holds everything the page shows. `scripts/build_path.py` checks it and builds the page.
`example.json` is a complete, made up sample: copy its shape, never its content.

## Evidence (from Zime, never invented)

| Key | Shape | Notes |
|---|---|---|
| `calls` | `{id: [date, title, account, status, url]}` | date `YYYY-MM-DD`; status `won`, `lost` (the call's deal closed that way), `open`, `customer`, `internal`; url is the Zime recording link without `?t=` |
| `q` | `{id: [callId, seconds, "HH:MM:SS", speaker, side, text]}` | side `buyer`, `rep` or `coach` (internal coaching). `seconds` is the start offset for the link. `text` is verbatim; mark cuts with `[...]`; keep transcription errors |
| `deals` | `[{name, outcome, close, amount, owner, url, story}]` | only closed won or lost deals in the range with the subject verified on a call. `amount` "Not recorded" when missing. `story` is 2 sentences of 25 words or fewer each, built only from the quotes; say "No loss reason is recorded" when none is |
| `card` | `{version, deals, won, lost, from, to}` | numbers from the battle card (`battle_card_get`), so the page can show where the card and the verified evidence differ |

## Lessons (your synthesis, tied to quote ids)

| Key | Shape |
|---|---|
| `obj` | `[{id, title, say:[quoteIds], reply:[quoteIds], lesson, do, dont}]`: one per objection, at most 5, most frequent first; at least one buyer quote each; `title` is the buyer's words in 6 words or fewer; `lesson`, `do` and `dont` are one sentence each, 20 words or fewer |
| `opens` | `[[title, quoteId]]`: up to 4 gaps buyers name in the subject; each title 6 words or fewer |
| `wins` | `[[bold lead, sentence]]`: where we win, each naming the account or quote it comes from |
| `discovery` | `[question]`: 4 to 6, taken from what worked or what coaching recommended |
| `coach` | `[quoteIds]`: internal coaching quotes (side `coach`) |
| `clips` | `[[quoteId, title, one line]]`: 4 to 6 moments to watch; each title 6 words or fewer |
| `checks` | `[[bold lead, sentence]]`: everything a rep must not repeat until confirmed (count mismatches, misattributed card lines, unverified prices, percentages, claims) |

## Course

| Key | Shape |
|---|---|
| `path` | `[[phase title, [[id, title, hint, day, href?, isAssignment?]]]]`. Must include ids `qz` (ticked by the quiz) and `so` (manager sign off). `href` is a tab: `#comp`, `#watch`, `#talk`, `#practice`, `#quiz`. Assignments (`true` as 6th item) get a link box |
| `scenarios` | `[[id, title, setup, [good looks like], [quoteIds]]]`: role plays, each "Based on <account> (<outcome>)" |
| `quiz` | `[[question, [options], correctIndex]]`: 5 to 6, every answer provable from a quote |
| `quizPrompt` | the short written answer prompt |

## Page copy

`subject` (e.g. "Gong"), `slug` (lowercase, hyphens), `built` (e.g. "11 Dec 2026"), `hero {eyebrow, title, accent, lede}` where `accent` is one word inside `title`, `opensIntro`, `askPlaceholder`.

No em or en dashes in any copy you write. Quotes are exempt.
