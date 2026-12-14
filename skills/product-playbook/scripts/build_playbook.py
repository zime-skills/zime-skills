import re
#!/usr/bin/env python3
"""Check the playbook data and build the page.

Usage: python build_playbook.py <playbook.json> <out.html>

Exits 1 and lists every problem if the data does not pass (see references/data-schema.md).
Fix the data and run again. Never edit the template or this script to make a file pass.
"""
import json, re, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = HERE / "assets" / "playbook-template.html"
LOGO = HERE / "assets" / "zime-logo-for-dark-bg.svg"
ORIGINS = ("doc", "calls", "web")
FLAGS = ("confirmed", "missing", "contradicted", "unused")
OUTCOMES = ("won", "lost", "open")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
DASH = re.compile("[\u2013\u2014]")
KEY = re.compile(r"[a-z][a-z0-9-]{1,30}")


STAGE = None


def fail(err):
    print("The data has problems:")
    for e in err:
        print(" - " + e)
    sys.exit(1)


def check_quotes(lst, where, side, err):
    if not isinstance(lst, list):
        err.append("%s: %s must be a list" % (where, side))
        return
    for q in lst:
        if not str(q.get("quote", "")).strip():
            err.append("%s: a %s entry has no quote" % (where, side))
        if not str(q.get("deal", "")).strip():
            err.append("%s: a %s quote needs the deal or account it came from" % (where, side))
        if q.get("outcome") and q["outcome"] not in OUTCOMES:
            err.append("%s: outcome must be won, lost or open" % where)
        if STAGE and not str(q.get("stage", "")).strip():
            err.append("%s: this is a %s stage playbook, so each quote needs stage, the deal stage when the call was held" % (where, STAGE))
        if q.get("date") and not DATE.fullmatch(str(q["date"])):
            err.append("%s: quote date must be YYYY-MM-DD" % where)
        if q.get("url") and not str(q["url"]).startswith("https://"):
            err.append("%s: quote url must start with https://" % where)


