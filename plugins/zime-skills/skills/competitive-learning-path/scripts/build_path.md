Learning path build script. Before running it, copy everything between the \`\`\`python fence below into a new file `scripts/build_path.py` in your working directory, unchanged.



```python
#!/usr/bin/env python3
"""Check a learning path data file and build the page.

Usage: python build_path.py <data.json> <out.html>
Exits 1 and lists every problem if the data does not pass. Fix them and run again.
"""
import datetime
import json
import uuid, re, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = HERE / "assets" / "lms-template.html"
DASH = re.compile("[–—]")
STATUS = {"won", "lost", "open", "customer", "internal"}
SIDES = {"buyer", "rep", "coach"}


def main(src, out):
    d = json.loads(pathlib.Path(src).read_text())
    d["build_id"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d%H%M%S") + "-" + uuid.uuid4().hex[:6]
    err = []
    need = ["subject", "slug", "built", "hero", "opensIntro", "wins", "discovery", "checks", "askPlaceholder", "clips", "coach",
            "path", "scenarios", "quiz", "quizPrompt", "calls", "q", "deals", "obj", "opens", "card"]
    for k in need:
        if k not in d:
            err.append("missing key: " + k)
    if err:
        return fail(err)
    if not re.fullmatch(r"[a-z0-9-]+", d["slug"]):
        err.append("slug must be lowercase letters, digits and hyphens")
    for cid, c in d["calls"].items():
        if len(c) != 5 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", c[0]) or c[3] not in STATUS or not c[4].startswith("https://"):
            err.append("call %s must be [YYYY-MM-DD, title, account, status, https url]" % cid)
    for qid, q in d["q"].items():
        if len(q) != 6 or q[0] not in d["calls"] or not isinstance(q[1], int) or q[4] not in SIDES or not q[5].strip():
            err.append("quote %s must be [call id, seconds, label, speaker, buyer|rep|coach, text] with a known call" % qid)
    ref = lambda ids, where: [err.append("%s names unknown quote %s" % (where, i)) for i in ids if i not in d["q"]]
    for o in d["obj"]:
        ref(o["say"] + o["reply"], "objection " + o["id"])
        if not o["say"]:
            err.append("objection %s has no buyer quote" % o["id"])
    ref([x[1] for x in d["opens"]], "opens")
    ref([x[0] for x in d["clips"]], "clips")
    ref(d["coach"], "coach")
    for s in d["scenarios"]:
        ref(s[4], "scenario " + s[0])
    for dl in d["deals"]:
        if dl["outcome"] not in ("won", "lost") or not dl["url"].startswith("https://"):
            err.append("deal %s needs outcome won|lost and an https url" % dl["name"])
    ids = [t[0] for p in d["path"] for t in p[1]]
    for must in ("qz", "so"):
        if must not in ids:
            err.append("path must include task id %s" % must)
    if len(set(ids)) != len(ids):
        err.append("path task ids must be unique")
    for i, q in enumerate(d["quiz"]):
        if not (0 <= q[2] < len(q[1])):
            err.append("quiz question %d: answer index out of range" % (i + 1))
    # no dashes in our own copy (quotes are verbatim and exempt)
    own = json.loads(json.dumps({k: v for k, v in d.items() if k not in ("q", "calls")}))
    def walk(v, path):
        if isinstance(v, str) and DASH.search(v):
            err.append("dash in our copy at %s: %s" % (path, v[:60]))
        elif isinstance(v, dict):
            [walk(x, path + "." + k) for k, x in v.items()]
        elif isinstance(v, list):
            [walk(x, "%s[%d]" % (path, i)) for i, x in enumerate(v)]
    walk(own, "data")
    if err:
        return fail(err)
    html = TEMPLATE.read_text()
    title = "Zime vs %s learning path" % d["subject"]
    data = json.dumps(d, ensure_ascii=False).replace("<", "\\u003c")
    html = html.replace("__TITLE__", title).replace("__DATA__", data)
    pathlib.Path(out).write_text(html)
    unused = set(d["q"]) - {i for o in d["obj"] for i in o["say"] + o["reply"]} - {x[1] for x in d["opens"]} - {x[0] for x in d["clips"]} - set(d["coach"]) - {i for s in d["scenarios"] for i in s[4]}
    print("built %s: %d calls, %d quotes, %d objections%s" % (out, len(d["calls"]), len(d["q"]), len(d["obj"]),
          ("; quotes not shown anywhere: " + ", ".join(sorted(unused))) if unused else ""))


def fail(err):
    print("data check failed:\n- " + "\n- ".join(err))
    sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

```



&nbsp;