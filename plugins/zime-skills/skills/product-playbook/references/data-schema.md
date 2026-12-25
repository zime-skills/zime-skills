# Data file for the playbook page

`scripts/build_playbook.py` takes one file, `playbook.json`. It follows the row model that the battle card and the learning path also use. `references/example.json` is a complete, made up sample in document mode for one stage: copy its shape, never its content.

```json
{
  "company": "Northwind",
  "subject": {"name": "Secure Access", "type": "product"},
  "product": {"about": {"text": "One or two sentences from the company's product page.", "links": [{"label": "example.com", "url": "https://example.com/secure-access"}]}},
  "mode": "document",
  "document": {"id": "the document_id from artifact_build, when the document is in Zime Documents", "name": "Secure Access playbook v3"},
  "range": {"from": "2026-06-01", "to": "2026-12-01"},
  "filter": {"outcomes": ["won", "lost"], "stages": []},
  "builtAt": "2026-12-12",
  "deals": [{"id": "d1", "name": "Tessel Retail", "outcome": "won", "url": "https://...", "stage": "Negotiation", "close": "2026-10-02"}],
  "calls": [{"url": "https://...", "name": "Demo 2", "date": "2026-10-20", "dealId": "d1"}],
  "stages": ["MQL", "Discovery", "Proof of concept", "Negotiation"],
  "competitors": ["Gatewall"],
  "summary": "Two sentences, only from rows in the page.",
  "asked": ["Every Ask Zime question, exactly as sent, in order."],
  "checks": ["One sentence per thing the user must verify."],
  "sections": [
    {"key": "pains", "tab": "Pains", "title": "Pains and triggers", "origin": "doc", "takeaways": [], "rows": []}
  ]
}
```

- `subject.type` is always `product`. The script sets `kind` and `build_id` itself.
- `mode`: `document` when there is a document (from Zime Documents or attached), else `default`. In `default` mode leave out `document`, never use `source: doc` and never set a `check`.
- `range`: the dates the user picked. Every quote date lies inside it.
- `filter`: the outcomes and stages the user picked. `stages: []` means any stage.
- `deals`: the deal list `artifact_build` returned after the yes, whole and unchanged (`link` is written as `url`). The page counts Deals, Won, Lost and Open from it. Never write counts.
- `calls`: every call that was read or quoted. Optional: the page adds the calls the quotes name.
- `stages`: the deal stage names in pipeline order. Needed for an all-stage playbook.
- `stage`: only for a one-stage playbook: `{"name": "01. MQL (inbound)", "label": "MQL", "brief": {"goal": "One sentence.", "joins": ["Role"], "exit": ["What was true on deals that moved on"], "nextStep": "One sentence."}}`. `name` is the CRM spelling, `label` the short name shown in headings. `brief.goal` is required.
- `sections`: in document mode, the document's own sections in its order (`origin: "doc"`), then every default section it lacks and any section for call content that fits none (`origin: "calls"`). In default mode, the sections of `references/default-structure.md`, with no `origin`. Keys are lowercase letters, digits and hyphens; `overview`, `changes`, `stages` and `sources` are taken by the page, and `settings`, `sidebar`, `customize`, `upgrade` and `downloads` by Claude. At most 500 rows in all.
- `takeaways`: 2 to 3 short points drawn from the section's rows, never from anything no row holds. Needed when the section has 2 or more rows.
- `rows: []` is right when nothing was found. Name the section in `checks`. Do not write a sentence that says nothing was found.

## A row

```json
{
  "id": "objections:we-just-renewed-the-vpn",
  "title": "We just renewed the VPN",
  "text": "",
  "source": "calls",
  "check": "missing",
  "publicNote": "The product page says Secure Access runs beside an existing VPN.",
  "links": [{"label": "example.com", "url": "https://example.com/secure-access"}],
  "won": {
    "deals": 1, "dealIds": ["d1"],
    "say": "",
    "quotes": [{"text": "We signed three more years on the VPN in March.", "speaker": "Jane Roe", "role": "customer",
                "dealId": "d1", "callUrl": "https://...", "call": "Demo 2", "sec": 754, "date": "2026-10-20", "stage": "Negotiation",
                "reply": {"text": "Could we start with contractors only and leave staff on the VPN?", "speaker": "Sam Lee", "sec": 771}}],
    "quoteTotal": 1,
    "rep": {"text": ""},
    "learning": [{"id": "objections:we-just-renewed-the-vpn:won:add", "action": "Add", "text": "Add this objection with the contractor-first answer."}]
  },
  "lost": {},
  "learning": [],
  "keep": false
}
```

