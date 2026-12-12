# Data files for the battle card page

`scripts/build_card.py` takes two files.

## card.json

The answer of `battle_card_get`, saved exactly as returned: the whole answer, or only its `data` object. Do not edit, sort or shorten it. The script drops `present` and `dashboard_path` itself.

## extra.json

The rows this skill adds. One object:

```json
{
  "builtAt": "2026-12-12",
  "summary": "Two sentences, drawn only from rows in the card.",
  "asked": ["Each Ask Zime question, as sent."],
  "checks": ["One sentence per thing the user must verify before reps use the card."],
  "learningPathUrl": "https://... (leave the key out when no learning path exists)",
  "sections": [
    {
      "key": "diff",
      "title": "Differentiators and why Northwind",
      "blocks": [
        {
          "id": "diff",
          "title": "Where Northwind differentiates",
          "rows": [ ]
        }
      ]
    }
  ]
}
```

`builtAt` is required even when `sections` is empty.

### Section keys and block ids

| Section `key` | Block `id` to use | Rows come from |
|---|---|---|
| `sw` | `strengths_new`, `weaknesses_new` | `ask` |
| `obj` | `objections_new` | `ask` |
| `msg` | `offense`, `defense` | `ask` |
| `diff` | `diff` (where we differentiate), `why` (why us) | `ask` |
| `feat` | `issues` | `ask` |
| `analyst` | `web_analyst` | `web` |
| `cust` | `web_ratings`, `web_reviews` | `web` |

When `card.json` already has a block with the same id, the page adds your rows under it. Give each block a plain `title`, for example "Why Northwind" or "Customer ratings".

### A row from Ask Zime

```json
{
  "origin": "ask",
  "title": "Reads the calls you already record",
  "sub": "Came up on 2 won deals and 1 lost deal.",
  "won":  {"customerDeals": 2, "customersSay": "...", "repsRespond": "..."},
  "lost": {"customerDeals": 1, "customersSay": "...", "repsRespond": "..."},
  "links": [{"label": "Harborvale demo, 00:18:40", "url": "https://..."}],
  "suggestions": [{"action": "Suggested", "text": "One sentence from the same answer."}]
}
```

- `origin` is `ask`. Use `won`, `lost` or `open` sides; each needs `customersSay` or `repsRespond`.
- `customerDeals` and `repDeals` are whole numbers, and only when Ask Zime's answer lets you count distinct deals. Otherwise leave them out. Never estimate.
- A point with no clear side can use `text` in place of the sides.
- `links` are recording links from the answer. Each `url` starts with `https://`.
- `suggestions` are optional and never carry an `id`. Only Zime's own suggestions have ids and can be approved.

### A row from a public page

```json
{
  "origin": "web",
  "title": "G2: 4.5 out of 5",
  "sub": "About 320 reviews, read 12 Dec 2026.",
  "text": "One or two sentences in your own words, or one short quote in quotation marks.",
  "links": [{"label": "g2.com", "url": "https://..."}]
}
```

- `origin` is `web`. Only in `analyst` and `cust`.
- At least one link, to the page the row came from. `text` or `sub` is required.
- No `won`, `lost` or `open` side.

`references/example-card.json` and `references/example-extra.json` are a complete, made up sample: copy their shape, never their content.
