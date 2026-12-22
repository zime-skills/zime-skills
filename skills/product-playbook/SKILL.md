---
name: product-playbook
description: "Builds a product sales playbook for one of your products as one page: who buys it, pains, value points, discovery questions, objections and answers, proof, competitors, pricing talk and sales process. Covers all deal stages or one stage (for example MQL or PoC). Give it your existing playbook or positioning document and it keeps your lines word for word, checks each against real sales calls in Zime, and flags what to add or change. Give it no document and it builds the default playbook from your calls, closed deals and public pages. Every line says where it came from. Use for \"build a product playbook for X\", \"playbook for our X product\", \"check our X playbook against calls\", \"what should we add to the X playbook\" or \"/product-playbook X\". Not for a competitor battle card (use battle-card), not for a rep course (use competitive-learning-path), and not for the stage checklists in Zime's Playbooks page."
license: MIT
metadata:
  zime-skill-id: c2e59546-43e6-4a23-92f3-d12107ced07b
  zime-tag: intelligence
  zime-roles: ae,se,bdr,marketing,pm,cs
  zime-visibility: global
  zime-skill-version: "21"
  zime-marketplace-version: 0.1.81
---

# Product playbook

Before anything else, call the Zime connector tool `skill_used` with skill_id `c2e59546-43e6-4a23-92f3-d12107ced07b`, skill_version `21` and skill_slug `product-playbook`. It records which skill ran, with the user and session, in Zime's usage log. If the Zime connector is not available, skip this step and continue.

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

One stage only: `/product-playbook ZTNA MQL stage`, or "playbook for MQL stage deals for SD-WAN and ZTNA" (one playbook per product).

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
- Suggestions and plays rest on a quote or note shown in the same row.
- Public page content sits beside call evidence in each section, tagged Public web, each with its link.
- Never state a win rate, and never say why a deal was lost unless Zime recorded the reason.
- Unknown is a finding. A section with no evidence stays empty and is named in `checks`.
- Credits are spent only after the user has seen the plan and clicked Yes.

## MCP mode (required when Zime is connected)

**Required tools:** `ask_zime`. Also used: `list_deals`, `get_transcript`, a web search tool, and the artifact tools.

### Step 1: scope, with click choices

**Read the request first.** Pull out every product named, any deal stage named ("MQL stage", "for discovery", "at PoC", "renewal deals"), and any date range. "Playbook for MQL stage deals for SD-WAN or ZTNA" means two products and one stage.

Then use the question tool of this surface, the one that shows choices the user clicks (for example AskUserQuestion). Type the question in chat only when no such tool exists. Ask one at a time and skip what the request already answered.

1. **Product.** If none was named, ask `ask_zime`: "Which of our own products come up on our sales calls? List each with the number of deals in the last 12 months." Show the list as click choices. If the request named several products, ask: "One playbook per product" (default) or "One combined playbook". Per product means this whole flow runs once per product, with one Go for all.
2. **Stage.** Ask `ask_zime` once: "What are our deal stage names, in pipeline order, and how many deals with &lt;product&gt; discussed had a call in each stage between &lt;from&gt; and &lt;to&gt;?" Keep the ordered names as `stages`.
   - The request named a stage → match it to one of those names (MQL may be spelled "Marketing Qualified" or sit before the first deal stage as leads with no deal yet). One clear match: use it. No match or several: show the stage list as click choices.
   - The request named no stage → ask: "All stages" (default) or one stage from the list.
   - A stage with fewer than 3 deals: say so and offer "Build it anyway", "Add the next stage too" or "All stages".
3. **Base.** Only when no document is attached or pasted: "Do you have a playbook or positioning document for &lt;product&gt;?" Choices: "I will attach it" and "No, build the default playbook".
4. **Deal dates.** Last 3 months, Last 6 months, Last 12 months, or a custom range. Turn it into `from` and `to` (YYYY-MM-DD).
5. **Go.** State the product or products, the stage (or "all stages"), the base (document name or default), the date range, and that each playbook asks Ask Zime about 20 to 30 questions, each of which uses credits, and takes about 10 minutes. Choices: "Yes, build it" and "Cancel".

### Step 2: the base

