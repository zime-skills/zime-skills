# Product archetypes

Classify at Gate 1. Pick the closest type, two for a hybrid, or "other". The
type decides three things: which pattern groups run, which are skipped, and
which extra checks apply. State the type and the reason in one line in the
report, and list skipped groups under "Not applicable".

If nothing fits, use **Other**: ask what the user does right after using it,
and derive the checks from that action.

## Which pattern groups run


| Group                  | A Dashboard         | B Pipeline or list  | C AI suggestion | D Generated output  | E Flow or form | F Record or briefing |
| ---------------------- | ------------------- | ------------------- | --------------- | ------------------- | -------------- | -------------------- |
| USE role usability     | yes                 | yes                 | yes             | yes                 | yes            | yes                  |
| CTX purpose            | yes                 | yes                 | yes             | yes                 | yes            | yes                  |
| SRC source fidelity    | only if user source | only if user source | yes             | only if user source | skip           | only if user source  |
| VAL value added        | VAL-6 to 11         | VAL-5, 9, 10        | all             | VAL-1, 3            | skip           | VAL-3, 9             |
| DAT data display       | yes                 | yes                 | yes             | DAT-9               | skip           | yes                  |
| MET metrics and charts | MET-1 to 5, 8       | MET-1, 2, 5         | MET-1, 8        | skip                | skip           | MET-1, 2             |
| PIP pipeline and list  | skip                | yes                 | skip            | skip                | skip           | skip                 |
| FLW flows and forms    | skip                | skip                | skip            | skip                | yes            | skip                 |
| GEN generated output   | skip                | skip                | GEN-2           | yes                 | skip           | GEN-2                |
| ACT action             | yes                 | yes                 | yes             | yes                 | yes            | yes                  |
| STA states             | yes                 | yes                 | yes             | yes                 | yes            | yes                  |
| UXC design             | yes                 | yes                 | yes             | UXC-7, 12, 14       | yes            | yes                  |
| CPY copy               | yes                 | yes                 | yes             | yes                 | yes            | yes                  |
| DEM demo               | yes                 | yes                 | yes             | yes                 | yes            | yes                  |


---

## A. Analytics dashboard or report

KPIs, charts, summaries a user reads to understand performance.

First five seconds: what is the headline, is it good or bad, and compared with
what?

Extra checks:

- Every KPI states its definition, unit, time range and comparison baseline
(MET-1, MET-2).
- Every KPI or chart has a so-what: a target, a threshold, a colour that means
something, or a one-line reading (MET-3).
- Chart type fits the question, axes honest, series count readable (MET-4).
- Sorting puts what matters first (MET-5).
- Partial periods and mixed time windows are labelled on screen (MET-2).
- Small samples are shown with their n (MET-8).
- The same metric shows the same value on every screen (DAT-2).
- Clicking a number opens the evidence (DAT-10).

## B. Pipeline review, list or queue

Rows the user scans to decide what to act on: deals, accounts, tasks,
tickets.

First five seconds: which rows need me now, and why?

Extra checks:

- Stage or status definitions are visible and match the owner's process
(PIP-1).
- Staleness and "what changed since last review" are visible (PIP-2).
- Attention rows surface at the top with a stated reason (PIP-3, PIP-7).
- Each row supports a next step with owner and date (PIP-4).
- Group, sort and saved views exist for the roles that use it: rep, manager,
executive (PIP-5).
- Totals shown on the page agree with each other as printed (DAT-2). Checks
against the system of record go to the hand-off list.
- Filters apply everywhere and persist (DAT-8).
- Design for 500 rows, not 5: pagination, sticky headers, bulk actions
(UXC-10).

## C. AI suggestion, redline or recommendation tool

The product reads the user's material and proposes changes or advice.

First five seconds: what does it suggest, and why should I believe it?

Extra checks:

- If the user has a source, mirror it exactly and map all of it (SRC-1 to
SRC-8).
- Every suggestion carries evidence: count, outcome, example (VAL-3, VAL-5).
- Suggestions differ from what the source already says, or say "no change"
(VAL-1, VAL-8).
- Used-and-failed is separated from not-used (VAL-4).
- Approve, edit and reject have a visible destination (UXC-13).
- Cost is shown before running (CTX-5).
- The screen states what it is and is not claiming; quality checks go to the
hand-off list.

## D. Generated output: document, deck, email, summary, PDF

The product produces an artefact a person will send or use.

First five seconds: could I send this as is, and to whom?

Extra checks:

- Audience and channel are right: internal versus customer-ready (GEN-1).
- Each claim shows where it came from (GEN-2). Fact-checking goes to the
hand-off list.
- The user can edit, regenerate and control length before sending (GEN-3).
- Format and brand are consistent, and export works (GEN-4, UXC-14).
- Only approved content reaches the output (SRC-8).

## E. Flow, form, onboarding or settings

A task the user completes in steps.

First five seconds: what is the first action, and how long until value?

Extra checks:

- Primary path in the fewest steps, with progress shown (FLW-1).
- Sensible defaults, required versus optional marked (FLW-2).
- Validation inline, errors say how to fix (FLW-3).
- Reversible: confirm destructive actions, save state, allow undo (FLW-4).
- Success confirms and points to the next step (FLW-5).
- Time to first value is short (FLW-6).
- Roles and permissions are respected (STA-3).

## F. Record page or briefing

One entity in depth: an account page, a call recap, a prep note.

First five seconds: what do I need to know about this one thing right now?

Extra checks:

- The most decision-relevant facts come first (UXC-7).
- Every claim has its evidence and date (DAT-9, DAT-10).
- Missing data is stated, not blank (STA-1).
- Freshness shown (STA-4, VAL-11).
- The next action is one click away (ACT-1).

---

## Hybrids

Most real products are hybrids. A pipeline review with AI risk flags is B plus
C. A dashboard with an export is A plus D. Run the union of the extra checks
and the union of pattern groups, and keep the report short by ranking
findings, not by dropping groups.