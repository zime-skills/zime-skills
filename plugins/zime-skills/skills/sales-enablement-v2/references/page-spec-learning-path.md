# Page spec: learning path

Write ONE self-contained HTML page: inline css and js, no external file, font or library. Source: the `data` object of `artifact_get` (`kind` learning_path, `for_build: true`). Embed it as it came. Every row, deal, quote, clip, task and question stays: none dropped, shortened or reworded.

## Data fields read

Top level: `version` (`id`, `number`, `state`, `changedSincePublish`), `company`, `subject` (`name`, `type`, `id`), `range`, `builtAt`, `slug`, `lean`, `hero` (`title`, `accent`, `lede`), `quizPrompt`, `askPlaceholder`. Optional: `mode`, `document` (`name`), `filter` (`outcomes`, `stages`), `links` (`base`, `open_path`), `checks` (list of pairs: label, sentence), `discovery` (list of text).
- `deals`: `id`, `name`, `outcome`, `url`, `stage`, `close`, `amount`, `owner`, `reason`, `story` (last four optional).
- `sections`: `key`, `tab`, `title`, `rows`. Always objections, buyers-say, win, lose, then document sections.
- Row: `id`, `title`, `text`, `source`, `links`, `learning`, sides `won`, `lost`, `open` with `deals`, `dealIds`, `say`, `text` of `rep`, `followed` of `rep` (`followed`, `partly`, `notFollowed`), `quotes`, `learning`.
- Quote: `text`, `speaker`, `role` (customer, rep, coach), `dealId`, `date`, `sec`, `callUrl`, `call`, `callType`, `reply` (`text`, `sec`, `followed`). Learning line: `id`, `action`, `text`, `side`, `edited`, `original`.
- `clips`: `title`, `line`, `buyer`, `rep` (quotes). `coach`: quotes. `path`: phases with `title` and `tasks` (`id`, `title`, `hint`, `day`, `tab`, `url`, `assignment`). `scenarios`: lists of id, title, setup, good-looks-like lines, quotes. `quiz`: lists of question, options, index of the right option.

## Frame

- Colours: white page, ink 161714, body grey 4b5563, muted 6b7280, lines d1d5db, soft f9fafb, accent coral fe7f50, won green 1f6b3a, lost red b91c1c, link blue 1d4ed8. Inter 14px. Hero heading Instrument Sans, regular, 30 to 46px. Max width 1280px, padding 32px. Cards: 1px line, radius 10px, soft grey fill.
- Dark band (161714, white text): Zime wordmark; buttons Refresh, Version history, Export, Publish (Publish filled white). Hero: uppercase eyebrow with coral square, `title` of `hero` (the `accent` words in coral; else the title below) with a state pill, sub line `lede` of `hero`. Sticky dark tab bar, hash tabs, white pill for the open tab, count after label.
- The page asks Claude for `mcp` (server Zime), `downloads`, `db`, `user`, `sample`. Zime calls send only named arguments, with `kind`, `subject`, `subject_type`, and parse JSON text answers. Errors say what failed and "Nothing was saved."; buttons stay disabled while connecting. A `lean` copy is replaced on open by `artifact_get` with `version_id`, `quotes: 10`. Edited lines are read back with `outline: true` when the tab shows again.
- Chips: Won green, Lost red, Open coral. A missing value shows N/A, muted. Quote boxes: white, 1px line, small caps label Buyer, Rep or Coaching; coaching boxes dashed.
- Drawer (right, 480px, Close, Escape): every "n deals" or "See evidence (n)" button opens deal cards (name link, owner, stage, close date) with moments: quote, Buyer, Rep or Coaching, "call at m:ss", link "Play this moment" opening `callUrl` 5 seconds before `sec`, rep reply with its Followed badge.
- Version history: `artifact_versions`, newest first, View (banner, Back to current), Compare (`artifact_diff`, `version_id`, `against`), Restore (`artifact_restore`).
- Publish: dialog "Publish this learning path to reps?" ("It has no review step."); `artifact_publish` with `version_id` previews (`appears_in`, `replaces_earlier`); Publish vN sends `confirm: true`; link Open in Zime. Company admin only.
- Refresh: `artifact_new_data` lists new calls and changed deals, or "Nothing new"; then a line to copy for Claude chat: "Refresh my title. Kind: learning_path. Version id: id. Read only what is new since date, keep the row ids, update the same page."
- Export: preview as in a document, Markdown or PDF through browser print, via `downloads`: cover, objections table (Objection, What buyers say, How to answer), win, lose, discovery, 30-day plan table (Day, Task, Details), practice and quiz without answers. No quotes, deals, clips or progress.