def main(src, out):
    d = json.loads(pathlib.Path(src).read_text())
    err = []
    for k in ("company", "builtAt", "mode", "product", "sections"):
        if k not in d:
            err.append("missing top-level key: " + k)
    if err:
        return fail(err)
    if not str(d["company"]).strip():
        err.append("company is empty")
    if not isinstance(d["product"], dict) or not str(d["product"].get("name", "")).strip():
        err.append("product.name is missing")
    if not DATE.fullmatch(str(d["builtAt"])):
        err.append("builtAt must be YYYY-MM-DD")
    if d["mode"] not in ("document", "default"):
        err.append("mode must be document or default")
    if d["mode"] == "document" and not (isinstance(d.get("document"), dict) and str(d["document"].get("name", "")).strip()):
        err.append("mode is document, so document.name is needed")
    global STAGE
    stg = d.get("stage")
    STAGE = stg.get("name") if isinstance(stg, dict) else None
    if stg is not None:
        if not isinstance(stg, dict) or not str(stg.get("name", "")).strip():
            err.append("stage must be an object with name, the deal stage as the company spells it")
        else:
            lab = str(stg.get("label", "")).strip()
            if not lab or len(lab) > 24 or re.search(r"[()\d/]", lab):
                err.append("stage.label is needed: the short everyday stage name for headings, such as PoC or MQL, with no numbers or brackets")
            br = stg.get("brief")
            if not isinstance(br, dict) or not str(br.get("goal", "")).strip():
                err.append("stage.brief.goal is needed for a stage playbook: one sentence from the document or the calls")
            for k in ("exit", "joins"):
                if isinstance(br, dict) and k in br and not isinstance(br[k], list):
                    err.append("stage.brief.%s must be a list" % k)
    if "stages" in d and not (isinstance(d["stages"], list) and all(isinstance(i, str) and i.strip() for i in d["stages"])):
        err.append("stages must be a list of stage names, in pipeline order")
    rng = d.get("range")
    if rng and not (DATE.fullmatch(str(rng.get("from", ""))) and DATE.fullmatch(str(rng.get("to", "")))):
        err.append("range.from and range.to must be YYYY-MM-DD")
    for k in ("asked", "checks", "competitors"):
        if not isinstance(d.get(k, []), list) or not all(isinstance(i, str) and i.strip() for i in d.get(k, [])):
            err.append("%s must be a list of text" % k)
    for k in ("summary",):
        if DASH.search(str(d.get(k, ""))):
            err.append("%s has an em or en dash. Rewrite the sentence" % k)

    seen, count = set(), {o: 0 for o in ORIGINS}
    if not isinstance(d["sections"], list) or not d["sections"]:
        err.append("sections must be a list with at least one section")
        return fail(err)
    for s in d["sections"]:
        key = str(s.get("key", ""))
        if not KEY.fullmatch(key) or key in ("overview", "changes", "sources", "stages"):
            err.append("section key '%s' must be lowercase letters, digits or hyphens, and not overview, changes, stages or sources" % key)
        if key in seen:
            err.append("section key '%s' is used twice" % key)
        seen.add(key)
        if not str(s.get("title", "")).strip():
            err.append("section %s has no title" % key)
        tk = s.get("takeaways", [])
        if not isinstance(tk, list) or not all(isinstance(i, str) and i.strip() for i in tk):
            err.append("section %s: takeaways must be a list of sentences" % key)
        if isinstance(s.get("rows"), list) and len(s["rows"]) >= 2 and not tk:
            err.append("section %s: add 2 to 4 takeaways, each drawn from rows of this section" % key)
        if isinstance(s.get("rows"), list) and not s["rows"] and not str(s.get("emptyNote", "")).strip():
            err.append("section %s: rows is empty, so emptyNote is needed: what was asked and that nothing was found" % key)
        if not isinstance(s.get("rows"), list):
            err.append("section %s: rows must be a list (use [] when nothing was found)" % key)
            continue
        for r in s["rows"]:
            where = "%s / '%s'" % (key, r.get("title", "?"))
            if not str(r.get("title", "")).strip():
                err.append("section %s: a row has no title" % key)
            o = r.get("origin")
            if o not in ORIGINS:
                err.append(where + ": origin must be doc, calls or web")
                continue
            count[o] += 1
            flag = r.get("flag")
            if flag is not None and flag not in FLAGS:
                err.append(where + ": flag must be confirmed, missing, contradicted or unused")
            if d["mode"] == "default" and flag:
                err.append(where + ": no flag in default mode (there is no document to check)")
            if d["mode"] == "default" and o == "doc":
                err.append(where + ": origin doc is not allowed in default mode")
            if o == "doc":
                if not str(r.get("docLine", "")).strip():
                    err.append(where + ": a document row needs docLine, the document's own words")
                if d["mode"] == "document" and flag not in ("confirmed", "contradicted", "unused"):
                    err.append(where + ": a document row needs flag confirmed, contradicted or unused")
            if o == "calls":
                if not (r.get("buyers") or r.get("reps")):
                    err.append(where + ": a calls row needs at least one buyer or rep quote")
                if not str(r.get("play", "")).strip():
                    err.append(where + ": a calls row needs play, one or two sentences on what the rep should do or say")
                if not r.get("reps") and not str(r.get("repNote", "")).strip():
                    err.append(where + ": no rep quote, so repNote is needed: what Ask Zime said reps did, or 'No rep reply found on these calls.'")
                if d["mode"] == "document" and flag != "missing":
                    err.append(where + ": a calls row in document mode is something the document lacks, so flag must be missing")
            if o == "web":
                links = r.get("links", [])
                if not links:
                    err.append(where + ": a public web row needs the link of the page it came from")
                if not str(r.get("text", "")).strip():
                    err.append(where + ": a public web row needs text")
                if r.get("buyers") or r.get("reps"):
                    err.append(where + ": a public web row has no call quotes")
            if flag in ("confirmed", "contradicted") and not (r.get("buyers") or r.get("reps")):
                err.append(where + ": flag %s needs the call quote that shows it" % flag)
            if flag in ("missing", "contradicted") and not str(r.get("suggestion", "")).strip():
                err.append(where + ": flag %s needs a suggestion" % flag)
            check_quotes(r.get("buyers", []), where, "buyers", err)
            check_quotes(r.get("reps", []), where, "reps", err)
            for l in r.get("links", []) or []:
                if not str(l.get("url", "")).startswith("https://"):
                    err.append(where + ": every link needs a url that starts with https://")
            if "deals" in r and not isinstance(r["deals"], int):
                err.append(where + ": deals must be a whole number, or left out")
            if r.get("publicNote") and not r.get("links"):
                err.append(where + ": publicNote needs the link of the page it came from")
            rv = r.get("review")
            if rv is not None:
                if not isinstance(rv, dict) or any(k not in ("play", "suggestion") or v not in ("approved", "rejected") for k, v in rv.items()):
                    err.append(where + ': review must be like {"play": "approved", "suggestion": "rejected"}')
            for k in ("title", "suggestion", "text", "play", "repNote", "buyerNote", "publicNote"):
                if o != "doc" and DASH.search(str(r.get(k, ""))):
                    err.append(where + ": %s has an em or en dash. Rewrite the sentence" % k)
    # The count tiles and the rows must tell one story.
    top = d.get("deals") if isinstance(d.get("deals"), dict) else {}
    quoted = {o: set() for o in OUTCOMES}
    for s in d["sections"]:
        for r in s["rows"]:
            for q in (r.get("buyers") or []) + (r.get("reps") or []):
                if q.get("outcome") in quoted and str(q.get("deal", "")).strip():
                    quoted[q["outcome"]].add(str(q["deal"]).strip().lower())
    for o in OUTCOMES:
        if o in top and isinstance(top[o], int) and len(quoted[o]) > top[o]:
            err.append("deals.%s is %d, but the rows quote %d %s deals (%s). Count every deal the page quotes: raise deals.%s, or correct the outcome on those quotes" % (o, top[o], len(quoted[o]), o, ", ".join(sorted(quoted[o])[:6]), o))
    total_deals = sum(v for v in top.values() if isinstance(v, int))
    if total_deals:
        for s in d["sections"]:
            for r in s["rows"]:
                if isinstance(r.get("deals"), int) and r["deals"] > total_deals:
                    err.append("%s / '%s': deals is %d, more than the %d deals the playbook counts. Use only deals from the playbook's own deal list, or leave deals out" % (s["key"], r.get("title", "?"), r["deals"], total_deals))
    # A count written inside a sentence must not exceed the playbook's own total.
    if total_deals:
        NUM = re.compile(r"\b(\d[\d,]*)\s+(?:closed |won |lost |open |more |other |different )?deals\b", re.I)
        def over(where, text):
            for m in NUM.finditer(str(text or "")):
                n = int(m.group(1).replace(",", ""))
                if n > total_deals:
                    err.append("%s says '%s', more than the %d deals the playbook counts. Count only deals from the playbook's own deal list, or drop the number" % (where, m.group(0), total_deals))
        over("summary", d.get("summary"))
        for k, v in ((d.get("stage") or {}).get("brief") or {}).items():
            over("stage.brief." + k, " ".join(v) if isinstance(v, list) else v)
        for s in d["sections"]:
            for x in s.get("takeaways") or []:
                over(s["key"] + " key points", x)
            for r in s["rows"]:
                for k in ("title", "text", "play", "suggestion", "repNote", "buyerNote"):
                    over("%s / '%s' %s" % (s["key"], r.get("title", "?"), k), r.get(k))
    # Sources must list every question that was sent.
    with_calls = [s["key"] for s in d["sections"] if any(r.get("origin") == "calls" for r in s["rows"])]
    asked = [a for a in (d.get("asked") or []) if str(a).strip()]
    if with_calls and len(asked) < len(with_calls):
        err.append("asked has %d questions, but %d sections have lines from calls. List every Ask Zime question exactly as sent, second pass and stage questions included" % (len(asked), len(with_calls)))
    if err:
        return fail(err)

    lab = (d.get("stage") or {}).get("label")
    title = "%s %splaybook" % (d["product"]["name"], lab + " " if lab else "")
    logo = re.sub(r"<\?xml[^>]*\?>", "", LOGO.read_text()).strip()
    page = TEMPLATE.read_text()
    page = page.replace("__TITLE__", title.replace("&", "&amp;").replace("<", "&lt;"))
    page = page.replace("__LOGO__", logo)
    page = page.replace("__DATA__", json.dumps(d, ensure_ascii=False).replace("<", "\\u003c"))
    pathlib.Path(out).write_text(page)
    total = sum(count.values()) or 1
    print("Built %s: %s" % (out, title))
    for s in d["sections"]:
        print("  %-14s %3d lines" % (s["key"], len(s["rows"])))
    if with_calls and len(asked) < 2 * len(with_calls):
        print("asked lists %d questions for %d sections with call lines. The skill sends two per section: check that none is missing." % (len(asked), len(with_calls)))
    if d.get("mode") == "document":
        fl = {k: sum(1 for s in d["sections"] for r in s["rows"] if r.get("flag") == k) for k in ("missing", "contradicted", "unused", "confirmed")}
        print("Document check: %d missing, %d calls disagree, %d not heard on calls, %d confirmed. The reply must use these numbers." % (fl["missing"], fl["contradicted"], fl["unused"], fl["confirmed"]))
    print("Lines by source: " + ", ".join("%s %d (%d%%)" % (k, v, round(v * 100 / total)) for k, v in count.items()))
    WEB_KEYS = ("buyers", "pains", "value", "proof", "competitors", "pricing")
    noweb = [s["title"] for s in d["sections"] if s["key"] in WEB_KEYS and not any(r.get("origin") == "web" or r.get("publicNote") for r in s["rows"])]
    if noweb:
        print("No public page content in: " + "; ".join(noweb) + ". Run the public research in SKILL.md Step 4 for these, or name them in checks as 'no public page found'.")
    if not (d.get("product") or {}).get("about"):
        print("product.about is missing: add what the product is, from the company's own product page, with its link.")
    if STAGE:
        off = sorted({q.get("stage") for s in d["sections"] for r in s["rows"] for q in (r.get("buyers") or []) + (r.get("reps") or []) if q.get("stage") and q.get("stage") != STAGE})
        if off:
            print("Quotes from other stages in a %s playbook: %s. Keep them only where the row says so in text, and name it in checks." % (STAGE, ", ".join(off)))
    thin = [s["title"] for s in d["sections"] if 0 < len(s["rows"]) < 4]
    if thin:
        print("Thin sections (under 4 lines): " + "; ".join(thin) + ". Run the second pass in SKILL.md Step 3 for these before publishing.")
    empty = [s["title"] for s in d["sections"] if not s["rows"]]
    if empty:
        print("No lines for: " + "; ".join(empty) + ". Name these in checks and in the reply.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1], sys.argv[2])
