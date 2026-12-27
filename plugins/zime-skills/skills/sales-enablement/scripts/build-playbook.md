A stored part of the sales enablement page files. Write it out with the steps in references/files.md.



```python
#!/usr/bin/env python3
"""Check the playbook data and build the page.

Usage: python build_playbook.py <playbook.json> <out.html> [--prev <prev.json>]

Exits 1 and lists every problem if the data does not pass (see references/data-schema.md).
Fix the data and run again. Never edit the template or this script to make a file pass.
--prev takes the data (or the artifact_get outline) of the last build and reports which rows
and learning lines are kept, new and dropped. It copies nothing: approvals live in Zime.
"""
import copy
import datetime
import hashlib
import pathlib
import sys
import uuid

@@check@@

HERE = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = HERE / "assets" / "playbook-template.html"
SOURCES = ("doc", "calls", "web")
CHECKS = ("confirmed", "missing", "contradicted", "unused")
DASH = re.compile("[\u2013\u2014]")
KEY = re.compile(r"[a-z][a-z0-9-]{1,30}")
TAKEN = ("overview", "changes", "sources", "stages")  # the page's own tabs
NUM = re.compile(r"\b(\d[\d,]*)\s+(?:closed |won |lost |open |more |other |different )?deals\b", re.I)
WEB_KEYS = ("buyers", "pains", "value", "proof", "competitors", "pricing")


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


def texts(d):
    """Every sentence we wrote, with where it sits: (where, text, is the document's own words)."""
    yield "summary", d.get("summary"), False
    for k, v in ((d.get("stage") or {}).get("brief") or {}).items():
        yield "stage.brief." + k, " ".join(v) if isinstance(v, list) else v, False
    for s in d["sections"]:
        for x in s.get("takeaways") or []:
            yield "%s key points" % s.get("key"), x, False
        for r in s.get("rows") or []:
            where = "%s / '%s'" % (s.get("key"), r.get("title", "?"))
            yield where + " title", r.get("title"), r.get("source") == "doc"
            yield where + " text", r.get("text"), r.get("source") == "doc"
            yield where + " publicNote", r.get("publicNote"), False
            for g in r.get("learning") or []:
                yield where + " learning", g.get("text"), False
            for k in Z_SIDES:
                x = r.get(k) or {}
                yield "%s %s say" % (where, k), x.get("say"), False
                yield "%s %s rep.text" % (where, k), (x.get("rep") or {}).get("text"), False
                for g in x.get("learning") or []:
                    yield "%s %s learning" % (where, k), g.get("text"), False


STOP = set("about after again also asked asks before being between both came come does each every from have heard here into "
           "lost more most name named only open other over same say says side sides some than that their them then there "
           "these they this those when where which while will with without won deal deals call calls buyer buyers "
           "customer customers rep reps team teams".split())


def _stems(text):
    """The words of a text that carry meaning, cut to five letters so 'price' meets 'pricing'."""
    return {w[:5] for w in _norm(text).split() if len(w) > 3 and w not in STOP}


def _row_text(r):
    out = [r.get("title"), r.get("text"), r.get("publicNote")] + [g.get("text") for g in r.get("learning") or []]
    for k in Z_SIDES:
        x = r.get(k) or {}
        out += [x.get("say"), (x.get("rep") or {}).get("text")] + [g.get("text") for g in x.get("learning") or []]
        for q in x.get("quotes") or []:
            out += [q.get("text"), (q.get("reply") or {}).get("text")]
    return " ".join(str(v) for v in out if v)


def check_trace(d, err, warn):
    """Every key point and the summary rest on rows: a competitor named there is in a row, and most words are too."""
    every = [r for s in d["sections"] for r in s.get("rows") or []]
    sets = [("%s key points" % s.get("key"), t, s.get("rows") or []) for s in d["sections"] for t in s.get("takeaways") or []]
    sets += [("summary", t, every) for t in re.split(r"(?<=[.!?])\s+", str(d.get("summary") or "")) if t.strip()]
    for where, line, rows in sets:
        have = " ".join(_row_text(r) for r in rows)
        for name in d.get("competitors") or []:
            if isinstance(name, str) and _norm(name) in _norm(line) and _norm(name) not in _norm(have):
                warn.append("%s: '%s' names %s, but no row there does. Write key points and the summary from rows only" % (where, line, name))
        words = _stems(line)
        if words and len(words & _stems(have)) * 2 < len(words):
            warn.append("%s: '%s' is mostly not in the rows behind it. Rewrite it from a row, or drop it" % (where, line))


def check_depth(d, warn):
    """Evidence that is there but not written up: the page would then show raw quote fragments and no followed bars."""
    for s in d["sections"]:
        for r in s.get("rows") or []:
            for k in Z_SIDES:
                x = r.get(k) or {}
                quotes = x.get("quotes") or []
                # say and rep.text may be empty: the page then shows the quote, or nothing.
                if any((q.get("reply") or {}).get("text") for q in quotes) and not (x.get("rep") or {}).get("followed"):
                    warn.append("%s / %s, %s side: the calls give evidence but rep.followed is empty. Write it from the quotes shown"
                                % (s.get("key"), r.get("title"), k))


def check_playbook(d, err, warn):
    """The checks that only a playbook has. The shared row model is checked by check_model."""
    day = lambda v: bool(Z_DAY.fullmatch(str(v or "")))
    if not str(d.get("company", "")).strip():
        err.append("company is empty")
    if (d.get("subject") or {}).get("type") == "competitor":
        err.append("subject.type cannot be competitor: a page about one competitor is a battle card or a learning path")
    if not day(d.get("builtAt")):
        err.append("builtAt must be YYYY-MM-DD")
    if d.get("mode") not in ("document", "default"):
        err.append("mode must be document or default")
    if d.get("mode") == "document" and not str((d.get("document") or {}).get("name", "")).strip():
        err.append("mode is document, so document.name is needed")
    rng = d.get("range") or {}
    if not (day(rng.get("from")) and day(rng.get("to"))):
        err.append("range.from and range.to are needed, as YYYY-MM-DD: the date range the user picked")
    deal_ids = {x.get("id") for x in d["deals"]}
    for c in d.get("calls") or []:
        if not str(c.get("url", "")).startswith("https://") or (c.get("dealId") and c["dealId"] not in deal_ids):
            err.append("calls: every call read needs a url that starts with https://, and a dealId from deals when it has one")
    stage, stages = d.get("stage"), d.get("stages") or []
    if not (isinstance(stages, list) and all(isinstance(i, str) and i.strip() for i in stages)):
        err.append("stages must be a list of stage names, in pipeline order")
        stages = []
    if stage is not None:
        if not isinstance(stage, dict) or not str(stage.get("name", "")).strip():
            err.append("stage must be an object with name, the deal stage as the company spells it")
        else:
            lab, br = str(stage.get("label", "")).strip(), stage.get("brief")
            if not lab or len(lab) > 24 or re.search(r"[()\d/]", lab):
                err.append("stage.label is needed: the short everyday stage name for headings, such as PoC or MQL, with no numbers or brackets")
            if not isinstance(br, dict) or not str(br.get("goal", "")).strip():
                err.append("stage.brief.goal is needed for a stage playbook: one sentence from the document or the calls")
            for k in ("exit", "joins"):
                if isinstance(br, dict) and k in br and not isinstance(br[k], list):
                    err.append("stage.brief.%s must be a list" % k)
    elif not stages:
        err.append("stages is needed for an all-stage playbook: the deal stage names in pipeline order")
    for k in ("asked", "checks", "competitors"):
        if not isinstance(d.get(k, []), list) or not all(isinstance(i, str) and i.strip() for i in d.get(k, [])):
            err.append("%s must be a list of text" % k)

    for s in d["sections"]:
        key, rows, tk = str(s.get("key", "")), s.get("rows"), s.get("takeaways", [])
        if not KEY.fullmatch(key) or key in TAKEN:
            err.append("section key '%s' must be lowercase letters, digits or hyphens, and not overview, changes, stages or sources" % key)
        if not str(s.get("title", "")).strip():
            err.append("section %s has no title" % key)
        if not isinstance(rows, list):
            err.append("section %s: rows must be a list (use [] when nothing was found)" % key)
            s["rows"] = rows = []
        if not isinstance(tk, list) or not all(isinstance(i, str) and i.strip() for i in tk):
            err.append("section %s: takeaways must be a list of sentences" % key)
        elif len(rows) >= 2 and not tk:
            err.append("section %s: add 2 to 3 takeaways, each drawn from rows of this section" % key)
        last = -1
        for r in rows:
            where = "%s / '%s'" % (key, r.get("title", "?"))
            src, chk, text = r.get("source"), r.get("check"), str(r.get("text", "")).strip()
            sides = [r[k] for k in Z_SIDES if isinstance(r.get(k), dict) and (r[k].get("say") or r[k].get("quotes"))]
            quotes = [q for x in sides for q in x.get("quotes") or []]
            lines = [g for x in sides + [r] for g in x.get("learning") or []]
            if not str(r.get("id", "")).startswith(key + ":"):
                err.append("%s: the row id must start with its section key: %s:" % (where, key))
            if chk is not None and chk not in CHECKS:
                err.append(where + ": check must be confirmed, missing, contradicted or unused")
            if d.get("mode") == "default" and (chk or src == "doc"):
                err.append(where + ": default mode has no document, so no check and no source doc")
            if src == "doc":
                want = "%s:d%s" % (key, hashlib.sha1(text.encode()).hexdigest()[:8])
                if not text:
                    err.append(where + ": a document row needs text, the document's own words")
                elif r.get("id") != want:
                    err.append("%s: a document row's id comes from its text. Use %s" % (where, want))
                if d.get("mode") == "document" and chk not in ("confirmed", "contradicted", "unused"):
                    err.append(where + ": a document row needs check confirmed, contradicted or unused")
            if src == "calls":
                if not quotes:
                    warn.append(where + ": a calls row has no quote on its won, lost or open side. The row is kept; add the call quote that shows it")
                if d.get("mode") == "document" and chk != "missing":
                    err.append(where + ": a calls row in document mode is something the document lacks, so check must be missing")
            if src == "web":
                if not r.get("links") or not text:
                    err.append(where + ": a public web row needs text and the link of the page it came from")
                if sides:
                    err.append(where + ": a public web row has no call quotes")
            if chk in ("confirmed", "contradicted") and not quotes:
                err.append(where + ": check %s needs the call quote that shows it" % chk)
            allowed = ("Add", "Change", "Remove") if chk == "contradicted" else ("Add", "Change")
            if chk in ("missing", "contradicted") and not any(g.get("action") in allowed for g in lines):
                err.append(where + ": check %s needs a learning line with action Add or Change, or Remove on a line the calls disagree with" % chk)
            if r.get("publicNote") and not r.get("links"):
                err.append(where + ": publicNote needs the link of the page it came from")
            # Stage: on every quote, spelled as in stages. Process rows follow the pipeline order.
            for q in quotes:
                if not str(q.get("stage", "")).strip():
                    err.append("%s: every quote needs stage, the deal stage when the call was held" % where)
                elif stage is None and stages and q["stage"] not in stages:
                    err.append("%s: quote stage '%s' is not in stages. Spell it as in stages" % (where, q["stage"]))
            if stage is None and stages and (r.get("stage") or key == "process"):
                if r.get("stage") not in stages:
                    err.append("%s: stage '%s' is not in stages. A process row needs its stage, spelled as in stages" % (where, r.get("stage", "")))
                elif key == "process":
                    if stages.index(r["stage"]) < last:
                        err.append("%s: process rows must follow the pipeline order: %s" % (where, ", ".join(stages)))
                    last = stages.index(r["stage"])
    # A count written inside a sentence must not exceed the playbook's own deal list.
    total = len(d["deals"])
    for where, text, own in texts(d):
        if not own and DASH.search(str(text or "")):
            err.append("%s has an em or en dash. Rewrite the sentence" % where)
        for m in NUM.finditer("" if own else str(text or "")):
            if total and int(m.group(1).replace(",", "")) > total:
                err.append("%s says '%s', more than the %s the playbook counts. Count only deals from the playbook's own deal list, or drop the number" % (where, m.group(0), _n(total, "deal")))
    # Sources must list every question that was sent.
    with_calls = [s["key"] for s in d["sections"] if any(r.get("source") == "calls" for r in s["rows"])]
    asked = d.get("asked") if isinstance(d.get("asked"), list) else []
    if len(asked) < len(with_calls):
        err.append("asked has %s, but %s lines from calls. List every Ask Zime question exactly as sent, second pass and stage questions included" % (_n(len(asked), "question"), _n(len(with_calls), "section") + (" has" if len(with_calls) == 1 else " have")))


def main(src, out, prev=None):
    d, server = from_zime(read_json(src))
    d["kind"] = "playbook"
    if not (server and d.get("build_id")):
        d["build_id"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d%H%M%S") + "-" + uuid.uuid4().hex[:6]
    err, warn = [], []
    if prev and not server:  # a server build keeps Zime's own ids
        d = carry_ids(d, read_json(prev))
    if not isinstance(d.get("deals"), list):
        err.append("deals must be the deal list that artifact_build returned: [{id, name, outcome, url, stage, close}], not counts")
        d["deals"] = []
    zime = d if server else None
    if server:  # the checks run on a copy: the page gets Zime's rows as they are
        d = copy.deepcopy(d)
    check_model(d, err, warn, strict=False)
    if not isinstance(d.get("sections"), list) or not d["sections"]:
        stop(err or ["sections must be a list with at least one section"])
    check_playbook(d, err, warn)
    check_trace(d, err, warn)
    check_depth(d, warn)
    check_build(d, err, warn)
    if server:  # nobody can fix what the server sent, so a broken rule is told and does not stop the page
        if (d["sections"], d["deals"]) != (zime["sections"], zime["deals"]):
            warn.append("some of Zime's rows break the page rules (see the other notes). The page keeps them as Zime sent them")
        warn, err, d = warn + err, [], zime
    if err:
        stop(err)
    lab = (d.get("stage") or {}).get("label")
    title = "%s %splaybook" % (named(d["subject"]), lab + " " if lab else "")
    d["change_summary"] = "First build"
    if prev:
        diff = diff_prev(d, from_zime(read_json(prev))[0])
        d["change_summary"] = diff["summary"]
    try:
        page = inject(TEMPLATE.read_text(encoding="utf-8"), title, d)
    except ValueError as e:
        stop([str(e)])
    pathlib.Path(out).write_text(page, encoding="utf-8")

    rows = [r for s in d["sections"] for r in s["rows"]]
    quotes = [q for r in rows for k in Z_SIDES for q in (r.get(k) or {}).get("quotes") or []]
    count = {k: sum(1 for r in rows if r["source"] == k) for k in SOURCES}
    print("Built %s: %s" % (out, title))
    for s in d["sections"]:
        print("  %-14s %3d %s" % (s["key"], len(s["rows"]), "line" if len(s["rows"]) == 1 else "lines"))
    for w in warn:
        print(("Note: " if server else "Read again: ") + w)
    print("Against the last build: " + diff["summary"] if prev else "First build")
    if prev:
        for part in ("rows", "lines"):
            for k in ("new", "dropped"):
                if diff[part][k]:
                    print("  %s %s: %s" % (k, part, ", ".join(diff[part][k])))
    with_calls = sum(1 for s in d["sections"] if any(r["source"] == "calls" for r in s["rows"]))
    if not server and len(d.get("asked") or []) < 2 * with_calls:
        print("asked lists %s for %s with call lines. The skill sends two per section: check that none is missing." % (_n(len(d.get("asked") or []), "question"), _n(with_calls, "section")))
    if d["mode"] == "document":
        n = {k: sum(1 for r in rows if r.get("check") == k) for k in CHECKS}
        print("Document check: %d missing, %d calls disagree, %d not heard on calls, %d confirmed. The reply must use these numbers." % (n["missing"], n["contradicted"], n["unused"], n["confirmed"]))
    print("Lines by source: " + ", ".join("%s %d (%d%%)" % (k, v, round(v * 100 / (len(rows) or 1))) for k, v in count.items()))
    noweb = [s["title"] for s in d["sections"] if s["key"] in WEB_KEYS and not any(r["source"] == "web" or r.get("publicNote") for r in s["rows"])]
    if noweb and not server:
        print("No public page content in: " + "; ".join(noweb) + ". Run the public research in SKILL.md for these, or name them in checks as 'no public page found'.")
    if not server and not (d.get("product") or {}).get("about"):
        print("product.about is missing: add what the product is, from the company's own product page, with its link.")
    stage = (d.get("stage") or {}).get("name")
    off = sorted({q["stage"] for q in quotes if stage and q["stage"] != stage})
    if off:
        print("Quotes from other stages in a %s playbook: %s. Keep them only where the row says so in text, and name it in checks." % (stage, ", ".join(off)))
    thin = [s["title"] for s in d["sections"] if 0 < len(s["rows"]) < 3]
    if thin and not server:
        print("Thin sections (under 3 lines): " + "; ".join(thin) + ". Run the second pass in SKILL.md for these.")
    empty = [s["title"] for s in d["sections"] if not s["rows"]]
    if empty:
        print("No lines for: " + "; ".join(empty) + ". Name these in checks and in the reply.")


if __name__ == "__main__":
    main(*cli(sys.argv[1:], __doc__))

```



&nbsp;