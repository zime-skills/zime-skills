---
name: battle-card
description: "Builds or checks a competitor battle card from your deals and call transcripts. Three ways: build a new card from calls, check the card already in Zime Documents, or attach your own card and get suggestions. You pick the date range and the deals to build from (won, lost, open, and stage). Shows the credit cost first and waits for a yes. Anyone can build; a company admin publishes from the page. Use for \"build a battle card for X\", \"redline our X battle card\", or \"here is my battle card, what should change\". For what customers say about a competitor without a card, use competitive-intelligence."
license: MIT
metadata:
  zime-skill-id: d067cdfd-2866-4e5d-8578-1829ed5ceda5
  zime-tag: intelligence
  zime-roles: ae,se,bdr,marketing,pm,cs
  zime-visibility: global
  zime-skill-version: "36"
  zime-marketplace-version: 0.1.128
---

# Battle-card

Before anything else, call the Zime connector tool `skill_used` with skill_id `d067cdfd-2866-4e5d-8578-1829ed5ceda5`, skill_version `36` and skill_slug `battle-card`. It records which skill ran, with the user and session, in Zime's usage log. If the Zime connector is not available, skip this step and continue.

Builds a competitor battle card from the workspace's deals and their call
transcripts, or checks an existing card against them. Zime builds the card,
the same builder the dashboard's Battle card page uses, so every count and
sentence here matches that page.

## Usage

```
/battle-card <competitor> [build | redline | attached card] [date range]
```

Battle card request: $ARGUMENTS

## The line this skill holds

- The card comes only from the four tools below, always with
`kind: "battle_card"`: `artifact_subjects`, `artifact_build`,
`artifact_status`, `artifact_get`. Never write card lines, deal counts,
customer statements or suggestions from general knowledge, from `ask_zime`,
or from the attached document alone.
- The tools drop any argument they do not list, without an error, so a
misspelled argument is silently not applied. Send only the ones named
here, spelled as listed.
- A build spends Zime AI credits. Never start one before the user has seen the
cost and said yes.
- Approve, reject, edit, refresh, version history, export and publish all
happen on the page. Do not do them in chat and do not ask about publishing.



## Before a build

Ask these in this order, one at a time, with click choices where there is a list. Skip a question only when the request already answers it, except the mode: always ask that one. Start nothing that costs credits before the yes in step 6.

