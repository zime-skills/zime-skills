#!/usr/bin/env python3
"""Check every quote against the real transcript text. No model, no credits.

Usage: verify_quotes.py quotes.json transcripts_dir out.json
  quotes.json: [{"id": "...", "call_id": "123", "quote": "words [...] more words"}]
  transcripts_dir: one text file per call, named <call_id>.txt (from get_transcript)
  out.json: [{"id", "call_id", "verified": true|false, "reason"}]
A quote passes only if every piece (split on "[...]") appears in the transcript.
Text is compared after lowercasing, removing punctuation and collapsing spaces.
"""
import json, os, re, sys

def norm(s):
    s = s.lower().replace("’", "'").replace("‘", "'")
    s = re.sub(r"[^a-z0-9' ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def main():
    if len(sys.argv) != 4:
        print(__doc__); sys.exit(2)
    quotes = json.load(open(sys.argv[1]))
    folder, out = sys.argv[2], sys.argv[3]
    cache, res = {}, []
    for q in quotes:
        cid = str(q["call_id"])
        path = os.path.join(folder, cid + ".txt")
        if cid not in cache:
            cache[cid] = norm(open(path).read()) if os.path.exists(path) else None
        text = cache[cid]
        if text is None:
            res.append({"id": q["id"], "call_id": cid, "verified": False, "reason": "transcript not fetched"}); continue
        pieces = [norm(p) for p in re.split(r"\[\.\.\.\]|…", q["quote"]) if norm(p)]
        if not pieces:
            res.append({"id": q["id"], "call_id": cid, "verified": False, "reason": "empty quote"}); continue
        total = sum(len(p.split()) for p in pieces)
        miss = [p for p in pieces if p not in text]
        tiny = [p for p in pieces if len(p.split()) < 2]
        if miss:
            res.append({"id": q["id"], "call_id": cid, "verified": False, "reason": "not found in transcript: " + miss[0][:80]})
        elif total < 4:
            res.append({"id": q["id"], "call_id": cid, "verified": False, "reason": "quote under 4 words, too short to check"})
        elif tiny:
            res.append({"id": q["id"], "call_id": cid, "verified": False, "reason": "a cut piece is a single word, too short to check"})
        else:
            res.append({"id": q["id"], "call_id": cid, "verified": True, "reason": ""})
    json.dump(res, open(out, "w"), indent=1)
    ok = sum(1 for r in res if r["verified"])
    print(f"{ok} of {len(res)} quotes verified")
    for r in res:
        if not r["verified"]:
            print(f"  DROP {r['id']} (call {r['call_id']}): {r['reason']}")

main()
