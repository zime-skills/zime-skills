A stored part of the sales enablement page files. Write it out with the steps in references/files.md.



```python
#!/usr/bin/env python3
"""Check a learning path data file and build the page.

Usage: python build_path.py <data.json> <out.html> [--prev prev.json]
Exits 1 and lists every problem if the data does not pass. Fix the data and run again.
--prev names the data file of the last build: the script then says which row and learning ids
are reused, new and dropped, and puts that line in the page as the change summary.
"""
import copy
import datetime
import pathlib
import sys
import uuid

@@check@@

HERE = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = HERE / "assets" / "lms-template.html"
DASH = re.compile("[\u2013\u2014]")
SLUG = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
NEED = ("company", "subject", "mode", "range", "builtAt", "slug", "hero", "deals", "sections", "clips", "coach", "discovery",
        "path", "scenarios", "quiz", "quizPrompt", "checks", "askPlaceholder")
OLD = ("card", "calls", "q", "obj", "opens", "wins", "built", "opensIntro")
DEFAULT = ("objections", "buyers-say", "win", "lose")
VERBATIM = ("name", "call", "speaker", "stage", "owner", "url", "callUrl")
COURSE = ("deals", "watch", "discovery", "path", "practice", "quiz", "ask", "manager", "sources")  # the page's own tabs


def _n(n, word):
    """A count and its noun: 1 deal, 2 deals."""
    return "%d %s%s" % (n, word, "" if n == 1 else "s")


def from_zime(d):
    """An artifact_get answer made ready: review state comes off the learning lines, because the page reads it from Zime.
    Returns (data, built by the server). A server build also gets its first wording back, so the page's save finds
    the stored version and adds none."""
    if "sections" not in d and isinstance(d.get("data"), dict):
        d = d["data"]
    server = bool(d.get("server_build"))
    if server or isinstance(d.get("version"), dict):
        for s in d.get("sections") or []:
            for r in s.get("rows") or []:
                for holder in [r] + [r.get(k) or {} for k in Z_SIDES]:
                    for g in holder.get("learning") or []:
                        if server and "original" in g:
                            g["text"] = g.pop("original")
                        for k in ("status", "by", "at", "edited"):
                            g.pop(k, None)
    return d, server


def names(d):
    """The page title. A competitor reads "<company> vs <name>"; a product or a topic has no "vs"."""
    sub = d["subject"]
    return ("%s vs %s" % (d["company"], sub["name"]) if sub["type"] == "competitor" else named(sub)) + " learning path"


def quote_ok(q, role):
    """A quote outside the row sections: a clip side, a coaching quote or a role play quote."""
    return (isinstance(q, dict) and str(q.get("text", "")).strip() and str(q.get("speaker", "")).strip() and q.get("role") == role
            and str(q.get("callUrl", "")).startswith("https://") and isinstance(q.get("sec"), int) and Z_DAY.fullmatch(str(q.get("date", ""))))


def check_path(d, err, warn):
    """Checks only the learning path has. The shared row model is checked by check_model."""
    if d.get("kind") != "learning_path":
        err.append("kind must be learning_path")
    for k in OLD:
        if k in d:
            err.append("remove the old key %s: the path reads no battle card and quotes are written inside the rows (references/data-schema.md)" % k)
    miss = [k for k in NEED if k not in d]
    if miss:
        err.append("missing key: " + ", ".join(miss))
        return
    company, sub = str(d["company"]).strip(), d["subject"] or {}
    if not company:
        err.append("company is empty: it is the seller's company name")
    if d["mode"] not in ("default", "document"):
        err.append("mode must be default or document")
    if not Z_DAY.fullmatch(str(d["builtAt"])) or not all(Z_DAY.fullmatch(str((d["range"] or {}).get(k, ""))) for k in ("from", "to")):
        err.append("builtAt, range.from and range.to must be YYYY-MM-DD")
    if not SLUG.fullmatch(str(d["slug"])):
        err.append("slug must be lower case letters, digits and hyphens")
    if not str((d["hero"] or {}).get("title", "")).strip():
        err.append("hero needs a title")
    if not isinstance(d["checks"], list) or any(not isinstance(c, list) or len(c) != 2 or not all(isinstance(x, str) and x.strip() for x in c) for c in d["checks"]):
        err.append("checks must be a list of pairs: [short label, sentence]")
    deals = {x.get("id"): x for x in d["deals"]}
    for x in d["deals"]:
        if x.get("url") and not str(x["url"]).startswith("https://"):
            err.append("deal %s: url must start with https://, or be left out" % x.get("name"))
    # sections and tabs
    keys = [s.get("key") for s in d["sections"]]
    for k in DEFAULT:
        if k not in keys:
            err.append("section %s is missing: a learning path always has objections, buyers-say, win and lose (rows may be empty)" % k)
    for k in keys:
        if k in COURSE or not SLUG.fullmatch(str(k)):
            err.append("section key %r: use lower case letters, digits and hyphens, and none of %s" % (k, ", ".join(COURSE)))
    customers = set()
    for s in d["sections"]:
        for r in s.get("rows") or []:
            where = "%s / %s" % (s.get("key"), r.get("title"))
            for side in Z_SIDES:
                for q in (r.get(side) or {}).get("quotes") or []:
                    if q.get("callType") != "external":
                        err.append("%s: evidence rows take quotes from customer calls only (callType external). An internal or training call goes in coach" % where)
                    if q.get("role") == "customer":
                        customers.add(str(q.get("speaker", "")).strip())
            for key, side, word in (("win", "won", "wins"), ("lose", "lost", "losses")):
                if s.get("key") == key and not (r.get(side) or {}).get("quotes"):
                    warn.append("%s: a row in %s has no %s side with a quote. The row is kept; add the call quote that shows it" % (where, key, side))
    # coaching: internal calls only, and nobody is both a coach and a customer
    for i, q in enumerate(d["coach"]):
        if not quote_ok(q, "coach") or q.get("callType") != "internal":
            err.append("coach[%d]: a coaching quote needs text, speaker, role coach, callType internal, callUrl, sec and date" % i)
        elif str(q["speaker"]).strip() in customers:
            err.append("coach[%d]: %s is a customer on another quote. One speaker has one side" % (i, q["speaker"]))
    # watch: a buyer line and the rep reply from the same call
    for i, c in enumerate(d["clips"]):
        b, r = (c or {}).get("buyer"), (c or {}).get("rep")
        if not str((c or {}).get("title", "")).strip() or not quote_ok(b, "customer") or not quote_ok(r, "rep"):
            err.append("clips[%d]: a clip needs a title, a buyer quote (role customer) and a rep quote (role rep), each with text, speaker, callUrl, sec and date" % i)
        elif b["callUrl"] != r["callUrl"] or r["sec"] <= b["sec"]:
            err.append("clips[%d]: the buyer line and the rep reply must come from one call, the reply after the buyer line" % i)
        elif b.get("dealId") not in deals:
            err.append("clips[%d]: dealId %r is not in deals" % (i, b.get("dealId")))
    for i, s in enumerate(d["scenarios"]):
        if not isinstance(s, list) or len(s) != 5 or any(not isinstance(q, dict) or not str(q.get("text", "")).strip() or not str(q.get("callUrl", "")).startswith("https://") for q in s[4]):
            err.append("scenarios[%d] must be [id, title, setup, [good looks like], [quotes with text, speaker, role and callUrl]]" % i)
    # path
    tabs, ids = set(keys) | set(COURSE), []
    for ph in d["path"]:
        for t in (ph or {}).get("tasks") or []:
            ids.append(t.get("id"))
            url, tab, name = t.get("url"), t.get("tab"), str(t.get("title", ""))
            if url and not str(url).startswith("https://"):
                err.append("path task %s: url must start with https://" % t.get("id"))
            if (tab == "watch" or name.lower().startswith("watch")) and not url:
                err.append("path task %s: a watch task needs url, the recording link with ?t=, so the rep opens the call" % t.get("id"))
            elif tab and tab not in tabs:
                err.append("path task %s: tab %r is not a tab of this page" % (t.get("id"), tab))
    for must in ("qz", "so"):
        if must not in ids:
            err.append("path must include task id %s" % must)
    tasks = [t for ph in d["path"] for t in (ph or {}).get("tasks") or []]
    clips = [t for t in tasks if t.get("tab") == "watch" or str(t.get("title", "")).lower().startswith("watch")]
    if len(tasks) < 8:
        warn.append("path has %d tasks for 30 days. Add a task for each section, each clip and each role play" % len(tasks))
    if d.get("objections") and not any(str(t.get("title", "")).lower().startswith("role") for t in tasks):
        warn.append("no role play task on the path. Add one per objection")
    if (d.get("clips") or []) and len(clips) < len(d.get("clips") or []):
        warn.append("path has %d clip tasks, the page has %d clips" % (len(clips), len(d.get("clips") or [])))
    if len(set(ids)) != len(ids):
        err.append("path task ids must be unique")
    # quiz
    right = []
    for i, q in enumerate(d["quiz"]):
        if not isinstance(q, list) or len(q) != 3 or not isinstance(q[1], list) or len(q[1]) < 2 or not isinstance(q[2], int) or not 0 <= q[2] < len(q[1]):
            err.append("quiz question %d: answer index out of range. Use [question, [options], index of the right option]" % (i + 1))
        else:
            right.append(q[2])
    if len(right) >= 4 and max(right.count(x) for x in set(right)) * 2 > len(right):
        err.append("quiz: more than half of the right answers sit in one position. Move them around")
    # our own copy: no dashes, and the seller is the company, never Zime (quotes and names from Zime are exempt)
    def walk(v, path):
        if isinstance(v, str):
            if DASH.search(v):
                err.append("dash in our copy at %s: %s" % (path, v[:60]))
            if company.lower() != "zime" and re.search(r"\bzime vs\b", v, re.I):
                err.append("%s says 'Zime vs': the seller is %s. Write the subject name alone" % (path, company))
        elif isinstance(v, dict):
            for k, x in v.items():
                # left as given: names, what a speaker said, and the words of the user's document
                if k not in VERBATIM and not (k == "text" and "speaker" in v) and not (k in ("title", "text") and v.get("source") == "doc"):
                    walk(x, path + "." + k)
        elif isinstance(v, list):
            for i, x in enumerate(v):
                walk(x, "%s[%d]" % (path, i))
    walk(d, "data")
    shown = {q.get("dealId") for s in d["sections"] for r in s.get("rows") or [] for side in Z_SIDES for q in (r.get(side) or {}).get("quotes") or []}
    shown |= {(c.get("buyer") or {}).get("dealId") for c in d["clips"] if isinstance(c, dict)}
    for x in d["deals"]:
        if x.get("id") not in shown:
            warn.append("deal %s has no quote on the page, so it gets no deal card. Read its calls, or drop it from the deal list" % x.get("name"))
    won = [q.get("callUrl") for s in d["sections"] for r in s.get("rows") or [] for q in (r.get("won") or {}).get("quotes") or []]
    if len(won) > 1 and len(set(won)) == 1:
        warn.append("every quote from a won deal comes from one call. Read more calls of the won deals, or say so in checks")


def main(argv):
    src, out, prev = cli(argv, __doc__)
    d, server = from_zime(read_json(src))
    zime = d if server else None
    if server:  # the checks run on a copy: the page gets Zime's rows as they are
        d = copy.deepcopy(d)
    err, warn = [], []
    check_path(d, err, warn)
    check_model(d, err, warn, strict=False)
    check_build(d, err, warn)
    # A server build: nobody can fix what the server sent, so only data that is not a whole page stops it.
    if server and not any(e.startswith(("missing key", "sections is missing")) for e in err):
        if (d["sections"], d["deals"]) != (zime["sections"], zime["deals"]):
            warn.append("some of Zime's rows break the page rules (see the other notes). The page keeps them as Zime sent them")
        warn, err, d = warn + err, [], zime
    for w in warn:
        print(("Note: " if server else "warning: ") + w)
    if err:
        stop(err)
    if not (server and d.get("build_id")):
        d["build_id"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d%H%M%S") + "-" + uuid.uuid4().hex[:6]
    d["change_summary"] = diff_prev(d, from_zime(read_json(prev))[0])["summary"] if prev else "First build"
    print(("Against the last build: " if prev else "") + d["change_summary"])
    try:
        page = inject(TEMPLATE.read_text(encoding="utf-8"), names(d), d)
    except ValueError as e:
        stop([str(e)])
    pathlib.Path(out).write_text(page, encoding="utf-8")
    rows = [r for s in d["sections"] for r in s.get("rows") or []]
    print("Built %s: %s, %s, %s, %s" % (out, names(d), _n(len(d["deals"]), "deal"), _n(len(d["sections"]), "section"), _n(len(rows), "row")))


if __name__ == "__main__":
    main(sys.argv[1:])

```



&nbsp;