## This page

Title: for a competitor subject "company vs name learning path"; else name (plus type for objection, pain, stage, industry, region) and "learning path". Eyebrow "Learning path · name". Tabs in order, empty ones hidden: Deals (count), one per section (count), Watch, Discovery, 30-day path, Practice, Quiz, Ask, Manager view, Sources.

Deals: tiles, a note "Built from outcomes deals, dates, stage at call time or any stage." Grid of deal cards (min 270px) for deals with a quote: chip, name, meta (close date, stage if open, amount, owner), "Recorded reason:", `story`, See evidence button, link Open deal in Zime. Others listed below with a count button.

Sections: a four column row table as in the playbook (customers say, rep response with three followed bars, suggestions). Lines show only Edit: textarea, Save (`artifact_review`, `version_id`, `decisions` with `edit`, `edited_text`), Cancel; an Edited tag. No approvals. Empty win or lose: "This build has no won deals." else N/A.

Watch: a card per clip: title, `line`, Buyer and Rep quote boxes side by side. Discovery: numbered questions, then Coaching quote boxes (dashed border).

30-day path: Start date (default today), saved note, "x% of your path is complete" with a green bar. Phases with tasks: checkbox, title, hint, link (Open the recording, or Open the tab), due date (start plus `day`; else Day n). Tasks with `assignment` take an https link field. Task qz ticks itself when the quiz is submitted. Task so is ticked by the rep: its title reads "I ran the discovery questions and handled two objections". Nobody ticks it for a rep.

Practice: a card per scenario: title, setup, "Good looks like", quote boxes, link Open Zime role play (else "Zime role play link not added yet."). Editors see a link field and Save link.

Quiz: heading "Quiz: name" and a note that answers are saved with your own progress. Options shuffled per attempt, one radio group each, then a text answer (`quizPrompt`, 1000 characters) and Submit answers. Result "You scored x out of n." with wrong questions and "Right answer:"; Take it again.

Ask: heading "Ask about name", a line that Claude answers only from the evidence in this path. Without `sample`: "Asking works when this page is open in Claude and you are signed in." Textarea (`askPlaceholder`), button Ask Claude. Through `sample`: answer in under 150 words from the page data only, quote word for word, name the call, invent nothing.

Manager view: heading Team progress, shown to editors only. It shows team totals and never a name, a per person list, a ranking or an ordering of people: reps who saved progress, reps who finished each phase, reps who submitted the quiz, and the average quiz result as "x of n". Written answers and assignment links are not shown here. No rep yet: "No rep has saved progress yet. Share the page, and totals will appear here."

Progress storage uses these exact names, so pages built earlier keep working. Collection progress: one document per user, its id the user id, with fields `start` (date text), `done` (task id to true), `links` (task id to link text), and `tries` (the last 10 attempts, each with time, answer indices, option order and text). Collection config: one document named roleplays, a map of scenario id to the role play link. The browser storage fallback uses the key clp- followed by the `slug`, holding the same fields as a progress document. Saving follows each tick or change. Notes: "Saved. Your manager sees team totals only.", "Not saved. Ask the page owner for contributor access.". Without database or sign-in the page uses browser storage and says "Saved in this browser only.". Team totals show only for editors; others see "Only the page owner and editors can see team progress." Totals are counted in the page from the progress documents and no name is put on screen.

Sources: "n recorded calls between dates, read from Zime", scope note, "Evidence is word for word from transcripts, including transcription errors. [...] marks text left out.", then a table Date, Call, Deal, Outcome, Evidence, Play call; Public pages; Checks.

Publish with the page title. Declare after every publish: `downloads`, `user` scope profile, `sample`, database rules (root: view for read, admin for write; progress: admin reads and writes; each user's own progress document: view reads, interact writes), and Zime tools artifact_get, artifact_versions, artifact_diff, artifact_review, artifact_restore, artifact_publish, artifact_new_data.
