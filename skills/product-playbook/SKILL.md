---
name: product-playbook
description: "Builds a product sales playbook for one of your products as one page: who buys it, pains, value points, discovery questions, objections and answers, proof, competitors, pricing talk and sales process. Covers all deal stages or one stage (for example MQL or PoC). Three ways: build it from your calls, check the playbook already in Zime Documents, or attach your own playbook. A document's lines are kept word for word and checked against real sales calls in Zime. Every line says where it came from, what customers said on won and on lost deals, how reps responded, and what to learn from the wins and from the losses. Use for \"build a product playbook for X\", \"playbook for our X product\", \"check our X playbook against calls\", \"what should we add to the X playbook\" or \"/product-playbook X\". Not for a competitor battle card (use battle-card), not for a rep course (use competitive-learning-path), and not for the stage checklists in Zime's Playbooks page."
license: MIT
metadata:
  zime-skill-id: c2e59546-43e6-4a23-92f3-d12107ced07b
  zime-tag: intelligence
  zime-roles: ae,se,bdr,marketing,pm,cs
  zime-visibility: global
  zime-skill-version: "41"
  zime-marketplace-version: 0.1.129
---

# Product playbook

Before anything else, call the Zime connector tool `skill_used` with skill_id `c2e59546-43e6-4a23-92f3-d12107ced07b`, skill_version `41` and skill_slug `product-playbook`. It records which skill ran, with the user and session, in Zime's usage log. If the Zime connector is not available, skip this step and continue.

Answers "how do we sell this product, and does our playbook match what happens on calls". Zime's server builds the page, from calls or as a check of a document. In a check, the team's document is the base and real calls in Zime are the check. The result is one page built from a template file.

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
- Every page comes from Zime's server and goes in as it came: add, change and drop nothing.
- Never state a win rate, and never say why a deal was lost unless Zime recorded the reason.
- Unknown is a finding. A section with no lines is named in the reply.
- Credits are spent only after the user has seen the counts and the cost and said yes.

## Zime tools

Every `artifact_*` call sends `kind: "playbook"`. Zime drops any argument a tool does not list, without an error, so a misspelled argument is silently not applied: send only these, spelled as listed. A playbook is named by `subject` (the product name), never by `subject_id`.


| Tool                | Required                                    | Optional                                                                                                                                                                                                                  |
| ------------------- | ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `artifact_subjects` | `kind`                                      | `query`                                                                                                                                                                                                                   |
| `artifact_build`    | `kind`, `subject`, `start_date`, `end_date` | `subject_type` (always send `product`), `outcomes`, `stages`, `stage` (the label, for a one-stage playbook), `mode` (`build`, `redline` or `upload`), `document_id`, `card_text` and `card_file_name` (upload), `confirm` |
| `artifact_status`   | `kind`, `version_id`                        | `wait`                                                                                                                                                                                                                    |
| `artifact_get`      | `kind`, and `version_id` or `subject`       | `stage`, `outline`, `quotes` (0 to 10), `for_build`                                                                                                                                                                       |
| `artifact_new_data` | `kind`, `version_id`                        | none                                                                                                                                                                                                                      |


The page calls `artifact_save`, `artifact_versions`, `artifact_diff`, `artifact_review`, `artifact_restore` and `artifact_publish` itself: do not call them in chat.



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



&nbsp;

## Build from calls and document checks

Zime's server builds the page in all three modes. It reads the calls, writes the lines and stores the version. In a document check it also reads the document, keeps its sections and lines word for word and checks each line against the calls. Do not call `ask_zime` or `get_transcript`, search the web, read the document for Zime, or write, add or change any row, quote or line.

### The first call

- **Build from calls:** `mode: "build"` and no `document_id`.
- **The file in Zime Documents:** `mode: "redline"`. When the answer is `status: "multiple_matches"`, show the `candidates` (title, file name, date), which can include "&lt;Competitor&gt; battle card published in Zime", and send the chosen `document_id` on every later call. If Zime has no such document, say so and offer the other two modes. Do not fetch the document any other way.
- **A file the user attached:** `mode: "upload"`, `card_text` with the whole text of the file and `card_file_name` with its name. Zime saves it in Zime Documents. Send the returned `document_id` on every later call and do not send `card_text` again. Text over 60,000 characters is refused: say so and ask which part to check.

In a document check the answer names the file in `document`. If `document.truncated` is true, say that only the first 60,000 characters are read.

### After the yes

