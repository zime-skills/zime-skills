# Page spec: playbook

Write ONE self-contained HTML page: inline css and js, no external file, font or library. Source: the `data` object of `artifact_get` (`kind` playbook, `for_build: true`). Embed it as it came. Every row, deal and quote stays: none dropped, shortened or reworded. Never paste page text into chat.

## Data fields read

Top level: `version` (`id`, `number`, `state`, `changedSincePublish`), `company`, `subject` (`name`, `type`, `id`), `range` (`from`, `to`), `builtAt`, `mode` (document or default), `summary`, `lean`. Optional: `document` (`name`, `id`), `filter` (`outcomes`, `stages`), `stage` (`name`, `label`, `brief` with `goal`, `joins`, `exit` as lists, `nextStep`), `stages` (stage names in pipeline order), `about` of `product` (`text`, `links`), `checks` (list of text), `asked` (list of text), `links` (`base`, `open_path`).

`deals`: `id`, `name`, `outcome` (won, lost, open), `url`, `stage`, `close`. `sections`: `key`, `tab`, `title`, `takeaways` (list of text, optional), `rows`.

Row: `id`, `title`, `text`, `source` (doc, calls, web), `check` (confirmed, missing, contradicted, unused; document mode only), `publicNote`, `stage`, `links` (`label`, `url`), `learning`, sides `won`, `lost`, `open`. A side: `deals`, `dealIds`, `say`, `text` of `rep`, `followed` of `rep` (`followed`, `partly`, `notFollowed`, optional `byState` with deal id lists), `quotes`, `quoteTotal`, `learning`. Quote: `text`, `speaker`, `role` (customer, rep), `dealId`, `date`, `sec`, `callUrl`, `call`, `stage`, `reply` (`text`, `speaker`, `sec`, `followed`). Learning line: `id`, `action` (add, change, remove, ask, do, dont), `text`, `side`, and after review `status` (pending, approved, rejected), `by`, `at`, `edited`, `original`. Review state is not in the data. Read it with `artifact_get` (`outline: true`) after load and when the tab shows again, redraw only what changed.

## Frame (same in all three pages)

- Colours: white page, ink 161714, body grey 4b5563, muted 6b7280, lines d1d5db, soft grey f9fafb, accent coral fe7f50, won green 1f6b3a, lost red b91c1c, teal 2f7a78, link blue 1d4ed8, amber b45309. Inter 14px. Hero heading Instrument Sans, regular, 30 to 46px. Content max 1280px, side padding 32px (18px narrow). Cards: 1px line, radius 10px.
- Dark band (161714, white text): Zime wordmark left; buttons right: Refresh, Version history, Export, Publish (Publish filled white, others outlined). Hero: small uppercase eyebrow with a coral square, title with a state pill (Published green, Draft, Building, Archived), a sub line joined by a middle dot. Then a sticky dark tab bar: 8px square marker per tab, open tab a white pill with a coral marker, a small count, tabs follow the link hash, count 0 hides a tab.
- The page asks Claude for the `mcp` capability (server Zime) and `downloads`. Each Zime call sends only the arguments named here, always with `kind`. Answers may be JSON text: parse it. On error say what failed and "Nothing was saved." (not connected: add Zime in Claude Settings, Connectors; signed out: reconnect; no right: ask the company admin; no answer: retry in a minute). Zime buttons stay disabled while connecting. Without Zime the page still reads.
- On open, a `lean` copy is replaced by `artifact_get` with `version_id` and `quotes: 10`, then redrawn. The page saves nothing on open.
- Deal tiles: Deals, Won, Lost (hide Won or Lost at zero). A number opens the evidence drawer (right side, 480px, Close, Escape closes): title, outcome chip, counts, a card per deal (name linking to `url`, owner, stage, close date) with call moments: quote, Buyer or Rep, "call at m:ss", link "Play this moment" opening `callUrl` 5 seconds before `sec` (no `sec`: "Play call"), the rep reply with a Followed, Partially followed or Not followed badge. Three moments per deal, then Show more. Filter box above 20 deals.
- Version history: `artifact_versions` (`subject`, `subject_type`, `stage`). Newest first: v-number, summary, state, by, date. View (`artifact_get` with `version_id`; banner "Showing version N", Back to current), Compare with the one before (`artifact_diff`, `version_id`, `against`: added, removed, changed with whole before and after text), Restore (confirm, `artifact_restore` with `version_id`, show the new version).
- Publish dialog "Publish this playbook to reps?": `artifact_publish` with `version_id` and no `confirm` returns `counts` (approved, pending, rejected), `appears_in`, `replaces_earlier`; show them. Button Publish vN sends `confirm: true`, then Published and an Open in Zime link (`open_in_zime`, else `open_path`). Company admin only.
- Export: full-screen preview with Back, Download, file type (Markdown, or PDF through browser print), section checkboxes, click a line to edit, a cross to remove. Cover, contents, sections; never deal names, quotes, call links, counts or review state. Save through `downloads`, else a plain download.

