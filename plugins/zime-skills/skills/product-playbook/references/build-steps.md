# Check the playbook data and build the page (no code)

This replaces `scripts/build_playbook.py`. It is the longest check in any of these skills because a playbook makes the most claims per page — do not shortcut it. Never relax a check to make bad data pass; fix the data instead.

## 1. Required top level

`company`, `builtAt`, `mode`, `product`, `sections` must all be present. If any is missing, stop and fix the data before checking anything else.

- `company` is a non-empty string.
- `product` is an object with a non-empty `name`.
- `builtAt` is `YYYY-MM-DD`.
- `mode` is `document` or `default`.
- If `mode` is `document`, `document` is an object with a non-empty `name`.
- If `stage` is present: it is an object with a non-empty `name` (keep this as `STAGE` for the row checks below).
  - `stage.label` is required: non-empty, 24 characters or fewer, and contains none of `(`, `)`, a digit, or `/` — this is the short everyday stage name for headings (e.g. "PoC" or "MQL"), not the CRM's full spelling.
  - `stage.brief` is an object with a non-empty `goal`.
  - `stage.brief.exit` and `stage.brief.joins`, if present, are each lists.
- `stages`, if present, is a list of non-empty strings (pipeline order).
- `range`, if present, has `from` and `to` both as `YYYY-MM-DD`.
- `asked`, `checks`, `competitors`, if present, are each a list of non-empty strings.
- `summary`, if present, contains no em dash (—) or en dash (–) — rewrite the sentence, do not substitute a hyphen.
- `sections` is a non-empty list.

## 2. Each section

- `key` matches: starts with a lowercase letter, followed by 1 to 30 more lowercase letters, digits or hyphens (2 to 31 characters total) — and is not `overview`, `changes`, `stages` or `sources` (those are reserved).
- `key` is not reused by another section.
- `title` is non-empty.
- `rows` is a list (use `[]`, never omit it, when nothing was found).
- If `rows` has 2 or more entries, `takeaways` is required: a list of non-empty sentences.
- If `rows` is empty, `emptyNote` is required: what was asked and that nothing was found.

## 3. Each row

