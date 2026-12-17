---
name: competitive-learning-path
description: "Builds a competitive learning path (seller LMS) for one competitor or product from the Zime calls and closed deals behind its battle card, and publishes it as a new page in the onboarding hub design. Use for \"build my learning path for Gong\", \"competitive learning path\", \"turn this battle card into a course\", \"LMS for deals where X shows up\", or when a battle card was just built in this chat or its link is pasted and the user asks for a learning path."
license: MIT
metadata:
  zime-skill-id: b2335d0f-37f3-4f03-8cd6-3129eb1251a6
  zime-tag: workflow
  zime-roles: ae,se,bdr,marketing,pm,cs
  zime-visibility: global
  zime-skill-version: "9"
  zime-marketplace-version: 0.1.74
---

# Competitive learning path

Before anything else, call the Zime connector tool `skill_used` with skill_id `b2335d0f-37f3-4f03-8cd6-3129eb1251a6`, skill_version `9` and skill_slug `competitive-learning-path`. It records which skill ran, with the user and session, in Zime's usage log. If the Zime connector is not available, skip this step and continue.

A battle card is the summary. This skill builds the course from what sits under it: the closed won and lost deals in the date range, every call where the competitor or product came up, what buyers said word for word, how our reps answered, and our internal coaching. The page follows the Zime onboarding hub format: the subject on our calls, Watch, Talk track, a 30 day path, Practice, Quiz, Ask, Manager view and Sources.

`references/example.json` is a made up sample (an invented competitor, accounts, people and quotes) that shows the shape of the data file. A real path should be deeper: more calls and more quotes per objection.

## Design

`assets/lms-template.md`is the onboarding hub design: dark header and hero, sticky tabs, white content, hairline rows, 6px corners, one square accent. Do not restyle it, swap fonts or colours, or add sections it does not have. The page is shared with the page's own Share menu, and the Manager view tab shows the owner and editors each rep's progress.

## The line this skill holds

- Every quote, count, deal and outcome comes from Zime tools in this session. Nothing from memory, the web or the battle card text alone.
- Quotes are verbatim. Keep transcription errors. Mark cuts with `[...]`. If Zime says a speaker is disputed, leave the quote out or say so.
- Never state a loss reason Zime did not record. Never say a deal was lost to the competitor unless a recorded reason says so.
- Rep claims about price, accuracy or win records go in `checks`, not into the lessons as fact.
- If the Zime connector is missing or answers `FORBIDDEN`, say so and stop.

## Steps

Make a task list with these steps. The user may be away: tell them the scope in one line at the start, and send findings that change the result (count mismatches, misattributions) as soon as you have them.

1. **Scope.** Get the subject (competitor, or one of our products) and the deal close date range. If a battle card was built or opened earlier in this chat, use the latest one: its competitor and date range. If the user pasted a battle card artifact link, read that card for both. Otherwise use what the user said, else the last 12 months. Call `battle_card_get` for the subject (with the range) to get the card's counts, version and lines; if there is no card, carry on without one and leave `card.version` null.
2. **Closed deals.** Ask `ask_zime`: "Which deals that were closed won or closed lost with a close date between &lt;from&gt; and &lt;to&gt; had &lt;subject&gt; mentioned on any call? Give only a table: deal name, account, won or lost, close date, and the call titles and dates where &lt;subject&gt; came up." Compare with the card's counts. A gap goes in `checks`.
3. **All calls.** Ask `ask_zime` to list every recorded call where &lt;subject&gt; was mentioned, from 3 months before &lt;from&gt; to &lt;to&gt;: call title, date, account, deal, one line on what was said. This gives open deals, customers and internal coaching calls.
4. **Verbatim exchanges.** Batch 3 to 6 calls per `ask_zime` question, naming each call by title, date and recording id: "Give the exact verbatim statements about &lt;subject&gt; with speaker names, role and timestamps, and our rep's exact reply, from these calls: ...". Do the closed deals first, then the strongest open or customer calls, then internal calls ("what guidance did the team give on positioning against &lt;subject&gt;"). Send independent questions in parallel. For each closed deal, also ask for the recorded loss or win reason.
5. **Check the card.** Ask `ask_zime` for the call behind each card line. If a line is attributed to the wrong side (for example a rep's demo words recorded as a buyer's), add it to `checks`.
6. **Write the data file** following `references/data-schema.md`. Group quotes into objections (what buyers said, how reps answered, do and don't), openings (gaps buyers name), where we win, discovery questions from what worked or what coaching recommended, role plays "Based on &lt;account&gt; (&lt;outcome&gt;)", and a quiz whose every answer is provable from a quote. Keep our copy short, plain and free of em and en dashes. Be crisp: page headings and titles are plain labels of 1 to 4 words with no subtitle or helper line; each point appears once; one quote or line per point unless a second adds new information; put every doubt in `checks`, not in the lessons.
7. **Build.** Copy the fenced code in scripts/build\_path.md into a new file scripts/build\_path.py, and the fenced code in assets/lms-template.md into a new file assets/lms-template.html, both verbatim, in your working directory. Then run `python scripts/build_path.py data.json out.html`. Fix every problem it lists and run it again. It names quotes you collected but never showed: use the good ones or drop them.
8. **Look.** If Playwright is available, screenshot the subject tab, Talk track with one objection open, and Sources at 1200 and 390 px wide. Fix overflow or clipped text.
9. **Publish.** Have the Artifact tool publish `out.html` with title "Zime vs &lt;subject&gt; learning path" and icon `book`. If a path for this subject already exists (search the user's artifacts by that title), republish to the same slug so links people already have keep working (if it is already shared, pass its current read value as `shared_live`). Then declare the page's capabilities (the declaration replaces the whole set, so send all of it; `downloads` lets Export save, `mcp` lets Refresh check Zime):
   ```json
        {"db": {"rules": [{"path": "", "read": "view", "write": "admin"}, {"path": "progress", "read": "admin", "write": "admin"},
          {"path": "progress/{self}", "read": "view", "write": "interact"}, {"path": "signoffs", "read": "view", "write": "admin"}]},
         "user": {"scopes": ["profile"]}, "sample": {}, "downloads": {},
        "mcp": {"servers": [{"server": "Zime", "tools": ["list_meetings", "artifact_publish"]}]}}
   ```
   ```
   Version history saves itself: the first time an editor opens the page after a build, the page stores that build as the next version (v1, v2 and so on) in its own database. End the reply with one line asking the user to open the page once so this build is saved as a version. Say that Publish to Zime saves the path in Zime Documents as a PDF, that only company admins can do it, and that anyone else is told to ask their admin. A rebuild must update the same page (same title) to keep adding versions.
   ```
10. **Reply** in three or four lines: what was built (deals, calls, quotes), the `checks` the user should resolve before reps use it, and two things the manager does next on the page: share it with reps from the page's own Share menu, and paste each Zime role play link on the Practice tab. Do not repeat the link; the artifact card shows it. Do not edit the battle card.

## When evidence is thin

Fewer than 3 calls with the subject: build anyway only if the user agrees, say which tabs will be thin, and never pad with general knowledge. No closed deals in range: say so, build from open and customer calls, and label the deals section accordingly in `card` and `checks`.