| `source` | Means | Needs | `check` in document mode |
|---|---|---|---|
| `doc` | A line of the document | `text`: the line, word for word | `confirmed`, `contradicted` or `unused` |
| `calls` | A point from calls | at least one side with a quote | `missing` |
| `web` | A finding from a public page | `text` in our words and at least one link; no sides | none |

**Sides.** `won`, `lost` and `open` hold the evidence from deals with that outcome. Leave a side out when it has none: a side with no `say` and no quote stops the build. So does a side with no `customer` quote, a `customer` quote that holds rep speech (its speaker or words are a rep's on that deal), and a row id used twice.

- `deals` and `dealIds`: the deals of that outcome that raised the point. `deals` equals the number of ids.
- `quotes`: at most 10, most telling first; `quoteTotal` is the full count. The page shows them in the side panel that opens from the deal count and from the followed bars.
- A quote needs `text` (verbatim, transcription errors kept, cuts marked `[...]`), `speaker` (the name in the transcript), `role` (`customer` or `rep`), `dealId` (a deal of this side), `callUrl`, `date` and `stage` (the deal stage when the call was held, spelled as in `stages`). `sec`, also required, is the second in the call where the quote starts; the page turns it into the time label and the link. `call` is the call's name. When the transcript gives the speaker no name ("Speaker 2"), drop the quote. One name has one role within a deal.
- `reply`: the rep turn that follows the customer quote on the same call, with `text`, `speaker` and a `sec` after the quote's. Leave it out when the rep said nothing on the point.
- `say`: one sentence on what customers said. `rep.text`: one sentence on what reps did. Both optional. Empty shows "N/A" on the page.
- `rep.followed` (write it on every side with a rep reply): how far the reps did what the row says, counted once per deal of this side: `{"followed": 2, "partly": 1, "notFollowed": 0, "dealIds": ["d1", "d4", "d9"], "byState": {"followed": ["d1", "d4"], "partly": ["d9"], "notFollowed": []}}`. Write it only for deals whose rep turns you read; a deal with several replies takes its best one. Always write `byState` with the counts: it says which deal is in which state, and the page opens those deals from a click on a bar. Each id in `byState` is one of this side's `dealIds` and sits in one list only, and each count equals the length of its list. Anything else stops the build. Without `byState` the page shows the three counts and cannot list their deals.
- `learning`: at least one line on every side that has `say` or a quote. `action` is `Do`, `Add`, `Change` or `Ask`. The page shows the lines under "Learning from wins", "Learning from losses" or "Learning from open deals". Never write `status`, `by` or `at`: approvals live in Zime. The page shows the text under a label made from the action ("Add to playbook", "Change in playbook", "Ask reps to do this better", "Ask reps to do this"): never write the action into the text, and write the text so it reads right on its own.

**Row level.** `learning` on the row itself is only for a row with no side (a document line not heard on calls, a public row). `keep: true` marks a document line to keep as it is. `checked: true` says you read the row's quotes and they support the title in other words; without it, a row none of whose quotes shares a word with its title stops the build. `publicNote` is one sentence on what a public page says about the same point; it needs that page in `links`. A process row carries `stage`, and process rows follow the order of `stages`.

**Checks.** `confirmed` and `contradicted` need the quote that shows it. `missing` and `contradicted` need a learning line with action `Add` or `Change`.

**Ids.** Lowercase letters, digits, `:` and `-`. Unique in the file.

| Thing | Id |
|---|---|
| Calls or public row | `<section key>:<title in lower case, words joined by hyphens>` |
| Document row | `<section key>:d<first 8 hex of the sha1 of text>`. The script prints the right id when it differs. |
| Learning line | `<row id>:<won, lost, open or row>:<action>`, the action in lower case letters only: `do`, `add`, `change`, `ask`, `dont`. A second line of the same action on the same side ends in `-2`, the third in `-3` (`objections:price-too-high:won:dont-2`). |

On a refresh keep the id of every row and line that stays, also when a title was reworded.

**Words.** `title`, `say`, `rep.text`, learning lines, `takeaways` and `summary` are our words: short, plain, no em or en dashes. A link `label` is the site name, never the address. A number of deals inside a sentence never exceeds the number of deals in `deals`.
