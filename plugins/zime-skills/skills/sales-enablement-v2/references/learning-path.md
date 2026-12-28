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
- Never write "Zime vs" unless Zime is the seller. The title comes from the server.
- **After the build.** Call `artifact_get` with `version_id` and `for_build: true`, and write the page as `page-spec-learning-path.md` says.

## The reply

Three or four lines: deals by outcome, calls read, the `checks` to resolve before reps use it, the artifact link, the page buttons, and that the manager shares it from the Share menu and pastes each Zime role play link on the Practice tab.
