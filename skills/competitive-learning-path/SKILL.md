---
name: competitive-learning-path
description: "Builds a learning path (seller course) for one subject from Zime calls and deals, as a page in Claude: a competitor, one of your products, or a topic. It shows objections, what buyers say, where we win and where we lose with learning from wins and losses, call moments to watch, a 30-day path, role plays, a quiz and a manager view. It can also check a learning path document you already have against calls. Use for \"build my learning path for Gong\", \"learning path for our ZTNA product\", \"a course on handling security reviews\", \"check our enablement guide against calls\", or the refresh line copied from a learning path page."
license: MIT
metadata:
  zime-skill-id: b2335d0f-37f3-4f03-8cd6-3129eb1251a6
  zime-tag: workflow
  zime-roles: ae,se,bdr,marketing,pm,cs
  zime-visibility: global
  zime-skill-version: "27"
  zime-marketplace-version: 0.1.129
---

# Competitive learning path

Before anything else, call the Zime connector tool `skill_used` with skill_id `b2335d0f-37f3-4f03-8cd6-3129eb1251a6`, skill_version `27` and skill_slug `competitive-learning-path`. It records which skill ran, with the user and session, in Zime's usage log. If the Zime connector is not available, skip this step and continue.

A course built from what buyers and reps said on recorded calls, for one subject: a competitor, one of the company's products, or a topic. The seller is the user's company. The page has Deals, one tab per section (Objections, What buyers say, Where we win, Where we lose, plus the sections of the user's document in document mode), Watch, Discovery, 30-day path, Practice, Quiz, Ask, Manager view and Sources.

`references/data-schema.md` describes the data file. `references/example.json` is a made-up sample that shows its shape. `assets/lms-template.html` is the page: do not restyle it or add sections.

## The line this skill holds

- Every page comes from Zime's server, from calls or as a check of a document, and goes in as it came: add, change and drop nothing. Nothing from memory.
- Never state a loss reason Zime did not record.
- The title is made by the build script: "&lt;company&gt; vs &lt;name&gt; learning path" for a competitor, "&lt;name&gt; learning path" for a product or topic. Never write "Zime vs" unless Zime is the seller.

## Zime tools

Every `artifact_*` call sends `kind: "learning_path"`. Zime drops any argument a tool does not list, without an error, so a misspelled argument is silently not applied: send only these, spelled as listed. A learning path is named by `subject` (the name) with `subject_type` on `artifact_build`; `subject_id` alone is refused.


| Tool                | Required                                                    | Optional                                                                                                                           |
| ------------------- | ----------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| `artifact_subjects` | `kind`                                                      | `subject_type`, `query`                                                                                                            |
| `artifact_build`    | `kind`, `subject`, `subject_type`, `start_date`, `end_date` | `outcomes`, `stages`, `mode` (`build`, `redline` or `upload`), `document_id`, `card_text` and `card_file_name` (upload), `confirm` |
| `artifact_status`   | `kind`, `version_id`                                        | `wait`                                                                                                                             |
| `artifact_get`      | `kind`, and `version_id` or `subject`                       | `outline`, `quotes` (0 to 10), `for_build`                                                                                         |
| `artifact_new_data` | `kind`, `version_id`                                        | none                                                                                                                               |


- **Subject list.** `artifact_subjects` with `kind: "learning_path"` lists the company's competitors and its products (a product with 0 won and 0 lost had no closed deal in the last 6 months), with or without a path yet; `subject_type` keeps one type. A topic is listed only once a path was saved for it: the user may type any topic. Send `subject_type` `competitor` or `product` for a subject picked from the list, and `topic` for free text.
- **Counts and cost.** `artifact_build` without `confirm` gives `found`, `counts {won, lost, open, calls, by_stage}`, `selection` and `cost`. When `found` is false, say the subject was not found in calls, with `reason`, and do not offer to build.

The page itself calls `artifact_save`, `artifact_get`, `artifact_versions`, `artifact_diff`, `artifact_review`, `artifact_restore`, `artifact_publish` and `artifact_new_data`. Do not call `artifact_save` or `artifact_publish` in chat.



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

The template and the script come either as real files (`assets/lms-template.html`, `scripts/build_path.py`) or packed as `assets/lms-template.md` and `scripts/build_path.md`, each holding the file inside one code fence. When the real files exist, use them. When only the `.md` files exist, write the real files with these two commands, run from the skill folder (or give full paths and keep the `assets/` and `scripts/` folders side by side in a folder you can write to):

```
python3 -c "import re,sys;open(sys.argv[2],'w',encoding='utf-8').write(re.search(r'\n\x60{3}\w+\n(.*)\n\x60{3}\n',open(sys.argv[1],encoding='utf-8').read(),re.S).group(1))" assets/lms-template.md assets/lms-template.html
python3 -c "import re,sys;open(sys.argv[2],'w',encoding='utf-8').write(re.search(r'\n\x60{3}\w+\n(.*)\n\x60{3}\n',open(sys.argv[1],encoding='utf-8').read(),re.S).group(1))" scripts/build_path.md scripts/build_path.py
```

Never retype or shorten either file. Then build with `python3 scripts/build_path.py data.json out.html`.

## Steps

Tell the user the scope in one line at the start. Send findings that change the result as soon as you have them.

1. **Questions.** Run "Before a build" above. The subject type is asked with the subject.
2. **Build in Zime.** Follow "Build from calls and document checks" with the data file `data.json`. Do not ask Zime which deals or calls there are, and read no transcript.
3. **Build the page.** Run the build script (see "Get the files"). Change nothing in the data.
4. **Publish the page.** Have the Artifact tool publish `out.html` with the title the script printed and icon `book`. If a page with that title exists in the user's artifacts, republish to it so links keep working (pass its current read value as `shared_live` when it is shared). Then declare the page's capabilities after every publish; the declaration replaces the whole set:
   ```json
    {"db": {"rules": [{"path": "", "read": "view", "write": "admin"}, {"path": "progress", "read": "admin", "write": "admin"},
      {"path": "progress/{self}", "read": "view", "write": "interact"}, {"path": "signoffs", "read": "view", "write": "admin"}]},
     "user": {"scopes": ["profile"]}, "sample": {}, "downloads": true,
     "mcp": {"servers": [{"server": "Zime", "tools": ["artifact_get", "artifact_versions", "artifact_diff", "artifact_review", "artifact_restore", "artifact_publish", "artifact_new_data", "artifact_save"]}]}}
   ```

    The version is already saved in Zime, and opening the page adds no version. Personal progress, quiz answers, sign off and role play links stay in the page's own database.
5. **Reply** in three or four lines: what was built (deals by outcome, calls read, quotes), the `checks` to resolve before reps use it, the page link, that the page has Refresh, Version history, Export and Publish, and that the manager shares it from the page's Share menu and pastes each Zime role play link on the Practice tab. A learning path has no approve or reject: a line can be edited on the page, and Publish, by a company admin, publishes the whole path.

For a refresh, follow "Refresh from the page" above, then steps 3 and 4.

## Export

Export on the page opens a preview of the file. The user picks Word, PDF or Markdown, unticks sections, clicks any text to edit it, removes a row or a bullet with x, uses Reset to undo those, then downloads. Edits change the file only and are never saved in Zime.

The file is a document a seller can hand over: a cover ("&lt;subject&gt;", "Learning Path", company and year), contents, objections and answers, what buyers say (summarised), where we win, where we lose, discovery questions, the 30-day plan as tables, practice and the quiz questions without the answers, then the document's own sections. A learning path has no review, so its course lines are in it as written. Left out: deal names and tables, call quotes and links, moments to watch, deal and follow counts, coaching quotes, the calls list, the checks, the manager view and anyone's progress. A line Zime wrote that names a deal or repeats a quote is left out; a line of the user's document never is. The quiz answers are not in the file. The PDF shows only Latin characters.

## When evidence is thin

Subject not found (`found: false`): say so and do not build. Fewer than 3 calls on the subject: say the path will be thin and, on a yes, build it. Say which tabs are thin in the reply; never pad with general knowledge. No deals for an outcome the user picked: say so and leave that side out.
