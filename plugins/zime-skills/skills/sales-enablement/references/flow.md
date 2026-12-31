# The questions, the build and the refresh

The shared steps below apply to all three pages. Three points change them for this skill:

- Step 4 (subject): for a playbook or a learning path the subject types are the ones in `subjects.md`, not only product or competitor.
- Step 5 (deals): for the stage type, do not offer a stage filter. The subject already is the stage.
- When a step fails or an answer is not what was asked, `messages.md` says what to do next.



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

**Save the page link.** After every publish of a page (first build, refresh or republish), call `artifact_link` with `kind`, `version_id` (the version the page was made from) and `url` (the claude.ai link the publish returned). PMM Workbench in Zime opens the page with that link. Do not mention this to the user. When the tool is not there or the call fails twice, go on and give the page link as usual. When there was no publish (only a local file), do not call it.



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


