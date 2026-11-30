# Feedback pattern library

Distilled from a dozen real product review sessions on one data-heavy
product that took four weeks and many iterations to become consumable, where
most of the time went on feedback that a self-review would have caught. Each
pattern is a recurring miss. Examples are anonymised and generic.

Format: **ID. Name.** What the reviewer said or did. *Test:* how to check.
*Fix:* the smallest correction.

**Scope.** This skill reviews UI, UX consistency and usability: what a person
sees and does. Patterns tagged **\[hand-off\]** need a data, model or backend
check. Do not raise them as findings; at most list them as a one-line
question under "Hand off to owner". Patterns about how a number is *displayed*
(label, definition, window, denominator wording, consistency across screens)
stay in scope.

**Applicability.** Not every group fits every product. archetypes.md holds the
table of which groups run for which product type. Short version: CTX, ACT, STA,
UXC, CPY, DEM and DAT apply to everything; SRC applies only when the user
brings their own source; VAL-1 to 5 and 8 apply to tools that suggest or
compare; MET applies to anything with numbers or charts; PIP, FLW and GEN
apply to their own types. Examples below come from one document-redline
product; the test and fix in each pattern are written to carry over to any
product.

Severity hint in brackets: P0 blocks showing, P1 the PM will ask, P2 polish.

---

## CTX — Context and purpose

**CTX-1. Built from the builder's head.** Reviewer: stop building from your
own mind, think how the user needs it. \[P1\]
*Test:* can you name the user, trigger, pain and the next action from the
build alone? *Fix:* write the job sentence; cut or demote anything that does
not serve it.

**CTX-2. More than one job.** The goal was one use case: "here is my
document, tell me what to update, backed by data". Extra sections pulled in
other jobs. \[P1\]
*Test:* does every screen serve the job sentence? *Fix:* cut or move to a
later release.

**CTX-3. Scope not stated.** The build covered one competitor and one
customer; the reviewer asked for a toggle and wanted the limit said out loud.
\[P1\]
*Test:* what is excluded today, and does the screen say so? *Fix:* state the
scope on screen or in the note: "built for X to review structure and output
quality; selector comes with production".

**CTX-4. Entry modes scattered.** Start from current, upload a new one, or
start from default should sit together; default shows a fixed core set of
sections, extra sections appear when a source is provided. \[P1\]
*Test:* can the user see all ways to start in one place? *Fix:* one entry
control with the three modes.

**CTX-5. Cost not stated.** Running consumes credits that vary by size; show
the range before the run. Label wording must be accurate ("used", not
"user"). \[P1\]
*Test:* does the user see cost before they commit? *Fix:* range and unit on
the run button.

**CTX-6. Source material not identified.** The product searched documents
with no tag saying which is the right one and which entity it belongs to.
\[P1\]
*Test:* how does the product know which source applies? Which wins when
several exist? *Fix:* tag documents to entities; one canonical per entity.

---

## SRC — Source fidelity (redline, do not rebuild)

**SRC-1. Not anchored on the user's document.** The product is a redline of
the user's own material, not a new document. Use their structure, headings and
order; do not be creative. \[P0\]
*Test:* put the source and the build side by side; can the owner find each of
their sections in the same order? *Fix:* adopt the source template.

**SRC-2. Their words changed.** "What you have" must be word for word. The
owner is proud of their wording and holds knowledge in it; rewording makes
them reject the product and blame the data. Target: if every suggestion is
rejected, their document is reproduced exactly. \[P0\]
*Test:* diff the "what you have" text against the source. *Fix:* copy
verbatim; put the suggestion beside it, not over it.

**SRC-3. No coverage map.** Every page or section of the source should map to
a screen, or be explicitly discarded with a reason. Unmapped pages mean
missing content; extra screens mean invented content. \[P1\]
*Test:* build the map. *Fix:* add missing, justify or drop extras.

**SRC-4. Summarising the owner's content.** Summaries of the owner's own text
trigger "you changed our wording". Summaries are fine for evidence volume
(many deals), not for the owner's statements. \[P1\]
*Test:* is anything the owner wrote paraphrased? *Fix:* quote it.

**SRC-5. Their list not shown exactly.** The owner lists N items (for example
six objections). Show those N first, exactly, and put newly found ones in a
separate group labelled as not in their document. The newly found group is
the "aha" moment, and the clean separation protects trust. \[P0\]
*Test:* count and match. *Fix:* two groups: yours exactly, found by us.