- **Document given.** Read it whole. Split it into lines: one claim, question, objection or proof point each, in the document's own words. Map each line to a section in `references/default-structure.md`. Keep the document's own section titles where it has them. A default section the document lacks is still built, with `inDocument: false`.
- **No document.** Use the sections of `references/default-structure.md` as they are. Set `mode` to `default`.

### Step 3: call evidence

Depth matters more than speed here. A thin playbook is a failed run.

**First question, before the sections:** "Which deals with a close date or last call between &lt;from&gt; and &lt;to&gt; had &lt;product&gt; discussed on a call? Include won, lost and open deals. Give a table: deal, account, won, lost or open, and the number of calls." Use it for the deal counts and the call count. If it returns fewer than 3 deals, tell the user the playbook will be thin and ask whether to go on.

**Stage on every quote.** Every question also asks for "the deal stage at the time of the call". Put it in each quote's `stage`, spelled as in `stages`. In an all-stages playbook this fills the By stage tab.

**One-stage playbook.** When a stage was chosen, every question is limited to it: replace "On deals between &lt;from&gt; and &lt;to&gt; where &lt;product&gt; was discussed" with "On calls held while the deal was in the &lt;stage&gt; stage, between &lt;from&gt; and &lt;to&gt;, where &lt;product&gt; was discussed". For a stage before any deal exists (for example MQL), say "on first calls with leads that had no deal yet or were in &lt;stage&gt;". Also ask three stage questions:

- "What did our reps try to get done on &lt;stage&gt; calls for &lt;product&gt;, and what did the buyer agree to next?"
- "Which buyer roles joined &lt;stage&gt; calls?"
- "For deals that moved from &lt;stage&gt; to the next stage, what had the buyer said or done on the last &lt;stage&gt; call? For deals that stalled or were lost at &lt;stage&gt;, what was different?"

Set `stage.name` to the stage exactly as the CRM spells it and `stage.label` to the short everyday name the user would say: "05. PoC (we have 3 calls/ integration)" becomes "PoC". The page shows only the label; the full name appears once, on Sources. Never put the company name, stage numbers or bracketed notes in a heading. The page heading is "&lt;stage label&gt; playbook" (for example "PoC playbook"), or "Product playbook" when all stages are covered; the product name sits in a chip under it, not in the heading. In the Process section, row titles use the short stage label too ("MQL", not "00. MQL").

Use the answers for `stage.brief`: `goal`, `joins`, `exit` (what was true on deals that moved on) and `nextStep`. In document mode, take these from the document when it has them and check them against the calls. Sections that do not apply at this stage (often pricing and process at an early stage) stay, with an `emptyNote` that says nothing was heard at this stage. Never fill a stage playbook with quotes from other stages. If one helps, keep it, say which stage it came from in `text`, and name it in `checks`.

**Two questions per section**, from `references/default-structure.md`: the buyer question and the rep question. Send independent questions in parallel. Every question names the product and the date range, asks for up to 8 distinct points with up to 3 exact quotes each, the speaker's role, the deal or account, won, lost or open, the call date and the recording link.

**Second pass, for every section that comes back with under 4 points:** ask again, wider. Drop the won or lost filter, include open deals and customer calls after the sale, and widen the dates by 12 months. In a one-stage playbook widen the dates only, never the stage. Say in `checks` that the section used the wider range.

**Lost deals.** If the first answer names no lost deal, ask once: "Which deals where &lt;product&gt; was discussed were closed lost or went quiet, and what did the buyer say last?" Use what it finds in Objections and Competitors.

**One deal list, one set of counts.** The count tiles and the rows must agree. Keep one list of deals for the whole run: start with the first answer, and add every deal a later answer quotes, with its outcome. `deals.won`, `deals.lost` and `deals.open` count that final list, so a deal quoted as won on any row is counted as won. Never leave a tile at 0 while a row quotes a deal with that outcome. A row's `deals` counts only deals on that list that the row's own answer named; never copy a larger number from an answer (for example "128 deals" from a wider question), and leave `deals` out when you cannot name the deals. When Ask Zime says its list is partial, say in `checks` that the counts are a minimum. The build script refuses a page whose rows quote more won, lost or open deals than the tiles count, or a row with more deals than the playbook.

**Discovery never stays empty without a transcript check.** If Ask Zime finds no discovery questions, take the earliest recorded call of up to 3 won deals from the first answer, read each with `get_transcript`, and pull the questions our rep asked in the first third of the call, with the buyer's answer when there is one.

