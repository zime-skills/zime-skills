#!/usr/bin/env python3
"""Check the battle card data and build the page.

Usage: python build_card.py <card.json> <extra.json> <out.html>

card.json   the answer of battle_card_get, saved as returned (the whole answer or only its "data").
extra.json  the rows this skill adds from Ask Zime and the public web (see references/data-schema.md).
            Pass "-" when there are none.

Exits 1 and lists every problem if the data does not pass. Fix the data and run again.
Never edit the template or this script to make a file pass.
"""
import json, re, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = HERE / "assets" / "card-template.html"
LOGO = HERE / "assets" / "zime-logo-for-dark-bg.svg"
SECTIONS = ["sw", "obj", "msg", "diff", "feat", "analyst", "cust"]
CALL_SECTIONS = ["sw", "obj", "msg", "diff", "feat"]
NAMES = {"sw": "strengths and weaknesses", "obj": "objections", "msg": "messaging", "diff": "differentiators and why us",
         "feat": "product issues and features", "analyst": "analyst perspective", "cust": "customer perspective"}
SIDES = ("won", "lost", "open")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


def fail(err):
    print("The data has problems:")
    for e in err:
        print(" - " + e)
    sys.exit(1)


def check_card(d, err):
    if not isinstance(d.get("competitor"), dict) or not str(d["competitor"].get("name", "")).strip():
        err.append("card: competitor.name is missing")
    if not isinstance(d.get("closedDeals"), dict):
        err.append("card: closedDeals is missing")
    if not isinstance(d.get("sections"), list):
        err.append("card: sections must be a list (use [] when Zime returned none)")
        return
    for s in d["sections"]:
        for b in s.get("blocks", []):
            for r in b.get("rows", []):
                if "origin" in r and r["origin"] != "zime":
                    err.append("card: row '%s' carries origin '%s'. Rows you add go in extra.json, not card.json" % (r.get("title"), r["origin"]))


def check_extra(x, err):
    if not DATE.fullmatch(str(x.get("builtAt", ""))):
        err.append("extra: builtAt must be YYYY-MM-DD")
    url = x.get("learningPathUrl")
    if url and not str(url).startswith("https://"):
        err.append("extra: learningPathUrl must start with https:// or be left out")
    for k in ("asked", "checks"):
        if not isinstance(x.get(k, []), list) or not all(isinstance(i, str) and i.strip() for i in x.get(k, [])):
            err.append("extra: %s must be a list of sentences" % k)
    for s in x.get("sections", []):
        key = s.get("key")
        if key not in SECTIONS:
            err.append("extra: section key '%s' is not one of %s" % (key, ", ".join(SECTIONS)))
            continue
        for b in s.get("blocks", []):
            if not b.get("id") or not b.get("title"):
                err.append("extra: a block in section %s needs an id and a title" % key)
            for r in b.get("rows", []):
                where = "extra row '%s' (%s)" % (r.get("title", "?"), key)
                if not str(r.get("title", "")).strip():
                    err.append("extra: a row in section %s has no title" % key)
                origin = r.get("origin")
                if origin not in ("ask", "web"):
                    err.append(where + ": origin must be ask or web")
                links = r.get("links", [])
                if not isinstance(links, list) or any(not str(l.get("url", "")).startswith("https://") for l in links):
                    err.append(where + ": every link needs a url that starts with https://")
                if origin == "web":
                    if key not in ("analyst", "cust"):
                        err.append(where + ": public web rows belong in analyst or cust only")
                    if not links:
                        err.append(where + ": a public web row needs the link of the page it came from")
                    if not str(r.get("text", "") or r.get("sub", "")).strip():
                        err.append(where + ": a public web row needs text or sub")
                    if any(k in r for k in SIDES):
                        err.append(where + ": a public web row has no won, lost or open side")
                if origin == "ask":
                    if key not in CALL_SECTIONS:
                        err.append(where + ": Ask Zime rows belong in %s only" % ", ".join(CALL_SECTIONS))
                    sides = [k for k in SIDES if k in r]
                    if not sides and not str(r.get("text", "")).strip():
                        err.append(where + ": an Ask Zime row needs a won, lost or open side, or text")
                    for k in sides:
                        side = r[k]
                        if not str(side.get("customersSay", "") or side.get("repsRespond", "")).strip():
                            err.append(where + ": the %s side needs customersSay or repsRespond" % k)
                        for n in ("customerDeals", "repDeals"):
                            if n in side and not isinstance(side[n], int):
                                err.append(where + ": %s.%s must be a whole number, or left out when Ask Zime gave none" % (k, n))
                for g in r.get("suggestions", []):
                    if "id" in g:
                        err.append(where + ": a suggestion you add must not have an id (ids are only for Zime's own suggestions)")
                    if not str(g.get("text", "")).strip():
                        err.append(where + ": a suggestion needs text")


def main(card_path, extra_path, out):
    err = []
    raw = json.loads(pathlib.Path(card_path).read_text())
    d = raw.get("data", raw) if isinstance(raw, dict) else {}
    if not isinstance(d, dict):
        return fail(["card.json must hold the battle_card_get answer"])
    d = {k: v for k, v in d.items() if k not in ("present", "dashboard_path", "extra")}
    check_card(d, err)
    x = {}
    if extra_path != "-":
        x = json.loads(pathlib.Path(extra_path).read_text())
        if not isinstance(x, dict):
            return fail(["extra.json must be an object"])
        check_extra(x, err)
    if err:
        return fail(err)
    if not x.get("builtAt"):
        return fail(["extra: builtAt is needed even with no added rows. Pass an extra.json with builtAt, sections: []"])
    d["extra"] = x

    count = {}
    for src in (d.get("sections", []), x.get("sections", [])):
        for s in src:
            n = sum(len(b.get("rows", [])) for b in s.get("blocks", []))
            count[s.get("key")] = count.get(s.get("key"), 0) + n
    title = "%s vs %s battle card" % (d.get("companyName") or "Our company", d["competitor"]["name"])
    logo = re.sub(r"<\?xml[^>]*\?>", "", LOGO.read_text()).strip()
    page = TEMPLATE.read_text()
    page = page.replace("__TITLE__", title.replace("&", "&amp;").replace("<", "&lt;"))
    page = page.replace("__LOGO__", logo)
    page = page.replace("__CARD__", json.dumps(d, ensure_ascii=False).replace("<", "\\u003c"))
    pathlib.Path(out).write_text(page)
    print("Built %s: %s" % (out, title))
    for k in SECTIONS:
        print("  %-8s %3d rows  %s" % (k, count.get(k, 0), NAMES[k]))
    missing = [NAMES[k] for k in SECTIONS if not count.get(k)]
    if missing:
        print("No rows for: " + "; ".join(missing) + ". Fill them from Ask Zime or the public web if you have not tried, and say so in the reply if nothing was found.")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1], sys.argv[2], sys.argv[3])