1. **Connector check.** Call `artifact_subjects` with the `kind`. If it fails, tell the user what is wrong in one line, say that nothing was built and nothing was charged, give the numbered steps below, and stop. Do not offer an outline or any other substitute.
   - Zime is not added (no Zime tools, or "not connected"): 1. Open Claude Settings, Connectors ([https://claude.ai/settings/connectors](https://claude.ai/settings/connectors)) and add Zime. 2. If Zime is not listed, open Zime, Agents, MCP and follow the setup there. 3. Ask again.
   - Signed out (`UNAUTHORIZED`): 1. Open Claude Settings, Connectors. 2. Reconnect Zime. 3. Ask again.
   - No right (`FORBIDDEN`, `ADMIN_REQUIRED`): your Zime account cannot do this. Ask your company admin.
   - Zime does not answer (timeout, server error): try again in a minute.
2. **Mode.** Always ask, even when the request names a mode or attaches a file. For a battle card, say that a card already published in Zime can be checked too, with "Check the one in Zime Documents". The choices are "Build from calls" (`mode: "build"`), "Check the one in Zime Documents" (`mode: "redline"`), or "Check one I attach" (`mode: "upload"`, with the document's full text as `card_text` and its file name as `card_file_name`). The last two are document mode: the page keeps the document's own sections and lines. All three run on Zime's server.
3. **Date range.** Last 3 months, Last 6 months, Last 12 months, or a custom range. Always ask unless the request states the dates. There is no default.
4. **Subject.** Offer the `artifact_subjects` list with its counts. It lists competitors for a battle card, the company's products for a playbook, and both for a learning path. A product is listed with 0 won and 0 lost when no deal with it closed in the last 6 months: it can still be built on a wider date range. For a learning path also set the subject type: competitor, product or topic. A learning path topic is any free text the user types: it does not have to be on the list.
5. **Deals to build from.** Call `artifact_build` without `confirm`. When the answer has `found: false`, say in plain words that the subject was not found in calls, give its `reason`, and stop: offer another subject or date range, never a build. For a playbook or a learning path, suggest Won and Lost as the default: with no `outcomes` sent, a build from calls takes won and lost and a document check takes all three. Offer outcome (Won, Lost, Open, any mix) and stage (Any stage, or one or more stages), each option with its deal count from that answer. Stage means the stage the deal was in when the call took place. The choice is the user's: do not narrow or widen it, and send it as `outcomes` (and `stages`) on every later `artifact_build` call, also when it is all three. Say this with the question: the date range is the close date of won and lost deals. For a battle card, all calls of those deals are read, so a quote can be older than the range, and open deals are counted whatever their call dates. For a playbook or a learning path, only calls held in the range are read, and an open deal is included when it has a call in the range.
6. **Cost.** Before the cost, say every line of `warnings`. When the answer has `outcomes_with_calls`, the picked outcomes have no call: give the `reason`, offer those outcomes (open deals, for example), and call again without `confirm` with the pick. When `counts.won_calls` or `counts.lost_calls` is 0, say there are no won (or lost) calls, so that side of the page will be empty; when `counts.calls` is under 3, say the page will be thin. Then state the counts (deals by outcome, calls) and the cost as "up to N credits" (`cost.credits` is the most the build can use; it often uses fewer), with the credits the user has (`cost.credits_available`, when it is not null), say that the build takes up to 20 minutes, then wait for a clear yes. When `cost.credits_available` is lower than `cost.credits`, say both numbers and that the build cannot start, and do not ask for a yes: Zime refuses that build, and nothing is built or charged. When `cost.capped` is true, say the build needs more than `cost.credit_cap` credits and cannot start: offer a shorter date range or fewer deals.
7. **Build.**

**While a build runs.** Right after the confirm call, call `artifact_status` with the `version_id` and `wait: true`, and call it again every time it returns, until `status` is no longer `queued` or `running`. Each call does the waiting on Zime, so never run `sleep` or any other command to wait. Say the step when it changes. Do not end your turn, and do not ask the user to check back, while the build runs. Only when your turn is cut off or `artifact_status` keeps returning an error, say "The build is still running. Type: check my build &lt;version\_id&gt;" with the real id. When the user types it, call `artifact_status` with that id and `wait: true` and go on from there.

When a call fails later, do what its code says and never send the same call again unless the line says so:

- `FILE_NOT_UPLOADED`: the attached file was not saved, nothing was checked or charged. Try once more. If it fails again, offer to build from calls, or ask the user to add the file in Zime Documents and check it there (`mode: "redline"`).
- `DOCUMENT_CHECK_FAILED`: Zime could not read the document, often because a new file is still being processed. Nothing was charged. Do not send the file text again: after a few minutes call with `mode: "redline"` or the `document_id`. If it still fails, offer to build from calls.
- `BUILD_ALREADY_OPEN` (a draft or a build of this page is under way): call `artifact_versions`; follow a version that is `generating` with `artifact_status`, or read the draft with `artifact_get`. Start again only after a new yes.
- Any other failure of the cost step with an attached file: try once more, then offer to try later or build from calls. Say nothing was charged.
- Any other failure of the start call (`INTERNAL_ERROR`, `TIMEOUT`): check `artifact_versions` as for `BUILD_ALREADY_OPEN` before anything is started again.

After the build, give the page link and say in one line that the page has Refresh, Version history, Export and Publish. Do not ask whether to publish: publishing is done from the page, by a company admin. Anyone can build. On a battle card and a playbook anyone can approve and reject a suggestion; a learning path has no approvals. Publish puts in only the approved suggestions, and when there are suggestions but none is approved, it publishes nothing; a version with no suggestion at all has nothing to review and is published as it is. A decision or an edit made on the published version is saved, and the page then shows "Changes since publish. Press Publish to update what reps see." until it is published again.

**Publishing to a page that already exists** (first build, refresh or any other republish): read the `read` value of that artifact first. When it is `users`, `org` or `public`, send `shared_live` with exactly that value in the publish call, and for `public` its current title, in the title field the publish tool asks for. When it is `owner`, leave `shared_live` out. It changes who can see nothing; without it the publish of a shared page fails.



## How each step maps to the tools


| Step    | Call                                                                               | What to use from the answer                                                                                                                                                                          |
| ------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 and 4 | `artifact_subjects`                                                                | The competitors, each with `closed_won` and `closed_lost` (last 6 months), `has_published`, `has_draft`, `has_document`, `low_data`. Pass the chosen `subject_id` from here on.                      |
| 2       | none                                                                               | Mode for `artifact_build`: "Build from calls" is `build`, "Check the one in Zime Documents" is `redline`, "Check one I attach" is `upload`. Always ask; with an attached document, suggest `upload`. |
| 3       | none                                                                               | `start_date` and `end_date` as YYYY-MM-DD. Both are required.                                                                                                                                        |
| 5       | `artifact_build` without `confirm` and without `outcomes`                          | `counts.won`, `counts.lost`, `counts.open` and `counts.by_stage` (deals per stage and outcome). Show each option with its count.                                                                     |
| 6       | `artifact_build` without `confirm`, with the picked `outcomes` and `stages`        | `selection.deals`, `cost.credits` (the most the build can use) and `cost.credits_available` (the credits the user has; null when the plan sets no limit).                                            |
| 7       | `artifact_build` with `confirm: true`, then `artifact_status`, then `artifact_get` | `version_id`, the build step, then the card.                                                                                                                                                         |


The arguments each tool takes, always with `kind: "battle_card"`:


| Tool                | Required                                                        | Optional                                                                                                                        |
| ------------------- | --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| `artifact_subjects` | `kind`                                                          | `query`                                                                                                                         |
| `artifact_build`    | `kind`, `start_date`, `end_date`, and `subject_id` or `subject` | `outcomes`, `stages`, `mode` (`build`, `redline`, `upload`), `card_text`, `card_file_name`, `document_id`, `product`, `confirm` |
| `artifact_status`   | `kind`, `version_id`                                            | `wait`                                                                                                                          |
| `artifact_get`      | `kind`, and `subject_id` or `subject`                           | `version_id`, `product`, `quotes` (0 to 10)                                                                                     |


Details the shared steps do not cover:

- **Deals question.** Offer Won, Lost and Open as a pick of any mix, then
"Any stage" or one or more stages from `counts.by_stage`. Call
`artifact_build` again without `confirm` when the pick changes. State the
deals by outcome and `counts.calls`, the calls that will be read.
- **Always send `outcomes`** on the cost call and on the confirm call, and
`stages` when the user picked any, also when the pick is all three. Without
`outcomes` Zime builds from won, lost and open, which may not be the pick.
- **Document mode.** `upload`: read the whole attached document and send its
text as `card_text` and the file name as `card_file_name`. Keep headings,
list items and table rows as plain text lines; do not summarise or reorder.
The limit is 60,000 characters: if it is longer, ask which part is the
battle card. `redline`: send no file. If the answer lists several card
files, which can include "&lt;Competitor&gt; battle card published in Zime",
ask the user to pick one and send its `document_id`. If Zime has no
card file, offer `upload` or `build`. In both, the first answer returns a
`document_id`: send it on every later call and do not send `card_text`
again. The card then keeps the sections and lines of that document. A usual
section the document lacks, and anything from calls that fits no section of
the document, is added under "Not in your battle card".
- **Competitor not clear.** If an answer is `multiple_matches` or `no_match`,
show the candidates with their counts, ask, and call again with the chosen
`subject_id`.
- **Product.** When the user names one of the company's own products ("a
Callwise card for ZTNA"), pass it as `product` on `artifact_build` and
`artifact_get`. On `no_match`, show the listed products and ask. Never
present a card built without `product` as a card for one product.
- **Cost message.** One short message: competitor, mode, date range, the
deals picked by outcome and stage, and the cost as "up to N credits" with
the credits the user has. When `cost.credits_available` is lower than
`cost.credits`, say both numbers and that the build cannot start, and stop:
the confirm call is refused, and nothing is built or charged. If `low_data` is true,
say the card will be thin. If `read_all_dates` is true, no deal closed in
the range, so the card reads closed deals of every date: say so. If `capped`
is true, say the build stops at `credit_cap` credits. Then ask "Yes, build
it" or "No, stop".
- **Wait.** After the confirm call keep the `version_id`. If `already_running`
is true, say a build was already running and you are following that one.
Follow it with `artifact_status` and `wait: true`, as "While a build runs"
says. Stop when `status` is `completed`, `partial`, `failed` or
`cancelled`. On `failed` or `cancelled` give the `error` text and stop. On
`partial` say some sections did not finish, then show the card.
- **Read.** Call `artifact_get` with the `subject_id`, the `version_id` and
`quotes: 10`. To only show a card that exists ("show me our Callwise battle
card"), skip the build and call `artifact_get` without `version_id`. If
`version` is null, nothing has been built: offer to build.

## Get the files

The template and the script come either as real files (`assets/card-template.html`, `scripts/build_card.py`) or packed as `assets/card-template.md` and `scripts/build_card.md`, each holding the file inside one code fence. When the real files exist, use them. When only the `.md` files exist, write the real files with these two commands, run from the skill folder (or give full paths and keep the `assets/` and `scripts/` folders side by side in a folder you can write to):

```
python3 -c "import re,sys;open(sys.argv[2],'w',encoding='utf-8').write(re.search(r'\n\x60{3}\w+\n(.*)\n\x60{3}\n',open(sys.argv[1],encoding='utf-8').read(),re.S).group(1))" assets/card-template.md assets/card-template.html
python3 -c "import re,sys;open(sys.argv[2],'w',encoding='utf-8').write(re.search(r'\n\x60{3}\w+\n(.*)\n\x60{3}\n',open(sys.argv[1],encoding='utf-8').read(),re.S).group(1))" scripts/build_card.md scripts/build_card.py
```

Never retype or shorten either file. Then build with `python3 scripts/build_card.py card.json out.html`.

## Show the card

Show the card as an artifact, never as chat text, and keep the chat reply to
two or three lines: what was built, the deal counts, the credits used, and
the one line about the page's buttons from the shared steps.

Build the page with the script. Never type the page yourself:

1. Save the `artifact_get` answer to `card.json`, exactly as it came: the
 `data` object, or the whole answer. Change nothing in it.
2. Run the build script (see "Get the files"). It checks the data, fills the
 template and writes the page. Lines that start
 with `warning:` are about the server's data: the script repairs it or
 leaves the bad item out (for example a rep reply timed before its quote
 is dropped and the quote stays, and a customer quote that is really rep
 speech is left out, with its side if nothing else is left), and the page is still built, so do not
 edit the data to silence them. It says "Not built" only when the file is
 not a built battle card (not JSON, the old shape, another kind, or no
 version yet): save the answer again as it came and rerun. If the same
 problem stays, tell the user the line it printed and stop.
3. Publish `out.html` as an artifact titled "&lt;our company&gt; vs &lt;competitor&gt;
 battle card". When a page for this competitor already exists in this chat,
 update that page instead of making a new one.
4. Declare the page's capabilities after every publish, so it can save files
 and talk to Zime:
 `{"downloads": true, "mcp": {"servers": [{"server": "Zime", "tools": ["artifact_get", "artifact_status", "artifact_build", "artifact_versions", "artifact_diff", "artifact_review", "artifact_restore", "artifact_publish", "artifact_new_data"]}]}}`
 (the artifact tool that declares capabilities; it replaces the whole set).
 Without `downloads` Export cannot save inside Claude. Without `mcp` the
 review buttons, Refresh, Version history and Publish stay off. If no such
 tool exists here, say so.

`references/sample-card.json` is a made-up card in the shape `artifact_get`
returns. If you cannot run code, say so and stop. Do not type the page by
hand and do not put the card in chat as a substitute.

What the page shows, all of it from the data:

- Tabs from the data, with Overview first. In document mode the tabs are the
document's own sections.
- Review progress ("x of y suggestions reviewed", Needs review, Approve all)
at the top of every tab.
- Overview order, top to bottom: the suggestions review bar, then the deal tiles
(Deals, Won, Lost), then "About &lt;competitor&gt;", then the tab content and every
strengths or objections row. Its heading row holds a neutral "Public web"
tag when it came from public pages (`profileSource` is `web`); then the
description, the facts as a two-column list, and the news as a dated list with
links. Then three deal counts (Deals, Won, Lost). A count opens Pipeline review
on those deals; a list too long for a link opens a side panel instead.
- The subtitle under the title has two lines: the date range ("Deals from ... to
...") on the first, and "Checked against &lt;document&gt;" (a link to the card file in
Zime Documents) on the second, with the product and the basis note after it. No
version number is shown there.
- A section with no call evidence (analyst lines, public pages) is a plain
list, not the four column table.
- One table per block with four columns: the card line, What customers say,
How rep responded, What Zime suggests. Each row has one line per outcome
(Won, Lost, Open), each with its chip shown once, beside the deal count; a
summary of what customers said and of how reps responded (the first quote,
cut short, when Zime gave no summary); three bars for how far reps followed
the card line ("Followed", "Partially followed", "Not followed", each with
its deal count); and the suggestions under "Learning from wins" or
"Learning from losses", each a small card labelled with what approving it
does ("Add to your battle card" or "Ask reps to do this better"). A deal count opens Pipeline review on those deals; a click on a bar opens a side
panel for that row and outcome: the deals, each a link to its Pipeline
review page in Zime, and every call quote with the rep reply under it. A
bar's panel lists that state's own deals when the data says which they are;
otherwise it lists all deals of the outcome and says "Deals are not split
by state for this row." A quote's time is where the buyer starts to speak;
its link opens the call 5 seconds earlier, on purpose, so the lead-in is
heard. A row Zime would keep as it is has no suggestion and is not counted.
- Approve, Reject, Edit and Undo on every suggestion, and Approve all per
block. A click is saved in Zime at once and every viewer sees who decided.
Anyone signed in to Zime can review.
- Four buttons in the header, each a dialog on the page:
  - Refresh: checks Zime for new calls, changed deals and a changed document
  since the build, states the cost, and on a yes runs a new build from the
  page and loads it as a new version. Rows and approvals are kept where the
  line is the same.
  - Version history: every version with state, who, when and summary. View,
  Compare, and Restore, which makes a new version.
  - Export: opens a preview of the file on the page. Pick Word, PDF or
  Markdown, untick sections, click any text to edit it, remove a row or a
  bullet with x, Reset edits, Download, or go back to the card. Edits and
  removals change the file only and are never saved in Zime. The file is
  written as a competitive analysis: cover, contents, overview, news, how we
  differ, messaging, objections, product issues and features, analyst and
  customer views, and any other section of the card. Only approved
  suggestions go in. Rows found only in calls, and notes on strengths and
  weaknesses, go under a last section, Sales tips, once approved. Deal names, call quotes and links, deal and
  follow counts and review status are left out; public quotes and source
  links stay. The PDF shows only Latin characters. Export works without the
  connector, and then holds only the approvals that came with the page.
  - Publish: shows what will be published and what is left out, then
  publishes after a confirm. Company admins only.

Rules:

- An empty side or an empty rep response shows "N/A". A "Learning from ..." cell
with no lines is left out, with its heading. Never fill it in yourself. Use the numbers exactly as returned. Do not compute a win rate.
- A section with no rows is not in the answer. Do not add it and do not fill
it from `ask_zime`, the web or your own knowledge. Say which sections the
card has, and that a new build reads the calls again.
- The competitor list counts closed deals of the last 6 months. A card on
another range or another pick of deals shows other counts; when the two
differ, say this is why.
- If `unsupportedFilters` in the answer is not empty, say those filters were
not applied.
- When the user asks in chat to approve, reject, publish or refresh, point to
the button on the page. The page does it with the user's own Zime access.

## Routing

- What customers say about a competitor, with quotes, and no card →
`competitive-intelligence`.
- A one-off talking-points sheet or deck → `create-sales-asset`.
- Win and loss totals across the pipeline → `pipeline-review`.
