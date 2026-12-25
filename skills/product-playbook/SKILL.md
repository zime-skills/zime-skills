---
name: product-playbook
description: "Builds a product sales playbook for one of your products as one page: who buys it, pains, value points, discovery questions, objections and answers, proof, competitors, pricing talk and sales process. Covers all deal stages or one stage (for example MQL or PoC). Three ways: build it from your calls, check the playbook already in Zime Documents, or attach your own playbook. A document's lines are kept word for word and checked against real sales calls in Zime. Every line says where it came from, what customers said on won and on lost deals, how reps responded, and what to learn from the wins and from the losses. Use for \"build a product playbook for X\", \"playbook for our X product\", \"check our X playbook against calls\", \"what should we add to the X playbook\" or \"/product-playbook X\". Not for a competitor battle card (use battle-card), not for a rep course (use competitive-learning-path), and not for the stage checklists in Zime's Playbooks page."
license: MIT
metadata:
  zime-skill-id: c2e59546-43e6-4a23-92f3-d12107ced07b
  zime-tag: intelligence
  zime-roles: ae,se,bdr,marketing,pm,cs
  zime-visibility: global
  zime-skill-version: "36"
  zime-marketplace-version: 0.1.115
---

# Product playbook

Before anything else, call the Zime connector tool `skill_used` with skill_id `c2e59546-43e6-4a23-92f3-d12107ced07b`, skill_version `36` and skill_slug `product-playbook`. It records which skill ran, with the user and session, in Zime's usage log. If the Zime connector is not available, skip this step and continue.

Answers "how do we sell this product, and does our playbook match what happens on calls". Built from calls, Zime's server builds the page. Checking a document, the team's document is the base and real calls in Zime are the check, collected in chat. The result is one page built from a template file.

This is not Zime's Playbooks page, which holds stage checklists that Zime scores calls against.

## Usage

```
/product-playbook <product> [stage] [date range] [with the attached document]
```

Playbook request: $ARGUMENTS

Several products mean one playbook per product, with one yes for all. A named stage ("MQL stage", "at PoC") means a one-stage playbook.

## Routing

- One named competitor, head to head → `battle-card`.
- A course, quiz or role plays → `competitive-learning-path`.
- "What are buyers saying about X" with no playbook → `competitive-intelligence`.
- A deck, one-pager or email from the playbook → `create-sales-asset`.

## The line this skill holds

- Document lines are copied word for word. Never reword, merge or drop one.
- A build from calls comes from Zime's server and goes into the page as it came: add, change and drop nothing.
- Every call quote comes from a Zime tool answer in this session, verbatim, with its deal. Never from memory.
- In a document check, every public line comes from a page opened in this session, with its link.
- Every learning line rests on a quote shown on the same side of the same row.
- Never state a win rate, and never say why a deal was lost unless Zime recorded the reason.
- Unknown is a finding. A field with no evidence stays empty, and a section with no evidence is named in `checks`.
- Credits are spent only after the user has seen the counts and the cost and said yes.

## Zime tools

Every `artifact_*` call sends `kind: "playbook"`. Zime drops any argument a tool does not list, without an error, so a misspelled argument is silently not applied: send only these, spelled as listed. A playbook is named by `subject` (the product name), never by `subject_id`.


| Tool                | Required                                    | Optional                                                                                                                     |
| ------------------- | ------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `artifact_subjects` | `kind`                                      | `query`                                                                                                                      |
| `artifact_build`    | `kind`, `subject`, `start_date`, `end_date` | `outcomes`, `stages`, `stage` (the label, for a one-stage playbook), `mode` (`build` or `redline`), `document_id`, `confirm` |
| `artifact_status`   | `kind`, `version_id`                        | none                                                                                                                         |
| `artifact_get`      | `kind`, and `version_id` or `subject`       | `stage`, `outline`, `quotes` (0 to 10), `for_build`                                                                          |
| `artifact_new_data` | `kind`, `version_id`                        | none                                                                                                                         |


In a document check, evidence comes from `ask_zime` and `get_transcript`, and public pages from a web search tool. The page calls `artifact_save`, `artifact_versions`, `artifact_diff`, `artifact_review`, `artifact_restore` and `artifact_publish` itself: do not call them in chat.



## Before a build

Ask these in this order, one at a time, with click choices where there is a list. Skip a question only when the request already answers it. Start nothing that costs credits before the yes in step 6.

