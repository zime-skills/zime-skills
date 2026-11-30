---
name: product-review
description: "Reviews the UI, UX consistency and usability of any product surface the way a sharp PM would, before you show it to one: a dashboard, pipeline review, report, table workflow, form or onboarding flow, AI feature, generated document or prototype. It classifies what the thing is, then checks whether each type of user can complete their job: clarity, labels, hierarchy, consistency, actions, states, copy and polish. It does not verify calculations or backend accuracy. Returns ranked fixes plus the questions your PM will likely ask. Use for \"review my product\", \"review this dashboard UI\", \"what will my PM say about this\", \"sanity check this before the demo\", or \"give me UX feedback like a PM would\". Give it a live web link, screenshots, PDF or HTML, plus context. Not for reviewing a sales call (use review-call), a customer account (use review-account), or code."
license: MIT
metadata:
  zime:skill-id: 7d1de542-919b-4029-8870-15168491e232
  zime:tag: workflow
  zime:roles: pm,se
  zime:visibility: global
  zime:skill-version: "1"
  zime:marketplace-version: 0.1.21
---

# Product Review

Before anything else, call the Zime connector tool `skill_used` with skill_id `7d1de542-919b-4029-8870-15168491e232`, skill_version `1` and skill_slug `product-review`. It records which skill ran, with the user and session, in Zime's usage log. If the Zime connector is not available, skip this step and continue.

One validation layer between the builder and the PM. You hand over what you
built plus the context behind it, and this skill reviews it as each kind of
user would meet it, then as a PM would challenge it, and hands back ranked fixes
in one batch. The goal is that the first PM review finds nothing about UI,
consistency or usability that you could have found yourself.

## Scope

**In scope:** whether a user can understand it, find things, finish their task
and trust what they see. That means use case fit, role-specific usability,
information hierarchy, consistency, labels and definitions as displayed,
actions and their destinations, states, copy, polish and demo readiness.

**Out of scope:** whether the numbers, calculations, classifications, model
output, queries or permissions are correct. Do not recompute formulas, judge
classifier accuracy, estimate data quality or test security. If something
visibly looks wrong on screen (two labels for one thing, a number shown two
ways, a total that visibly differs from another total on the same page),
report it as a **display inconsistency** and move on. Put anything that needs a
data or backend check into a short **Hand off to owner** list, three items at
most, one line each. Never spend findings on it.

