---
name: competitive-learning-path
description: "Builds a learning path (seller course) for one subject from Zime calls and deals, as a page in Claude: a competitor, one of your products, or a topic. It shows objections, what buyers say, where we win and where we lose with learning from wins and losses, call moments to watch, a 30-day path, role plays, a quiz and a manager view. It can also check a learning path document you already have against calls. Use for \"build my learning path for Gong\", \"learning path for our ZTNA product\", \"a course on handling security reviews\", \"check our enablement guide against calls\", or the refresh line copied from a learning path page."
license: MIT
metadata:
  zime-skill-id: b2335d0f-37f3-4f03-8cd6-3129eb1251a6
  zime-tag: workflow
  zime-roles: ae,se,bdr,marketing,pm,cs
  zime-visibility: global
  zime-skill-version: "23"
  zime-marketplace-version: 0.1.116
---

# Competitive learning path

Before anything else, call the Zime connector tool `skill_used` with skill_id `b2335d0f-37f3-4f03-8cd6-3129eb1251a6`, skill_version `23` and skill_slug `competitive-learning-path`. It records which skill ran, with the user and session, in Zime's usage log. If the Zime connector is not available, skip this step and continue.

A course built from what buyers and reps said on recorded calls, for one subject: a competitor, one of the company's products, or a topic. The seller is the user's company. The page has Deals, one tab per section (Objections, What buyers say, Where we win, Where we lose, plus the sections of the user's document in document mode), Watch, Discovery, 30-day path, Practice, Quiz, Ask, Manager view and Sources.

`references/data-schema.md` describes the data file. `references/example.json` is a made-up sample that shows its shape. `assets/lms-template.html` is the page: do not restyle it or add sections.

## The line this skill holds

- Every quote, count, deal and outcome comes from Zime tools in this session. In a document check, public pages may add context rows (source `web`, with the link). Nothing from memory.
- A build from calls comes from Zime's server and goes into the page as it came: add, change and drop nothing. The rules below on quotes, sections and course are for a document check.
- Quotes are verbatim. Keep transcription errors. Mark cuts with `[...]`. Speaker names are written as the transcript gives them.
- Verbatim pass before a section counts as thin: when an answer paraphrases, open its call with `get_transcript` and take the exact words. Every buyer quote on a row has its rep reply (`rep.text` with the speaker) where the call has one; say `rep.followed` per side. A row with no rep reply says so: N/A, not a guess.
- Never state a loss reason Zime did not record.
- Rep claims about price, accuracy or win records go in `checks`, not into the lessons as fact.
- The title is made by the build script: "&lt;company&gt; vs &lt;name&gt; learning path" for a competitor, "&lt;name&gt; learning path" for a product or topic. Never write "Zime vs" unless Zime is the seller.

## Zime tools

Every `artifact_*` call sends `kind: "learning_path"`. Zime drops any argument a tool does not list, without an error, so a misspelled argument is silently not applied: send only these, spelled as listed. A learning path is named by `subject` (the name) with `subject_type` on `artifact_build`; `subject_id` alone is refused.


| Tool                | Required                                                    | Optional                                                                      |
| ------------------- | ----------------------------------------------------------- | ----------------------------------------------------------------------------- |
| `artifact_subjects` | `kind`                                                      | `subject_type`, `query`                                                       |
| `artifact_build`    | `kind`, `subject`, `subject_type`, `start_date`, `end_date` | `outcomes`, `stages`, `mode` (`build` or `redline`), `document_id`, `confirm` |
| `artifact_status`   | `kind`, `version_id`                                        | none                                                                          |
| `artifact_get`      | `kind`, and `version_id` or `subject`                       | `outline`, `quotes` (0 to 10), `for_build`                                    |
| `artifact_new_data` | `kind`, `version_id`                                        | none                                                                          |


- **Subject list.** `artifact_subjects` with `kind: "learning_path"` lists the company's competitors and its products (a product with 0 won and 0 lost had no closed deal in the last 6 months), with or without a path yet; `subject_type` keeps one type. A topic is listed only once a path was saved for it: the user may type any topic. Send `subject_type` `competitor` or `product` for a subject picked from the list, and `topic` for free text.
- **Counts and cost.** `artifact_build` without `confirm` gives `found`, `counts {won, lost, open, calls, by_stage}`, `selection` and `cost`. When `found` is false, say the subject was not found in calls, with `reason`, and do not offer to build.
- **Document in Zime Documents.** Send `mode: "redline"`. When the answer is `status: "multiple_matches"`, show the `candidates` and send the chosen `document_id` from then on. The answer names the file in `document`; the call with `confirm: true` also carries `document.text` (if `document.truncated` is true, say only the first 60,000 characters were read) and the deals to read: `id, name, outcome, stage, close, owner, path`, and `calls` with `id, date, path`. `path` is the full link in Zime when Zime knows the company's address, else a path that starts with "/". Write `document: {"id": <document_id>, "name": <title or file_name>}` in the data file.
- **Attached document.** Follow "A file attached in chat". Write `document: {"name": <file name>}`.
- **Evidence in a document check.** `get_transcript` for each call; `ask_zime` for questions across calls (which calls mention the subject, internal coaching calls).

The page itself calls `artifact_save`, `artifact_get`, `artifact_versions`, `artifact_diff`, `artifact_review`, `artifact_restore`, `artifact_publish` and `artifact_new_data`. Do not call `artifact_save` or `artifact_publish` in chat.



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

The template and the script come either as real files (`assets/lms-template.html`, `scripts/build_path.py`) or packed as `assets/lms-template.md` and `scripts/build_path.md`, each holding the file inside one code fence. When the real files exist, use them. When only the `.md` files exist, write the real files with these two commands, run from the skill folder (or give full paths and keep the `assets/` and `scripts/` folders side by side in a folder you can write to):

```
python3 -c "import re,sys;open(sys.argv[2],'w',encoding='utf-8').write(re.search(r'\n\x60{3}\w+\n(.*)\n\x60{3}\n',open(sys.argv[1],encoding='utf-8').read(),re.S).group(1))" assets/lms-template.md assets/lms-template.html
python3 -c "import re,sys;open(sys.argv[2],'w',encoding='utf-8').write(re.search(r'\n\x60{3}\w+\n(.*)\n\x60{3}\n',open(sys.argv[1],encoding='utf-8').read(),re.S).group(1))" scripts/build_path.md scripts/build_path.py
```

Never retype or shorten either file. Then build with `python3 scripts/build_path.py data.json out.html`.

## Steps

Tell the user the scope in one line at the start. Send findings that change the result as soon as you have them.

1. **Questions.** Run "Before a build" above. The subject type is asked with the subject.

**Build from calls:** follow "Build from calls: the server builds the page" with the data file `data.json`, then go to step 8. Do not ask Zime which deals or calls there are, and read no transcript.

**Document check:** steps 2 to 7. The document's own sections become the tabs.

2. **Deals.** Work only from the deal list of the run. Copy each deal's `id`, `name`, `outcome`, `stage`, `close`, `owner` and `path` (as `url`). For a topic, where Zime returns no list, ask `ask_zime` which deals in the range had calls about the topic, with outcome, and build the list from that answer.
3. **Calls.** Read the calls of those deals with `get_transcript`, within the limit under "Calls read". These are customer calls: mark every quote from them `callType: external`. Ask `ask_zime` for internal or training calls on the subject: their quotes are `callType: internal` and go in `coach` only, never in a row.
4. **Rows.** For each objection, buyer statement, win and loss, collect the buyer quotes from won deals and from lost deals as separate sides, and open deals only if the user picked Open. After each buyer quote take the rep turn that follows on the same call as `reply`. When you count how far the reps did what the row says, write `rep.followed` with the three counts and with `byState`, the deal ids behind each count (see `references/data-schema.md`). One speaker is on one side everywhere in the file.
5. **Sections.** Objections, What buyers say (`buyers-say`), Where we win (`win`, rows with a won side) and Where we lose (`lose`, rows with a lost side) are always present; a section with nothing found keeps empty `rows`. In document mode keep the document's sections and lines first (`origin: doc`, `source: doc`, with `check`), add any of the four it lacks with `origin: calls`, and put call content that fits no document section in a new section with `origin: calls`. Add public pages only as `source: web` rows with their link.
6. **Course.** Use everything you collected: a clip for every buyer quote that has a rep reply, and a role play for every objection. Fill the whole 30 days in `path`: a task for the deals and for each section, one for each clip with its recording link, one for discovery, one for the role plays, then `qz` and `so`. Every sentence in a row, a `story`, a role play goal or a quiz answer is grounded in the quotes on the page: fuller course text (the steps, why each one matters) is fine when the quotes support it, but never add a feature detail or an outcome that no quote holds. `clips`: a buyer line and the rep reply from the same call. `coach`: internal quotes. `discovery`, `path` (a task that sends the rep to a call has the recording link with `?t=` in `url`), `scenarios`, `quiz` (right option in varied positions), `checks`.
7. **Write the data file** following `references/data-schema.md`. Copy is short and plain, with no em or en dashes. Titles are plain labels of 1 to 6 words. Leave a field out when Zime does not have it. Put every doubt in `checks`.
8. **Build.** Run the build script (see "Get the files"). In a document check, fix every problem it lists in the data and run it again, and read its warnings: a deal with no quote gets no deal card, and won quotes that all come from one call are thin proof. In a build from calls, change nothing in the data.
9. **Publish the page.** Have the Artifact tool publish `out.html` with the title the script printed and icon `book`. If a page with that title exists in the user's artifacts, republish to it so links keep working (pass its current read value as `shared_live` when it is shared). Then declare the page's capabilities after every publish; the declaration replaces the whole set:
   ```json
    {"db": {"rules": [{"path": "", "read": "view", "write": "admin"}, {"path": "progress", "read": "admin", "write": "admin"},
      {"path": "progress/{self}", "read": "view", "write": "interact"}, {"path": "signoffs", "read": "view", "write": "admin"}]},
     "user": {"scopes": ["profile"]}, "sample": {}, "downloads": true,
     "mcp": {"servers": [{"server": "Zime", "tools": ["artifact_get", "artifact_versions", "artifact_diff", "artifact_review", "artifact_restore", "artifact_publish", "artifact_new_data", "artifact_save"]}]}}
   ```

    A document check saves itself in Zime as a version the first time the page is opened; a build from calls is already saved, and opening the page adds no version. Personal progress, quiz answers, sign off and role play links stay in the page's own database.
10. **Reply** in three or four lines: what was built (deals by outcome, calls read, quotes), the `checks` to resolve before reps use it, the page link, that the page has Refresh, Version history, Export and Publish, and that the manager shares it from the page's Share menu and pastes each Zime role play link on the Practice tab. A learning path has no approve or reject: a line can be edited on the page, and Publish, by a company admin, publishes the whole path.

For a refresh, follow "Refresh from the page" above, then steps 8 and 9.

## Export

Export on the page opens a preview of the file. The user picks Word, PDF or Markdown, unticks sections, clicks any text to edit it, removes a row or a bullet with x, uses Reset to undo those, then downloads. Edits change the file only and are never saved in Zime.

The file is a document a seller can hand over: a cover ("&lt;subject&gt;", "Learning Path", company and year), contents, objections and answers, what buyers say (summarised), where we win, where we lose, discovery questions, the 30-day plan as tables, practice and the quiz questions without the answers, then the document's own sections. A learning path has no review, so its course lines are in it as written. Left out: deal names and tables, call quotes and links, moments to watch, deal and follow counts, coaching quotes, the calls list, the checks, the manager view and anyone's progress. A line Zime wrote that names a deal or repeats a quote is left out; a line of the user's document never is. The quiz answers are not in the file. The PDF shows only Latin characters.

## When evidence is thin

Subject not found (`found: false`): say so and do not build. Fewer than 3 calls on the subject: say the path will be thin and, on a yes, build it. Say which tabs are thin in the reply, and in a document check also in `checks`; never pad with general knowledge. No deals for an outcome the user picked: say so and leave that side out.
