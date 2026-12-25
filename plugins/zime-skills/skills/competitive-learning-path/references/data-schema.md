# Learning path data file

One JSON file holds everything the page shows. `scripts/build_path.py` checks it and builds the page.
`example.json` is a complete, made up sample: copy its shape, never its content.

## Top level

| Key | Shape | Notes |
|---|---|---|
| `kind` | `"learning_path"` | |
| `company` | string | The seller's company. Never "Zime" unless Zime is the seller. |
| `subject` | `{name, type}` | `type` is `competitor`, `product` or `topic`. It drives every title: a competitor reads "<company> vs <name> learning path", a product or topic reads "<name> learning path". |
| `mode` | `default` or `document` | In document mode add `document {id, name}` (`id` is the `document_id` from `artifact_build` when the document is in Zime Documents) and give every section an `origin`. |
| `range` | `{from, to}` | `YYYY-MM-DD`. Every quote date sits inside it. |
| `filter` | `{outcomes[], stages[]}` | The user's pick: any of won, lost, open; stages empty means any stage. |
| `builtAt` | `YYYY-MM-DD` | |
| `slug` | lower case, hyphens | Names the personal progress kept in the browser. |
| `hero` | `{title, accent, lede}` | `accent` is one word inside `title`. |

Do not write `build_id`, `change_summary` or `version`: the script and Zime set them.

## Evidence (from Zime, never invented)

| Key | Shape | Notes |
|---|---|---|
| `deals` | `[{id, name, outcome, url, stage, close, amount, owner, reason, story}]` | Only the deals `artifact_build` returned. `outcome` is `won`, `lost` or `open`. `url` is the deal's `link`. Leave out `close`, `amount`, `owner`, `reason` and `story` when Zime does not have them. `story` is at most 2 sentences built only from the quotes. |
| `sections` | `[{key, tab, title, origin, rows[]}]` | Always holds `objections`, `buyers-say` (What buyers say), `win` (Where we win) and `lose` (Where we lose); `rows` may be empty. In document mode the document's own sections come first, with their own keys and titles, and `origin` is `doc` or `calls`. A key is lower case with hyphens and is not one of `deals`, `watch`, `discovery`, `path`, `practice`, `quiz`, `ask`, `manager`, `sources`, nor one Claude uses: `settings`, `sidebar`, `customize`, `upgrade`, `downloads`. At most 500 rows in all. |

A row follows the shared row model:

```json
{"id": "objections:we-already-have-callwise", "title": "We already have Callwise", "text": "the lesson in one sentence, or the document's own words",
 "source": "calls | doc | web", "check": "confirmed | missing | contradicted | unused",
 "links": [{"label": "example.com", "url": "https://..."}],
 "won": {"deals": 2, "dealIds": ["d1", "d2"], "say": "", "quoteTotal": 2,
         "quotes": [{"text": "...", "speaker": "Ana Rivera", "role": "customer", "dealId": "d1", "callUrl": "https://...", "call": "Intro call",
                     "sec": 410, "date": "2026-03-04", "callType": "external",
                     "reply": {"text": "...", "speaker": "Dev Sample", "sec": 500}}],
         "rep": {"text": ""},
         "learning": [{"id": "objections:we-already-have-callwise:won:do", "action": "Do", "text": "..."}]},
 "lost": {}, "open": {}, "learning": []}
```

- Row id: `<section key>:<slug of the title>`; a document row is `<section key>:d<first 8 hex of sha1 of the line>`. Learning id: `<row id>:<won, lost, open or row>:<action>`, the action in lower case letters only: `do`, `add`, `change`, `ask`, `dont`. A second line of the same action on the same side ends in `-2`, the third in `-3` (`objections:price-too-high:won:dont-2`). Keep ids on a refresh.
- A side exists only when it has `say` or a quote: a side with neither stops the build. So does a side with no `customer` quote, a `customer` quote that holds rep speech (its speaker or words are a rep's on that deal), and a row id used twice. Its outcome comes from the deals in `dealIds`, never from the call.
- `checked: true` on a row says you read its quotes and they support the title in other words; without it, a row none of whose quotes shares a word with its title stops the build.
- `quotes`: at most 10 per side, `quoteTotal` holds the full count. `callType` is `external` on every evidence quote. `sec`, required on every quote, is the start in seconds; the page makes the time label and the link from it. A quote's `dealId` is one of its side's `dealIds`. When the transcript gives the speaker no name ("Speaker 2"), drop the quote. `reply` is the rep turn that follows on the same call; leave it out when the rep said nothing.
- `rep.followed` (optional): how far the reps did what the row says, counted once per deal of this side: `{"followed": 2, "partly": 1, "notFollowed": 0, "dealIds": ["d1", "d4", "d9"], "byState": {"followed": ["d1", "d4"], "partly": ["d9"], "notFollowed": []}}`. Write it only for deals whose rep turns you read; a deal with several replies takes its best one. Always write `byState` with the counts: it says which deal is in which state, and the page opens those deals from a click on a bar. Each id in `byState` is one of this side's `dealIds` and sits in one list only, and each count equals the length of its list. Anything else stops the build. Without `byState` the page shows the three counts and cannot list their deals.
- `learning` actions: `Do`, `Don't`, `Add`, `Change`, `Ask`. Every side with evidence has at least one line. Row level `learning` is only for a row with no side (a document line not heard on calls, a public page). The page shows the text alone, without the action: write it so it reads right on its own, and start the text of a `Don't` line with "Do not".
- A row in `win` needs a won side with a quote. A row in `lose` needs a lost side with a quote.
- Empty means an empty string or a missing key. The page prints "N/A". Never write "Not recorded" or a similar sentence.

## Course

| Key | Shape |
|---|---|
| `clips` | `[{title, line, buyer, rep}]`: moments to watch. `buyer` (role `customer`) and `rep` (role `rep`) are quotes from one call, the rep after the buyer, each with `text, speaker, role, dealId, callUrl, call, sec, date`. |
| `coach` | `[quote]` with `role: "coach"` and `callType: "internal"`: internal and training calls only, no `dealId`. A coach is never a customer on another quote. |
| `discovery` | `[question]`: 4 to 6, from what worked or what coaching recommended. |
| `path` | `[{title, tasks: [{id, title, hint, day, tab, url, assignment}]}]`. Must include ids `qz` (ticked by the quiz) and `so` (manager sign off). `tab` is a tab of the page: `deals`, a section key, `discovery`, `practice`, `quiz`. A task that sends the rep to a call moment has `url`, the recording link with `?t=<seconds>`. `assignment: true` gives a link box. |
| `scenarios` | `[[id, title, setup, [good looks like], [quotes]]]`: role plays, with the quotes written in full. |
| `quiz` | `[[question, [options], index of the right option]]`: 5 to 6, every answer provable from a quote. Spread the right option across positions. |
| `quizPrompt`, `askPlaceholder` | strings |
| `checks` | `[[bold lead, sentence]]`, always pairs of two strings: everything a rep must not repeat until confirmed (unverified prices, percentages, claims, thin evidence). |

No em or en dashes in any copy you write. Quotes and names from Zime are exempt.
