# Build the learning path page (no code)

This replaces `scripts/build_path.py`. Follow every check before building; none of them is cosmetic.

## 1. Check the data

Required top-level keys, all present: `subject`, `slug`, `built`, `hero`, `opensIntro`, `wins`, `discovery`, `checks`, `askPlaceholder`, `clips`, `coach`, `path`, `scenarios`, `quiz`, `quizPrompt`, `calls`, `q`, `deals`, `obj`, `opens`, `card`. If any is missing, stop and fix the data file before checking anything else below.

Then check all of:

- `slug` is lowercase letters, digits and hyphens only.
- Every entry in `calls` (keyed by call id) is `[date, title, account, status, url]` where: `date` is `YYYY-MM-DD`; `status` is one of `won`, `lost`, `open`, `customer`, `internal`; `url` starts with `https://`.
- Every entry in `q` (keyed by quote id) is `[call_id, seconds, label, speaker, side, text]` where: `call_id` is a key in `calls`; `seconds` is a whole number; `side` is one of `buyer`, `rep`, `coach`; `text` is non-empty.
- Every objection in `obj` has an `id`; every quote id in its `say` and `reply` lists exists in `q`; `say` (the buyer's quote) is non-empty — an objection needs a buyer quote.
- Every quote id referenced as the second element of each entry in `opens`, the first element of each entry in `clips`, each id listed in `coach`, and the fifth element (`s[4]`, the quote-id list) of every entry in `scenarios` — all exist in `q`.
- Every deal in `deals` has `outcome` of `won` or `lost`, and a `url` starting with `https://`.
- Collect every task id from every `path` entry's task list (`t[0]` for each task `t` in each path step's task list). The ids `qz` and `so` must both be present, and no id may repeat.
- Every entry in `quiz` has its answer index (`q[2]`) within range of its own choices list (`q[1]`) — i.e. `0 <= answer index < number of choices`.
- No em dash (—) or en dash (–) appears anywhere in the data's own copy — every string value except the text inside `q` (quotes) and `calls` (verbatim and exempt). If you find one, rewrite the sentence; do not substitute a hyphen.

If any check fails, fix the data file from real evidence and check again. Do not build on a failing check.

## 2. Build the page

1. Set `build_id` to a value unique to this build: the current UTC time as `YYYYMMDDHHMMSS` followed by a hyphen and 6 lowercase hex characters you pick. It only needs to tell builds apart, not be cryptographically random.
2. Compute the title: `"Zime vs <subject> learning path"`, used exactly as written — this one is **not** escaped before use (unlike the other three skills' templates), so do not alter it.
3. Open `references/lms-template.md` and take the HTML inside its fenced code block, verbatim, unedited.
4. Prepare the data text: the data file's JSON (as checked in step 1, with `build_id` set), with every `<` character replaced by the literal six characters `\u003c`. Leave every other character untouched.
5. In the template, replace the `__TITLE__` token with the title from step 2 **first**, then replace the `__DATA__` token with the prepared data **second**.
6. The result is the finished page. Publish it as the artifact exactly as written — do not retype, reformat or redesign it, and do not restyle, swap fonts or colors, or add sections the template does not have.

## 3. What to tell the user

State the call count, quote count, and objection count. Also check: is every quote in `q` referenced somewhere (in an objection's `say`/`reply`, `opens`, `clips`, `coach`, or a scenario's quote list)? If any quote you collected is never shown anywhere, either use it or remove it from `q` — do not leave collected-but-unused quotes in the data.