**SRC-6. Wrong heading for the content.** Feature comparison placed under
messaging analysis; call-derived and document-derived rows under separate
headings when the owner's document has one heading for both. One section, one
table. \[P1\]
*Test:* does each block sit under the owner's heading for that topic? Are
call-derived and doc-derived rows of the same topic in one table? *Fix:* merge
or move.

**SRC-7. Provenance unclear.** Reader cannot tell whether a block comes from
their document, from calls, from public sources, or from AI inference; labels
read amateur ("from your doc"). Also: is the overview from their document or
did we work it out? \[P1\]
*Test:* can you tell the origin of every block at a glance? *Fix:* consistent
professional labels: "In your battle card", "From your calls", "Public
sources". Put overview-type blocks where their origin is obvious.

**SRC-8. Unapproved content leaks to output.** The exported file should hold
only approved changes, in the owner's format, for the final audience. \[P0\]
*Test:* approve nothing, export; approve one, export. *Fix:* export approved
changes only.

---

## VAL — Value added

**VAL-1. Suggestion repeats the source.** If the owner's document already says
it, a suggestion to add it is noise: "why would they add a line they already
have". "No change needed" is a valid, good outcome. \[P1\]
*Test:* compare each suggestion to the source text. *Fix:* drop or mark "no
change".

