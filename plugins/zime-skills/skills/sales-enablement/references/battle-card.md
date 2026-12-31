# Battle card

A competitor battle card from the workspace's deals and call transcripts, or a check of an existing card. It is the same builder the dashboard's Battle card page uses, so every count here matches that page.

## Tools

Every call sends `kind: "battle_card"`.

| Tool | Required | Optional |
|---|---|---|
| `artifact_subjects` | `kind` | `query` |
| `artifact_build` | `kind`, `start_date`, `end_date`, and `subject_id` or `subject` | `outcomes`, `stages`, `mode` (`build`, `redline`, `upload`), `card_text`, `card_file_name`, `document_id`, `product`, `confirm` |
| `artifact_status` | `kind`, `version_id` | `wait` |
| `artifact_get` | `kind`, and `subject_id` or `subject` | `version_id`, `product`, `quotes` (0 to 10) |

## Kind details

- **Competitor.** `artifact_subjects` gives each with `closed_won`, `closed_lost`, `has_published`, `has_draft`, `has_document`, `low_data`. Pass the chosen `subject_id` from then on. An answer of `multiple_matches` or `no_match` lists candidates: show them and ask.
- **Product.** When the user names one of the company's own products ("a card for ZTNA"), send it as `product` on `artifact_build` and `artifact_get`. Never present a card built without `product` as a card for one product.
- **Dates.** `start_date` and `end_date` are both required, as `YYYY-MM-DD`.
- **Deals.** Offer Won, Lost and Open in any mix, then any stage or one or more stages from `counts.by_stage`. Call `artifact_build` without `confirm` again when the pick changes. Send `outcomes` on the cost call and on the confirm call, and `stages` when the user picked any.
- **Document check.** `upload`: send the whole text of the attached file as `card_text` and its name as `card_file_name`. Keep headings, list items and table rows as plain lines. The limit is 60,000 characters. `redline`: send no file. If several card files are listed (one can be "<Competitor> battle card published in Zime"), ask which one and send its `document_id`. The first answer returns a `document_id`: send it on later calls and leave `card_text` out.
- **Cost.** One short message: competitor, mode, dates, deals by outcome and stage, and "up to N credits" with the credits the user has. `low_data` true: say the card will be thin. `read_all_dates` true: no deal closed in the range, so closed deals of every date are read.
- **Wait.** Follow the build with `artifact_status` and `wait: true`, as "While a build runs" in `flow.md` says. Then call `artifact_get` with `subject_id`, `version_id` and `quotes: 10`.
- **Show an existing card.** Skip the build and call `artifact_get` without `version_id`. A `version` of null means nothing was built yet: offer to build.

A battle card is never built for an objection, pain, stage, industry, region or topic. Offer a playbook or a learning path for those.

## The page

1. Save the `artifact_get` answer to `card.json`, exactly as it came.
2. Run `build_card.py` (see `files.md`) on `card.json`. Lines starting with `warning:` are about the server's data: the script repairs it or leaves the bad item out. Do not edit the data to silence them.
3. Publish `out.html` as an artifact titled "<our company> vs <competitor> battle card". Update the page of this competitor if one already exists. Then save its link ("Save the page link" in `flow.md`).
4. Declare the capabilities after every publish (the declaration replaces the whole set):
   `{"downloads": true, "mcp": {"servers": [{"server": "Zime", "tools": ["artifact_get", "artifact_status", "artifact_build", "artifact_versions", "artifact_diff", "artifact_review", "artifact_restore", "artifact_publish", "artifact_new_data"]}]}}`

Reply in two or three lines: what was built, the deal counts, the credits used, and that the page has Refresh, Version history, Export and Publish.
