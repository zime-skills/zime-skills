#!/usr/bin/env python3
"""Build one artifact page from a data file.

Usage: build_artifact.py data.json out.html [--quotes verified.json]
  --quotes: output of verify_quotes.py. Quotes not marked verified are dropped.
Checks the data, counts what is shown, and writes a self-contained page.
Exit code 1 lists problems to fix. Exit 0 prints a summary.
"""
import json, os, re, sys

KINDS = {"battle_card", "playbook", "product", "learning_path"}
HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "assets", "artifact-template.html")
LOGO = os.path.join(HERE, "..", "assets", "zime-logo.svg")
MAX_DATA = 240000

def walk_strings(o, path=""):
    if isinstance(o, str):
        yield path, o
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from walk_strings(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            yield from walk_strings(v, f"{path}[{i}]")

def main():
    args = [a for a in sys.argv[1:]]
    qpath = None
    if "--quotes" in args:
        i = args.index("--quotes"); qpath = args[i + 1]; del args[i:i + 2]
    if len(args) != 2:
        print(__doc__); sys.exit(2)
    d = json.load(open(args[0]))
    problems = []
    for k in ("type", "subject", "title", "summary", "built_at", "sections"):
        if not d.get(k):
            problems.append(f"missing {k}")
    if d.get("type") not in KINDS:
        problems.append(f"type must be one of {sorted(KINDS)}")
    verified = None
    if qpath:
        verified = {r["id"]: r for r in json.load(open(qpath))}
    seen, ok, dropped, calls = set(), 0, 0, set()
    for s in d.get("sections", []):
        if not s.get("id") or not s.get("title"):
            problems.append("a section needs id and title")
        keep = []
        for it in s.get("items", []):
            iid = it.get("id")
            if not iid or iid in seen:
                problems.append(f"item id missing or repeated: {iid}")
            seen.add(iid)
            if s.get("kind") != "quiz" and not (it.get("title") or it.get("body")):
                problems.append(f"item {iid} has no title or body")
            ev = []
            for e in it.get("evidence", []):
                if e.get("who") not in ("buyer", "rep") or not e.get("quote") or not e.get("call"):
                    problems.append(f"evidence on {iid} needs who, quote and call")
                    continue
                if verified is not None:
                    key = e.get("qid") or f"{iid}:{e['who']}"
                    r = verified.get(key)
                    if not r or not r["verified"]:
                        dropped += 1
                        print(f"  dropped quote {key}: {(r or {}).get('reason', 'not in verify output')}")
                        continue
                    e["verified"] = True
                elif not e.get("verified"):
                    dropped += 1
                    print(f"  dropped quote on {iid}: not marked verified")
                    continue
                ok += 1
                if e.get("call_id"):
                    calls.add(str(e["call_id"]))
                ev.append(e)
            it["evidence"] = ev
            keep.append(it)
        s["items"] = keep
    for path, text in walk_strings(d):
        if chr(0x2014) in text or chr(0x2013) in text:
            problems.append(f"dash character in {path}: {text[:50]}")
    c = d.setdefault("counts", {})
    c["quotes_ok"], c["quotes_dropped"] = ok, dropped
    if "calls" not in c and calls:
        c["calls"] = len(calls)
    raw = json.dumps(d, ensure_ascii=False, separators=(",", ":"))
    if len(raw) > MAX_DATA:
        problems.append(f"data is {len(raw)} characters, over the {MAX_DATA} version history limit. Cut items or quotes.")
    if problems:
        print("PROBLEMS:"); [print(" -", p) for p in problems]; sys.exit(1)
    html = open(TEMPLATE).read()
    safe = raw.replace("<", "\\u003c")
    html = html.replace("__TITLE__", re.sub(r"[<>&]", "", d["title"])).replace("__LOGO__", open(LOGO).read()).replace("__DATA__", safe)
    open(args[1], "w").write(html)
    items = sum(len(s["items"]) for s in d["sections"])
    print(f"built {args[1]}: {len(d['sections'])} sections, {items} items, {ok} quotes kept, {dropped} dropped, {len(raw)} data chars")

main()
