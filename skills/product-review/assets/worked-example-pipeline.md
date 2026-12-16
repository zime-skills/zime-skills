# Worked example 2 (synthetic): pipeline review screen

A made-up review, to show the expected style: plain words, short cells, tables.
Product: a weekly pipeline review screen for sales managers.

---

# Review: Weekly Pipeline Review

| | |
|---|---|
| **Gate reached** | Gate 4 of 4 |
| **Found** | 4 must fix, 4 should fix, 1 brand fix, 2 copy fixes |
| **Bottom line** | Not ready. 4 must-fix items. |
| **Looked at** | main table, KPI strip, Owner filter |
| **For roles** | sales managers |
| **Not looked at** | rep view, export, small window |

## Summary: what to change
| # | Major change | Why it matters | Details in |
|---|---|---|---|
| 1 | Add a "Since last review" column: New, Moved, Slipped, Stalled | The manager's whole job on Monday is what moved | Must fix |
| 2 | Use one total, or explain the difference | "Which one is right?" ends trust | Must fix |
| 3 | Add a one-line reason under each risk label | "High because of what?" sends them back to the CRM | Must fix |

## Gate results
| Gate | Result | Why |
|---|---|---|
| 1. Understand the data | Pass | The manager, the Monday review and the CRM gap are all stated. |
| 2. The exact use case | Pass | One trigger: Monday review. One pain: what moved since last week. |
| 3. Does the solution land | Fail | No "what changed" view. A manager would still open the CRM. |
| 4. Design quality | Fail | Two totals with no explanation, a risk label with no reason, default sort hides big deals. |

## As the sales manager, I'd say

**As a sales manager**
| Moment | What I think or do |
|---|---|
| I came here to | Run my Monday review and pick the deals to talk about |
| First 5 seconds | "A long list of deals. Which ones need me?" |
| I try to | Scan the table, sort by risk, open the biggest deals |
| I get stuck at | "Risk: High" with no reason, and a total that does not match the header: "Which one is right?" |
| I would want | What moved since last week |
| What excites me | Nothing yet. It looks like my CRM list. |
| Would I use it again? | Maybe. It saves a little time, but I would still check the CRM for changes. |

## Verdict
It shows today's state and the manager's task is "what moved". That is the
wrong first screen for a weekly review. Add the change view first. The rest is
fixing words and order.

## Questions you must answer
| Question | Your answer |
|---|---|
| What changed since last week? | Fix first: see item 1 |
| Why are the two totals different? | Fix first: see item 2 |
| Why is this deal High risk? | Fix first: see item 3 |
| Is this for reps or managers? | Ready: managers. Rep view comes later (already agreed). |

## Check it with real users
| Who to show | What to ask | It worked if |
|---|---|---|
| A sales manager before their Monday review | "Pick the deals you would discuss" | They pick in under a minute without opening the CRM |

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
None found. Wording items are in Copy fixes.

## Brand fixes
| Where | Now | Should be |
|---|---|---|
| Risk label "High" | Red text on a red-tinted pill, same pill as the Apply button area | Red only for the risk label. Keep the Apply button Zime Orange `#FE7F50` |

## Copy fixes
| Where (exact label) | Says now | Should say |
|---|---|---|
| Button "Go" | Go | Apply filters |
| Empty table | No data | No deals match. Clear filters. |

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
