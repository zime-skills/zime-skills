# Verify quotes and build the artifact page (no code)

This replaces `scripts/verify_quotes.py` and `scripts/build_artifact.py`. Follow both exactly; neither check exists for decoration.

## 1. Verify every quote against its transcript

For every quote you plan to show (`{"id", "call_id", "quote"}`, where a cut in the quote is marked `[...]`):

1. Fetch the full transcript text for `call_id` with `get_transcript`, if you have not already fetched it this run.
2. Normalize both the quote and the transcript the same way: lowercase; turn curly quotes (`'` `'`) into a straight `'`; remove every character that is not a lowercase letter, digit, apostrophe or space; collapse runs of whitespace to one space; trim the ends.
3. Split the quote into pieces at every `[...]` or `…`. Drop any piece that normalizes to nothing.
4. The quote is **verified** only if every one of these holds:
   - The transcript was actually fetched.
   - There is at least one non-empty piece.
   - Every piece, normalized, appears as a literal substring of the normalized transcript text.
   - The pieces together have 4 words or more.
   - No individual piece is a single word (under 2 words).
5. A quote that fails any check is **dropped**: never show it as spoken words. Say in your working notes which quotes you dropped and why (not found in transcript / too short / transcript not fetched), the same as the script would have printed.

Do this for every quote before writing the data file. A quote you have not verified this way does not go in `evidence`.

## 2. Check the data file

The data object needs:

- `type`, `subject`, `title`, `summary`, `built_at`, `sections` all present and non-empty.
- `type` is one of `battle_card`, `playbook`, `product`, `learning_path`.
- Every section has `id` and `title`.
- Every item has a unique `id` (unique across the whole data file, not just its section).
- Unless the section's `kind` is `quiz`, every item has a `title` or a `body`.
- Every entry in an item's `evidence` has `who` (`buyer` or `rep`), `quote`, and `call`, and has passed the verification in step 1 (if it did not, drop it from `evidence` rather than including it unverified).
- No string value anywhere in the data contains an em dash (—) or en dash (–). If you find one, rewrite the sentence instead of swapping the character.
- Update `counts.quotes_ok` and `counts.quotes_dropped` to the totals from step 1. Set `counts.calls` to the number of distinct calls you cited, if `counts` does not already have a `calls` key.
- The data, serialized as JSON, is under 240,000 characters (the version-history limit). If it is over, cut items or quotes — do not truncate blindly.

Fix anything that fails before building. Never adjust the check to make bad data pass.

## 3. Build the page

1. Open `references/artifact-template.md` and take the HTML inside its fenced code block, verbatim, unedited.
2. Compute the title text: take `title` and remove every `<`, `>` and `&` character from it entirely (not escaped — removed).
3. Prepare the data text: the data file's JSON (as checked in step 2), with every `<` character replaced by the literal six characters `\u003c`. Leave every other character untouched.
4. In the template, replace the `__TITLE__` token with the prepared title **first**, then replace the `__DATA__` token with the prepared data **second**.
5. The result is the finished page. Publish it as the artifact exactly as written — do not retype, reformat or redesign it.

## 4. What to tell the user

State the section count, item count, quotes kept and quotes dropped (from step 1), and the data size in characters.
