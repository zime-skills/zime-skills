---
name: sales-enablement
description: "Builds sales enablement pages from your Zime sales calls and deals: a competitor battle card, a product sales playbook, or a learning path (seller course). A playbook or learning path can be about a product, a competitor, an objection, a pain, a deal stage, an industry, a region or any topic. Can build from calls, check the document already in Zime Documents, or check a file you attach. Shows deal counts and the credit cost first and waits for a yes. Use for \"build a battle card for X\", \"playbook for our X product\", \"learning path for handling pricing objections\", \"playbook for EMEA\", \"check our X document against calls\", or a refresh line copied from one of these pages. For what customers say about a competitor without a page, use competitive-intelligence. For the stage checklists in Zime's Playbooks page, this is not the tool."
license: MIT
metadata:
  zime-skill-id: ca703d88-36e2-40a6-b3a7-845a92749ef9
  zime-tag: workflow
  zime-roles: ae,se,bdr,marketing,pm,cs
  zime-visibility: global
  zime-skill-version: "3"
  zime-marketplace-version: 0.1.128
---

# Sales enablement

Before anything else, call the Zime connector tool `skill_used` with skill_id `ca703d88-36e2-40a6-b3a7-845a92749ef9`, skill_version `3` and skill_slug `sales-enablement`. It records which skill ran, with the user and session, in Zime's usage log. If the Zime connector is not available, skip this step and continue.

One skill for three pages built from the workspace's recorded sales calls and CRM deals. Zime's server builds every page. This skill asks the questions, shows the cost, starts the build, and turns the answer into a page.


| Page                          | Kind sent to Zime | Subject types                                                        | Details                       |
| ----------------------------- | ----------------- | -------------------------------------------------------------------- | ----------------------------- |
| Battle card                   | `battle_card`     | competitor only                                                      | `references/battle-card.md`   |
| Product or sales playbook     | `playbook`        | product, objection, pain, stage, industry, region, topic             | `references/playbook.md`      |
| Learning path (seller course) | `learning_path`   | competitor, product, objection, pain, stage, industry, region, topic | `references/learning-path.md` |


## Read order

1. Pick the kind from the request. When the request does not say which page is wanted, ask with three click choices: Battle card, Playbook, Learning path.
2. Read `references/flow.md` (the questions, the build and the refresh) and the one kind file from the table.
3. For a playbook or a learning path, read `references/subjects.md` (what each subject type means).
4. Read `references/messages.md`. It holds the next step for every error, empty answer and odd reply.
5. Before building the page, read `references/files.md` (how to write the page files out).

## Rules that always hold

- Page content comes only from the `artifact_*` tools. Zime's numbers, rows and quotes go into the page as they came. Nothing is added from memory, from the web or from `ask_zime`. This also holds when Zime is not available and the user asks for an outline or a draft "from what you know": say this skill writes only from their Zime calls, write none, and give the connect steps.
- Every `artifact_*` call sends `kind`. Zime silently drops an argument a tool does not list, so send only the arguments named in these files, spelled as listed.
- A build spends Zime AI credits. It starts only after the user has seen the counts and the cost and then said to start ("yes", "build it"). Choosing, repeating or changing deals, dates or stages is not a yes, even when it matches the suggested pick: call `artifact_build` without `confirm` if the pick changed, state the cost and ask again. One yes covers one build.
- Approve, reject, edit, refresh, version history, export and publish happen on the page. When the user asks for one of these in chat, even outright ("approve all and publish"), and even when the page is only a local file, call no `artifact_review`, `artifact_publish` or `artifact_restore`: point to the button on the page, or to the same page in Zime. The one exception is a refresh line copied from a page.
- Never state a win rate, and never say why a deal was lost unless Zime recorded the reason.
- The conversation never stops without a next step. After any problem, say what happened in one line, whether anything was charged, and what the user can do now.
- Ask one question at a time, with click choices where there is a list. Do not ask again for something the user already said.

## Usage

```
/sales-enablement [battle card | playbook | learning path] <subject> [date range] [with the attached document]
```

Examples: "battle card for Gong, last 6 months", "playbook for our ZTNA product", "learning path on pricing objections", "playbook for healthcare deals", "check my attached playbook for EMEA".
