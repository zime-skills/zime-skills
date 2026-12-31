# Learning path

A seller course on one subject: deals, one tab per section (Objections, What buyers say, Where we win, Where we lose, plus document sections), Watch, Discovery, 30-day path, Practice, Quiz, Ask, Manager view and Sources.

## Tools

Every call sends `kind: "learning_path"`. It is named by `subject` with `subject_type`. `subject_id` alone is refused.

| Tool | Required | Optional |
|---|---|---|
| `artifact_subjects` | `kind` | `subject_type`, `query` |
| `artifact_build` | `kind`, `subject`, `subject_type`, `start_date`, `end_date` | `outcomes`, `stages`, `mode`, `document_id`, `card_text`, `card_file_name`, `confirm` |
| `artifact_status` | `kind`, `version_id` | `wait` |
| `artifact_get` | `kind`, and `version_id` or `subject` | `subject_type`, `outline`, `quotes` (0 to 10), `for_build` |
| `artifact_new_data` | `kind`, `version_id` | none |

## Kind details

- A learning path has no approve or reject. A line can be edited on the page, and Publish (company admin) publishes the whole path.
- **Fewer than 3 calls** on the subject: say the path will be thin and, on a yes, build it.
- **No deal of an outcome** the user picked: say so and leave that side out.
- Never write "Zime vs" unless Zime is the seller. The title is made by the script.
- The data file is `data.json`.

## The page

1. Save the `data` object of `artifact_get` to `data.json`, exactly as it came.
2. Run `build_path.py` (see `files.md`) on `data.json`, with `--rows N` from the status line "Draft ready with N rows" (see `flow.md`).
3. Publish `out.html` with the title the script printed, icon `book`. Republish to the artifact with that title when one exists (pass its current read value as `shared_live` when it is shared). Then save its link ("Save the page link" in `flow.md`).
4. Declare the capabilities after every publish:
   `{"db": {"rules": [{"path": "", "read": "view", "write": "admin"}, {"path": "progress", "read": "admin", "write": "admin"}, {"path": "progress/{self}", "read": "view", "write": "interact"}, {"path": "signoffs", "read": "view", "write": "admin"}]}, "user": {"scopes": ["profile"]}, "sample": {}, "downloads": true, "mcp": {"servers": [{"server": "Zime", "tools": ["artifact_get", "artifact_versions", "artifact_diff", "artifact_review", "artifact_restore", "artifact_publish", "artifact_new_data", "artifact_save"]}]}}`

Reply in three or four lines: deals by outcome, calls read, the `checks` to resolve before reps use it, the page link, the page buttons, and that the manager shares it from the Share menu and pastes each Zime role play link on the Practice tab.
