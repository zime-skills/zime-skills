---
name: battle-card
description: "Builds or checks a competitor battle card from your closed deals and call transcripts. Three ways: build a new card for a competitor and date range, redline the card already in Zime Documents, or attach your own card and get suggestions. Shows the credit cost first and waits for a yes. Company admins only. Use for \"build a battle card for X\", \"redline our X battle card\", or \"here is my battle card, what should change\". For what customers say about a competitor without a card, use competitive-intelligence."
license: MIT
metadata:
  zime:skill-id: d067cdfd-2866-4e5d-8578-1829ed5ceda5
  zime:tag: intelligence
  zime:roles: ae,se,bdr,marketing,pm,cs
  zime:visibility: global
  zime:skill-version: "4"
  zime:marketplace-version: 0.1.37
---

# Battle-card

Before anything else, call the Zime connector tool `skill_used` with skill_id `d067cdfd-2866-4e5d-8578-1829ed5ceda5`, skill_version `4` and skill_slug `battle-card`. It records which skill ran, with the user and session, in Zime's usage log. If the Zime connector is not available, skip this step and continue.

# Battle card

Builds a competitor battle card from the workspace's closed won and lost deals
and their call transcripts, or checks an existing card against them. The card
is built by Zime, the same builder the dashboard's Battle card page
uses, so every count and sentence here matches that page.

## Usage

```
/battle-card <competitor> [build | redline | attached card] [date range]
```

Battle card request: $ARGUMENTS

## The line this skill holds

- The card comes only from the battle card tools. Never write card lines,
deal counts, customer statements or suggestions from general knowledge, from
`ask_zime`, or from the attached document alone.
- A build spends Zime AI credits. Never start one before the user has seen the
cost and said yes.
- If the Zime connector is not connected, or a tool answers `FORBIDDEN` (the
tools are for company admins), say so and stop. Do not write a card by hand.

## Pick the mode


| The user                                                                    | Mode      | What you need                                       |
| --------------------------------------------------------------------------- | --------- | --------------------------------------------------- |
| wants a new card from data ("build a battle card for Gong, last 6 months")  | `build`   | competitor; date range optional                     |
| wants the existing card checked ("redline our Gong battle card")            | `redline` | competitor; the card file comes from Zime Documents |
| attached a card or pasted its text ("here is my card, give me suggestions") | `upload`  | competitor and the document's text                  |


If the request does not say which, ask one short question. If a document is
attached, the mode is `upload`.

Date range: pass `start_date` and `end_date` (YYYY-MM-DD, deal close dates)
only when the user gave a range; turn "last 6 months" or "this quarter" into
dates. With no range, send neither: Zime uses the last 12 months.

Product: when the user names one of the company's own products ("a Palo Alto
battle card for ZTNA"), pass it as `product`. The card then uses only the calls
where that product was discussed beside the competitor, and counts only their
deals. If the answer is `no_match`, show the listed products and ask which one.
Never present a card built without `product` as a card for one product. With
no product named, send none: the card covers all products.

## Steps

1. **Competitor.** Call `battle_card_build` with `competitor` set to the name
 the user gave. If the answer is `multiple_matches` or `no_match`, show the
 candidates with their closed won and lost counts and ask which one; then
 use its `competitor_id`. If the user asks what is available, call
 `battle_card_competitors`.
2. **Card file.**
   - `upload`: read the whole attached document and pass its text as
    `card_text`, and the file's name as `card_file_name`. Keep headings, list
    items and table rows as plain text lines; do not summarise or reorder.
    The limit is 60,000 characters: if the document is longer, tell the user
    and ask which part is the battle card.
   - `redline`: send no file. If the answer lists several card files, ask the
   user to pick one and send its `document_id`. If Zime says there is no
   card file, offer `upload` (attach the card) or `build`.
   - `build`: nothing to send.
