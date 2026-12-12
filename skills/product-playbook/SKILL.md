---
name: product-playbook
description: "Builds a product sales playbook for one of your products as one page: who buys it, pains, value points, discovery questions, objections and answers, proof, competitors, pricing talk and sales process. Give it your existing playbook or positioning document and it keeps your lines word for word, checks each against real sales calls in Zime, and flags what to add or change. Give it no document and it builds the default playbook from your calls, closed deals and public pages. Every line says where it came from. Use for \"build a product playbook for X\", \"playbook for our X product\", \"check our X playbook against calls\", \"what should we add to the X playbook\" or \"/product-playbook X\". Not for a competitor battle card (use battle-card), not for a rep course (use competitive-learning-path), and not for the stage checklists in Zime's Playbooks page."
license: MIT
metadata:
  zime:skill-id: c2e59546-43e6-4a23-92f3-d12107ced07b
  zime:tag: intelligence
  zime:roles: ae,se,bdr,marketing,pm,cs
  zime:visibility: global
  zime:skill-version: "1"
  zime:marketplace-version: 0.1.34
---

# Product playbook

Before anything else, call the Zime connector tool `skill_used` with skill_id `c2e59546-43e6-4a23-92f3-d12107ced07b`, skill_version `1` and skill_slug `product-playbook`. It records which skill ran, with the user and session, in Zime's usage log. If the Zime connector is not available, skip this step and continue.

Answers "how do we sell this product, and does our playbook match what happens on calls". The team's own document is the base when there is one. Real calls in Zime are the check, and the source for what the document lacks. The result is one page built from a template file.