For every row, check in this order (stop checking a row's other fields only where noted):

1. `title` is non-empty.
2. `origin` is `doc`, `calls` or `web`. If it is none of these, skip the rest of this row's checks and move on, but the row still fails overall.
3. `flag`, if present, is one of `confirmed`, `missing`, `contradicted`, `unused`.
4. If `mode` is `default`: the row has no `flag`, and `origin` is never `doc` (there is no document to check against).
5. If `origin` is `doc`: `docLine` is required (the document's own words). If `mode` is `document`, `flag` must be `confirmed`, `contradicted` or `unused`.
6. If `origin` is `calls`: at least one of `buyers` or `reps` is present. `play` is required — one or two sentences, 20 words or fewer, starting with a verb, telling the rep what to do or say, built only from this row's own evidence. If there is no `reps` quote, `repNote` is required (what Ask Zime said reps did, or literally "No rep reply found on these calls."). If `mode` is `document`, `flag` must be `missing` (a calls-origin row in document mode is something the document lacks).
7. If `origin` is `web`: `links` is required and non-empty; `text` is required; the row has neither `buyers` nor `reps` (a public-web row carries no call quotes).
8. If `flag` is `confirmed` or `contradicted`: the row has a `buyers` or `reps` quote that shows it.
9. If `flag` is `missing` or `contradicted`: `suggestion` is required.
10. Every quote in `buyers` and `reps` (see step 4 below) passes its own checks.
11. Every entry in `links` has a `url` starting with `https://`.
12. If `deals` is present, it is a whole number.
13. If `publicNote` is present, `links` is required.
14. For `title`, `suggestion`, `text`, `play`, `repNote`, `buyerNote` on a row whose `origin` is not `doc`: none contains an em dash (—) or en dash (–) — rewrite the sentence.

## 4. Each quote (every entry in a row's `buyers` and `reps`)

- `quote` is non-empty.
- `deal` is non-empty (the deal or account it came from).
- `outcome`, if present, is `won`, `lost` or `open`.
- If this is a stage playbook (`stage` was set in step 1), every quote needs its own `stage` field, non-empty — the deal stage when that call was held.
- `date`, if present, is `YYYY-MM-DD`.
- `url`, if present, starts with `https://`.

## 5. Cross-checks, after every row is built

- **Deal-count tiles must not undercount.** Build, per outcome (`won`/`lost`/`open`), the set of distinct deal names (lowercase, trimmed) that any row's quotes cite with that outcome. If `deals.<outcome>` is a number and is smaller than the number of distinct deals quoted with that outcome, that is a failure — say which deals are over the count, and either raise the tile or fix the quote's `outcome`.
- **Total deals is a ceiling.** Let `total_deals` be the sum of `deals.won` + `deals.lost` + `deals.open` (the ones given as numbers). If any row's own `deals` number is greater than `total_deals`, that is a failure — a row cannot cite more deals than the whole playbook counts.
- **No sentence may overstate the total either.** If `total_deals` is set, scan every one of these free-text fields for a number immediately followed by the word "deals" (optionally preceded by "closed", "won", "lost", "open", "more", "other" or "different"): `summary`; every value in `stage.brief`; every section's `takeaways`; and every row's `title`, `text`, `play`, `suggestion`, `repNote`, `buyerNote`. If the number found is greater than `total_deals`, that is a failure — rewrite the sentence or correct the count, never state more deals than the playbook itself counts.
- **Every calls-citing section must have been asked about.** Let `with_calls` be the section keys that have at least one row with `origin: calls`. `asked` (non-empty entries) must have at least as many questions as there are `with_calls` sections — every Ask Zime question you actually sent belongs in `asked`, in order: both questions per section, the second pass, the stage questions, and the lost-deal question.

If anything in sections 1 through 5 fails, fix the data from real evidence and check everything again. Do not build on a failing check.

## 6. Build the page

1. Set `build_id` to a value unique to this build: the current UTC time as `YYYYMMDDHHMMSS` followed by a hyphen and 6 lowercase hex characters you pick.
2. Compute the title: if `stage.label` is set, `"<product.name> <stage.label> playbook"`; otherwise `"<product.name> playbook"`.
3. Prepare the title text: replace `&` with `&amp;` and `<` with `&lt;`.
4. Open `references/playbook-template.md` and take the HTML inside its fenced code block, verbatim, unedited.
5. Prepare the data text: the checked data (with `build_id` set), with every `<` character replaced by the literal six characters `\u003c`. Leave every other character untouched.
6. In the template, replace the `__TITLE__` token with the prepared title **first**, then replace the `__DATA__` token with the prepared data **second**.
7. The result is the finished page. Publish it as the artifact exactly as written — do not retype, reformat or redesign it.

## 7. What to tell the user (the numbers the script used to print)

Before replying, work out and use these exact figures — never estimate them another way:

- Lines per section: the row count of each section.
- "Lines by source": count of rows with `origin` doc / calls / web, each as a percent of the total row count.
- If `mode` is `document`: the count of rows with `flag` = `missing`, `contradicted`, `unused`, `confirmed` — the reply's "add or change" numbers.
- Sections with no `web`-origin row or `publicNote`, among `buyers`, `pains`, `value`, `proof`, `competitors`, `pricing` — name them as needing the public-page research step, or already named in `checks`.
- If `product.about` is missing, say so — it should be the product's own product-page description, with its link.
- If this is a stage playbook, any quote whose own `stage` differs from the playbook's stage — only acceptable where the row's `text` says so and it is named in `checks`.
- Sections with 1 or 2 rows ("thin") and sections with 0 rows ("empty") — name both in the reply and in `checks`.