3. **Cost.** The first `battle_card_build` call (no `confirm`) starts nothing.
 It returns `cost.credits` and `closed_deals`. Tell the user, in one short
 message: the competitor, the mode, the date range, closed deals (won and
 lost), and the credits. If `low_data` is true, say the card will be thin.
 Ask to confirm.
4. **Start.** Only after a clear yes, call `battle_card_build` again with the
 same arguments, `confirm: true`, and the `document_id` from step 3 (do not
 send `card_text` again). Keep the `version_id`. If `already_running` is
 true, say a build was already in progress and you are following that one.
5. **Wait.** Call `battle_card_status` with the `version_id` about once a
 minute. Tell the user the step when it changes. Stop when `status` is
 `completed`, `partial`, `failed` or `cancelled`. A build takes a few
 minutes. On `failed` or `cancelled`, give the `error` text and stop. On
 `partial`, say some sections did not finish.
6. **Read.** Call `battle_card_get` with the `competitor_id` and the
 `version_id`.

To only read a card that already exists ("show me our Gong battle card"),
skip to step 6 with no `version_id`. If `version` is null, no card has been
built: offer to build one.

## Show the card

Show the card as an artifact, not as chat text, and keep the chat reply to two
or three lines (what was built, deal counts, credits used). If artifacts are
not available, show the same content in the chat as tables.

`battle_card_get` returns a `present` field with an HTML template that looks
and works like the Battle card page in Zime: a section list on the left, three
count tiles, one table per block (In your battle card | What customers say |
How reps respond | What Zime suggests), Won and Lost rows with deal counts,
the three follow-through boxes (Followed, Partially followed, Not followed),
suggestion boxes with Approve and Reject, and a "New, not in your card" badge.
Build the artifact from that template:

- Copy the template exactly. Replace the token `__CARD__` with the JSON of the
answer's `data` (every section, block, row and suggestion, word for word),
leaving out only `present` and `dashboard_path` and adding
`"companyName": "<our company>"`. Replace `BATTLE_CARD_TITLE` with
"&lt;our company&gt; vs &lt;competitor&gt; battle card".
- Change nothing else: no restyling, no extra scripts, fonts or images, no
summaries, no reordering, no findings of your own.
- A side with no data shows `N/A`. Never fill it in yourself. Use the numbers
exactly as returned. Do not compute a win rate.
- The artifact's buttons work on their own: the section list jumps to a
section, the tiles filter rows by won or lost, block headers collapse, "Needs
review" hides finished rows, long text expands, and Approve, Reject, Undo and
Approve all mark suggestions. "Copy my decisions for Claude" gives the user a
line to paste back.

Close with: the card is a draft, and the user can approve or reject
suggestions in the artifact, paste the decisions back, and then ask you to
publish. The quotes and deal lists behind each count, and public sources, are
in Zime under Winbook, Battle card (`dashboard_path`). If `unsupportedFilters`
is not empty, say those filters were not applied.

## Approve, reject and publish

Everything here is saved in Zime, so the dashboard shows the same state.

1. **Approve or reject.** When the user names suggestions, or pastes the
 decisions line from the artifact ("Approve these battle card suggestions:
 ..."), call
 `battle_card_review` with `decisions`: one entry per suggestion, with the
 suggestion's `id` from `battle_card_get` and `approve`, `reject` or `undo`.
 If they changed the wording, send it as `edited_text`. Use
 `all_pending` only when the user said all. Never decide a suggestion the
 user did not name.
2. **Publish.** When the user asks to publish, call `battle_card_publish`
 without `confirm`. Show the approved, pending and rejected counts and say
 that publishing shows the card to reps with the approved suggestions added.
 After a clear yes, call again with `confirm: true`.
3. After either step, update the artifact so its statuses match.

## Routing

- What customers say about a competitor, with quotes, and no card →
`competitive-intelligence`.
- A one-off talking-points sheet or deck → `create-sales-asset`.
- Win and loss totals across the pipeline → `pipeline-review`.
