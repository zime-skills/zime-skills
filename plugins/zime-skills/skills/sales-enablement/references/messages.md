# What to say, and what to do next

Every situation ends with a next step. Say the line, then do the next step. Words in angle brackets come from the answer. Error codes are the `code` of a failed tool call.

## Before anything is charged

| Situation | Say | Next step |
|---|---|---|
| No Zime tools, or not connected | "Zime is not connected yet, so nothing was built and nothing was charged." | Give: 1. Claude Settings, Connectors (https://claude.ai/settings/connectors), add Zime. 2. If Zime is not listed, open Zime, Agents, MCP. 3. Ask me again. Stop. |
| `UNAUTHORIZED` | "Your Zime sign-in has ended. Nothing was charged." | Reconnect Zime in Claude Settings, Connectors, then ask again. |
| `FORBIDDEN`, `ADMIN_REQUIRED` | "Your Zime account cannot do this. Ask your company admin." | Offer what the user can do: build or view another page. |
| `TIMEOUT` or `INTERNAL_ERROR` on a read | "Zime did not answer. Nothing was charged." | Retry once after a minute. Then offer "Try again" or "Stop". |
| Any tool missing (for example no `artifact_build`) | "This workspace does not offer page building yet. Nothing was charged." | Ask them to reconnect Zime, or ask their admin. Stop. |
| Zime refuses a `subject_type` (invalid value) | "Zime does not support <type> pages on your workspace yet. Nothing was charged." | Offer the same words as a `topic`, or a product or competitor page. |
| `INVALID_DATE_RANGE` | "Those dates do not work." | Ask for the range again with the four choices. |
| Start date in the future, or end before start | "The range must end after it starts and cannot be in the future." | Ask again. |
| `FILE_NOT_UPLOADED` | "Zime could not save the attached file, so nothing was checked or charged." | Try once more. Then offer: build from calls, or add the file in Zime Documents and check it there (`mode: "redline"`). |
| `DOCUMENT_CHECK_FAILED` | "Zime could not read the document yet. Nothing was charged." | Do not send the file text again. After a few minutes call with `mode: "redline"` or the `document_id`. If it still fails, offer to build from calls. |
| `BUILD_ALREADY_OPEN` | "A draft or a build of this page is already open, so this did not go through." | Call `artifact_versions`. Follow a `generating` version with `artifact_status`, or read the draft with `artifact_get`. Start again only after a new yes. |
| Another error on the cost step with an attached file | "Zime could not check the attached file. Nothing was charged." | Try once more. Then offer: try later, or build from calls. |
| Zime says it is busy | "Zime is busy right now." | Wait a minute, then make the same call once. Then offer "Try again" or "Stop". |
| `INVALID_ARGUMENT` | The message Zime sent, as it came. | Fix that one argument and call again once. If the same message returns, stop and say what is not done. |
| `found` false | "<subject> was not found in calls for those dates and deals. <reason> Nothing was charged." | Offer: another name, a wider date range, or another type. For a topic, say that the search reads call titles and summaries, not full transcripts. |
| `warnings` in the cost answer | Every line, before the cost. | Then show the cost and ask. |
| `outcomes_with_calls` in the cost answer | The `reason`. "Nothing was charged." | Offer those outcomes. On a pick, call without `confirm` with `outcomes` set to it. |
| `won_calls` or `lost_calls` is 0 | "There are no <won or lost> calls, so that side of the page will be empty." | Offer to go on, add open deals, or widen the range. |
| Counts are all zero | "No deals match these choices." | Offer: add outcomes, any stage, or a longer range. |
| `multiple_matches` or `no_match` | "Which one do you mean?" | Show the candidates as click choices. |
| `cost.capped` true | "This needs more than <cap> credits, so it cannot start." | Offer a shorter range or fewer deals. |
| `credits_available` below `credits` | "This needs up to <N> credits and you have <M>, so the build cannot start." | Offer a smaller pick, or ask their admin for credits. Do not ask for a yes. |
| `CREDIT_LIMIT` on confirm | The message Zime sent, with "Nothing was built or charged." | Same as above. |

## The build

| Situation | Say | Next step |
|---|---|---|
| `already_running` true | "A build for this was already running, so I am following that one." | Follow its `version_id` with `artifact_status` and `wait: true`. |
| Start call timed out, or gave `INTERNAL_ERROR` | "Zime did not confirm the start. I will check before starting anything again." | Call `artifact_get` with `kind` and `subject` (and `subject_type`), or `artifact_versions`. A version being generated is followed. Start again only after the user says yes again. |
| Status check fails or times out | "I could not read the status. The build keeps running on Zime." | Call again with `wait: true`, up to three times. Then say "The build is still running on Zime. Type: check my build <version_id>" with the real id. |
| Your turn is cut off while the build runs | "The build is still running on Zime. Type: check my build <version_id>" | Give the real `version_id`. In every other case keep calling `artifact_status` with `wait: true`. |
| The user types "check my build <id>" | The status and step. | Call `artifact_status` with that id and `wait: true` until it is done, then build the page. |
| `partial` | "Some sections did not finish. Here is what was built." | Build the page, name the missing sections. |
| `failed` | "The build failed: <error>." | Offer: try again (new cost check and new yes), a smaller range, or stop. |
| `cancelled` | "The build was cancelled." | Offer to start again with a new cost check. |
| Page data is empty (no sections) | "The build finished but found no lines for this subject." | Offer a wider range or another subject. Do not publish an empty page. |

## Making the page

| Situation | Say | Next step |
|---|---|---|
| Code cannot run here | "I cannot make the page here because code cannot run. The build is saved in Zime." | Give the `version_id` and `open_in_zime` link if any. Stop. |
| Script says the data holds fewer rows than Zime built | "The data file was not complete, so I am writing it again." | Write the whole `data` object again from the `artifact_get` answer (call it again if needed) and run once more. If it repeats, give the `version_id` and `open_in_zime` link. |
| Script says "Not built" | "The page was not built: <line the script printed>." | Call `artifact_get` again, save it exactly, run again once. If it repeats, give the line and the `version_id`. |
| Restore of files fails | "The page files could not be written." | Run the two commands of `files.md` again in a writable folder. |
| Publish of the artifact fails | "The page is made but I could not publish it." | Retry once. Then give the file path. |
| Capabilities cannot be declared | "The page is up, but review and refresh buttons stay off here." | Say that the dashboard in Zime can do the same. |
| No tool to publish an artifact | "Here is the page file." | Give the path of `out.html`. |

## Odd answers from the user

| The user | Do this |
|---|---|
| Says "yes" before seeing the cost | Show counts and cost first, then ask again. |
| Says "maybe", "not sure", or asks a question | Answer it. Ask the yes question again. Do not build. |
| Says "no" or "stop" | Say nothing was built or charged. Offer to change the choices. |
| Changes subject, dates or deals after the cost | Call `artifact_build` without `confirm` again and show the new cost. The old yes no longer counts. |
| Picks a number or a word that fits no choice | Ask again with the same choices and name the closest one. |
| Asks to skip the cost step | Say the cost must be seen first, then show it. |
| Asks for a page of two types at once ("battle card and playbook") | Do one at a time, each with its own cost and yes. |
| Asks for a battle card on a product, objection or region | Say a battle card is about one competitor, and offer a playbook or learning path. |
| Asks to approve, reject, publish or refresh in chat | Point to the button on the page. |
| Says "cancel the build" | Say a started build cannot be cancelled from chat. Offer to leave it, and do not read it. |
| Asks for something else mid-way | Answer it, then offer "Continue the <page>" with the choices kept. |
| Goes quiet, then returns with a new message | Continue from the last open question. Ask for the yes again if a cost was shown before today. |
| Sends a refresh line copied from a page | Follow "Refresh from the page" in `flow.md`. The line names the kind, the title and the version id. A battle card refreshes on the page itself. |
| Attaches a file that is not a document of this kind | Say what you see in one line and ask whether to check it as the <page>, or build from calls. |
| Attaches a file over 60,000 characters | Say the limit and ask which part to check. |
| Asks for win rates or loss reasons that are not recorded | Say Zime does not record that, and show the counts it does have. |