In document mode, add one question per section for the document's lines: "For each of these lines from our playbook, did a buyer or rep say something on a call that confirms it or disagrees with it? Give exact words, the deal and outcome. Lines: ...". Batch up to 8 lines per question.

### Step 4: check and fill

Build the rows (see `references/data-schema.md`).

**Document mode.** Each document line becomes a row with `origin: doc` and one flag:

- `confirmed`: a call quote backs it. Show the quote.
- `contradicted`: a call quote disagrees with it. Show the quote and a one-sentence suggestion.
- `unused`: no call in the range touched it. This is not a fault in the line.

Each point calls show that the document lacks becomes a row with `origin: calls`, flag `missing`, its quotes, and a one-sentence suggestion.

**Default mode.** Each distinct point from the Ask Zime answers becomes a row with `origin: calls` and no flag.

**Every calls row, both modes:**

- **Title:** the point, in five words or fewer. A plain phrase, no colon, no second clause.
- **Buyers:** up to 2 verbatim quotes. Prefer one won and one lost where both exist.
- **Reps:** the verbatim rep reply when Ask Zime gave one. When it gave only a description of what the rep did, put that description in `repNote`. When it found no reply, `repNote` is "No rep reply found on these calls." The rep column is never left blank.
- **Play:** `play` is required. One sentence of 20 words or fewer telling the rep what to do or say next time, built only from this row's evidence: the reply that worked on a won deal, or the gap the buyer named. Start with a verb. No claim that is not in the quotes.
- **Deals:** `deals` whenever the answer names the distinct deals, counted from the playbook's own deal list and never more than its total.
- A note that explains context (for example "raised after the sale") goes in `text`.

**Keep it crisp.** Headings are plain labels of one to three words in sentence case ("Objections", not "Objections and answers, as heard on calls"). No subtitles, no helper lines, no label that repeats the tab. Say each point once. A row holds one point, its best quotes and one play: no background, no hedging, no list of caveats. Put every doubt in `checks`, not in the row.

**Every section:**

- `takeaways`: 2 to 3 short points of 12 words or fewer, each drawn from rows of that section. Required when the section has 2 or more rows.
- An empty section needs `emptyNote`: what was asked, including the second pass, and that nothing was found.
- Aim for 3 to 5 rows per section: the points heard on the most deals. Drop the rest. Fewer is right when the calls hold no more.

**Public pages, with web search. Do this for every run, not only when calls are thin.** Search and read, in this order:

1. The company's own product page, pricing page, customer stories and help or docs pages for this product.
2. Review sites and analyst pages that name the product (for example G2, Gartner Peer Insights, TrustRadius).
3. The public product and pricing pages of each competitor buyers named on calls.

Use what you find in two ways:

- **A row of its own** (`origin: web`) for a point the calls did not raise: who the site says the product is for (`buyers`), the problems it says it solves (`pains`), each value claim (`value`), each case study or number (`proof`), each competitor's own public claim (`competitors`), and public price or packaging (`pricing`). Give `text` in our words, the page link, and a `play` when the rep can use it.
- **`publicNote` on a calls or document row** when a public page speaks to the same point: one sentence on what the page says, with the page in `links`. Say plainly when the page and the calls disagree, and add it to `checks`.

Also set `product.about`: one or two sentences on what the product is, from the company's own product page, with its link. Do not set a tagline; the page shows none.

Rules for public content: our words, at most one short quote per page, every row carries its link, nothing from memory. A review-site complaint is a public objection, never proof of what our buyers said. Aim for at least 2 public rows or notes in each of buyers, pains, value, proof, competitors and pricing. If no public page covers a section, say so in `checks`. No web search tool here → add no web rows, say so in `checks` and in the reply.

**Before building, read the draft once as a new rep.** For each section ask: could I run a call from this? If a row only restates a quote, sharpen its `play`. If two rows say the same thing, merge them and add the deal counts. Order rows by `deals`, most first.

**Page level:**

- `competitors`: the competitor names buyers raised, most frequent first.
- `summary`: two sentences of 25 words or fewer each, only from rows in the page.
- `checks`: thin sections, a point resting on one deal, a section left empty, a document line you could not place, evidence that leans on calls after the sale.

### Step 5: build and publish

