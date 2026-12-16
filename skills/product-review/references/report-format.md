# Report format

The report must be easy to read in two minutes by someone who is not a
reviewer. Plain words. Short cells. Tables for anything that is a list of
items. No jargon. No codes.

## The layout

Use exactly this layout. Every section below that shows a table must be a table.

```markdown
# Review: <product or screen name>

| | |
|---|---|
| **Gate reached** | <Gate 4 of 4 / Stopped at Gate 1 / Stopped at Gate 2 / Stopped at Gate 3> |
| **Found** | <N must fix, N should fix, N brand fixes, N copy fixes> |
| **Bottom line** | <Ready to show. Only small things left.> or <Not ready. N must-fix items.> or <Stopped at Gate N. One sentence on why.> |
| **Looked at** | <screens, one line> |
| **For roles** | <roles, one line> |
| **Not looked at** | <one line> |

## Summary: what to change
Read this first. The major changes in one table, most important first. The
detail is further down.

| # | Major change | Why it matters | Details in |
|---|---|---|---|
| 1 | <one concrete change> | <the user problem it removes> | <section name, e.g. Must fix 2> |
| 2 | <change> | <why> | <section> |
| 3 | <change> | <why> | <section> |

## Gate results
| Gate | Result | Why |
|---|---|---|
| 1. Understand the data | Pass / Pass with notes / Fail / Not checked | <one line, with evidence> |
| 2. The exact use case | same | <one line> |
| 3. Does the solution land | same | <one line> |
| 4. Design quality | same | <one line> |

## As the PMM, I'd say
Use this heading when the user is a product marketing manager. For any other
user, write "As the <role>, I'd say". One table per role, in first person, in the user's own words. Direct. No praise
filler.

**As a <role>**
| Moment | What I think or do |
|---|---|
| I came here to | <the task, in their words> |
| First 5 seconds | <what they understand, or "I am not sure what this is"> |
| I try to | <steps, in order> |
| I get stuck at | <exact spot, and what they think, for example "What does Utilization mean?"> |
| What excites me | <the one moment "this is what I needed", or "Nothing yet"> |
| I would want | <the one thing they miss> |
| Would I use it again? | <Yes / Maybe / No, and the one reason> |

## Verdict
Two to four short sentences in the product leader's voice. Say if it is
accurate but hard to consume, say what is wrong first, and say what to do next.
No generic praise.

## Questions you must answer
| Question | Your answer |
|---|---|
| <question a PM or the user will ask> | <"Ready: <answer>" or "Fix first: see item N" or "Open: you must decide"> |
(up to 5 rows)

## Check it with real users
| Who to show | What to ask | It worked if |
|---|---|---|
| <person type> | <one question> | <the answer you want> |
(up to 3 rows)

## Can they finish their task?
| Task (in the user's words) | Can they finish? | Where it breaks |
|---|---|---|
| <task> | Yes / Yes, but hard / No | <exact spot, or "-"> |
(up to 5 rows)

## Must fix before you show it
| # | Where (exact label) | Problem | User thinks | Fix |
|---|---|---|---|---|
| 1 | <screen and label> | <what the user sees or does wrong> | "<their words>" | <one short sentence> |
(up to 6 rows)

## Should fix
| # | Where | Problem | Fix |
|---|---|---|---|
| 7 | <screen and label> | <short> | <short> |
(up to 6 rows)

## Small polish
| Where | Fix |
|---|---|
| <label> | <one line> |
(up to 5 rows)

## Brand fixes
Compared with the Zime brand and the rest of the app. Exact values.
| Where | Now | Should be |
|---|---|---|
| <screen and element> | <colour, font or style seen, "by eye" if not measured> | <exact value or "same as <existing page>"> |
(up to 6 rows)

## Copy fixes
Spelling, grammar, Zime terms and tone. Write the real replacement text.
| Where (exact label) | Says now | Should say |
|---|---|---|
| <screen and label> | <current text> | <replacement text> |
(up to 6 rows)

## Already good (keep it)
| What | Why it works |
|---|---|
| <thing> | <one line> |
(up to 4 rows)

## Ask the owner (not a UI issue)
| Question | Who |
|---|---|
| <one line> | <owner> |
(up to 3 rows)

## Copy-paste fix list
| Screen | Fix to make |
|---|---|
| <screen> | <one short instruction> |
```

