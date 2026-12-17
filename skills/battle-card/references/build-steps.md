# Build the battle card page (no code)

This replaces `scripts/build_card.py`. Follow it exactly; do not skip a check to make a page build faster.

## 1. Check the data

The data must be the `data` object of the `battle_card_get` answer, saved exactly as it came — not the whole tool answer. If it has a top-level `data` key and no `sections` key, you saved the wrong object: go back and save `answer.data`.

Before building, confirm every one of these, and fix any failure from the tool's own answer (never invent a value) before going on:

- `version` is present. If it is missing, no card has been built for this competitor yet — stop and say so.
- `competitor.name` is present.
- `closedDeals` is an object with all of: `total`, `won`, `lost`, `closeFrom`, `closeTo`.
- `sections` is a list.
- Every section has a `key` and a `blocks` list.
- Every block has a non-empty `rows` list.
- For a row in a block that has `layout` set (the public-perspective layout): the row has `lines` or `ratings`.
- For every other row: the row has `title` or `line`.
- For a row that has a `won`, `lost` or `open` key: that side's object has `customerDeals`.
- Every suggestion in a row's `suggestions` has an `id` and `text`.
- No suggestion `id` repeats anywhere in the whole card.

If any check fails, do not build. Fix `card.json` from the tool's own answer and check again.

## 2. Build the page

1. Drop the key `dashboard_path` from the data if present — it is not shown on the page.
2. Compute the title: `"<companyName or 'Our company'> vs <competitor.name> battle card"`.
3. Open `references/card-template.md` and take the HTML inside its fenced code block, verbatim, unedited. Confirm it contains exactly one `BATTLE_CARD_TITLE` token and exactly one `__CARD__` token. If it does not, the template is damaged — stop and say so.
4. Prepare the data text: the card's JSON exactly as checked in step 1, with every occurrence of the two characters `</` replaced by `<\/` (a backslash before the slash). This only stops the embedded data from closing the page's own `<script>` tag early — leave every other `<` in the data untouched.
5. Prepare the title text: in the title from step 2, replace `&` with `&amp;` and `<` with `&lt;`.
6. In the template, replace the `BATTLE_CARD_TITLE` token with the prepared title **first**, then replace the `__CARD__` token with the prepared data **second**. Doing the title first and the data last means nothing inside the card's own text can accidentally match a token.
7. The result is the finished page. Publish it as the artifact exactly as written — do not retype, reformat or redesign it.

## 3. What to tell the user

State the section count, the total row count across all sections, and the title you built. If you dropped or fixed anything in step 1, say what.
