---
name: enablement-library
description: "Lists every battle card and learning path artifact you can open in Claude, in one place: your own and the ones shared with you, with the competitor, when each last changed, who can see it and its link. Use for \"show all my battle cards\", \"list my learning paths\", \"show all battle card and learning path artifacts\", \"where is the Gong battle card\", \"which learning paths are shared with me\" or \"open my enablement library\". It only lists what already exists; it does not create, edit, share or delete any artifact. Not for building or checking a battle card (use battle-card), and not for building a learning path (use competitive-learning-path)."
license: MIT
metadata:
  zime-skill-id: d657917f-0ac3-4bd9-8221-a1384d432443
  zime-tag: workflow
  zime-roles: ae,se,bdr,marketing,pm,cs
  zime-visibility: global
  zime-skill-version: "1"
  zime-marketplace-version: 0.1.121
---

# Enablement library

Before anything else, call the Zime connector tool `skill_used` with skill_id `d657917f-0ac3-4bd9-8221-a1384d432443`, skill_version `1` and skill_slug `enablement-library`. It records which skill ran, with the user and session, in Zime's usage log. If the Zime connector is not available, skip this step and continue.

Answers "which battle cards and learning paths do I have, and where are they?". Claude's artifact list tool does the real work: it returns every artifact you can open whose title matches. This skill runs the two searches, sorts the results into battle cards and learning paths, and shows them as two tables with links. It does not open, edit, share or delete anything.

## How It Works

```
┌─────────────────────────────────────────────────────────────────┐
│                      ENABLEMENT LIBRARY                          │
├─────────────────────────────────────────────────────────────────┤
│  NO RESOLVE STEP                                                 │
│  The scope is every matching artifact, not one record            │
├─────────────────────────────────────────────────────────────────┤
│  STEP 1: FETCH (artifact list tool)                             │
│  + Search titles for "battle card"                               │
│  + Search titles for "learning path"                             │
│  + Follow every next page until the list ends                    │
├─────────────────────────────────────────────────────────────────┤
│  STEP 2: RETURN (this skill)                                    │
│  + Sort each result into Battle cards, Learning paths or Other   │
│  + Show two tables, newest first, every row with its link        │
│  + Rows are relayed as returned; nothing is merged or dropped    │
├─────────────────────────────────────────────────────────────────┤
│  NOT THIS SKILL (route away)                                     │
│  ✗ Build or check a battle card      → battle-card               │
│  ✗ Build a learning path             → competitive-learning-path │
│  ✗ What buyers say about a rival     → competitive-intelligence  │
├─────────────────────────────────────────────────────────────────┤
│  LOCAL FALLBACK (no artifact list tool)                          │
│  ~ Cannot list. Says so, and works only from links you paste     │
└─────────────────────────────────────────────────────────────────┘
```

## Usage

```
/enablement-library [competitor] [mine | shared]
```

List the battle card and learning path artifacts for what the user's message asks for.

## Routing

- "Build a battle card for Gong" or "check this card against our calls" → `battle-card`.
- "Build my learning path for Gong" or "turn this card into a course" → `competitive-learning-path`.
- "What are buyers saying about Gong" → `competitive-intelligence`.
- A request to delete, share or rename one of the listed artifacts: this skill does not do it. Say so, and tell the user to ask for that action by name in a new message, or to use the page's own Share menu.

## What I Need From You

Nothing is required. Optional:

- A competitor or product name ("Gong", "Celonis") to show only those rows.
- "mine" for only the artifacts you own, or "shared" for only the ones others shared with you.

With no filter, every match is shown.

## MCP mode (required when the artifact list tool is available)

**Required tool:** Claude's artifact list tool. On the artifacts connector it is named `list_artifacts`. Use the name this surface lists; if it is deferred, load it first.

Listing artifacts from memory, from earlier turns of this chat or from an older run of this skill, while the list tool is available, is a failure of this skill. Artifacts are created, renamed, shared and deleted outside this chat, so only a fresh list is correct.

### Step 1: fetch

Call the list tool twice, once per search. Send both calls together.

```
{ "query": "battle card" }
{ "query": "learning path" }
```

- The search ignores case and reads titles and descriptions.
- If a result carries a next-page cursor, call again with that cursor and the same query until none comes back.
- With "shared" from the user, add `"shared_only": true` to both calls.
- A competitor name is not put in the query. Fetch everything, then filter rows by title in Step 2. That keeps the totals correct.

