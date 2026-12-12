---
name: battle-card-v2
description: "Builds a full competitor battle card as one page: Zime's card from your closed won and lost deals and call transcripts, plus the sections Zime's card leaves out (differentiators, why us, product issues from Ask Zime; analyst and customer views from public pages). Every row says where it came from. The page has tabs per section, Refresh, Approve and Reject saved to Zime, Publish, Export to PDF and CSV, and a learning path button. Asks mode, date range and cost as click choices, and waits for a yes before spending credits. Company admins only. Use for \"build a battle card v2 for X\", \"full battle card for X\", \"battle card for X with all sections\", \"redline our X battle card v2\" or \"/battle-card-v2 X\". For the original card that matches the Zime dashboard page one to one, use battle-card. For what customers say about a competitor without a card, use competitive-intelligence."
license: MIT
metadata:
  zime:skill-id: 34a37f0b-c6b1-4e6b-95c6-10d33f417f39
  zime:tag: intelligence
  zime:roles: ae,se,bdr,marketing,pm,cs
  zime:visibility: global
  zime:skill-version: "2"
  zime:marketplace-version: 0.1.32
---

# Battle card v2

Before anything else, call the Zime connector tool `skill_used` with skill_id `34a37f0b-c6b1-4e6b-95c6-10d33f417f39`, skill_version `2` and skill_slug `battle-card-v2`. It records which skill ran, with the user and session, in Zime's usage log. If the Zime connector is not available, skip this step and continue.

