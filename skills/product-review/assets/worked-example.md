# Worked example 1 (synthetic): AI suggestion tool

A made-up review, to show the expected style: plain words, short cells, tables.
Product: a tool that reads a customer's competitor document ("battle card"),
compares it with call data and suggests edits.

---

# Review: Battle Card Review

| | |
|---|---|
| **Gate reached** | Gate 4 of 4 |
| **Found** | 4 must fix, 3 should fix, 2 brand fixes, 3 copy fixes |
| **Bottom line** | Not ready. 4 must-fix items. |
| **Looked at** | Overview, Objections and Messaging tabs |
| **For roles** | product marketing managers |
| **Not looked at** | export, the other competitors |

## Summary: what to change
| # | Major change | Why it matters | Details in |
|---|---|---|---|
| 1 | Show all 6 of the customer's objections word for word | The PMM thinks "that is not how I wrote it" and stops trusting it | Must fix |
| 2 | Write badges in words: "Came up in 8 deals: lost 5, won 3" | "5 of 43" cannot be read without guessing | Must fix |
| 3 | Replace per-row Approve, Reject, Edit with one "Add to battle card" per block, and show where it goes | The PMM does not know what an approval does | Must fix |

## Gate results
| Gate | Result | Why |
|---|---|---|
| 1. Understand the data | Pass with notes | Persona and problem are clear. The gap versus the customer's own document is not stated. |
| 2. The exact use case | Pass | One user, one trigger (after a quarter of calls), one pain: the document is out of date with what is said on calls. |
| 3. Does the solution land | Fail | The PMM cannot tell where an approval goes, and their wording is not kept. |
| 4. Design quality | Fail | A badge cannot be read, one tab uses a different layout, two labels show different numbers. |

## As the PMM, I'd say

**As a product marketing manager**
| Moment | What I think or do |
|---|---|
| I came here to | See what to change in my battle card, from real calls |
| First 5 seconds | "This is my document, good. But where do I start?" |
| I try to | Find my six objections, read what happened on calls, approve changes |
| I get stuck at | "5 of 43": "5 of what?" And Approve: "Where does this go?" |
| I would want | My own words kept exactly, with suggestions beside them |
| What excites me | The group "Found in calls, not in your card": that is new to me |
| Would I use it again? | Yes, if my wording stays untouched. No, if it rewrites my document. |

## Verdict
It is accurate and still hard to use. The PMM's own document is the product's
anchor and it is not shown word for word, so trust breaks in the first minute.
Fix the three changes below before anyone else sees it.

## Questions you must answer
| Question | Your answer |
|---|---|
| What does "5 of 43" mean? | Fix first: see item 2 |
| Why are these not in the customer's words? | Fix first: see item 1 |
| If I approve this, where does it go? | Fix first: see item 3 |
| How good are the suggestions? | Ready: "Layout and wording checked. Quality needs the customer's marketer to read it." |

## Check it with real users
| Who to show | What to ask | It worked if |
|---|---|---|
| A product marketing manager with a live battle card | "Show me what you would change in your card from this" | They find one real change in under 2 minutes without help |
| A sales rep who uses that card | "Which line would you read before a call?" | They point to the suggestion, not the raw call data |

## Can they finish their task?
| Task (in the user's words) | Can they finish? | Where it breaks |
|---|---|---|
| Find which of my objections show up on calls | Yes, but hard | One is reworded, so it is hard to match |
| Decide what to add to my card | No | Approve has no visible destination |
| See how well each objection is handled | Yes, but hard | The badge is unclear |

## Must fix before you show it
| # | Where | Problem | User thinks | Fix |
|---|---|---|---|---|
| 1 | Objections tab, "In your battle card" | Their document lists 6 objections. Screen shows 5, one reworded ("Costs more" vs "Higher total cost of ownership"). | "That is not how I wrote it. Why did it change my wording?" | Show all 6 word for word. Put new ones in "Found in calls, not in your card" |
| 2 | Row "Pricing", badge "5 of 43" | Could mean 43 lost deals or 43 deals where it came up. Text beside it says 5 lost. | "5 of what?" | Write it in words: "Came up in 8 deals: lost 5, won 3" |
| 3 | Every row: "Approve", "Reject", "Edit" | Three buttons on 40 rows. Nothing says where an approval goes. | "What happens when I approve this?" | One "Add to battle card" and one Edit per block. Show the destination in a footer |
| 4 | Overview "Won deals 8" and Objections "Won deals 9" | Two numbers for one label on tabs the user moves between | "Which one is right?" | Use one number, or add "1 deal pending" |

## Should fix
| # | Where | Problem | Fix |
|---|---|---|---|
| 5 | Messaging (2 columns) and Objections (4 columns) | Different layouts for the same kind of content | Use the same three columns: In your card, On calls, What to change |
| 6 | Row "Easy to deploy" | Suggests adding a line the card already has | Show "No change needed" |
| 7 | Row "Slow console" | Quote is about login, suggestion is about reporting | Remove the quote and link to the call |

## Small polish
None found. Wording items are in Copy fixes.

## Brand fixes
| Where | Now | Should be |
|---|---|---|
| Approve button on every row | Blue (by eye) | Zime Orange `#FE7F50`, and only one orange button per block |
| Row highlight on "Found in calls" group | Pale blue (by eye) | Light Orange `#FFF3EF` |

## Copy fixes
| Where (exact label) | Says now | Should say |
|---|---|---|
| Button "Check new reports" | Check new reports | Check latest report on web |
| Counter | 28 user | 28 used |
| Tab heading | OBJECTIONS | Objections |

## Already good (keep it)
| What | Why it works |
|---|---|
| Won and lost split inside each objection | Shows what to copy and what to fix |
| Group "Found in calls, not in your card" | The strongest moment in the demo |

## Ask the owner (not a UI issue)
| Question | Who |
|---|---|
| Why does product "Edge-Link" show 0 mentions across 26 deals? Could be a naming issue. | Data pipeline |
| Are the suggestions good enough? | The customer's marketer |

## Copy-paste fix list
| Screen | Fix to make |
|---|---|
| Objections | Show all 6 source objections word for word |
| Objections | Add group "Found in calls, not in your card" |
| Objections | Badges: write "Came up in X deals: lost a, won b" |
| Objections | Replace per-row Approve, Reject, Edit with one "Add to battle card" and one Edit per block |
| Objections | Show where approved items go in a footer |
| Objections | Row "Slow console": remove the quote, link the call |
| Objections | Row "Easy to deploy": show "No change needed" |
| Overview and Objections | Use one "Won deals" number |
| Messaging | Use the same three columns as Objections |
| All | Rename "Check new reports" to "Check latest report on web"; "28 user" to "28 used" |
