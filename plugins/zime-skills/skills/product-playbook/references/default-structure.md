# Default playbook structure

Used as the whole structure when the user gives no document, and as the checklist of sections when they do. The sections follow what published sales playbook guides agree on: who buys, pains, messaging, discovery, objections with proof, competitors, pricing and process.

In every question, replace `<product>`, `<from>` and `<to>`, and ask for the deal stage at the time of each call. For a one-stage playbook, limit every question to calls held in that stage (see SKILL.md Step 3). End every question with: "Give up to 8 distinct points, each with up to 3 exact quotes, the speaker's role, the deal or account, won, lost or open, the call date and the recording link. Say plainly if nothing was found."

| # | `key` | `tab` | `title` | Filled from |
|---|---|---|---|---|
| 1 | `buyers` | Who buys | Who buys it | Calls, then public pages |
| 2 | `pains` | Pains | Pains and triggers | Calls, then public pages |
| 3 | `value` | Value | Value points and positioning | Public pages, then calls |
| 4 | `discovery` | Discovery | Discovery questions | Calls |
| 5 | `objections` | Objections | Objections and answers | Calls |
| 6 | `proof` | Proof | Proof | Public pages, then calls |
| 7 | `competitors` | Competitors | Competitors that show up | Calls, then competitor pages |
| 8 | `pricing` | Pricing | Pricing and packaging talk | Calls, then public pricing page |
| 9 | `process` | Process | Sales process by stage | Calls and deals |

What the product is (`product.about`, shown on Overview) comes from the company's own product page, with its link. The page shows no tagline.

## Ask Zime questions per section

Each section has a buyer question (a) and a rep question (b). Ask both.

1. **buyers.** (a) "On deals between <from> and <to> where <product> was discussed, which buyer roles joined the calls, and what did each role say they care about? Count the deals per role." (b) "For each of those roles, how did our reps tailor what they showed or said?"
2. **pains.** (a) "On those deals, which problems or events did buyers say made them look at <product>? Group the same pain together and count the deals." (b) "When buyers named those pains, what did our reps say or show in reply?"
3. **value.** (a) "On those deals, which benefits of <product> did buyers repeat back or react well to?" (b) "Which lines or demos did our reps use to describe <product>, and which got a positive reaction?"
4. **discovery.** (a) "On those deals, which questions did our reps ask in the first or second call about the buyer's current process, tools, team or goals? List the questions as asked, even where the answer was short." (b) "Which of those questions got the buyer to describe a real problem or cost? Give the buyer's answer."
5. **objections.** (a) "On those deals, which objections, doubts or complaints did buyers raise about <product>? Group the same objection together and count the deals, won and lost." (b) "For each of those objections, what exactly did our rep say or do in reply, and what happened next on the deal?"
6. **proof.** (a) "On those deals, which customer stories, numbers or references did our reps use for <product>?" (b) "How did buyers react to each, and which results did existing customers report on calls?"
7. **competitors.** (a) "On those deals, which competitors or in-house alternatives did buyers name beside <product>, and what did they say about each? Count the deals per competitor." (b) "How did our reps position <product> against each?"
8. **pricing.** (a) "On those deals, what did buyers say or ask about the price, packaging or limits of <product>?" (b) "How did our reps explain or defend the price?"
9. **process.** (a) "For won deals among those, what happened at each deal stage: who joined, what was shown, and what the buyer asked for next? Use our stage names." (b) "What did our reps do to move the deal from each stage to the next?"

## Row shape per section

- `buyers`: title is the role. Buyer quote shows what the role cares about.
- `pains`, `value`, `competitors`, `pricing`: title is the point. Buyer quotes first, rep replies beside them.
- `discovery`: title is the question. The rep quote is the question as asked; the buyer quote is the answer.
- `objections`: title is the objection in the buyer's words, shortened. Rep quote is the answer that was used. Prefer the answer from a won deal.
- `proof`: title is the story or number. Public rows carry the page link.
- `process`: one row per stage, title is the stage name.

## When a document is given

Keep the document's own section titles in `title` where it has them, and map each to the nearest `key` above. A document section that fits none gets its own `key` (lowercase, hyphens) and sits after the nine. A default section the document lacks is still built from calls, with `inDocument: false`.
