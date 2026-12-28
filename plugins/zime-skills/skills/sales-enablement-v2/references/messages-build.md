# The build

| Situation | Say | Next step |
|---|---|---|
| `already_running` true | "A build for this was already running, so I am following that one." | Follow its `version_id` with `artifact_status` and `wait: true`. |
| Start call timed out, or gave `INTERNAL_ERROR` | "Zime did not confirm the start. I will check before starting anything again." | Call `artifact_get` with `kind` and `subject` (and `subject_type`), or `artifact_versions`. A version being generated is followed. Start again only after the user says yes again. |
| Status check fails or times out | "I could not read the status. The build keeps running on Zime." | Call again with `wait: true`, up to three times. Then say "The build is still running on Zime. Type: check my build" with the real version id. |
| Your turn is cut off while the build runs | "The build is still running on Zime. Type: check my build" | Give the real `version_id`. In every other case keep calling `artifact_status` with `wait: true`. |
| The user types "check my build" with an id | The status and step. | Call `artifact_status` with that id and `wait: true` until it is done, then write the page. |
| `partial` | "Some sections did not finish. Here is what was built." | Write the page, name the missing sections. |
| `failed` | "The build failed: (the error)." | Offer: try again (new cost check and new yes), a smaller range, or stop. |
| `cancelled` | "The build was cancelled." | Offer to start again with a new cost check. |
| Page has no sections | "The build finished but found no lines for this subject." | Offer a wider range or another subject. Do not publish an empty page. |
| The page data is incomplete or the answer was cut off | "The page data was not complete, so I am reading it again." | Call `artifact_get` again and write the page once more. If it repeats, give the `version_id`. |
| Publish of the artifact fails | "The page is made but I could not publish it." | Retry once. Then say the build is stored in Zime and give the `version_id`. |
| The page buttons stay off | "The page is up, but review and refresh buttons stay off here." | Say that the page in Zime can do the same. |
| No tool to publish an artifact | "The build is stored in Zime." | Give the `version_id` and say where to find the page in Zime. |