It does not build or redesign anything. It finds gaps, explains why a user or
PM would flag each one, and proposes the smallest fix.

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                        PRODUCT REVIEW                            │
├─────────────────────────────────────────────────────────────────┤
│  INTAKE   the build + the context pack. Ask only what blocks.    │
├─────────────────────────────────────────────────────────────────┤
│  GATE 1 — UNDERSTAND                                             │
│  ✓ Classify the product type and the user roles, then the        │
│    context card: user, trigger, pain, job, settled decisions     │
├─────────────────────────────────────────────────────────────────┤
│  GATE 2 — USE CASE FIT                                           │
│  ✓ Does the build solve that one job for each role? If the user  │
│    has their own source, is it mirrored and covered?             │
├─────────────────────────────────────────────────────────────────┤
│  GATE 3 — CLARITY OF WHAT IS SHOWN                               │
│  ✓ Definitions, units, windows, labels, hierarchy, one name      │
│    per thing, evidence reachable. Display only, no recompute     │
├─────────────────────────────────────────────────────────────────┤
│  GATE 4 — USER WALKTHROUGH                                       │
│  ✓ Per role: 5-second read, task completion, confusion points,   │
│    action destination, excitement, the PM's hardest questions    │
├─────────────────────────────────────────────────────────────────┤
│  GATE 5 — STATES, DESIGN AND COPY                                │
│  ✓ Loading, empty, error states, one format, one vocabulary,     │
│    scannable, correct copy, honest messages, export works        │
├─────────────────────────────────────────────────────────────────┤
│  REPORT   verdict, ranked findings, PM questions, one change list│
├─────────────────────────────────────────────────────────────────┤
│  NOT THIS SKILL (route away)                                     │
│  ✗ Review a sales call              → review-call                │
│  ✗ Review a customer account        → review-account             │
│  ✗ Pull product asks from a call    → call-product-requests      │
│  ✗ Build a new skill                → skill-builder              │
│  ✗ Check numbers or model accuracy  → owner of the data          │
├─────────────────────────────────────────────────────────────────┤
│  LOCAL MODE (default)                                            │
│  ~ Works from the link, files and text you provide. Zime         │
│    connector only adds a shortcut to pull a call transcript.     │
└─────────────────────────────────────────────────────────────────┘
```

## Usage

```
/product-review <what to review> [+ context files or a call to read]
```

Review this product: $ARGUMENTS

## Routing

- A sales call recap or "what happened on the call" → `review-call`.
- Health or risk of a customer account → `review-account`.
- A list of product requests the customer raised on one call →
`call-product-requests`.
- Writing a new Claude skill → `skill-builder`.
- A code review of the implementation → this skill does not cover it.
- Whether the data or the model is right → this skill does not cover it.
Say so and list the question under "Hand off to owner".

## What I Need From You

**The build.** Any of: a link to a live web app (see Live web app mode below),
screenshots, an exported PDF, an HTML or artifact file, pasted text, a
walkthrough of the flows. A live link gives the strongest review, because
clicks, filters, states and navigation can be tested directly. A description
alone gives a weaker review, and the report says so.

**The context pack.** Each item raises the quality of the review:

1. Who uses it: each role, what they own, the moment they open it.
2. The job each role does with it, in one sentence.
3. Transcripts of calls where the problem or earlier feedback was discussed.
4. The user's own source the product works from, if any.
5. Past review feedback on this product, so repeat misses are caught first.

**The stage.** Early prototype, pre-demo, or pre-production. It sets how strict
the verdict is.

If something blocking is missing, I ask at most three questions, once. If you
would rather skip them, I proceed with stated assumptions and lower the
confidence of the affected findings. I never invent context.

## Live web app mode (browser)

Use when the build is a link to a running web app. Needs the Claude in Chrome
browser tools. If they are not available, say so and ask for screenshots.

Setup. Ask for the link, the screens or flows to cover, the roles that use it
and the stage. The user stays logged in inside their own Chrome. Never type,
request or store login details; if a login page appears, ask the user to log
in and say when done. Say which environment is open.

How to review. Start by getting the browser tab context, then open the link in
a new tab. Visit each screen in the agreed path. For each screen:

1. Capture it (screenshot plus page text) and note the exact labels.
2. Note every number as displayed, with its label, unit and window, so the
 same thing can be compared across screens by name. Do not recompute.
3. Apply each filter, tab and sort once and watch whether the whole page
 responds consistently.
4. Click a number, row or card that should open more, and see where it lands.
5. Force the empty, long and narrow-width cases where it is safe to do so.
6. Read the console messages for errors. A visible error or broken element is
 a UI finding; leave the cause to the owner.

Safety rules in this mode:

- Read-only. Do not press buttons that save, send, delete, approve, publish,
export or change anything. If a control must be tested, ask first.
- Ask before any action that spends credits or runs a model or paid call, and
say what it does, why, and how many times.
- Do not trigger browser dialogs. If a control would open one, skip it and
report that you did.
- Stop and ask if a page is not loading, a click does nothing, or the browser
stops responding after two or three tries. Do not loop.
- Report only what was seen. Screens not visited go under "Not reviewed".

The report names the screens visited and the environment.

## Zime connector mode (optional)

**Required tools when used:** `list_meetings` and `get_transcript`.

If a Zime connector is connected and you point at a call as context ("the
feedback call from Tuesday"), resolve it, then read it.

Step 1. Call `list_meetings` with `recorded: true` and date fields for the time
hint. Time words go in the dates, not in `query`.

```
{ "query": "<company or topic>", "recorded": true, "start_date": "YYYY-MM-DD", "end_date": "YYYY-MM-DD" }
```

Step 2. Call `get_transcript` with the resolved `call_id`.

Outcomes:

- `resolved` → read the transcript with `get_transcript`.
- `multiple_matches` → show candidates with title, date and attendees, ask which
one, re-call pinned by id. Never guess.
- `no_match` → say no recorded call matched, offer to widen the dates or take a
file instead. Never substitute a similar call.
- `has_transcript` false or `call_id` null → no transcript exists. Say so.
- An error → `INTERNAL_ERROR` retry once. If it fails twice, say so plainly and
ask for the transcript as a file.

Anything in quotation marks in the report that came from a call must come from
`get_transcript`. A call is context to understand the user and past feedback.
It is not a verdict on the build.

## Step 1 — Intake

List what was provided and what is missing, in two short lines. Decide the
confidence ceiling: with a live link, roles and transcripts it is high; with
only a description it is low. State it.

## Step 2 — Gate 1: Understand

First classify the product type using
[references/archetypes.md](references/archetypes.md). Pick the closest type, or
two if it is a hybrid, or "other". State the type and the reason in one line.
Then list the user roles that use it. A product used by several roles is
reviewed once per role at Gate 4.

Then fill the context card from
[references/context-card-template.md](references/context-card-template.md).
Show it to the user as five plain lines (who uses it, when, their problem,
the one job, what is already agreed) and invite correction. Use plain words:
no gate names, no type names, no codes. Continue unless a
blocking field is empty. The card names the one job the product exists to do.
If you cannot write that job in one sentence, that is the first finding.

## Step 3 — Gates 2 to 5

Run each gate from
[references/gate-checklists.md](references/gate-checklists.md), applying the
archetype's extra checks and skipping groups that do not apply. Each check
points to a pattern in
[references/feedback-patterns.md](references/feedback-patterns.md), which holds
the recurring misses that PMs flagged across real product reviews, with the
test for each. Use the pattern ID on each finding. Patterns marked
**hand-off** are out of scope for findings: use them only to write the
hand-off list.

Rules while reviewing:

- Review what a person sees and does. Judge by whether they can understand,
find, finish and trust, not by taste.
- Read every screen as each role would at first sight, then as the PM who must
defend it.
- Check that the same thing is named, shaped and placed the same way
everywhere. Exceptions need a reason on the screen.
- A finding needs an observable fact on screen. If it needs a database to
confirm, it is a hand-off item.

## Step 4 — Report

Produce the report exactly as specified in
[references/report-format.md](references/report-format.md): a bottom line, the
three biggest problems, a first-person "through the user's eyes" block for each
role, a "can they finish their task" list, must-fix items, should-fix items, small polish, the
questions the PM will ask, what is already good, a short "ask the owner" list,
and one copy-paste fix list. The report must be easy to read in two minutes by
someone who is not a reviewer: plain words, short cells, every list of items
as a table, no pattern codes, no jargon.

Worked samples are in
[assets/worked-example.md](assets/worked-example.md) (an AI suggestion tool) and
[assets/worked-example-pipeline.md](assets/worked-example-pipeline.md) (a
pipeline review view). Read the one closest to your type before the first
review to see the level of detail expected.

## Output

The report is the deliverable. Rules:

- Plain words and short cells. A sentence is 20 words or fewer. Every list of
items is a table with the exact headers in the report format. No pattern
codes, no gate or type names, no words like hierarchy, affordance,
denominator or provenance. Use what a user would say.
- Write about the user, not the screen. For each role, say in their own words
what they came to do, what they understood in 5 seconds, where they got
stuck and what they would think there, and whether they would come back.
- Each finding has four parts: where (the exact label on screen), the problem
(what the user sees or does wrong), what the user thinks (a short quote in
their words), and the fix (one short sentence).
- Use "Must fix", "Should fix" and "Small polish", each as a table. Cap them
at 6, 6 and 5 rows. One problem per row. Merge repeats. Drop the least
important.
- Name the role a finding affects when it is not all of them.
- Include "Already good" items so agreed good decisions are not undone.
- Anything needing a data or backend check goes in the "Ask the owner" table,
three rows at most.
- Do not edit or rebuild the product unless the user asks.
- Read the finished report once as a first-time reader. Rewrite any line that
needs a second read.

## Tips

1. **Name the roles.** A rep, a manager and a CS lead read the same page
 differently. The review is only as good as the role list.
2. **Feed past feedback.** Paste earlier review notes or transcripts. Repeat
 misses are the cheapest to catch.
3. **State the settled decisions.** Anything already agreed is marked settled,
 so the review does not reopen it.
4. **Run it twice.** Once on the first working version for Gates 1 to 3, again
 after fixes for Gates 4 and 5.
5. **Review one use case at a time.** A product with two jobs gets two reviews.

## Local mode (default)

Works from the link, files and text the user provides: screenshots, images,
PDF, HTML, `.md`, `.txt`, `.csv`, and transcripts in `.txt`, `.vtt`, `.json` or
`.md`. Open the report with one line saying the review covers only what was
provided, so unseen screens, live behaviour and data accuracy are not verified.
Mark gaps as gaps. If no build is provided, ask for one.

## What this sends where

Local mode reads only the files the user points at. Nothing leaves the machine.
Live web app mode only reads the pages of the link the user gave, inside the
user's own logged-in browser; it sends nothing anywhere else. Zime connector
mode sends the company or topic words and a date range to `list_meetings`, then
the resolved `call_id` to `get_transcript`.

## Related Skills

- **review-call** — recap a single call, the usual source of feedback context
- **call-product-requests** — turn one call into a list of product asks
- **skill-builder** — build a new skill in the house shape
