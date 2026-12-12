# Default playbook structure

Used as the whole structure when the user gives no document, and as the checklist of sections when they do. The sections follow what published sales playbook guides agree on: who buys, pains, messaging, discovery, objections with proof, competitors, pricing and process.

In every question, replace `<product>`, `<from>` and `<to>`. End every question with: "Give exact words with the speaker's role, the deal or account, won, lost or open, the call date and the recording link. Say plainly if nothing was found."

| # | `key` | `tab` | `title` | Filled from |
|---|---|---|---|---|
| 1 | `buyers` | Who buys | Who buys it | Calls |
| 2 | `pains` | Pains | Pains and triggers | Calls |
| 3 | `value` | Value | Value points and positioning | Public pages, then calls |
| 4 | `discovery` | Discovery | Discovery questions | Calls |
| 5 | `objections` | Objections | Objections and answers | Calls |
| 6 | `proof` | Proof | Proof | Public pages, then calls |
| 7 | `competitors` | Competitors | Competitors that show up | Calls |
| 8 | `pricing` | Pricing | Pricing and packaging talk | Calls |
| 9 | `process` | Process | Sales process by stage | Calls and deals |

The product's one line (hero text, `product.oneLine`) comes from the company's own website, quoted, or from the document.

## Ask Zime question per section

1. **buyers.** "On deals between <from> and <to> where <product> was discussed, which buyer roles joined the calls, and what did each role care about? Count the deals per role."
2. **pains.** "On those deals, which problems or events did buyers say made them look at <product>? Group the same pain together and count the deals."
3. **value.** "On those deals, which benefits of <product> did buyers repeat back or react well to, and which lines did our reps use to describe it?"
4. **discovery.** "On won deals among those, which questions did our reps ask early that got the buyer to describe a real problem or cost? Give the question and the buyer's answer."
5. **objections.** "On those deals, which objections did buyers raise about <product>, and how did our reps answer? Group the same objection together, count the deals, and show a won and a lost example where both exist."
6. **proof.** "On those deals, which customer stories, numbers or references did our reps use for <product>, and how did buyers react?"
7. **competitors.** "On those deals, which competitors or in-house alternatives did buyers name beside <product>, and what did they say about each? Count the deals per competitor."
8. **pricing.** "On those deals, what did buyers say about the price or packaging of <product>, and how did our reps respond?"
9. **process.** "For won deals among those, what happened at each deal stage: who joined, what was shown, and what the buyer asked for next? Use our stage names."

## Row shape per section

- `buyers`: title is the role. Buyer quote shows what the role cares about.
- `pains`, `value`, `competitors`, `pricing`: title is the point. Buyer quotes first, rep replies beside them.
- `discovery`: title is the question. The rep quote is the question as asked; the buyer quote is the answer.
- `objections`: title is the objection in the buyer's words, shortened. Rep quote is the answer that was used. Prefer the answer from a won deal.
- `proof`: title is the story or number. Public rows carry the page link.
- `process`: one row per stage, title is the stage name.

## When a document is given

Keep the document's own section titles in `title` where it has them, and map each to the nearest `key` above. A document section that fits none gets its own `key` (lowercase, hyphens) and sits after the nine. A default section the document lacks is still built from calls, with `inDocument: false`.
