# Data file for the playbook page

`scripts/build_playbook.py` takes one file, `playbook.json`.

```json
{
  "company": "Northwind",
  "product": {"name": "Secure Access", "about": {"text": "Two or three sentences on what the product is, from the company's product page.", "links": [{"label": "example.com/secure-access", "url": "https://example.com/secure-access"}]}},
  "mode": "document",
  "document": {"name": "Secure Access playbook v3"},
  "range": {"from": "2025-12-12", "to": "2026-12-12"},
  "builtAt": "2026-12-12",
  "deals": {"won": 7, "lost": 5, "open": 4},
  "calls": 31,
  "competitors": ["Gatewall", "Perimeta"],
  "summary": "Two sentences, only from rows in the page.",
  "asked": ["Every Ask Zime question, exactly as sent, in order. Never a selection."],
  "checks": ["One sentence per thing the user must verify."],
  "sections": [
    {"key": "pains", "tab": "Pains", "title": "Pains and triggers", "inDocument": true, "rows": []}
  ]
}
```

- `mode`: `document` when the user gave a document, else `default`. In `default` mode leave out `document`, never use `origin: doc`, and never set a `flag`.
- `deals` and `calls`: counted from the run's one deal list: the first Ask Zime answer plus every deal a later answer quotes. A deal quoted as won, lost or open on any row is counted under that outcome. Leave a count out when Zime did not give it.
- `sections`: in the order of `references/default-structure.md`. Keys are lowercase letters, digits and hyphens. `overview`, `changes` and `sources` are taken. `rows: []` is right when nothing was found.
- `inDocument`: `false` for a default section the document lacks. Only used in `document` mode.
- `stages`: the company's deal stage names in pipeline order, from Ask Zime. With it, and a `stage` on quotes, the page shows a By stage tab.
- `stage`: only for a one-stage playbook: `{"name": "01. MQL (inbound)", "label": "MQL", "brief": {"goal": "One sentence.", "joins": ["Role"], "exit": ["What was true on deals that moved on"], "nextStep": "One sentence."}}`. `name` is the CRM spelling, `label` the short name shown in headings. `brief.goal` is required. Then `deals` and `calls` count only that stage, and every quote needs `stage`.
- A quote's `stage` is the deal stage when the call was held, spelled as in `stages`.
- `takeaways`: 2 to 4 sentences drawn from the section's rows. Required when the section has 2 or more rows.
- `emptyNote`: required when `rows` is empty. What was asked and that nothing was found.

## A row

```json
{
  "origin": "doc",
  "flag": "contradicted",
  "title": "Per-user pricing is simple",
  "docLine": "Per-user pricing is easy for buyers to budget.",
  "deals": 2,
  "buyers": [{"quote": "\"Per user does not work for us.\"", "who": "Finance Lead", "deal": "Tessel Retail", "outcome": "won", "date": "2026-10-20", "url": "https://..."}],
  "reps": [],
  "suggestion": "Change the line. Buyers with seasonal staff pushed back on 2 deals.",
  "text": "Optional plain note.",
  "links": [{"label": "example.com", "url": "https://..."}]
}
```

| `origin` | Means | Needs | `flag` in document mode |
|---|---|---|---|
| `doc` | A line of the user's document | `docLine`, word for word | `confirmed`, `contradicted` or `unused` |
| `calls` | A point from Ask Zime | at least one entry in `buyers` or `reps` | `missing` |
| `web` | A finding from a public page | `text` and at least one link; no quotes | none |

- A `calls` row also needs `play` (one or two sentences on what the rep should do or say, from this row's evidence) and either a rep quote or `repNote` (Ask Zime's description of what reps did, or "No rep reply found on these calls.").
- `buyerNote` is optional: Ask Zime's own sentence about what buyers said, shown above the buyer quotes.
- `play` is optional on `doc` and `web` rows.
- `review` is optional and set only from the user's pasted review line (SKILL.md Step 6): `{"play": "approved"}`, `{"suggestion": "rejected"}` or both. Never set it yourself.
- `publicNote` is optional on `calls` and `doc` rows: one sentence on what a public page says about the same point. It needs that page in `links`.
- `confirmed` and `contradicted` need the call quote that shows it. `missing` and `contradicted` need a `suggestion`.
- A quote needs `quote` and `deal`. `who` is the speaker's role. `outcome` is `won`, `lost` or `open`. `date` is YYYY-MM-DD. `url` is the recording link and starts with `https://`.
- Quotes are verbatim, in quotation marks. Keep transcription errors. Mark cuts with `[...]`.
- `deals` is a whole number, only when the answer names the distinct deals, and never more than the playbook's total deals.
- `title`, `suggestion`, `text` and `summary` are our words: short, plain, no em or en dashes.

`references/example.json` is a complete, made up sample in document mode: copy its shape, never its content.
