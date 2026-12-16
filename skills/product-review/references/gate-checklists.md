# Gate checklists

The four review gates are defined in [session-flow.md](session-flow.md). This file
holds the detailed checks. Map:

| Review gate | Checks used |
|---|---|
| 1. Understand the data | Check A (items 1, 4, 5) plus the quiz in session-flow |
| 2. The exact use case | Check A and Check B |
| 3. Does the solution land | Check C and Check D |
| 4. Design quality | Check E |

A failure at review Gate 1 or 2 is structural: say so first, because polish on
the wrong product is wasted. Checks C to E produce the bulk of the findings. Pattern IDs point to [feedback-patterns.md](feedback-patterns.md),
which holds the test and the fix for each.

Scope reminder: review what a person sees and does. Do not recompute formulas,
judge model or classifier accuracy, or test permissions. Put those in the
hand-off list.

## Check A — Understand

Purpose: know the user roles and the job before judging anything.

1. Classify the product type (archetypes.md) and list the user roles.
2. Fill the context card (context-card-template.md).
3. Write the job in one sentence, per role if it differs. If it needs "and"
   between two outputs, stop and ask which one to review.
4. List the settled decisions. They are protected.
5. Scan the provided past feedback for repeat patterns; note the IDs now and
   check them first in later gates.

Patterns: CTX-1, CTX-2, CTX-3.

Output: the context card and a confidence ceiling (high, medium, low).

## Check B — Use case fit

Purpose: does the build solve that one job for each role, and add something the
user does not already have? If the user has their own source (document,
template, playbook, CRM view), also check the build is anchored on it. Skip
steps 3 to 5 when there is no user source.

1. Walk each role's workflow: trigger, the moment of opening the product, the
   next action. Does the build fit that path?
2. List every screen or section. Tag each as **serves the job**, **supporting**
   or **cannot justify**. Cannot-justify items are candidates to cut.
3. Build a coverage map: each source section mapped to a screen, or marked
   "discarded, reason". Extra screens with no source need a stated reason.
4. Compare wording and order against the source. Where the source defines a
   heading, a list or an order, the build should mirror it exactly.
5. For each suggested change to the source, ask: is it different from what the
   source already says?
6. Check entry paths and scope: how does the user start, what is excluded
   today, and is that stated on screen.
7. Check cost and prerequisites the user must know before running anything.

Patterns: CTX-4 to CTX-6, VAL-1 to VAL-3; SRC-1 to SRC-8 only when the user has
a source.

## Check C — Clarity of what is shown

Purpose: every number, label and block can be understood without asking the
builder. This gate is about display, not correctness.

1. List every number and metric on screen with its label, unit and window as
   displayed.
2. For each, ask: could a first-time reader say what it counts, over what
   period, compared with what? Missing definition, window or baseline is a
   finding.
3. Same thing, same name: find any concept that appears under two names, or one
   name used for two things, across tabs and screens. A figure that visibly
   shows two different values for the same labelled thing on screens the user
   moves between is a display inconsistency.
4. For each ratio or badge, state the denominator in words. If a reader could
   read it two ways, it is a finding.
5. Visible impossibilities: a figure above 100 percent, "9 of 7", a part
   larger than its whole as printed. Report the printed fact only.
6. Check the visual hierarchy: does size, position and colour put the most
   important thing first? Is colour doing a job or decoration?
7. Check that filters, tabs and sorts respond consistently across the page, and
   that numbers open the evidence behind them, landing in the right place.
8. Check that each excerpt, quote or example shown beside a claim visibly
   belongs with it, and that excerpts appear consistently or not at all.
9. Check freshness is visible: an as-of time or last refreshed stamp.
10. Add every question that needs a data or model check to the hand-off list.

Patterns: DAT-1 to DAT-4, DAT-8 to DAT-10, MET-1 to MET-5, MET-8, VAL-6, VAL-7,
VAL-11. Hand-off only: DAT-5 to DAT-7, DAT-11, MET-7, STA-3.

## Check D — User walkthrough

Purpose: become each user for 30 seconds, then the PM.