This is not Zime's Playbooks page. That page holds stage checklists that Zime scores calls against. This skill reads calls and writes a selling guide for one product. It changes nothing in Zime.

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                       PRODUCT PLAYBOOK                           │
├─────────────────────────────────────────────────────────────────┤
│  STEP 1: ASK (click choices)                                     │
│  ✓ Product, document or default, deal dates, then a yes          │
├─────────────────────────────────────────────────────────────────┤
│  STEP 2: BASE                                                    │
│  + Document attached → its lines, word for word                  │
│  + No document       → the default structure                     │
├─────────────────────────────────────────────────────────────────┤
│  STEP 3: CALLS (ask_zime, one question per section)              │
│  + Buyer words, rep replies, deal and outcome                    │
├─────────────────────────────────────────────────────────────────┤
│  STEP 4: CHECK AND FILL                                          │
│  + Confirmed, missing, calls disagree, not heard on calls        │
│  + Public pages for the product line and proof                   │
├─────────────────────────────────────────────────────────────────┤
│  STEP 5: PAGE (scripts/build_playbook.py + template)             │
├─────────────────────────────────────────────────────────────────┤
│  NOT THIS SKILL (route away)                                     │
│  ✗ One competitor, head to head      → battle-card               │
│  ✗ A course with quiz and role plays → competitive-learning-path │
│  ✗ A deck or one-pager               → create-sales-asset        │
├─────────────────────────────────────────────────────────────────┤
│  LOCAL FALLBACK (no Zime connector)                              │
│  ~ Document and public pages only, labelled as not call-checked  │
└─────────────────────────────────────────────────────────────────┘
```

## Usage

```
/product-playbook <product> [date range] [with the attached document]
```

Playbook request: $ARGUMENTS

## Routing

- One named competitor, head to head → `battle-card`.
- "Turn this into a course", quiz, role plays → `competitive-learning-path`.
- "What are buyers saying about X" with no playbook → `competitive-intelligence`.
- A deck, one-pager or email from the playbook → `create-sales-asset`.

## What I Need From You

The product. A playbook or positioning document helps but is not required. Everything else is asked as click choices.

## The line this skill holds

- Document lines are copied word for word. Never reword, merge or drop one.
- Every call quote comes from a Zime tool answer in this session, verbatim, with its deal. Never from memory.
- Every public line comes from a page opened in this session, with its link.
- Suggestions are one sentence and rest on a quote shown in the same row.
- Never state a win rate, and never say why a deal was lost unless Zime recorded the reason.
- Unknown is a finding. A section with no evidence stays empty and is named in `checks`.
- Credits are spent only after the user has seen the plan and clicked Yes.

## MCP mode (required when Zime is connected)

**Required tools:** `ask_zime`. Also used: `list_deals`, `get_transcript`, a web search tool, and the artifact tools.

### Step 1: ask with click choices

Use the question tool of this surface, the one that shows choices the user clicks (for example AskUserQuestion). Type the question in chat only when no such tool exists. Ask one at a time and skip what the request already answered.

1. **Product.** If none was named, ask `ask_zime`: "Which of our own products come up on our sales calls? List each with the number of deals in the last 12 months." Show the list as click choices.
2. **Base.** Only when no document is attached or pasted: "Do you have a playbook or positioning document for &lt;product&gt;?" Choices: "I will attach it" and "No, build the default playbook".
3. **Deal dates.** Last 3 months, Last 6 months, Last 12 months, or a custom range. Turn it into `from` and `to` (YYYY-MM-DD).
4. **Go.** State the product, the base (document name or default), the date range, and that it asks Ask Zime about 8 to 12 questions, each of which uses credits. Choices: "Yes, build it" and "Cancel".

### Step 2: the base

- **Document given.** Read it whole. Split it into lines: one claim, question, objection or proof point each, in the document's own words. Map each line to a section in `references/default-structure.md`. Keep the document's own section titles where it has them. A default section the document lacks is still built, with `inDocument: false`.
- **No document.** Use the sections of `references/default-structure.md` as they are. Set `mode` to `default`.

### Step 3: call evidence

Ask `ask_zime` one question per section, using the question for that section in `references/default-structure.md`. Send independent questions in parallel. Every question names the product, the date range, and asks for exact words with speaker role, the deal or account, won, lost or open, the call date and the recording link.

First question, before the sections: "Which deals with a close date or last call between &lt;from&gt; and &lt;to&gt; had &lt;product&gt; discussed on a call? Give a table: deal, account, won, lost or open, and the number of calls." Use it for the deal counts and the call count. If it returns fewer than 3 deals, tell the user the playbook will be thin and ask whether to go on.

In document mode, add one question per section for the document's lines: "For each of these lines from our playbook, did a buyer or rep say something on a call that confirms it or disagrees with it? Give exact words, the deal and outcome. Lines: ...". Batch up to 8 lines per question.

Use `get_transcript` only to settle a quote whose speaker or wording is unclear.

### Step 4: check and fill

Build the rows (see `references/data-schema.md`).

**Document mode.** Each document line becomes a row with `origin: doc` and one flag:

- `confirmed`: a call quote backs it. Show the quote.
- `contradicted`: a call quote disagrees with it. Show the quote and a one-sentence suggestion.
- `unused`: no call in the range touched it. Say so in `text`. This is not a fault in the line.

Each point calls show that the document lacks becomes a row with `origin: calls`, flag `missing`, its quotes, and a one-sentence suggestion.

**Default mode.** Each distinct point from the Ask Zime answers becomes a row with `origin: calls` and no flag. A suggestion is optional.

**Both modes.**

- One row per distinct point. Title in eight words or fewer.
- `deals` only when the answer lets you count distinct deals.
- Public pages, with web search: the product's one line and value points from the company's own site, and proof (case studies, numbers) from its customer pages. One row per finding, `origin: web`, with the page link. At most one short quote per page. No web search tool here → add no web rows and say so.
- `competitors`: the competitor names buyers raised, most frequent first.
- `summary`: two sentences, only from rows in the page.
- `checks`: thin sections, a flag resting on one deal, a section left empty, a document line you could not place.

### Step 5: build and publish

1. Write `playbook.json` and run `python scripts/build_playbook.py playbook.json out.html`. Fix every problem it lists in the data and run it again. It prints lines per section and the split by source.
2. Publish `out.html` with the artifact tool: title "&lt;company&gt; &lt;product&gt; playbook", icon `book`. If this chat already published this playbook, republish to the same artifact so the link stays.
3. Declare the artifact's capabilities so Export works: `{"downloads": true}`. If capabilities cannot be declared here, skip this and say in the reply that Export will not work.

Where code cannot be run: read `assets/playbook-template.html`, replace `__DATA__` with the JSON (write each `<` inside it as `<`), `__TITLE__` with the title, and `__LOGO__` with the text of `assets/zime-logo-for-dark-bg.svg`. Change nothing else, and say the page was assembled by hand.

### Outcomes

- Product not found on calls → show the products Ask Zime does find as click choices. Never substitute a similar product.
- Fewer than 3 deals → ask before building; say which sections will be thin.
- A section with no evidence → keep it, empty, and name it in `checks`.
- Document too long to read whole → say which part was read; do not guess the rest.
- `FORBIDDEN` or `UNAUTHORIZED` → Zime needs reconnecting, or the user lacks access. Say so and stop.
- A tool fails twice → say plainly that Zime could not be reached. Never present guessed lines as call evidence.

## Output

The page, built from `assets/playbook-template.html`:

- Dark header with the Zime logo, Export (PDF and CSV) and Next steps (lines to paste for a battle card per competitor, or a rebuild).
- Tabs: Overview, one per section, "Add or change" when lines are flagged, and Sources.
- Overview: deal and call counts, a bar showing how many lines come from the document, calls and public pages, the summary and the section list.
- Each section: a table with four columns: playbook line, what buyers said, how our reps answered, what to add or change. Each line carries a source tag and, in document mode, its check.

The chat reply is four lines at most:

```
Built the <product> playbook: [N] lines across [S] sections. [D] from your document, [C] from calls, [W] from public pages.
Checked against [deals] deals and [calls] calls, <from> to <to>.
To add or change: [n missing], [n calls disagree]. Top one: [one line].
Check first: [the one or two most important items from checks].
```

Rules:

- The split by source is reported as counted. Do not steer it toward a target mix.
- Do not paste the playbook into the chat, and do not repeat the page's link when the app already shows the page as a card.

## Tips

1. A real document gives the best result: the page then shows what to add or change, not only what calls say.
2. Pick a date range with enough deals. Under 3 deals, expect little.
3. "Not heard on calls" means no call in the range touched the line. Widen the range before dropping the line.

## Local mode (only when no Zime connector is connected)

Without Zime there is no call evidence, so the page is not built. Say that Zime is not connected. If the user gave a document, offer a plain outline in chat of which sections of `references/default-structure.md` it covers and which it lacks, labelled as not checked against calls. `references/example.json` is a made up sample (invented company, people and quotes): use it only to demonstrate the page, named as a sample.

## What this sends where

- To Zime: the product name, the date range, the questions in `references/default-structure.md`, and, in document mode, the document's lines inside those questions (`ask_zime`); a call id (`get_transcript`).
- To web search: the company and product name with words such as "case study". Nothing about deals or customers.
- To the user's Claude artifacts: the finished page, which includes call quotes with deal names. It starts private to the user. The page loads the Instrument Sans font from Google Fonts.

## Related Skills

- **battle-card**: one competitor, head to head, from closed deals
- **competitive-learning-path**: a course for reps with quiz and role plays
- **create-sales-asset**: a deck or one-pager from this evidence