1. **Connector check.** Call `artifact_subjects` with the `kind`. If it fails, tell the user what is wrong in one line, say that nothing was built and nothing was charged, give the numbered steps below, and stop. Do not offer an outline or any other substitute.
   - Zime is not added (no Zime tools, or "not connected"): 1. Open Claude Settings, Connectors ([https://claude.ai/settings/connectors](https://claude.ai/settings/connectors)) and add Zime. 2. If Zime is not listed, open Zime, Agents, MCP and follow the setup there. 3. Ask again.
   - Signed out (`UNAUTHORIZED`): 1. Open Claude Settings, Connectors. 2. Reconnect Zime. 3. Ask again.
   - No right (`FORBIDDEN`, `ADMIN_REQUIRED`): your Zime account cannot do this. Ask your company admin.
   - Zime does not answer (timeout, server error): try again in a minute.
2. **Mode.** "Build from calls" (`mode: "build"`), "Check the one in Zime Documents" (`mode: "redline"`), or "Check one I attach". The last two are document mode: the page keeps the document's own sections and lines. A battle card sends an attached document's text to Zime (`mode: "upload"`). A playbook or a learning path built from calls is built by Zime's server; a document check of theirs is done in chat, and their own skill says how each runs, an attached file included.
3. **Date range.** Last 3 months, Last 6 months, Last 12 months, or a custom range. Always ask unless the request states the dates. There is no default.
4. **Subject.** Offer the `artifact_subjects` list with its counts. It lists competitors for a battle card, the company's products for a playbook, and both for a learning path. A product is listed with 0 won and 0 lost when no deal with it closed in the last 6 months: it can still be built on a wider date range. For a learning path also set the subject type: competitor, product or topic. A learning path topic is any free text the user types: it does not have to be on the list.
5. **Deals to build from.** Call `artifact_build` without `confirm`. When the answer has `found: false`, say in plain words that the subject was not found in calls, give its `reason`, and stop: offer another subject or date range, never a build. For a playbook or a learning path, suggest Won and Lost as the default. Offer outcome (Won, Lost, Open, any mix) and stage (Any stage, or one or more stages), each option with its deal count from that answer. Stage means the stage the deal was in when the call took place. The choice is the user's: do not narrow or widen it, and send it as `outcomes` (and `stages`) on every later `artifact_build` call, also when it is all three. Say this with the question: the date range is the close date of won and lost deals; an open deal is included when it has a call in the range, and only calls held in the range are read, for every outcome.
6. **Cost.** State the counts (deals by outcome, calls) and the cost as "up to N credits" (`cost.credits` is the most the build can use; it often uses fewer), with the credits the user has (`cost.credits_available`, when it is not null), then wait for a clear yes. When `cost.credits_available` is lower than `cost.credits`, say both numbers and that the build cannot start, and do not ask for a yes: Zime refuses that build, and nothing is built or charged. When the answer gives no credit figure (`cost.credits` is null, as on a document check), state the counts and say the cost depends on the questions asked. When `cost.capped` is true, say the build needs more than `cost.credit_cap` credits and cannot start: offer a shorter date range or fewer deals.
7. **Build.**

After the build, give the page link and say in one line that the page has Refresh, Version history, Export and Publish. Do not ask whether to publish: publishing is done from the page, by a company admin. Anyone can build. On a battle card and a playbook anyone can approve and reject a suggestion; a learning path has no approvals. Publish puts in only the approved suggestions, and when there are suggestions but none is approved, it publishes nothing; a version with no suggestion at all has nothing to review and is published as it is. A decision or an edit made on the published version is saved, and the page then shows "Changes since publish. Press Publish to update what reps see." until it is published again.



&nbsp;

## Build from calls and document checks

`artifact_build` without `confirm` says which of the two runs: `build: "server"` or `build: "chat"`.

### Build from calls: the server builds the page

Send `mode: "build"` and no `document_id`. The server reads the calls, groups the rows, writes the learning lines and stores the version. Do not call `ask_zime` or `get_transcript`, search the web, or write, add or change any row, quote or line.

1. After the yes, call `artifact_build` with `confirm: true` and the same arguments. It returns `version_id`. When `already_running` is true, say that a build was already running and that you are following that one.
2. Call `artifact_status` with the `version_id` about once a minute and tell the user the step when it changes. Stop when `status` is `completed`, `partial`, `failed` or `cancelled`. On `failed` or `cancelled` give the `error` text and stop. On `partial` say that some parts did not finish, and go on.
3. Call `artifact_get` with `kind`, `version_id` and `for_build: true`. The answer is a small copy, marked `lean`: the published page reads the whole version from Zime, every quote and deal link included, when it opens.
4. Save the `data` object to the data file exactly as it came. When the tool result was saved to a file, copy it with code; do not retype, shorten or edit it.
5. Run the build script without `--prev`. It takes review state off the learning lines itself and puts Zime's rows in the page as they are, so that the page's own save adds no new version. Do not fix what its `Note:` lines say: the data is Zime's. When it says `Not built`, save the answer again as it came and rerun; if the same problem stays, give the user the line it printed and stop.
6. Publish the page and declare its capabilities, as the skill says.

The server build reads public web pages and puts what it finds in the page, with its links. It reads no internal coaching calls: say so when the user expects them. Do not add either in chat.

### A document check: built in chat

A document check is `mode: "redline"`, or the chosen `document_id`. The server answers `build: "chat"`; `confirm: true` then starts no job and returns the deal list and the document's text. You collect the evidence in chat by the rules below, and the page stores itself with `artifact_save`.

**A file attached in chat.** Zime has no route for it on a playbook or a learning path, and `artifact_build` with `confirm: true` and no `document_id` would start a paid build from calls that ignores the file. Ask the user to upload the file to Zime Documents with the subject's name in the file name, then check it with `mode: "redline"`. When they will not, read the attachment yourself, get the deal list from `ask_zime` (deals in the range with calls on the subject: name, outcome, stage, close date, owner, and each call with its date and link), say that the list came from Ask Zime, state that the cost depends on the questions asked, and wait for a yes. Make no `artifact_build` call with `confirm`.

**Calls read.** Read about 20 calls with `get_transcript` at most: the calls behind the most lines first, lost deals before won, spread across deals. Add the line "Calls read: N of M." to the page's `checks`, with N the calls you read and M the calls of the deal list, and say the same in the reply.

#### Evidence rules for a document check

The build script checks these and stops when one is broken. Fix the data, never the script.

1. Work only from the deal list of the run: the one `artifact_build` returns after the yes, or the one "A file attached in chat" describes. Every quote names its `dealId`. Won, Lost or Open comes from that deal, never from the call.
2. For each row collect quotes from won deals and from lost deals separately. Use open deals only when the user picked Open.
3. For each customer quote read the same call with `get_transcript` and take the rep turn that follows it as `reply`. If the rep said nothing on that point, leave `reply` out.
4. Every quote has the speaker name as the transcript gives it, the role (customer or rep), the call link, `sec` (the second of the call where it starts: the page shows that time and opens the call 5 seconds earlier, so the lead-in is heard) and the date. When the transcript has no name for the speaker ("Speaker 2"), keep the quote as the transcript gives it; the script warns, so fix the name if the call shows it.
5. Only customer calls feed evidence rows. Internal and training calls feed Coaching only. One speaker has one role.
6. Read each quote against its row title. Drop it if it does not support the row. When no quote of a row shares a word with its title, keep the row and its quotes and mark it: set `checked: true` on the row once you have read them and they support it in other words. The script warns about any row that is not marked, and the row stays on the page.
7. One quote appears in one row. Merge rows that say the same thing.
8. Never write a sentence where data is missing. Leave the field empty and the page shows "N/A".
9. Every side has its deal count and `dealIds`.
10. Every side with evidence gets at least one learning line, written only from that side's evidence. The page shows it under "Learning from wins" or "Learning from losses".
11. Quote dates stay inside the date range. In an all-stage playbook every quote has `stage`, and process rows follow the pipeline order.
12. Use public pages in the language of the build only. A link label is the site name, never the address.
13. Do not write `status`, `by` or `at` on a learning line. Approvals live in Zime and the page reads them.

## Refresh from the page

The Refresh button on the page checks Zime for new data and gives the user a line to paste here. When that line arrives:

1. Call `artifact_new_data` with the version id and report what is new: calls, changed deals, document. If nothing is new, say so and stop. For a topic subject Zime may not be able to count new calls: say so in plain words and go on.
2. Call `artifact_get` with the version id, `for_build: true` and `quotes: 10`. Its `range.from`, `filter.outcomes`, `filter.stages` and `document` say how the page was built. Keep this answer as `prev.json`.
3. Call `artifact_build` without `confirm`, with `range.from` as `start_date`, today as `end_date`, and those `outcomes` and `stages`. Never start the range at the last build's date: the page must still cover every deal it showed. State the counts and the cost ("up to N credits", and the credits the user has) and wait for a yes.
4. **A page built from calls** (no `document`): follow "Build from calls" above. The server rebuilds the whole page and keeps the decisions on lines that did not change. Run the build script without `--prev`, then compare the two versions for the user with what the script prints or with the page's Version history.
5. **A document check** (`document` is set): send its `document.id` on the `artifact_build` calls. Collect evidence from the new calls only, by the rules above, merge it into the data of step 2, and keep the id of every row and learning line that stays. First remove `status`, `by` and `at` from every learning line, and `version`, `build_id`, `server_build`, `suggestions` and `links` from the top of the data file. Run the build script with `--prev prev.json`: it reports the ids that are reused, new and dropped.
6. Publish the page to the same artifact.


## Get the files

The template and the script come either as real files (`assets/playbook-template.html`, `scripts/build_playbook.py`) or packed as `assets/playbook-template.md` and `scripts/build_playbook.md`, each holding the file inside one code fence. When the real files exist, use them. When only the `.md` files exist, write the real files with these two commands, run from the skill folder (or give full paths and keep the `assets/` and `scripts/` folders side by side in a folder you can write to):

```
python3 -c "import re,sys;open(sys.argv[2],'w',encoding='utf-8').write(re.search(r'\n\x60{3}\w+\n(.*)\n\x60{3}\n',open(sys.argv[1],encoding='utf-8').read(),re.S).group(1))" assets/playbook-template.md assets/playbook-template.html
python3 -c "import re,sys;open(sys.argv[2],'w',encoding='utf-8').write(re.search(r'\n\x60{3}\w+\n(.*)\n\x60{3}\n',open(sys.argv[1],encoding='utf-8').read(),re.S).group(1))" scripts/build_playbook.md scripts/build_playbook.py
```

Never retype or shorten either file. Then build with `python3 scripts/build_playbook.py playbook.json out.html`.

## Playbook steps

### Step 1: the questions

Follow "Before a build", with these points:

- **Subject.** `artifact_subjects` with `kind: "playbook"` lists the company's products that calls name, each with `closed_won` and `closed_lost` of the last 6 months (0 and 0 when no deal with it closed in that time), with or without a playbook yet. It lists no competitor. Offer that list. The user may name a product that is not on it. Never substitute a similar product.
- **Deals to build from.** `artifact_build` without `confirm` gives `counts` (won, lost, open, calls) and `counts.by_stage`. Offer the stage names of `by_stage`. One stage makes a one-stage playbook: match a named stage to one `by_stage` name (MQL may be spelled "Marketing Qualified"), and show the stages as choices when no match is clear. Fewer than 3 deals in the choice: say the playbook will be thin and ask whether to go on.
- **Cost.** Call `artifact_build` again with the chosen `outcomes` and `stages`. State `selection.deals`, `selection.calls` and the cost as "Before a build" says. A build from calls takes a few minutes. A document check has no credit figure: say that it asks Ask Zime about 20 to 30 questions, that each uses credits, and that it takes about 10 minutes.

### Step 2: build from calls

Follow "Build from calls: the server builds the page". The data file is `playbook.json`. A one-stage playbook is made by sending that one name in `stages`: do not send `stage`, the server names the page. Then go to "Build and publish". Steps 3 to 5 are for a document check only.

### Step 3: the document and its deals

- **Document in Zime Documents.** Call `artifact_build` with `mode: "redline"`. When the answer is `status: "multiple_matches"`, show the `candidates` (title, file name, date) and send the chosen `document_id` on every later call. The answer names the file in `document`; the call with `confirm: true` also carries `document.text`. If `document.truncated` is true, say that only the first 60,000 characters were read. Write `document: {"id": <document_id>, "name": <title or file_name>}` in the data file. If Zime has no such document, say so and offer the other two modes. Do not fetch the document any other way.
- **Attached document.** Follow "A file attached in chat". Write `document: {"name": <file name>}`. If it is too long to read whole, say which part was read and do not guess the rest.
- **Deal list.** After the yes, the call with `confirm: true` (with `stage`, the short label, for one stage) returns the deal list (`id`, `name`, `outcome`, `stage`, `close`, `owner`, `path`, and each deal's `calls` with `id`, `date`, `path`). `path` is the full link in Zime when Zime knows the company's address, else a path that starts with "/". This is the one deal list of the run. Write it to `deals` (`path` becomes `url`) and the stage names of `by_stage`, in order, to `stages`. Never add a deal and never count deals another way. A quote's `callUrl` is the call's `path` from this list.

### The base

Split the document into lines: one claim, question, objection or proof point each, in its own words. Keep every section of the document, with its own title and order (`origin: "doc"`), using a key of `references/default-structure.md` when a section matches one. Then add every default section the document lacks, and a section for call content that fits none (`origin: "calls"`). The page puts no source tag on them.

### Step 4: call evidence

Check every document, even when the calls are thin. Never stop to ask whether to build from less evidence. Say which sections are thin in the reply and in `checks`. Collect by the evidence rules above, plus:

- **Two questions per section** from `references/default-structure.md` (buyer and rep), sent in parallel. Each names the product, the date range and the outcomes picked, and asks for up to 8 distinct points with up to 3 exact quotes each, the speaker's name and role, the deal, the call, the date, the time in the call and the deal stage at that time.
- **Match every quote to the deal list.** Drop a quote whose deal is not on it. Its side is the deal's outcome on that list.
- **Rep replies.** For each customer quote kept, read that call with `get_transcript` and take the rep turn that follows as `reply` (`text`, `speaker`, `sec`). Take `sec`, the speaker names and the call link from the transcript and the deal list, not from the Ask Zime summary. When Ask Zime only described what reps did, put that one sentence in `rep.text`. When you count how far the reps did what the row says, write `rep.followed` with the three counts and with `byState`, the deal ids behind each count (see `references/data-schema.md`).
- **Won and lost apart.** Up to 10 quotes per side as guidance, most telling first. More is allowed when the calls support it: the script warns, it does not stop. If no answer names a lost deal though the list has some, run one more question for those lost deals: "On these lost deals: &lt;names&gt;, what did the buyer say about &lt;product&gt; on the last calls?" Do not ask the user.
- **Verbatim pass.** An Ask Zime answer often paraphrases. Never drop a point for that reason alone: open the call it names with `get_transcript`, find the exact words and quote them. Check each point against its transcript within the limit under "Calls read", lost deals first. A point you could not check word for word is marked unverified in `checks` and does not count toward a section's depth; never drop it for that reason alone. A quote is a whole sentence: never cut it where the transcript only breaks a line.
- **Stage on every quote**, spelled as in `stages`. Process rows are one per stage, in pipeline order.
- **One-stage playbook.** Limit every question to calls held while the deal was in that stage (for a stage before any deal exists, such as MQL: "first calls with leads that had no deal yet or were in &lt;stage&gt;"). Also ask what reps tried to get done, which buyer roles joined, and what differed on deals that moved on against deals that stalled. Use the answers for `stage.brief`. Never fill a stage playbook with quotes from other stages.
- **Second pass** for every section under 4 points: ask again with the same deals and dates, naming the deals the first answer did not use. If the section is still thin, widen its dates by 12 months and drop the won/lost filter for it; open deals stay in the list. Say in `checks` which sections were widened and which stayed thin.
- **Discovery.** If Ask Zime finds no discovery questions, read the earliest call of up to 3 won deals and take the questions our rep asked in the first third, with the buyer's answer.
- **The document's lines** get one question per section, up to 8 lines each: "For each of these lines from our playbook, did a buyer or rep say something on a call that confirms it or disagrees with it? Give exact words, the speaker, the deal, the call, the date, the time in the call and the stage. Lines: ...".

### Step 5: rows

Write the rows as `references/data-schema.md` says. Read `references/example.json` for the shape, never for content.


| Row                          | `source` | `check` (document mode only)                                 | Holds                                                         |
| ---------------------------- | -------- | ------------------------------------------------------------ | ------------------------------------------------------------- |
| A document line              | `doc`    | `confirmed`, `contradicted` or `unused` (no call touched it) | `text`: the line, word for word. The sides with their quotes. |
| A point from calls           | `calls`  | `missing`                                                    | At least one side with a quote.                               |
| A finding from a public page | `web`    | none                                                         | `text` in our words and the page in `links`. No sides.        |


- **Title:** the point in five words or fewer, no colon.
- **Each side** (`open` only when the user picked Open): `deals`, `dealIds`, the quotes, `say` on every side with a quote (one sentence that sums up what customers said), `rep.text` on every side where a rep replied, and `rep.followed` with `byState` on every side with a rep reply. Without them the page shows raw quote fragments and no followed bars.
- **Learning.** Every side with evidence gets at least one line: a won side says what to repeat (`Do`), a lost side what to change or ask (`Change`, `Ask`). One sentence of 20 words or fewer, starting with a verb. In document mode a `missing` row needs an `Add` line and a `contradicted` row a `Change` line.
- A document line no call touched, and a public row, have no sides. Set `keep: true` on a document line that should stay as it is.
- **Per section:** `takeaways`, 2 to 3 points of 12 words or fewer (needed from 2 rows up). Aim for 3 to 5 rows, the points heard on the most deals. A section with no evidence keeps `rows: []` and is named in `checks`. Every key point and every sentence of the summary must come from a row on the page (the summary from any row, a key point from a row of its section): name no competitor, feature or number that no row holds. The script stops on a competitor no row names and warns on the rest.
- **Public pages, on every run:** the company's own product, pricing and customer story pages; review and analyst pages that name the product; the public pages of each competitor buyers named. A `source: web` row for a point the calls did not raise; `publicNote` (with the page in `links`) on a row a page speaks to; `product.about` from the company's product page. Our words, at most one short quote per page. A review-site complaint is a public objection, never proof of what our buyers said. No page or no web search tool: say so in `checks`.
- **Page level:** `calls`, `competitors` (most frequent first), `summary` (two sentences of 25 words or fewer, only from rows in the page), `asked` (every Ask Zime question exactly as sent), `checks`.

### Build and publish

1. Run the build script on `playbook.json` (see "Get the files"). In a document check it stops on every broken rule and says what to fix: fix the data, never the script, and run it again, and fix every "Read again" line it prints unless the calls hold nothing to fill it with (then name it in `checks`). In a build from calls, change nothing in the data.
2. Publish `out.html` with the artifact tool: title "&lt;product&gt; playbook", or "&lt;product&gt; &lt;stage label&gt; playbook" for one stage, icon `book`. First search the user's artifacts for that exact title and republish to it when it exists, so the link stays.
3. Declare the page's capabilities after every publish, in one call (it replaces the whole set):
 `{"downloads": true, "mcp": {"servers": [{"server": "Zime", "tools": ["artifact_save", "artifact_get", "artifact_versions", "artifact_diff", "artifact_review", "artifact_restore", "artifact_publish", "artifact_new_data"]}]}}`
4. A document check is saved in Zime as a new version the first time the page is opened: ask the user to open it. A build from calls is already saved, and opening the page adds no version.

Where code cannot be run, say so and stop: the checks in the script are part of the build. When a Zime tool fails, use the message and steps of "Before a build", step 1. When a tool fails twice in the middle of a build, say which sections are not done. Never present guessed lines as call evidence.

## Refresh, for a playbook

The pasted line names the kind, the title and the version id. Follow "Refresh from the page" and republish to the same artifact. In a document check, also set `range.to` to today, replace `deals` with the new deal list (a deal that changed outcome moves its quotes to the new side), and quote the line after "Against the last build" in the reply.

## Export

Export on the page opens a preview of the file. The user picks Word, PDF or Markdown, unticks sections, clicks any text to edit it, removes a row or a bullet with x, uses Reset to undo those, then downloads. Edits change the file only and are never saved in Zime.

The file is a document a seller can hand over: a cover ("&lt;product&gt;", "Sales Playbook", company and year), contents, what the product is, the stage in short for a one-stage playbook, then the playbook's sections in the page's order, with objections and answers as a table. Every line of the user's document and every public finding is in it, with its source link. Of what calls show and Zime suggests, only approved suggestions are in it, in the approved words, so a row found in calls appears once one of its suggestions is approved. Left out: deal names and tables, call quotes and links, deal and follow counts, review status, key points, the summary, the checks and the questions asked. The PDF shows only Latin characters.

## Reply

Five lines at most. Do not paste the playbook into the chat and do not ask whether to publish.

Built from calls:

```
Built the <product> playbook: [N] lines across [S] sections, from [deals] deals ([won] won, [lost] lost, [open] open), <from> to <to>.
[The "Transcripts read" line of checks.] [Credits used, from artifact_status.]
Empty sections: [names, or none].
The page has Refresh, Version history, Export and Publish.
```

Document check:

```
Checked <document> for <product>: [N] lines across [S] sections. [D] from your document, [C] from calls, [W] from public pages.
Built from [deals] deals ([won] won, [lost] lost, [open] open), <from> to <to>. Calls read: [n] of [m].
To add or change: [n missing], [n calls disagree], [n not heard on calls]. Top one: [one line].
Check first: [the one or two most important items from checks].
The page has Refresh, Version history, Export and Publish. Open it once so this build is saved in Zime.
```

The numbers are the ones the build script prints. A number of deals in any sentence counts only deals from the playbook's own deal list.
