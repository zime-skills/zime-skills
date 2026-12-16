# Zime context pack

What the review loads before judging. The skill never invents these facts. If an
item is not provided, ask for it once, or mark Gate 1 "unverified".

## The target user to role-play

**The product marketing manager (PMM).** They build content (battle cards,
messaging, objection handling) from tribal knowledge, then have to turn it into
something sales reps can use on a call.

**Zime's pitch to them:** we collect your tribal knowledge and operationalize it,
so your team wins more.

Read as this person: busy, owns the content, answers to sales leadership, judged
by whether reps actually use it. They know their own document well and notice
quickly when their wording is changed or ignored.

EDIT: add the persona details from the persona slides here (job titles, goals,
frustrations, how they work, what a win looks like). Until then, ask the
developer to paste them, and say Gate 1 is unverified for the persona.

## Documents to load

Ask for these. Each one raises the review's quality. Use what is given.

| # | Item | Used for |
|---|---|---|
| 1 | Product-market fit and product-marketing document | Gate 1: the problem and the gap |
| 2 | User persona slides | Gate 1 and the PMM voice |
| 3 | Sales decks | How the product is pitched, the words customers hear |
| 4 | A PDF or export of what has been built so far | Gate 3 and 4 when there is no live link |
| 5 | The transcript of the planning meeting where this skill was discussed | The standard the team wants |
| 6 | Call transcripts from the last 3 to 4 weeks, including the product leader's past feedback to the developer | The style and standard of feedback expected |
| 7 | Zime brand and app palette | Already in [zime-brand-ui.md](zime-brand-ui.md). Update it when the brand changes |
| 8 | Zime copy rules and key terms | Already in [zime-copy.md](zime-copy.md). Add your team's product words there |

If the Zime connector is connected, items 5 and 6 can be pulled with
`list_meetings` and `get_transcript` (see SKILL.md). Never quote a call unless
it came from `get_transcript`.

## Who this review serves

Zime developers building product features. The aim is to catch, in one session,
what a PM would otherwise flag over several rounds: wrong user, unclear use case,
hard to read, wrong columns, wrong words, hidden cost, broken edges.

## The benchmark

A competitor battle card. The first version was accurate and still hard to
consume. The good version was rebuilt so a rep could use it at a glance. Use it
as the reminder that accurate is not enough: the user must be able to read it,
trust it and use it in the moment.

## Style of feedback to match

Direct and specific. Names the exact thing. Says what to change. No filler
praise. Uses the user's voice first, then the product leader's verdict. Past
feedback transcripts (item 6) are the best guide: read them before the first
review and copy their level of detail and directness, not their wording.

## Reuse across the team

Anyone who builds a Zime feature can run this. Anyone can add new rules: when a
PM flags something this skill missed, add a pattern to
[feedback-patterns.md](feedback-patterns.md) with its test and fix.