## This page

Header: eyebrow "Playbook · company". Title: subject name, the stage `label` when set, then "playbook". For types objection, pain, stage, industry, region the type follows the name ("Discovery stage playbook"). Sub line: "Deals from" dates, "Checked against" document name, "Built" date.

Tabs in order: Overview; one per section (label `tab` else `title`, row count); By stage (only when `stage` is absent and `stages` is not empty); Add to your playbook (document mode, rows whose `check` is not confirmed; count); Sources.

Overview: review bar, tiles. With `stage`: heading "The label stage in short", four boxes (Goal of this stage, Who joins from the buyer, What must be true to move on, Next step to ask for). Heading Summary: `summary`, an About box (`text` of `about` of `product`, links). With an Add tab: "n lines to add to your playbook" linking to it. Heading Top lines: 5 rows with most deals, one per title, numbered: title (link to its tab), first suggestion, section, "n deals" button.

Review bar: "x of N suggestions reviewed", progress bar, "Needs review (n)" toggle (banner "Showing only rows that need review." with Show all rows), Approve all n. Section headings repeat it. Not on Sources.

Section tab: heading, a grey "Key points" box (`takeaways` bullets), then a four column table: Add to your playbook (In your playbook when `source` doc), What customers say, How rep responded, What Zime suggests. Col 1: tag (New for calls rows when a document was checked; Public web), bold title, "Public pages say:" plus `publicNote`, `text` clamped to 4 lines with Show more, links. Each side present is one line across columns 2 to 4. Col 2: chip, "n deals" button (drawer), `say`, else the first customer quote cut to 160 characters. Col 3: `text` of `rep` in full, three bars Followed, Partially followed, Not followed with deal counts, tinted green, amber, red, each opening the drawer on that state. Col 4: side label (Learning from wins, losses, open deals) and suggestion cards. No side: N/A. A column empty in every row is dropped. Doc rows and other rows are two tables. A row that repeats an earlier one (same title, nothing new) is not drawn; one decision covers both.

Suggestion card: coral left border (teal for ask, do, dont; green approved; grey struck through rejected). Small caps label from `action`: Add to your playbook, Remove from your playbook, Ask reps to do this better, Ask reps to do this, Ask reps to avoid this. Buttons Approve, Reject, Edit (Undo once decided). `artifact_review`: `version_id`, `decisions` (each `id` with `decision` approve, reject or undo; or edit with `edited_text`, 2000 characters; at most 200 per call). Approve all: `all_pending` approve. Edited lines get an Edited tag. A decision on a published version shows "Changes since publish. Press Publish to update what reps see."

By stage: per name in `stages` a heading and a numbered list of rows with a quote from that stage (else row `stage`), one per title: title link, first suggestion, section name, side chips. Show 5, then more.

Sources: "Where each line comes from" (Deal stage, Your document or Structure, Your calls with dates, Deals used, Public web with read date), "Public pages linked", "Check before reps use this" (`checks`), "n questions sent to Ask Zime" (`asked`). Skip sentences naming a tool, field or file.

Refresh: `artifact_new_data` (`version_id`) lists new calls, changed and new deals, document changed, or "Nothing new". Then a line to copy for Claude chat (Copy update steps): "Refresh my title. Kind: playbook. Version id: id. Read only what is new since date, keep the row ids, update the same page."

Export: cover (subject, "Sales playbook", company, year), About, stage brief, sections. Calls rows only as approved suggestions; doc rows word for word; objections as a table Objection, Answer.

Publish with the page title. Declare `downloads` and the Zime tools artifact_get, artifact_versions, artifact_diff, artifact_review, artifact_restore, artifact_publish, artifact_new_data, after every publish.