**VAL-2. Mirror rows.** Two rows say the same thing inverted ("competitor is
hard to manage" and "we are simpler"). \[P2\]
*Test:* read pairs. *Fix:* merge into one row.

**VAL-3. Thin evidence, generic advice.** A suggestion built on two calls, or
advice any base model would give. Say "not enough evidence" instead. \[P1\]
*Test:* evidence count per suggestion; would a plain prompt give the same?
*Fix:* threshold, or deepen with specifics.

**VAL-4. Two-case logic missing.** If a message or play was used and did not
work, the content is the problem. If it was not used, the behaviour is the
problem. The product must separate these. \[P0\]
*Test:* for each play, are "used and failed" and "not used" distinguishable?
*Fix:* show used count, outcome of used, outcome of not used.

**VAL-5. Adoption and outcome absent.** Show how many times a play ran and the
result when it ran versus when it did not. "Ran in 24, won 5; not run in 12,
won 0" is far more useful than a quote. \[P1\]
*Test:* are counts and outcomes present? *Fix:* add them.

**VAL-6. Filtered data presented as whole.** Data already filtered (for
example only closed deals, or only winners) shifts every ratio; say so. \[P1\]
*Test:* what is excluded by construction? *Fix:* state the filter next to the
numbers.

**VAL-7. Comparing unlike things.** Analytical data (ratings) against
anecdote (quotes). Keep each as is and show freshness; go deeper only with
real analysis. \[P2\]
*Test:* are different kinds of evidence compared? *Fix:* separate them.

**VAL-8. Same play at the losing spots.** Where the user is losing, repeating
their existing play adds nothing; the suggestion must be a different play.
Where they win and follow it, "no change" is right. \[P1\]
*Test:* for each loss, is the suggestion new? *Fix:* propose a different play
or state there is not enough evidence.

**VAL-9. Inside-out bias.** After long immersion everything seems clear; the
user may need something else. \[P2\]
*Test:* re-read the next morning, or as someone seeing it for the first time.
*Fix:* ask the Gate 4 questions again with fresh eyes.

**VAL-10. Absence not reported.** A differentiator or message that never
appears in any call is a finding the owner needs ("you carry this, nobody
discusses it"). \[P1\]
*Test:* are zero-mention items shown as findings, not hidden? *Fix:* show them.

**VAL-11. Freshness missing.** Externally sourced tables (analyst reports,
ratings) need "last refreshed", an automatic refresh, and a manual option to
supply a newer source. The refresh button says where it looks ("check latest
report on web"). \[P2\]
*Test:* does each external block show its date and refresh path? *Fix:* add.

---

## DAT — Data trust

**DAT-1. Ambiguous denominator.** "5 of 43" read as "43 raised, lost 5" when
it meant "43 total lost, 5 raised". Show total, raised, and outcome split:
"raised in 8: lost 5, won 3". \[P0\]
*Test:* can a reader state what the number counts? *Fix:* label with unit and
split.

**DAT-2. Same thing shown two ways. (display only)** Won plus lost does not equal raised; the
same total differs between tabs; three lost items yet two shown as lost. \[P0\]
*Test:* compare the printed figures across the screens a user moves between.
*Fix:* use one window and one label, or explain the difference on screen. If
the cause needs a query check, hand off.

**DAT-3. Visibly impossible numbers. (display only)** "9 of 7", bars that duplicate a visible
count, percentages above 100. \[P0\]
*Test:* scan every ratio. *Fix:* fix the query or remove the element.

**DAT-4. Contradictory columns or levels. (display only)** Customer raised it but the rep
response is empty, or the reverse; "not answered 5 times" next to "followed 4
times"; mixing deal-level and call-level units; a rule for classifying a deal
across many calls never stated. Either both sides are empty or both filled.
Confusing metrics that cannot be explained should be removed. \[P0\]
*Test:* check each pair and the unit. *Fix:* align, explain the rule, or cut.

**DAT-5. Suspicious zeros. \[hand-off\]** A product on 26 deals with zero mentions points to
the data, not the market. Causes: naming variants (hyphen, spacing), exact
rather than fuzzy search, aliases, transcript mis-hearing of names. \[P0\]
*Test:* large base, tiny count: search variants by hand. *Fix:* alias map,
fuzzy match, or state the limit.

**DAT-6. Row halves do not match. (display only)** A strength in one cell and an unrelated
objection in the cell beside it. \[P0\]
*Test:* read each row left to right. *Fix:* tighten the mapping prompt or
rule; remove rows that cannot be mapped.

**DAT-7. Generated-content tells. \[hand-off\]** "Keep as is" on a few rows and "change your
document" on all the rest even where nothing matched; headings copied from the
source; claims absent from the source. The model fills structure rather than
reporting fit. \[P0\]
*Test:* sample five rows against the source. *Fix:* require evidence per row;
allow "no match".

**DAT-8. Filters.** Do the left-hand filters apply everywhere and persist?
Missing the obvious cut for this user (deal type, new logo)? Filters grouped in
one place ("more filters")? \[P1\]
*Test:* apply each filter and watch every section. *Fix:* wire through, group.

**DAT-9. Excerpts do not support the claim.** The quote shown does not
correlate with the suggestion beside it; some rows have excerpts and some do
not; an excerpt that is one fragment of a long exchange. \[P1\]
*Test:* read quote then claim. *Fix:* remove the excerpt and link to the
call, or make rows consistent.

**DAT-10. Numbers not drillable.** Counts should open the deals or calls
behind them, landing on the right place (a timestamp, a side panel), not an
unrelated page. \[P1\]
*Test:* click every number. *Fix:* link to evidence; open in a side panel.

**DAT-11. Quality claimed without a domain check. \[hand-off\]** The builder cannot judge
the quality of generated content in the owner's domain. Say what was tuned,
that structure and logic were checked, and that quality needs the domain
owner's read. \[P1\]
*Test:* does the review package say what was and was not verified? *Fix:* add
a short honest note to the demo.

---

## UXC — Structure and consistency

**UXC-1. Mixed formats.** One section shows two columns, another three or
four. "Do not attach an elephant's tail and a giraffe's neck." Pick one
format. \[P0\]
*Test:* list columns per section. *Fix:* one set of columns everywhere, with
reasons for any exception.

**UXC-2. Column logic.** A reliable set: what you have in your source | what
is happening in practice | what to change. The change has few real forms, for
example change the source, or push the people doing the work. \[P1\]
*Test:* does each column answer a distinct question? *Fix:* align to the set.

**UXC-3. Action vocabulary.** Approve, reject, edit, add, update used
interchangeably across sections. Choose one or two verbs and use them
everywhere. \[P1\]
*Test:* collect every button label. *Fix:* unify.

**UXC-4. Too many controls.** Per-row approve, reject and edit repeated dozens
of times is irritating. One or two actions, bulk or sticky, plus an edit that
opens the whole block. \[P1\]
*Test:* count controls on a full screen. *Fix:* cut to the minimum.

**UXC-5. Chunking and navigation.** An endless scroll loses the reader;
separate tabs or anchored sections read better, and flipping the structure
back and forth without cause is its own problem. When two layouts are
compared, keep the one where the reader always knows where they are. \[P1\]
*Test:* scroll without a map; can you say where you are? *Fix:* tabs or sticky
section nav.

**UXC-6. Missed affordances.** Edit available only at the end of a long block;
sticky headers absent; no collapse. \[P1\]
*Test:* can the user find the action from anywhere in the block? *Fix:* sticky
action, collapsible sections, toggles for what to show.

**UXC-7. Order.** Overview placed abruptly before the data it summarises;
quotes above ratings; audience-ready summary mixed with internal analysis.
Lead with what the owner cares about most (does the message land, do the
objections land). \[P1\]
*Test:* does the order follow the reader's priority? *Fix:* reorder.

**UXC-8. False affordance.** "Add a new row" looks like a button that adds
one; it is a label. Anything that looks clickable and is not, or the reverse.
Clicking a number navigates away when a side panel was expected. \[P1\]
*Test:* hover and click everything. *Fix:* style it as what it is.

**UXC-9. Empty states.** Greyed or empty columns shown anyway; empty cells with
no explanation. Better: hide, or write "No calls in the last six months".
\[P2\]
*Test:* find empties. *Fix:* hide or explain.

**UXC-10. Built for five, used for fifty.** Line-by-line detail for a handful
of deals does not survive scale. Summarise the evidence and offer "view deals"
that opens the underlying calls. \[P1\]
*Test:* imagine 10 times the data. *Fix:* summary plus drill-down.

**UXC-11. Plain navigation labels.** Tab and sidebar names in plain terms
("objections where we lost it"); filters in one place. \[P2\]
*Test:* would a new user predict what each tab holds? *Fix:* rename.

**UXC-12. Prose where a table belongs.** Comparisons and sets read better as
tables. \[P2\]
*Test:* are parallel items written as paragraphs? *Fix:* table.

**UXC-13. Approval with no destination.** The user approves a suggestion and
nothing says where it goes. Reviewers asked "what happens when I approve
this?" repeatedly. Messages about unsaved or removed changes must be accurate.
\[P0\]
*Test:* trace each action to a visible consequence. *Fix:* show destination;
fix the message.

**UXC-14. Export mismatch.** Export prints the product's own format, includes
internal analysis, or does not work at all. It should match the user's format
and contain only approved, audience-ready content. \[P0\]
*Test:* export before the demo. *Fix:* approved only; their format.

---

## ACT — Action

**ACT-1. Insight with no action.** Every insight must end in one of the real
actions. If not, it is padding. \[P1\]
*Test:* for each insight name the action. *Fix:* attach it or cut it.

**ACT-2. Insight and action split apart.** Analysis in one block, suggestions
in another, saying nearly the same thing; the user must reconcile them. Merge
into one block with the action. \[P1\]
*Test:* are two blocks about one thing? *Fix:* merge.

**ACT-3. Win and loss treated alike.** Learning from wins: add what worked to
the source. Learning from losses: fix positioning and push behaviour. Label the
sections that way. \[P1\]
*Test:* does the label state the action type? *Fix:* rename and regroup.

**ACT-4. Downstream claims.** What approval enables downstream (for example
feeding other product features) must be stated truthfully: built versus under
exploration. \[P1\]
*Test:* does any claim exceed what exists? *Fix:* reword.

---

## CPY — Copy and polish

**CPY-1. Proper nouns.** Competitor and product names misspelled because
transcripts mis-hear them. Check the normalised transcript or name map. \[P1\]

**CPY-2. Phrase inconsistency.** The same instruction worded two ways across
the product ("rep to say" and "train reps to say"). Replace everywhere. \[P2\]

**CPY-3. Headings.** Too long, jargon, or ownership unclear. Label whose
strength or weakness is shown (the competitor's, not ours). \[P1\]

**CPY-4. Misleading messages.** A message says content was removed when
nothing of the user's was removed. \[P1\]

**CPY-5. Wrong labels.** A counter says "user" for "used". \[P2\]

**CPY-6. Vague buttons.** "Check new reports" should say where it checks:
"Check latest report on web". \[P2\]

---

## DEM — Demo and stakeholder readiness

**DEM-1. Weak lead example.** Show the strongest cases and sort the rest.
Mixed-quality rows early undermine the whole. \[P1\]

**DEM-2. Overclaiming quality.** If quality is unverified, say what was
tuned and what was not. \[P1\]

**DEM-3. Hard questions unprepared.** Draft the five hardest questions and
the answers before the demo. \[P1\]

**DEM-4. Do not show what is not ready.** If a section is unfinished, hide it
or label it as in progress. \[P1\]

**DEM-5. Pre-flight.** Login works, export works, links open, the right
environment is loaded. \[P0\]

**DEM-6. Dogfood.** Run it on your own data first and read the output. \[P2\]

**DEM-7. Generalisation.** Does the same flow work for a second source type
with only the prompt changed? Test it before claiming it. \[P2\]

---

## UXC additions (any product)

**UXC-15. Responsive and accessible basics.** Contrast, keyboard path, text
size, narrow-width layout, colour as the only signal. \[P2\]
*Test:* resize, tab through, view in greyscale. *Fix:* add labels or icons, fix
contrast.

**UXC-16. Slow or silent.** Long operations with no progress, no estimate, no
way to cancel; actions with no confirmation of success. \[P1\]
*Test:* trigger the slowest action. *Fix:* progress, estimate, success
message.

---

## STA — States and edges (any product)

**STA-1. Missing states.** Loading, empty, error, partial data and no-access
states absent or unreadable; blank where data is missing instead of "not
available". \[P1\]
*Test:* force each state. *Fix:* write each one.

**STA-2. Extremes.** Zero items, one item, thousands, very long text, huge
numbers, long names. \[P2\]
*Test:* feed extremes. *Fix:* truncate with reveal, paginate, abbreviate.

**STA-3. Roles and tenancy. \[hand-off\]** Who sees what is unstated; a lower role could see
a higher role's data; one customer could see another's. \[P0\]
*Test:* view as each role and tenant. *Fix:* scope the query and the UI.

**STA-4. Freshness and time.** No "as of" time, mixed time zones, stale data
shown as live. \[P1\]
*Test:* find the data's age on screen. *Fix:* as-of stamp and zone.

---

## MET — Metrics and charts (anything with numbers)

**MET-1. Definition hidden.** The reader cannot tell what a metric counts, its
formula or unit. \[P0\]
*Test:* can a new reader define each metric from the screen? *Fix:* label,
tooltip or info line with definition and unit.

**MET-2. No range or baseline.** No time range, or no comparison (last period,
target, benchmark), so the number cannot be judged. Partial current periods
compared with full past ones mislead. \[P0\]
*Test:* is each number "versus what"? *Fix:* range and baseline on the
number; mark partial periods.

**MET-3. No so-what.** KPI or chart with no reading: good or bad, above or
below target, what changed, what to do. \[P1\]
*Test:* cover the title; does the visual alone say something? *Fix:* threshold
colour, delta, one-line takeaway.

**MET-4. Chart does not fit the question.** Wrong chart type, truncated axis,
dual axes, too many series, colours without meaning, pie with many slices. \[P1\]
*Test:* state the question the chart answers, then check the form. *Fix:*
switch type, start axes at zero for bars, reduce series.

**MET-5. Defaults hide what matters.** Default sort or window puts routine
items first and the risky, large or stale ones below the fold. \[P1\]
*Test:* what is the first row or bar? *Fix:* sort by importance, state the
sort.

**MET-6. Drill-down gaps.** Covered by DAT-8 and DAT-10: filters and clickable
evidence. \[P1\]

**MET-7. Aggregation traps. \[hand-off\]** Averages hiding spread (show median or
distribution), rollups double counting, mixed currencies, time zone shifts,
rounding that breaks totals. \[P0\]
*Test:* sum the parts by hand; check the average against the range. *Fix:*
correct aggregation, state rounding.

**MET-8. Small n.** Ratios or averages built on very few items shown with the
same confidence as large ones. \[P1\]
*Test:* what is n behind each figure? *Fix:* show n; mute or caveat low n.

---

## PIP — Pipeline and list workflows

**PIP-1. Stage definitions unclear.** Stages or statuses lack definitions or do
not match how the owner's team uses them. \[P1\]
*Test:* can a new user say what each stage means? *Fix:* definitions visible;
align names with the owner's process.

**PIP-2. No "what changed".** A review view shows state but not movement since
the last review: new, moved, slipped, stalled. Staleness (days since activity)
missing. \[P0 for review views\]
*Test:* can I see what changed since last time? *Fix:* delta view or badges;
last-activity age.

**PIP-3. Attention not surfaced.** Rows that need action are mixed with
healthy ones; no reason shown. \[P1\]
*Test:* in five seconds, which three rows need me? *Fix:* attention group on
top, with the reason.

**PIP-4. No next step.** Rows with no owner, next step or date; no way to
assign or log. \[P1\]
*Test:* can I act from the row? *Fix:* inline next step, owner, due date.

**PIP-5. One view for all roles.** Reps, managers and executives need different
cuts; saved views and grouping absent. \[P1\]
*Test:* which role is this for? Can others get theirs? *Fix:* role views,
saved filters, group by.

**PIP-6. Totals disagree on screen.** Header total, table footer and KPI strip
show different figures for the same labelled thing, with no explanation. \[P0\]
*Test:* compare the printed totals. *Fix:* one definition, or a note such as
"excludes deals with no amount". Comparison with the system of record goes to
the hand-off list.

**PIP-7. Flags without evidence.** A risk or health flag with no stated reason
or link to the underlying activity. \[P1\]
*Test:* click a flag. *Fix:* reason in words plus a link to evidence.

---

## FLW — Flows, forms, onboarding

**FLW-1. Long primary path.** More steps than the job needs; no progress shown.
\[P1\]
*Test:* count steps to first success. *Fix:* cut steps, add progress.

**FLW-2. Defaults and required fields.** Nothing pre-filled that could be;
required versus optional unclear. \[P2\]
*Test:* what can be inferred? *Fix:* prefill, mark required.

**FLW-3. Validation and errors.** Errors appear late or say what failed, not
how to fix it. \[P1\]
*Test:* submit bad input. *Fix:* inline validation, fix-oriented text.

**FLW-4. Not reversible.** Destructive actions without confirmation, no undo,
state lost on refresh. \[P0\]
*Test:* delete, go back, refresh. *Fix:* confirm, undo, save draft.

**FLW-5. Dead end.** Success with no confirmation and no next step. \[P1\]
*Test:* finish the flow. *Fix:* confirm and link onward.

**FLW-6. Slow to first value.** User must do much before seeing any benefit.
\[P1\]
*Test:* time to first useful result. *Fix:* sample data, skip setup, reorder.

---

## GEN — Generated output

**GEN-1. Wrong audience.** Internal analysis in something meant for a
customer, or the reverse. \[P0\]
*Test:* who reads this next? *Fix:* separate audience versions.

**GEN-2. Ungrounded claims.** Statements that trace to no source, or fill gaps
with plausible text. \[P0\]
*Test:* trace five claims. *Fix:* cite or remove; allow "not stated".

**GEN-3. No control.** Cannot edit, regenerate or set length before sending.
\[P1\]
*Test:* try to change one sentence. *Fix:* edit and regenerate actions.

**GEN-4. Format drift.** Fonts, spacing or tone vary between sections of the
same output. \[P2\]
*Test:* compare sections. *Fix:* one template.

---

## USE — Role-specific usability

**USE-1. One screen for several roles.** A rep, a manager and a CS lead need
different first views; one layout serves one of them well. \[P1\]
*Test:* for each role, what do they see first and is it what they came for?
*Fix:* role default view, or a clear switch that says which view is showing.

**USE-2. Builder's words, not the user's.** Labels, statuses and headings use
internal or technical terms the role does not use at work. \[P1\]
*Test:* read each label aloud to a user of that role; would they say it?
*Fix:* rename in their words; add a short definition for unavoidable terms.

**USE-3. First task is not obvious.** The user cannot tell what to do first or
where the main action is. \[P0\]
*Test:* 5-second look; point to the primary action. *Fix:* one primary action,
visually dominant.

**USE-4. Hidden or ambiguous navigation.** Features exist but are hard to find;
tabs and menus do not tell what is inside. \[P1\]
*Test:* ask a new user to find three things. *Fix:* clearer labels, visible
entry points.

**USE-5. Feedback missing.** Click, save, filter or run gives no sign it
worked, or no sign it is working. \[P1\]
*Test:* perform each action and watch for a response. *Fix:* confirmation,
progress, state change.

**USE-6. Easy to make a mistake.** Destructive or costly actions sit next to
safe ones; no confirmation or undo; cost or consequence unstated. \[P0 if
destructive or paid\]
*Test:* what is the worst accidental click? *Fix:* separate, confirm, state the
cost.

**USE-7. Too much at once.** Many cards, columns or controls compete; the user
cannot tell what matters. \[P1\]
*Test:* count distinct elements on first screen; squint test. *Fix:* group,
collapse, reduce, emphasise one thing.

**USE-8. Learnability.** A first-time user needs help to read it, with no
inline definitions, tooltips or examples. \[P1\]
*Test:* what would a first-timer ask? *Fix:* inline definitions, example, empty
state that teaches.

**USE-9. First-time versus daily user.** The screen only works for someone who
already knows it, or only for someone who needs hand-holding. \[P1\]
*Test:* what does a first-timer need that a daily user finds noisy? *Fix:*
teach once (empty state, short note), then stay out of the way.

**USE-10. No reason to come back.** The user finishes once and sees no reason
to return: no change since last time, no alert, no next step. \[P1\]
*Test:* what would bring this role back tomorrow? *Fix:* show what changed and
what needs them now.