1. Call `artifact_build` with `confirm: true` and the same arguments, with the `document_id` in a document check. It returns `version_id`. When `already_running` is true, say that a build was already running and that you are following that one.
2. Follow the build with `artifact_status` and `wait: true`, as "While a build runs" says. On `failed` or `cancelled` give the `error` text and stop. On `partial` say that some parts did not finish, and go on.
3. Call `artifact_get` with `kind`, `version_id` and `for_build: true`. The answer is a small copy, marked `lean`: the published page reads the whole version from Zime, every quote and deal link included, when it opens.
4. Save the `data` object to the data file exactly as it came. When the tool result was saved to a file, copy it with code. Otherwise write it out in full from the answer: no row, deal or quote left out, shortened or reworded. Never look for it in session logs or other files.
5. Run the build script without `--prev`, with `--rows N` when a line of `artifact_status` said "Draft ready with N rows": it stops when the data file does not hold N rows; then write the file again. Without that line, leave `--rows` out. It takes review state off the learning lines itself and puts Zime's rows in the page as they are, so that the page's own save adds no new version. Do not fix what its `Note:` lines say: the data is Zime's. When it says `Not built`, save the answer again as it came and rerun; if the same problem stays, give the user the line it printed and stop.
6. Publish the page and declare its capabilities, as the skill says.

The server reads public web pages and puts what it finds in the page, with its links. It reads no internal coaching calls: say so when the user expects them. Do not add either in chat. It reads a sample of the call transcripts: the page's `checks` say how many, so say the same in the reply.

## Refresh from the page

The Refresh button on the page checks Zime for new data and gives the user a line to paste here. When that line arrives:

1. Call `artifact_new_data` with the version id and report what is new: calls, changed deals, document. If nothing is new, say so and stop. For a topic subject Zime may not be able to count new calls: say so in plain words and go on.
2. Call `artifact_get` with the version id, `for_build: true` and `quotes: 10`. Its `range.from`, `filter.outcomes`, `filter.stages` and `document` say how the page was built. Keep this answer as `prev.json`.
3. Call `artifact_build` without `confirm`, with `range.from` as `start_date`, today as `end_date`, and those `outcomes` and `stages`. Never start the range at the last build's date: the page must still cover every deal it showed. State the counts and the cost ("up to N credits", and the credits the user has) and wait for a yes.
4. Send the `document.id` of step 2 on both `artifact_build` calls when `document` is set, with no `card_text`: the server checks that document again.
5. Follow "After the yes". The server rebuilds the whole page and keeps the decisions on lines that did not change. Then compare the two versions for the user with what the script prints or with the page's Version history.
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
- **Cost.** Call `artifact_build` again with the chosen `outcomes` and `stages`. State `selection.deals`, `selection.calls` and the cost as "Before a build" says. A build or a check takes up to 20 minutes: say so with the cost.

### Step 2: build

Follow "Build from calls and document checks". The data file is `playbook.json`. A one-stage playbook is made by sending that one name in `stages`: do not send `stage`, the server names the page.

### Build and publish

1. Run the build script on `playbook.json` (see "Get the files"). Change nothing in the data.
2. Publish `out.html` with the artifact tool: title "&lt;product&gt; playbook", or "&lt;product&gt; &lt;stage label&gt; playbook" for one stage, icon `book`. First search the user's artifacts for that exact title and republish to it when it exists, so the link stays.
3. Declare the page's capabilities after every publish, in one call (it replaces the whole set):
 `{"downloads": true, "mcp": {"servers": [{"server": "Zime", "tools": ["artifact_save", "artifact_get", "artifact_versions", "artifact_diff", "artifact_review", "artifact_restore", "artifact_publish", "artifact_new_data"]}]}}`
4. The version is already saved in Zime, and opening the page adds no version.

Where code cannot be run, say so and stop: the checks in the script are part of the build. When a Zime tool fails, use the message and steps of "Before a build", step 1. When a tool fails twice in the middle of a build, say what is not done. Never present guessed lines as call evidence.

## Refresh, for a playbook

The pasted line names the kind, the title and the version id. Follow "Refresh from the page" and republish to the same artifact.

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
Built from [deals] deals ([won] won, [lost] lost, [open] open), <from> to <to>. [The "Transcripts read" line of checks.]
To add or change: [n missing from your document], [n where calls disagree], [n in your document but not found in calls]. Top one: [one line].
Check first: [the one or two most important items from checks].
The page has Refresh, Version history, Export and Publish.
```

The numbers are the ones the build script prints. A number of deals in any sentence counts only deals from the playbook's own deal list.