Run this once per role that uses the product. Write the results in the report
as that user, in first person, in their own words. Also record the main tasks
and whether each can be finished, and where it breaks.

1. **5-second test.** Read the first screen only. In two sentences, say what it
   tells this role and what they should do. If you cannot, the first screen
   fails for this role.
2. **Task test.** Name the task this role came to do. Count the clicks and
   decisions to finish it. Note every place they stop or guess, and what they
   would think at that moment. Mark each task Yes, Yes but hard, or No.
3. **First-time and daily test.** Would a first-time user and a daily user
   behave differently here? What does a first-time user need explained that a
   daily user does not? Would this role come back tomorrow, and why?
4. **Excitement test.** Name the one thing that makes this role say "this is
   what I needed". If there is none on the first two screens, say so.
5. **Confusion test.** List every element where a first-time user would ask
   "what is this" or "where does this go".
6. **Action test.** For each insight, name the action it enables. Insights with
   no action are padding. Each action must have a visible destination and
   consequence.
7. **Language test.** Does it use the words this role uses at work, or the
   builder's words?
8. **Scale test.** Imagine 10 times the content. Does the layout still read?
9. **Role fit.** What does this role see that is meant for another role, or miss
   that it needs?
10. **Skeptic test.** Draft the five hardest questions the PM would ask about
   clarity, usability and value. These go in the report.
11. **Demo test.** Which example is strongest? Which weak examples should be
    sorted lower or removed before showing?

Patterns: USE-1 to USE-8, ACT-1 to ACT-4, VAL-8 to VAL-10, UXC-10, DEM-1 to
DEM-4.

## Check E — States, design and copy

Purpose: consistent, scannable, honest, correct, and sound at the edges.

1. **States.** Loading, empty, error, partial data, one item, thousands of
   items, long text. Each should exist and read well.
2. **Format consistency.** Same columns, same order, same heading pattern in
   every comparable section. List each deviation.
3. **Vocabulary.** One word per action and per concept, across buttons,
   headings, tabs, column headers and messages, and across screens.
4. **Controls.** Count the buttons per row. Repeated per-row actions that could
   be one action get flagged. Check that controls look like what they are.
5. **Navigation.** Long scroll without anchors, sticky headers missing, tabs or
   collapsed sections where chunking would help.
6. **Order.** Headline first, evidence next, detail last. Audience-ready content
   separate from internal content.
7. **Empty states.** Hide empty columns, write real empty messages.
8. **Copy.** Spelling of proper nouns, grammar, heading length, awkward
   provenance labels, misleading system messages, label accuracy, date and unit
   formats that read one way only.
9. **Export and output.** Does it work, in the user's expected format, with
   only approved content, for the intended audience?
10. **Basics.** Contrast, keyboard path, narrow width, colour as the only signal.
11. **Pre-flight.** Login, environment, export and links work for the demo.
12. **Brand.** Compare colours, buttons, cards, fonts, spacing and states with
    [zime-brand-ui.md](zime-brand-ui.md) and with an existing Zime page. List
    each difference with the exact value it should have.
13. **Zime copy.** Check every label against
    [zime-copy.md](zime-copy.md): spelling, grammar, case, buttons, dashes,
    Zime terms. Write the replacement text for each.

Patterns: STA-1, STA-2, STA-4, UXC-1 to UXC-16, CPY-1 to CPY-6, DEM-5 to DEM-7.

## Archetype checks

After the generic checks in each section, run the extra checks for the product type
from archetypes.md. They are where a dashboard, a pipeline view, a flow or a
generated output differ. Patterns that do not fit the type are skipped, and the
report lists them under "Not applicable" in one line.

## Verdict rules

- **Stopped at Gate 1 or 2**: the developer cannot yet state the persona, the
  problem or one exact use case, or the build solves a different job or
  duplicates the user's source. Do not review the solution. Show the gate
  result, the quiz and a one-paragraph direction.
- **Not ready**: Gates 1 and 2 pass, but Gate 3 fails, or there is any must-fix
  item. Fix, then run again.
- **Ready to show**: all four gates pass, no must-fix, and at most three
  should-fix items, each with a prepared answer. For an early prototype, relax
  small polish and the second half of Check E.