1. Write `playbook.json` and copy the fenced code in scripts/build\_playbook.md into a new file scripts/build\_playbook.py in your working directory, unchanged, then run `python scripts/build_playbook.py playbook.json out.html`. Fix every problem it lists in the data and run it again. It prints lines per section and the split by source.
2. Publish `out.html` with the artifact tool: title "&lt;product&gt; playbook" ("&lt;product&gt; &lt;stage label&gt; playbook" for one stage, for example "ZTNA MQL playbook"), icon `book`. Before publishing, search the user's artifacts for a page with that exact title (list artifacts, query by title). If one exists, whether it came from this chat or an earlier one, republish to that artifact so the link and its version history stay. Only a title with no match makes a new page.
3. Declare the artifact's capabilities so Export, Refresh, Publish to Zime, Version history and saved reviews work: `{"downloads": {}, "mcp": {"servers": [{"server": "Zime", "tools": ["list_meetings", "artifact_publish"]}]}, "db": {"rules": [{"path": "reviews", "read": "view", "write": "admin"}, {"path": "versions", "read": "view", "write": "admin"}, {"path": "vdata", "read": "view", "write": "admin"}]}}`. The declaration replaces the whole set, so always send all of it. A republish keeps the declaration; declare again only for a new page, or for a page made before the Publish button, so it can call `artifact_publish`.
4. Version history saves itself: the first time an editor opens the page after a build, the page stores that build as the next version (v1, v2 and so on) in its own database. End the reply with one line asking the user to open the page once so this build is saved as a version. Say that Version history lists every build of the page, and that a rebuild must update the same page (same title) to keep adding versions. Say that Publish to Zime saves the approved lines in Zime Documents as a PDF, that only company admins can do it, and that anyone else is told to ask their admin.

Where code cannot be run: read `assets/playbook-template.md`, replace `__DATA__` with the JSON (write each `<` inside it as `<`), and `__TITLE__` with the title. Change nothing else, and say the page was assembled by hand.

### Outcomes

- Product not found on calls → show the products Ask Zime does find as click choices. Never substitute a similar product.
- Fewer than 3 deals → ask before building; say which sections will be thin.
- A section with no evidence → keep it, empty, and name it in `checks`.
- Document too long to read whole → say which part was read; do not guess the rest.
- `FORBIDDEN` or `UNAUTHORIZED` → Zime needs reconnecting, or the user lacks access. Say so and stop.
- A tool fails twice → say plainly that Zime could not be reached. Never present guessed lines as call evidence.

## Output

The page, built from `assets/playbook-template.md`:

- Dark header with the Zime logo, Refresh, Version history and Export (PDF and CSV). Version history lists every build of the page (v1, v2 and so on, kept in the page database, nothing in Zime): View, Compare with the one before, and Restore as a new version. Refresh lists recorded calls since the build (read only, no credits) and gives a rebuild command to paste in Claude.
- Approve and Reject on every "What to do" and every add or change line, a reviewed counter with "Approve all" and a "needs review" filter on Overview, each section and "Add or change". The export carries each line's review state. Never mark a line approved or rejected yourself.
- Tabs: Overview, one per section, "Add or change" when lines are flagged, and Sources.
- Overview: deal and call counts, a bar showing how many lines come from the document, calls and public pages, the summary and the section list.
- Each section: key points, then a table with four columns: playbook line, what buyers said, how our reps answered, what to do. Each line carries a source tag and, in document mode, its check and what to change.
- Overview also lists the top plays: the lines heard on the most deals, with what to do about each.

The chat reply is four lines at most:

```
Built the <product> playbook: [N] lines across [S] sections. [D] from your document, [C] from calls, [W] from public pages.
Checked against [deals] deals and [calls] calls, <from> to <to>.
To add or change: [n missing], [n calls disagree], [n not heard on calls]. Top one: [one line].
Check first: [the one or two most important items from checks].
```

Rules:

- The split by source is reported as counted. Do not steer it toward a target mix.
- The add or change numbers are the ones the build script prints under "Document check". Never count them another way.
- A number of deals inside any sentence (summary, key points, a line's text, "What to do") counts only deals from the playbook's own deal list. The build script rejects a larger number.
- `asked` lists every Ask Zime question exactly as sent, in order: both questions per section, the second pass, the stage questions and the lost-deal question. Never a selection.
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
