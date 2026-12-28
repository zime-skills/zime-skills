# Before anything is charged

| Situation | Say | Next step |
|---|---|---|
| No Zime tools, or not connected | "Zime is not connected yet, so nothing was built and nothing was charged." | Say to add the Zime connector in Claude, or to ask their Zime admin for the setup steps, and then ask again. Stop. |
| `UNAUTHORIZED` | "Your Zime sign-in has ended. Nothing was charged." | Reconnect the Zime connector in Claude, then ask again. |
| `FORBIDDEN`, `ADMIN_REQUIRED` | "Your Zime account cannot do this. Ask your company admin." | Offer what the user can do: build or view another page. |
| `TIMEOUT` or `INTERNAL_ERROR` on a read | "Zime did not answer. Nothing was charged." | Retry once after a minute. Then offer "Try again" or "Stop". |
| Any tool missing (for example no `artifact_build`) | "This workspace does not offer page building yet. Nothing was charged." | Ask them to reconnect Zime, or ask their admin. Stop. |
| Zime refuses a `subject_type` (invalid value) | "Zime does not support this page type on your workspace yet. Nothing was charged." | Offer the same words as a `topic`, or a product or competitor page. |
| `INVALID_DATE_RANGE` | "Those dates do not work." | Ask for the range again with the four choices. |
| Start date in the future, or end before start | "The range must end after it starts and cannot be in the future." | Ask again. |
| `FILE_NOT_UPLOADED` | "Zime could not save the attached file, so nothing was checked or charged." | Try once more. Then offer: build from calls, or add the file in Zime Documents and check it there (`mode: "redline"`). |
| `DOCUMENT_CHECK_FAILED` | "Zime could not read the document yet. Nothing was charged." | Do not send the file text again. After a few minutes call with `mode: "redline"` or the `document_id`. If it still fails, offer to build from calls. |
| `BUILD_ALREADY_OPEN` | "A draft or a build of this page is already open, so this did not go through." | Call `artifact_versions`. Follow a `generating` version with `artifact_status`, or read the draft with `artifact_get`. Start again only after a new yes. |
| Another error on the cost step with an attached file | "Zime could not check the attached file. Nothing was charged." | Try once more. Then offer: try later, or build from calls. |
| Zime says it is busy | "Zime is busy right now." | Wait a minute, then make the same call once. Then offer "Try again" or "Stop". |
| `INVALID_ARGUMENT` | The message Zime sent, as it came. | Fix that one argument and call again once. If the same message returns, stop and say what is not done. |
| `found` false | "The subject was not found in calls for those dates and deals. (The reason.) Nothing was charged." | Offer: another name, a wider date range, or another type. For a topic, say that the search reads call titles and summaries, not full transcripts. |
| `warnings` in the cost answer | Every line, before the cost. | Then show the cost and ask. |
| `outcomes_with_calls` in the cost answer | The `reason`. "Nothing was charged." | Offer those outcomes. On a pick, call without `confirm` with `outcomes` set to it. |
| `won_calls` or `lost_calls` is 0 | "There are no won (or lost) calls, so that side of the page will be empty." | Offer to go on, add open deals, or widen the range. |
| Counts are all zero | "No deals match these choices." | Offer: add outcomes, any stage, or a longer range. |
| `multiple_matches` or `no_match` | "Which one do you mean?" | Show the candidates as click choices. |
| `capped` of `cost` true | "This needs more than the credit cap, so it cannot start." | Offer a shorter range or fewer deals. |
| `credits_available` below `credits` | "This needs up to N credits and you have fewer, so the build cannot start." | Offer a smaller pick, or ask their admin for credits. Do not ask for a yes. |
| `CREDIT_LIMIT` on confirm | The message Zime sent, with "Nothing was built or charged." | Same as above. |
