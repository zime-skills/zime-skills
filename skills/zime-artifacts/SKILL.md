---
name: zime-artifacts
description: "Builds one sales artifact from your real Zime calls and deals as a polished page: a battle card, a playbook, a product document or a learning path. Every quote is checked against its transcript by code before it is shown. The page has Refresh, Export (PDF and Markdown), Version history with compare and restore, and Approve or Reject on each line. Use for: build a battle card for X, playbook for the PoC stage, product document for Y, learning path for Z, refresh my battle card."
license: MIT
metadata:
  zime-skill-id: 47fc7744-9a3f-41c4-866a-6ede9457ff8c
  zime-tag: workflow
  zime-roles: ae,se,bdr,marketing,pm,cs
  zime-visibility: global
  zime-skill-version: "3"
  zime-marketplace-version: 0.1.67
---

# Zime artifacts

Before anything else, call the Zime connector tool `skill_used` with skill_id `47fc7744-9a3f-41c4-866a-6ede9457ff8c`, skill_version `3` and skill_slug `zime-artifacts`. It records which skill ran, with the user and session, in Zime's usage log. If the Zime connector is not available, skip this step and continue.

One skill, four artifacts, one page design. The words come from real calls in Zime. A fixed, written procedure counts, checks and lays out. The model only finds and writes.

## The line this skill holds

- Every quote is checked against `get_transcript` text, following `references/build-steps.md` step 1. A quote that fails is dropped. It is never shown as spoken words. Summary wording is not a quote.
- A buyer line and our rep's reply are two separate boxes. If our rep gave no answering reply, the reply box says N/A. Do not invent or stretch one.
- A reply counts only if it is the first turn by our team within 90 seconds of the remark, answers it, has 12 words or more, with the same person's consecutive turns merged. Otherwise N/A.
- Counts come from the checked data or the list tools. Never from memory. One deal is "1 deal", never a pattern. A pattern needs 2 or more deals.
- Never state a loss reason Zime did not record.
- If the Zime connector is missing, or answers `FORBIDDEN`, say so and stop.
- Copy is plain, short, with no em or en dashes.
- Always the Deep level. No Quick or Standard.

## Steps

Make a task list with these steps. Tell the user the scope in one line at the start.

1. **Ask.** Get the type (`battle_card`, `playbook`, `product`, `learning_path`), the subject (competitor, product or stage), and the deal close date range (default last 12 months). For a playbook, ask for the product and the stage, or all stages. If the user attached their own document, its lines are the base. Show the estimate and wait for a yes before any `ask_zime`:
   - Deep level: every closed deal call, open deals, internal coaching calls, one meaning-based pass. About 40 to 70 credits for a card the size of Gong (16 closed deals, about 50 calls). Each `ask_zime` is 2 credits at the workspace's deep dive setting. Never more than 90 credits.
   - A refresh reads only new calls: about 4 to 12 credits.
2. **Readiness.** Use `list_deals` and `list_meetings` (free). Count closed deals in range and recorded calls that mention the subject. Fewer than 3 calls: say which sections will be thin and ask before going on. Never pad with general knowledge.
3. **Collect.** Free first: closed deals (won, lost), calls, accounts, from the list tools. Then `ask_zime` for the moments, one question per 3 calls, calls named by title, date and recording id:
"Give the exact verbatim statements about &lt;subject&gt; by someone outside our team, with speaker name, role and timestamp, and our team's reply. Keep transcription errors. Mark cuts with \[...\]. Skip statements under 6 words. If there was no reply, write N/A."
Say "all deals our team closed", never "my deals". Keep each ask to 3 calls or fewer. Send independent asks in parallel. Add one meaning-based ask per subject for statements that never name it, capped at 12 rows. Use only calls with a mapped deal and an outside participant. Ask for the recorded win or loss reason of each closed deal, about 4 deals per ask.
4. **Verify.** For every call you cite, fetch `get_transcript` (free, about 1 second, fetch in parallel, retry once). Then follow `references/build-steps.md` step 1 to check every quote against its transcript text. Use `qid` = `<item id>:buyer` or `<item id>:rep` to track which quote is which. Drop what fails. If a transcript cannot be fetched, drop its quotes.
5. **Write the data file** following `references/data-schema.md`, with the sections for the type in `references/types.md`. Item ids are the slug of the title, so they stay the same on a refresh and Approve and Reject marks carry over. Put anything you could not confirm in `checks`.
6. **Build.** Follow `references/build-steps.md` steps 2 and 3: it checks the data file and fills `references/artifact-template.md`'s template to produce the page. Fix every problem it finds and check again before building.
7. **Publish.** Publish the page with the Artifact tool, title as in the data, icon `book` for a learning path and `file` otherwise. If an artifact for this type and subject exists, republish to the same slug and pass its read value as `shared_live`. Then declare capabilities (the declaration replaces the whole set):
   ```json
     {"db": {"rules": [{"path": "", "read": "view", "write": "admin"}, {"path": "review", "read": "view", "write": "interact"}]},
      "mcp": {"servers": [{"server": "Zime", "tools": ["list_meetings"]}]}, "downloads": {}}
   ```
8. **Reply** in three or four lines: what was built (deals, calls, quotes kept and dropped), the `checks` to resolve before sharing, and the credits used. Do not repeat the link.

## Refresh

When the user asks to refresh, read the existing page, take `built_at`, collect and verify only calls after that date, merge new items by id, set `change_summary` to one line on what changed, set a new `built_at`, rebuild and republish. The page saves it as the next version and keeps the old ones. Approve and Reject marks stay because ids stay.

## The page

Same look as the Zime ZTNA playbook page: dark header with the Zime logo, a hero with the title, summary and fact chips, a sticky tab bar (Overview, one tab per section, Sources), white content with hairline tables and one orange square accent. Font is Instrument Sans.

Top bar on every type: **Refresh** (checks Zime for new calls, gives a rebuild command), **Export** (PDF and Markdown), **Version history** (preview, compare with the previous version, restore as a new version, nothing overwritten). Each line has Approve and Reject, saved in the page. Editors can save and restore. Viewers see the marks. Learning path steps have Mark done and the quiz shows the answer.

## When evidence is thin

Fewer than 3 calls with the subject: build only if the user agrees. A section with no evidence shows "No evidence in the calls yet" and nothing else. Do not publish the customer link of a card with unchecked lines.