## Stopped early

When Gate 1 or 2 fails, the solution is not reviewed. Use only this layout:

```markdown
# Review: <product or screen name>

| | |
|---|---|
| **Gate reached** | Stopped at Gate <1 or 2> |
| **Bottom line** | <one sentence on what is missing> |

## Gate results
| Gate | Result | Why |
|---|---|---|
| 1. Understand the data | <result> | <one line> |
| 2. The exact use case | <result> | <one line, or "Not checked"> |

## Verdict
<Two or three sentences, direct. What the developer must be able to say before
the solution is reviewed.>

## Questions you must answer
| Question | Your answer |
|---|---|
| <quiz question> | Open |
(up to 5 rows)

## Do this next
| Step | What to do |
|---|---|
| 1 | <small step> |
| 2 | <small step> |
| 3 | <small step> |
```

## Table rules

1. Tables only for lists of items. The header block and the verdict stay as
   shown.
2. At most 5 columns (4 in the Summary table). At most 20 words in a cell. If a cell needs more, cut it.
3. One row per problem. Never put two problems in one row.
4. Number the must-fix and should-fix rows in one running sequence, so "see
   item 3" always points to one row.
5. Quote the screen's exact label in the Where column.
6. Keep the header row exactly as shown, so every review reads the same.
7. If a table has no rows, write one line under the heading: "None found."

## Words to use

| Say this | Not this |
|---|---|
| Must fix | P0, blocker, critical |
| Should fix | P1, major |
| Small polish | P2, nit |
| the same thing has two names | vocabulary inconsistency |
| it is not clear what this number counts | denominator ambiguity |
| a user will not know where to click | discoverability issue |
| not ready / ready to show / stopped at Gate N | Rethink / Fix first / Ready |

## Writing for the user

The report must be about the user, not the screen. For each problem, ask: what
is this person trying to do, what do they think when they see it, and what do
they do next? Write that.

- Use the user's own words and thoughts. "I do not know if 63% is good." "Where
  do I click to see these deals?" "Why is this red?"
- Show the cost to the user: time lost, a wrong guess, a click that goes
  nowhere, a number they will not trust, a question they must ask someone.
- Show the user's reaction in the first 5 seconds. A first-time user and a daily
  user are different. Say which one you mean when it matters.
- If a role has no problem, say so in one line. Do not invent problems.

## Writing rules

1. **Short.** One idea per cell. A sentence is 20 words or fewer.
2. **Plain words and the user's voice.** Write like you are explaining to a
   teammate. No pattern codes in the output. No words like gate, archetype,
   hierarchy, affordance, denominator, heuristic, provenance. Use what a user
   would say.
3. **Say what the user sees.** "The card says 63% but the line under it says
   Target 50% coverage, which looks like a different measure." Not "metric
   ambiguity".
4. **One fix per problem.** The smallest change that solves it. Do not
   redesign.
5. **Merge repeats.** If the same problem appears on many screens, write one row
   and list the screens in the Where cell.
6. **Cap the length.** At most 6 must-fix, 6 should-fix, 5 small polish, 6 brand and 6 copy rows.
   Keep the ones that matter most. Drop the rest.
7. **Order by what to do first.** Must fix first. Inside a group, put the
   problem that affects the most users or the first screen first.
8. **Name the role when it matters.** "Affects reps only."
9. **UI only.** Do not claim a number is wrong. If something needs a data check,
   write one row under "Ask the owner", for example "Confirm where the $23K
   comes from."
10. **No opinion without a reason.** Every row says what goes wrong for a user.
11. **Do not invent a PM view.** Questions are "likely", based on the screens and
    the feedback history given.
12. **Keep internal.** The skill uses pattern codes and check names to think.
    Do not print them. The four gate names in the Gate results table are the
    only gate words printed.
13. **Summary first.** The Summary table sits right under the header. Anything in
    it must also appear in the detail below, with the same wording.
14. **Brand and copy are written as edits.** Each row gives the exact value or
    the exact new text, not a description.
15. **Direct, no generic praise.** Never "great start". Good decisions go in the
    "Already good" table with the reason.

## When the answer is "stopped early"

Use the Stopped early layout above. Do not list design findings for a solution
that may change.

## Before sending the report

Read it once as a person seeing it for the first time. If any cell needs a
second read, rewrite it shorter.