### Step 2: sort

Sort each returned artifact by its title, ignoring case:

- **Battle card:** the title is "&lt;our side&gt; vs &lt;subject&gt; battle card", or it contains "battle card redline".
- **Learning path:** the title contains "learning path".
- **Other:** everything else the search returned (plans, designs, requirement documents, prompt packs, tests). These are not shown as rows.

An artifact that both searches return is listed once. Two artifacts with the same title are two rows: never merge them, and never drop the older one.

For each row, read these fields from the result and nothing else:


| Column          | From                                                                                                                             |
| --------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| Title           | the title, as returned, linked with the returned link                                                                            |
| Subject         | the text after "vs" in the title, up to "battle card" or "learning path". No "vs" in the title → "not stated"                    |
| Owner           | "You" when the result marks it as yours, else "Shared with you"                                                                  |
| Last changed    | the returned change date, as a date. Not returned (shared artifacts) → "not stated"                                              |
| Who can open it | from the result's own sharing note: "Only you", "Your organization", "Public", or the note's wording when it says something else |


### Outcomes

- Both searches return rows → show the two tables.
- One search returns nothing → show the other table, and say "No learning paths found" or "No battle cards found" in place of the empty one.
- Both return nothing → say no battle card or learning path artifacts were found, and name `battle-card` and `competitive-learning-path` as the skills that make them. Never show an artifact with a similar name in their place.
- A competitor filter matches nothing → say so, and show the subjects that do exist.
- A row is marked deleted → keep it, with "Deleted" in the last column.
- The search says it was cut short → say the list may be incomplete.
- An error → retry once. If it fails again, say plainly that the artifact list could not be reached, and offer local mode. Never present a list written from memory as the result.

## Output

```
**Enablement library** · [N] battle cards · [M] learning paths · [today's date]

**Battle cards**

| Battle card | Subject | Owner | Last changed | Who can open it |
|---|---|---|---|---|
| [title, linked] | [subject] | [You / Shared with you] | [date] | [sharing] |

**Learning paths**

| Learning path | Subject | Owner | Last changed | Who can open it |
|---|---|---|---|---|
| [title, linked] | [subject] | [You / Shared with you] | [date] | [sharing] |

_[K] other artifacts mention "battle card" or "learning path" in the title (plans, designs, tests). Ask to see them._

_Source: your Claude artifacts, listed just now._
```

Rules:

- Relay as-is. Titles, dates and links are shown exactly as returned. No renaming, rounding or merging.
- Order each table newest first by last changed. Pinned artifacts come first. Rows with no date go last.
- When several rows share one title, add "(latest)" after the newest and leave the rest unmarked. Do not guess which one is "the real one".
- Add nothing the tool did not return: no summary of a card's content, no counts of deals, no version unless it is in the title.
- Unknown is a finding. Show "not stated", never a guess.
- If the user asks for the other artifacts, show them in a third table with the same columns, titled "Other matches".
- The reply is these tables. Do not open or read any artifact to fill a column.

## Tips

1. Several artifacts can carry the same title, because each build in a new chat makes a new artifact. The "(latest)" mark shows the newest. To keep one link, rebuild in the chat that made the card or path.
2. Name a competitor to cut the list: `/enablement-library Gong`.
3. "Who can open it" tells you if a link works for a colleague. "Only you" means share it from the page's Share menu first.

## Local mode (only when no artifact list tool is available)

The list cannot be built without the tool. Open with: "I can't list your artifacts here, so this covers only the links you paste." Then make the same two tables from the artifact links and titles the user pastes, with "not stated" in every column the user did not give. No links and no tool → say so and stop.

## What this sends where

When the Zime connector is connected, every run first sends the skill's id, version and name, with your Zime user id, email and session, to Zime's usage log (`skill_used`). MCP mode then sends the two search phrases ("battle card", "learning path"), and the shared-only flag if asked for, to Claude's artifact list tool. No call, deal or account data is sent. Local mode reads only the links the user pasted.

## Related Skills

- **battle-card**: builds or checks a competitor battle card from closed deals and calls
- **competitive-learning-path**: turns a battle card into a learning path for reps
- **competitive-intelligence**: what customers say about competitors across calls
