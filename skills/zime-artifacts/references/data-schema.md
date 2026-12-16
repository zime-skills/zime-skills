# Data file

One JSON object. `build_artifact.py` checks it and fills `counts.quotes_ok` and `counts.quotes_dropped`.

```
{
 "type": "battle_card | playbook | product | learning_path",
 "subject": "Gong",
 "title": "Zime vs Gong battle card",
 "summary": "Two or three plain sentences. Counts in it must match counts below.",
 "built_at": "2026-12-14",
 "change_summary": "First build",
 "range": {"from": "2026-06-14", "to": "2026-12-14"},
 "counts": {"deals": 16, "won": 9, "lost": 7, "calls": 41},
 "checks": ["one line per thing to resolve before sharing"],
 "sections": [
  {"id": "objections", "title": "What buyers say about Gong", "intro": "optional", "kind": "evidence | steps | quiz",
   "items": [
    {"id": "gong-is-cheaper", "title": "Gong is already paid for", "body": "optional, 1 to 2 sentences",
     "deals": 5, "outcome": "won | lost | open", "tags": ["public page: gong.io"], "expect_reply": true,
     "evidence": [
      {"who": "buyer", "qid": "gong-is-cheaper:buyer", "call_id": "212093", "quote": "exact words [...] more", "speaker": "Priya Shah", "call": "Acme pricing review", "date": "2026-09-14", "ts": "12:40"},
      {"who": "rep",   "qid": "gong-is-cheaper:rep",   "call_id": "212093", "quote": "exact words", "speaker": "Sam Lee", "call": "Acme pricing review", "date": "2026-09-14", "ts": "12:58"}]}]},
  {"id": "quiz", "title": "Quiz", "kind": "quiz", "items": [
    {"id": "q1", "title": "Question", "options": ["a", "b", "c"], "answer": 1, "why": "provable from a quote"}]}
 ],
 "sources": [{"call": "title", "date": "2026-09-14", "deal": "Acme renewal", "outcome": "won | lost | open"}]
}
```

## Rules

- `id` values are unique and stable. Use the slug of the title.
- An item needs a `title` or a `body`.
- A quote needs `who`, `quote`, `call`, and a `qid` that matches the verify output. Without a verified match it is dropped.
- `expect_reply: true` shows the rep box with N/A when no verified rep quote exists.
- Keep one build under 240,000 characters. Cut items or quotes first, never the checks.
- `tags` carry the source of anything not from a call, for example `public page: skan.ai`. Public page facts have no `evidence`.
- No em or en dashes anywhere. Use a comma, colon or full stop.
- Sample data in `example.json` is made up. Never copy it into a real build.

