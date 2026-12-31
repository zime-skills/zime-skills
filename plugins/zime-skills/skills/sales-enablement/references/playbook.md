# Playbook

How we sell a product, or how we handle a subject: who buys, pains, value points, discovery questions, objections and answers, proof, competitors, pricing talk and sales process. Each line shows what customers said on won and lost deals, how reps responded, and what to learn.

This is not Zime's Playbooks page, which holds stage checklists that Zime scores calls against. A request about one competitor is a battle card or a learning path, not a playbook.

## Tools

Every call sends `kind: "playbook"`. A playbook is named by `subject`, never by `subject_id`.

| Tool | Required | Optional |
|---|---|---|
| `artifact_subjects` | `kind` | `subject_type`, `query` |
| `artifact_build` | `kind`, `subject`, `start_date`, `end_date` | `subject_type`, `outcomes`, `stages`, `stage` (label of a one-stage playbook), `mode`, `document_id`, `card_text`, `card_file_name`, `confirm` |
| `artifact_status` | `kind`, `version_id` | `wait` |
| `artifact_get` | `kind`, and `version_id` or `subject` | `subject_type`, `stage`, `outline`, `quotes` (0 to 10), `for_build` |
| `artifact_new_data` | `kind`, `version_id` | none |

## Kind details

- **Always send `subject_type`** on `artifact_build`, also `product`: left out, any name is read as a product.
- **Several products** mean one playbook per product, with one yes for all, after showing the total cost.
- **One stage of a product:** send that one name in `stages`. Do not send `stage`: the server names the page.
- **Fewer than 3 deals or calls** in the choice: say the playbook will be thin and ask whether to go on.
- **Credits.** Show `selection.deals`, `selection.calls` and "up to N credits". A build or a check takes up to 20 minutes: say so with the cost.
- The data file is `playbook.json`.

## The page

1. Save the `data` object of `artifact_get` to `playbook.json`, exactly as it came. When the tool result was saved to a file, copy it with code.
2. Run `build_playbook.py` (see `files.md`) on `playbook.json`, with `--rows N` from the status line "Draft ready with N rows" (see `flow.md`). Change nothing in the data.
3. Publish `out.html` with title "<subject> playbook" (the script prints it), icon `book`. Republish to the artifact with that exact title when one exists. Then save its link ("Save the page link" in `flow.md`).
4. Declare the capabilities after every publish:
   `{"downloads": true, "mcp": {"servers": [{"server": "Zime", "tools": ["artifact_save", "artifact_get", "artifact_versions", "artifact_diff", "artifact_review", "artifact_restore", "artifact_publish", "artifact_new_data"]}]}}`

Reply in five lines at most: lines and sections built, deals by outcome and dates, the "Transcripts read" line of `checks`, credits used, empty sections, and that the page has Refresh, Version history, Export and Publish. For a document check add how many lines came from the document, from calls and from public pages, and the one or two items to check first. Do not paste the playbook into the chat.