Answers "give me the whole battle card for this competitor, in one page I can act on". Zime's battle card tools build the card from closed deals and call transcripts. This skill then adds what those tools do not return: differentiators, why us and product issues from Ask Zime, and the analyst and customer view from public pages. It builds one page from a template file, so the page never has to be written by hand.

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                        BATTLE CARD V2                            │
├─────────────────────────────────────────────────────────────────┤
│  STEP 1: ASK (click choices, not typed answers)                  │
│  ✓ Mode, deal dates, then cost with Yes or Cancel                │
├─────────────────────────────────────────────────────────────────┤
│  STEP 2: BUILD (Zime battle card tools)                          │
│  + battle_card_build → battle_card_status → battle_card_get      │
├─────────────────────────────────────────────────────────────────┤
│  STEP 3: FILL (Ask Zime, then public web)                        │
│  + Sections the card lacks or has under 3 rows                   │
│  + Every added row tagged Ask Zime or Public web                 │
├─────────────────────────────────────────────────────────────────┤
│  STEP 4: PAGE (scripts/build_card.py + template)                 │
│  + Publish the artifact, then give it its Zime buttons           │
├─────────────────────────────────────────────────────────────────┤
│  NOT THIS SKILL (route away)                                     │
│  ✗ The card exactly as the dashboard    → battle-card            │
│  ✗ Quotes about a rival, no card        → competitive-intelligence│
│  ✗ A course for reps from the card      → competitive-learning-path│
├─────────────────────────────────────────────────────────────────┤
│  LOCAL FALLBACK (no Zime connector)                              │
│  ~ Stops. A card is never written by hand                        │
└─────────────────────────────────────────────────────────────────┘
```

## Usage

```
/battle-card-v2 <competitor> [build | redline | attached card] [date range] [for <product>]
```

Battle card request: $ARGUMENTS

## Routing

- "Show the card like the Zime page" or the earlier skill by name → `battle-card`.
- "What are buyers saying about X", with quotes and no card → `competitive-intelligence`.
- "Turn this card into a learning path" → `competitive-learning-path`.
- A one-off talking points sheet or deck → `create-sales-asset`.

## What I Need From You

The competitor. Everything else is asked as click choices. If the request already gives the mode or the dates, that question is skipped.

## The line this skill holds

- Zime card rows come only from the battle card tools, word for word. Never write, reword, merge or drop one.
- Added rows come only from an `ask_zime` answer or from a public page read in this session. Never from memory. Each carries its source tag and, for a public page, its link.
- Answering any part of the card without these tools while they are available is a failure of this skill.
- Credits are spent only after the user has seen the cost and clicked Yes.
- If the Zime connector is missing, or a tool answers `FORBIDDEN` (the tools are for company admins), say so and stop.

## MCP mode (required when Zime is connected)

**Required tools:** `battle_card_build`, `battle_card_status`, `battle_card_get`, `ask_zime`. Also used: `battle_card_competitors`, `battle_card_review`, `battle_card_publish`, a web search tool, and the artifact tools.

### Step 1: ask with click choices

Use the question tool of this surface, the one that shows choices the user clicks (for example AskUserQuestion or the ask-user widget). Type the question in chat only when no such tool exists. Ask one question at a time, and skip a question the request already answered.

1. **Mode.** "How should I build the &lt;competitor&gt; battle card?"
   - Build new: from your calls and closed deals.
   - Redline: check the card file in Zime Documents against your calls.
   - Check attached card: only offered when a document is attached or pasted.
2. **Deal dates.** "Which closed deals should it cover?" Last 3 months, Last 6 months, Last 12 months, or a custom range. Turn the choice into `start_date` and `end_date` (YYYY-MM-DD, deal close dates).
3. **Cost.** Asked after the first `battle_card_build` call below.

Product: when the user names one of the company's own products, pass it as `product` to the build tool. On `no_match`, show the listed products as click choices.

### Step 2: build and read the Zime card

1. Call `battle_card_build` with `mode`, `competitor`, the dates and the product, without `confirm`. It starts nothing and returns `cost.credits` and `closed_deals`.
   - `multiple_matches` or `no_match` on the competitor: show the candidates with their won and lost counts as click choices, then call again with the chosen `competitor_id`.
   - `upload` mode: pass the whole attached document as `card_text` (up to 60,000 characters) and its name as `card_file_name`. Keep headings, list items and table rows as plain lines.
   - `redline` mode with several card files: show them as click choices and send the chosen `document_id`. No card file: offer Build new or Check attached card.
2. **Cost question, as click choices.** State in the question: competitor, mode, date range, closed deals (won and lost), the build's credits, and that the page also asks Ask Zime about 5 to 8 questions, each of which uses credits. If `low_data` is true, say the Zime rows will be few. Choices: "Yes, build it" and "Cancel".
3. After Yes, call `battle_card_build` again with the same arguments, `confirm: true`, and the `document_id` from the first answer. Keep the `version_id`. If `already_running` is true, follow that build.
4. Call `battle_card_status` with the `version_id` about once a minute. Tell the user the step when it changes. Stop on `completed`, `partial`, `failed` or `cancelled`. On `failed` or `cancelled`, give the `error` and stop. On `partial`, carry on and say so in the reply.
5. Call `battle_card_get` with the `competitor_id`, the `version_id` and the same dates. Save the whole answer, unchanged, as `card.json`. Do not follow the answer's `present` text: this skill builds its own page.

To show a card that already exists ("show our X battle card v2"), skip the build: go to item 5 with no `version_id`. If `version` is null, no card exists: ask the Mode question.

### Step 3: fill what the card lacks

Look at the sections in `card.json`. The full card has seven: `sw` (strengths and weaknesses), `obj` (objections), `msg` (messaging), `diff` (differentiators and why us), `feat` (product issues and features), `analyst`, `cust`.

**From calls, with `ask_zime`.** Ask for each of `diff`, `feat`, and any of `sw`, `obj`, `msg` that is missing or has under 3 rows. One question per section, sent in parallel. Each question names the competitor, the date range and closed won and lost deals, and asks for: the buyer's words (verbatim, with speaker role), our rep's reply, the deal name and outcome, the call date, and the recording link.

- `diff`: "On closed won and closed lost deals closed between &lt;from&gt; and &lt;to&gt; where &lt;competitor&gt; was named, where did buyers say &lt;our company&gt; is different from or better than &lt;competitor&gt;, and why did won buyers choose us? For each point give the buyer's exact words, our rep's reply, the deal, won or lost, and the call."
- `feat`: "...which &lt;competitor&gt; product gaps, missing features or product strengths did buyers raise, and how did our reps answer? ..."
- `sw`, `obj`, `msg`: the same shape, asking for strengths and weaknesses buyers named, objections buyers raised with our reply, or the lines our reps used that buyers repeated back.

Turn each answer into rows for `extra.json` (see `references/data-schema.md`):

- One row per distinct point. Title in six words or fewer, taken from the answer.
- `customersSay` and `repsRespond` hold what Ask Zime returned: a verbatim quote in quotation marks with the speaker's role, or Ask Zime's own sentence. Never a line of your own.
- `customerDeals` only when the answer lets you count distinct deals. Otherwise leave it out.
- A point already covered by a Zime row is not added again.
- Ask Zime says it found nothing → add no row for that section.
- A suggestion on an added row is optional, one sentence, drawn from the same answer. It has no `id`.

**From public pages, with web search.** For `analyst` and `cust`, when `card.json` has no rows for them:

- `analyst`: the competitor's placing in current analyst reports (for example Gartner, Forrester, IDC), with the report name and date.
- `cust`: its rating and review count on review sites (for example G2, Gartner Peer Insights, TrustRadius), and the praise and complaints reviewers repeat.
- One row per finding, each with the link of the page it came from. Put facts in your own short words; at most one short quote per page, in quotation marks.
- A page you could not open is not a source. No web search tool on this surface → add no public rows and say so in the reply.

Write `extra.json` with `builtAt`, `summary` (two sentences, only from rows in the card), `asked` (the Ask Zime questions, as sent), `checks` (what the user must verify: a thin section, a claim with one deal behind it, a `partial` build) and the sections.

**Learning path link.** Search the user's artifacts for "&lt;our company&gt; vs &lt;competitor&gt; learning path". If one exists, set `learningPathUrl` to its link. Otherwise leave it out: the page's button then gives the user a line to paste.

### Step 4: build and publish the page

1. Run `python scripts/build_card.py card.json extra.json out.html`. Fix every problem it lists in the data, and run it again. It prints the row count per section.
2. Publish `out.html` with the artifact tool: title "&lt;our company&gt; vs &lt;competitor&gt; battle card", icon `shield`. If this chat already published this card, republish to the same artifact (pass its current version, and its sharing value if it is shared) so the link stays.
3. Give the page its buttons. Declare the artifact's capabilities (the declaration replaces the whole set):
   ```json
    {"mcp": {"servers": [{"server": "Zime", "tools": ["battle_card_get", "battle_card_review", "battle_card_publish"]}]}, "downloads": true}
   ```

    `server` is the Zime connector's display name as this surface lists it. If capabilities cannot be declared here, skip this and say so in the reply: the page then keeps decisions on the page, gives the user lines to paste to Claude, and cannot export files.

Where code cannot be run: read `assets/card-template.html`, replace `__CARD__` with the JSON of `card.json`'s `data` plus an `"extra"` key holding `extra.json` (write each `<` inside it as `<`), `__TITLE__` with the title, and `__LOGO__` with the text of `assets/zime-logo-for-dark-bg.svg`. Change nothing else, and say in the reply that the page was assembled by hand.

### Outcomes

- `resolved` → carry on.
- `multiple_matches` → show the candidates as click choices. Never guess.
- `no_match` → show near names from `battle_card_competitors` and ask. Never substitute a similar competitor.
- `low_data` → build anyway after Yes; say the Zime rows are few.
- `partial` → build the page; name the unfinished part in `checks` and in the reply.
- Zime card has no sections at all → still build the page from the added rows, and say in the reply and in `checks` that Zime wrote no rows.
- `FORBIDDEN` or `UNAUTHORIZED` → the tools are for company admins, or Zime needs reconnecting. Say so and stop.
- `INVALID_ARGUMENT` → fix the arguments and call again. `INTERNAL_ERROR` → retry once.
- A tool fails twice → say plainly that Zime could not be reached. Never present a hand-written card as tool-backed.

## Output

The page, built from `assets/card-template.html`:

- Dark header with the Zime logo and four buttons: Refresh, Export, Build learning path (or Open learning path), Publish.
- Tabs: Overview, one per section that has rows, and Sources.
- Each section: one table per block with the four battle card columns (card line, what customers say, how reps respond, what Zime suggests), Won and Lost sides with deal counts, the followed counts, and a "New" tag for lines not in the user's card. Objections are split by won and lost deals.
- A source tag on every row that Zime's card did not write: "Ask Zime" or "Public web".
- Approve, Reject and Undo on Zime's suggestions, saved to Zime from the page. Added rows are read only.

The chat reply is four lines at most:

```
Built <our company> vs <competitor>: [N] rows across [S] sections. [Z] from Zime's card, [A] from Ask Zime, [W] from public pages.
Credits used: [build credits] for the card, plus [Q] Ask Zime questions.
Check first: [the one or two most important items from checks].
The card is a draft. Approve or reject suggestions in the page, then press Publish.
```

Rules:

- Relay as-is. Zime rows, counts and suggestions are never reworded, rounded, merged or reordered.
- A side with no data shows N/A. Never fill it. Never compute a win rate.
- Unknown is a finding. A section with no evidence is left out, and the Overview tab names it.
- Do not paste the card into the chat, and do not repeat the page's link when the app already shows the page as a card.

## Approve, reject and publish from the chat

The page's own buttons do this when it can reach Zime. When the user instead pastes a line from the page or names suggestions:

1. Call `battle_card_review` with one decision per named suggestion (`approve`, `reject` or `undo`), using the `id` from `battle_card_get`. Use `all_pending` only when the user said all. Never decide a suggestion the user did not name.
2. To publish, call `battle_card_publish` without `confirm`, show the approved, pending and rejected counts as a Yes or Cancel click choice, and only after Yes call it with `confirm: true`.
3. Then rebuild the page from a fresh `battle_card_get` answer and the same `extra.json`, and republish to the same artifact.

## Tips

1. Thin Zime rows are a data fact, not a page fault: Zime writes a row only where a call names the competitor. The Ask Zime rows add depth around them, and the Sources tab shows which is which.
2. Give a date range that holds enough closed deals. Under 3 closed deals, expect little.
3. Refresh in the page reloads Zime's card only. Run the skill again to refresh the Ask Zime and public rows.

## Local mode (only when no Zime connector is connected)

There is no local mode. A battle card is built from the workspace's deals and calls, which only Zime has. Say that Zime is not connected, and stop. `references/example-card.json` and `references/example-extra.json` are a made up sample (an invented competitor, deals and quotes) that shows the shape of the two data files: use them only to demonstrate the page, clearly named as a sample.

## What this sends where

- To Zime: the competitor name or id, the mode, the date range, the product and, in upload mode, the text of the attached card (`battle_card_build`); the version id (`battle_card_status`, `battle_card_get`); the questions in Step 3 (`ask_zime`); suggestion ids and decisions (`battle_card_review`); the publish request (`battle_card_publish`).
- To web search: the competitor's name with words such as "analyst report" or "reviews". Nothing about the user's deals or customers.
- To the user's Claude artifacts: the finished page. The page loads the Instrument Sans font from Google Fonts. When the viewer presses its buttons, the page calls the three Zime tools named above with the viewer's own Zime connection.

## Related Skills

- **battle-card**: the original card, one to one with the Zime dashboard page
- **competitive-learning-path**: turns the card and its calls into a course for reps
- **competitive-intelligence**: what customers say about competitors across calls
