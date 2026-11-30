# Worked example 2 (synthetic): pipeline review screen

A made-up review, to show the expected style: plain words, short cells, tables.
Product: a weekly pipeline review screen for sales managers.

---

# Review: Weekly Pipeline Review

| | |
|---|---|
| **Bottom line** | Fix a few things first, then show. 4 must-fix items. |
| **Looked at** | main table, KPI strip, Owner filter |
| **For roles** | sales managers |
| **Not looked at** | rep view, export, small window |

## The 3 biggest problems
1. A manager cannot see what changed since last week.
2. Two different totals appear on the same page with no explanation.
3. Deals marked "High risk" do not say why.

## Through the user's eyes

**As a sales manager**
| Moment | What I think or do |
|---|---|
| I came here to | Run my Monday review and pick the deals to talk about |
| First 5 seconds | "A long list of deals. Which ones need me?" |
| I try to | Scan the table, sort by risk, open the biggest deals |
| I get stuck at | "Risk: High" with no reason, and a total that does not match the header: "Which one is right?" |
| I would want | What moved since last week |
| Would I use it again? | Maybe. It saves a little time, but I would still check the CRM for changes. |

## Can they finish their task?
| Task (in the user's words) | Can they finish? | Where it breaks |
|---|---|---|
| Pick the deals to discuss on Monday | Yes, but hard | Big at-risk deals are on page 3 |
| See what changed since last week | No | No change view |
| Give a deal a next step | No | Rows have no owner or date |

## Must fix before you show it
| # | Where | Problem | User thinks | Fix |
|---|---|---|---|---|
| 1 | Table, columns Stage and Amount | Shows today only. A weekly review starts with "what moved?" | "What is different from last week? I have to remember it." | Add column "Since last review": New, Moved, Slipped, Stalled |
| 2 | Header "$4.2M open pipeline" and table footer "$3.9M" | Two totals on one page, no explanation | "Which one is right?" | Use one definition, or add "Excludes 4 deals with no amount" |
| 3 | Column "Risk", value "High" | No reason shown. The manager must open each deal. | "High because of what? I will check the deal myself." | Add one line under it, e.g. "No contact in 21 days", with a link |
| 4 | Default sort "Close date, earliest first" | Two large at-risk deals sit on page 3 | "Where are my big deals?" | Default to at-risk first, then amount |

## Should fix
| # | Where | Problem | Fix |
|---|---|---|---|
| 5 | Tile "Win rate 31%" | No time range, no comparison | "31% over the last 90 days, up 4 points" |
| 6 | Every row | No owner, next step or due date | Add Next step, Owner, Due date |
| 7 | Filter "Owner" | Changes the table but not the KPI strip | Apply the filter to the whole page |
| 8 | Stage names "Eval", "Proposal-B" | A new manager does not know them | Add a short hover note per stage |

## Small polish
| Where | Fix |
|---|---|
| Empty table | Show "No deals match. Clear filters." |
| Button "Go" | Rename to "Apply filters" |

## Questions your PM will ask
| Question | Your answer |
|---|---|
| What changed since last week? | Fix first: see item 1 |
| Why are the two totals different? | Fix first: see item 2 |
| Why is this deal High risk? | Fix first: see item 3 |
| Is this for reps or managers? | Ready: managers. Rep view comes later (already agreed). |

## Already good (keep it)
| What | Why it works |
|---|---|
| Grouping by owner on the left | Managers review by person |
| "Days since last activity" column | Supports the stalled call-out |

## Ask the owner (not a UI issue)
| Question | Who |
|---|---|
| Does the risk rule match how sales leadership defines risk? | Head of sales |
| Does $4.2M match the CRM? | Whoever owns the sync |

## Copy-paste fix list
| Screen | Fix to make |
|---|---|
| Table | Add column "Since last review": New, Moved, Slipped, Stalled |
| Table | Add a one-line reason and link under each Risk label |
| Table | Sort at-risk deals first by default |
| Table | Add Next step, Owner, Due date to each row |
| Table | Add a hover note for each stage name |
| Table | Empty state: "No deals match. Clear filters." |
| Header | Use one definition for the two totals, or add the exclusion note |
| Header | Win rate tile: add time range and change vs before |
| Filters | Apply the Owner filter to the KPI strip too |
| Filters | Rename "Go" to "Apply filters" |
