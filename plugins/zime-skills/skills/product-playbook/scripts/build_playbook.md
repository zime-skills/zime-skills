Product playbook build script. The file is inside the code fence below. Write it out unchanged with the command in SKILL.md, section "Get the files": python3 -c "import re,sys;open(sys.argv[2],'w',encoding='utf-8').write(re.search(r'\n\x60{3}\w+\n(.*)\n\x60{3}\n',open(sys.argv[1],encoding='utf-8').read(),re.S).group(1))" scripts/build_playbook.md scripts/build_playbook.py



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

# SHARED:BEGIN v1 check
# A playbook or learning path subject. The LENS_TYPES carry their type in the page title ("Discovery stage playbook").
LENS_TYPES = ("objection", "pain", "stage", "industry", "region")
SUBJECT_TYPES = ("competitor", "product", "topic") + LENS_TYPES


def named(sub):
    return "%s %s" % (sub["name"], sub["type"]) if sub.get("type") in LENS_TYPES else sub["name"]


# Shared checks. Edit only in skill-shared/shared_check.py, then run sync.py.
#   check_model(d, err, warn, strict=True)  checks 1 to 10 of the shared row model (see skill-shared/row-model.md)
#   check_build(d, err)                     the three things that stop every build, server data included
#   inject(template, title, d, ...)         checks 11 and 12, then returns the finished page text
#   diff_prev(d, prev)                      which row and learning ids are reused, new and dropped against the last build
#   cli(argv, usage), read_json(path), stop(err)   the command line, a UTF-8 JSON file, and the one error heading
import json
import re
import sys

Z_ID = re.compile(r"[a-z0-9][a-z0-9:-]{2,80}")
Z_ID_SERVER = re.compile(r"[A-Za-z0-9][A-Za-z0-9_:-]{2,80}")
Z_DAY = re.compile(r"\d{4}-\d{2}-\d{2}")
Z_SIDES = ("won", "lost", "open")
Z_FOLLOW = ("followed", "partly", "notFollowed")
Z_BAD_SPEAKER = re.compile(r"participant|speaker\s*\d+|unknown", re.I)
Z_PLACEHOLDER = re.compile(r"\s*(no\b.{0,60}\bfound\b.{0,40}|not recorded|n/?a|none|unknown|tbd)\s*\.?\s*", re.I)
# A sentence that only says there is nothing, in the two fields we write ourselves: say and rep.text.
Z_NOTHING = re.compile(r"\s*(-+|not (available|applicable|found)|no (data|reply|replies|response|answer|rep reply)\b.{0,40}|nothing\b.{0,40}"
                       r"|(the |our )?reps? (did not|didn't|never) (reply|respond|answer)\b.{0,30})\s*\.?\s*", re.I)
# Text copied as it was said or written: never checked for placeholder words.
Z_VERBATIM = ("name", "stage", "speaker", "call", "url", "callUrl", "id", "dealId")
# Hashes claude.ai keeps for itself: a tab with one of these keys would not open from a link.
Z_RESERVED = ("settings", "sidebar", "customize", "upgrade", "downloads")
Z_MARKERS = ("SHARED:BEGIN v1 css", "SHARED:BEGIN v1 header", "SHARED:BEGIN v1 js")


def _norm(text):
    return re.sub(r"[^a-z0-9]+", " ", str(text).lower()).strip()


def _count(n, word):
    """'1 row', '2 rows': a count with its word."""
    return "%d %s%s" % (n, word, "" if n == 1 else "s")


def _strings(v, path):
    """Every text we wrote ourselves. Left out: names, quote and reply text, and the title and text of a document row."""
    if isinstance(v, str):
        yield path, v
    elif isinstance(v, dict):
        own = ("title", "text") if v.get("source") == "doc" else ("text",) if "speaker" in v else ()
        for k, x in v.items():
            if k not in Z_VERBATIM and k not in own:
                yield from _strings(x, "%s.%s" % (path, k))
    elif isinstance(v, list):
        for i, x in enumerate(v):
            yield from _strings(x, "%s[%d]" % (path, i))


def check_model(d, err, warn, strict=True):
    """Append every problem to err (the build stops) or warn (printed only).

    strict=False sends checks 5 to 9 to warn. Data built by the server (strict=False, or kind battle_card) keeps
    the server's own shapes: ids with capitals and '_', a learning id that is not built from its row id,
    quotes without speaker, date or sec, and call links as paths when links.base is absent.

    Server data is never refused for one bad item, because the person cannot fix what the server sent. Each
    such problem goes to warn and d is repaired in place: a bad deal, quote, learning line or link is left
    out, a reply that is not after its quote is dropped and the quote stays, a customer quote that is really
    rep speech is left out (and its side, when no customer quote is left), a bad date, sec or call link is
    removed from its quote, more than 10 quotes are cut to 10, deals is set to the deals that are listed, and a
    rep.followed.byState that does not match its counts or its side's deals is removed (the counts stay).
    Only a file that is not a page at all stops: no sections, a wrong kind, no subject.
    """
    soft = err if strict else warn
    server = not strict or d.get("kind") == "battle_card"
    bad = warn if server else err  # one bad item of server data: repaired or left out, with a warning
    no_base = server and not (d.get("links") or {}).get("base")
    sections = d.get("sections")
    if not isinstance(sections, list):
        err.append("sections is missing")
        return
    if d.get("kind") not in ("battle_card", "playbook", "learning_path"):
        err.append("kind must be battle_card, playbook or learning_path")
    if (d.get("subject") or {}).get("type") not in SUBJECT_TYPES or not (d.get("subject") or {}).get("name"):
        err.append("subject needs a name and a type: " + ", ".join(SUBJECT_TYPES))
    rng = d.get("range") or {}
    # 2 deals
    deals = {}
    for x in d.get("deals") or []:
        if not isinstance(x, dict) or not x.get("id") or not x.get("name") or x.get("outcome") not in Z_SIDES:
            bad.append("deal %r needs an id, a name and outcome won, lost or open" % (isinstance(x, dict) and (x.get("id") or x.get("name")) or x,))
        elif x["id"] in deals:
            bad.append("deal id %s appears twice" % x["id"])
        else:
            deals[x["id"]] = x
    if server and isinstance(d.get("deals"), list):
        d["deals"] = list(deals.values())
    ids, keys, roles, seen = set(), set(), {}, {}
    cust_sides = no_reply = rows = 0

    def use_id(i, where):
        if not isinstance(i, str) or not (Z_ID_SERVER if server else Z_ID).fullmatch(i):
            bad.append("%s: id %r must be %s, 3 to 81 characters long" % (where, i, "letters, digits, ':', '-' and '_'" if server else "lower case letters, digits, ':' and '-'"))
        elif i in ids:
            bad.append("%s: id %s appears twice" % (where, i))
        ids.add(i)

    def lines(holder, row_id, where, side):
        lst = holder.get("learning") or []
        if server and lst:
            holder["learning"] = [g for g in lst if isinstance(g, dict) and str(g.get("text", "")).strip()]
        for g in lst:
            if not isinstance(g, dict):
                bad.append("%s: a learning line is not an object" % where)
                continue
            want = "%s:%s:%s" % (row_id, side or "row", re.sub(r"[^a-z]", "", str(g.get("action", "")).lower()))
            if not server and not re.fullmatch(re.escape(want) + r"(-[2-9])?", str(g.get("id", ""))):
                err.append("%s: learning id %r must be %s, or %s-2 for a second line of the same action" % (where, g.get("id"), want, want))
            else:
                use_id(g.get("id"), where)  # 1
            if not str(g.get("text", "")).strip():
                bad.append("%s: a learning line has no text" % where)
            if any(k in g for k in ("status", "by", "at")) and (strict or d.get("kind") != "battle_card"):  # 8
                err.append("%s: learning line %s carries status, by or at. Remove them: review decisions live in Zime only" % (where, g.get("id")))

    for s in sections:
        key = s.get("key")
        if not key or key in keys:  # 10
            bad.append("section key %r is missing or appears twice" % (key,))
            if server:  # the tabs open by key, so the section gets one of its own
                key = s["key"] = "%s-%d" % (key or "section", len(keys) + 1)
        if key in Z_RESERVED:
            soft.append("section key %r is reserved. Do not use %s" % (key, ", ".join(Z_RESERVED)))
        keys.add(key)
        if d.get("mode") == "document" and s.get("origin") not in (("doc", "calls", "web") if server else ("doc", "calls")):
            bad.append("section %s: in document mode every section needs origin doc or calls" % key)
        for r in s.get("rows") or []:
            where = "%s / %s" % (key, r.get("title") or r.get("id"))
            rows += 1
            use_id(r.get("id"), where)  # 1
            if not str(r.get("title", "")).strip():
                bad.append("%s: the row has no title" % where)
            if r.get("source") not in ("doc", "calls", "web"):
                bad.append("%s: source must be doc, calls or web" % where)
            links = []
            for l in r.get("links") or []:  # 10
                label, url = str(l.get("label", "")).strip(), str(l.get("url", ""))
                if not url.startswith("https://"):
                    bad.append("%s: a link url must start with https://" % where)
                    continue
                if label.lower().startswith("http") or not label:
                    bad.append("%s: a link label must be the site name, not the address" % where)
                    l = dict(l, label=re.sub(r"^www\.", "", url[8:].split("/")[0]))  # the site name, read from the address
                links.append(l)
            if server and r.get("links"):
                r["links"] = links
            for k in list(r):
                if isinstance(r[k], dict) and "quotes" in r[k] and k not in Z_SIDES:  # 3
                    bad.append("%s: side %r is not allowed. Sides are won, lost and open" % (where, k))
                    if server:
                        del r[k]
            words = [w for w in _norm(r.get("title", "")).split() if len(w) > 3]
            texts = []
            for side in Z_SIDES:
                x = r.get(side)
                if x is None or x == {}:
                    continue
                at = "%s, %s side" % (where, side)
                quotes = x.get("quotes") or []
                n, dids = x.get("deals"), x.get("dealIds") or []
                if server:  # the deals this side can show: listed, known, and of this outcome
                    known = [i for i in dids if i in deals and deals[i]["outcome"] == side]
                    for i in dids:
                        if i not in deals:
                            warn.append("%s: dealId %s is not in deals" % (at, i))
                        elif deals[i]["outcome"] != side:
                            warn.append("%s: deal %s is %s, so it cannot sit on the %s side" % (at, i, deals[i]["outcome"], side))
                    if n != len(known) or isinstance(n, bool):
                        warn.append("%s: deals is %r but %s listed" % (at, n, "1 deal is" if len(known) == 1 else "%d deals are" % len(known)))
                    if not known:
                        del r[side]  # a side with no deal the page can name is not drawn
                        continue
                    dids = x["dealIds"] = known
                    n = x["deals"] = len(known)
                elif not isinstance(n, int) or isinstance(n, bool) or n < 1:  # 3
                    err.append("%s: deals must be a whole number of 1 or more" % at)
                elif len(dids) != n:
                    err.append("%s: deals is %d but dealIds lists %d" % (at, n, len(dids)))
                if not (server or str(x.get("say", "")).strip() or quotes):
                    soft.append("%s: the side has no say and no quote, so the page does not draw it. Add the evidence or remove the side" % at)
                for k, v in (("say", x.get("say")), ("rep.text", (x.get("rep") or {}).get("text"))):  # 7
                    if Z_NOTHING.fullmatch(str(v or "x")):
                        soft.append("%s: %s holds the placeholder %r: leave it empty" % (at, k, str(v).strip()))
                for i in () if server else dids:
                    if i not in deals:
                        err.append("%s: dealId %s is not in deals" % (at, i))
                    elif deals[i]["outcome"] != side:
                        err.append("%s: deal %s is %s, so it cannot sit on the %s side" % (at, i, deals[i]["outcome"], side))
                fol = (x.get("rep") or {}).get("followed")
                if isinstance(fol, dict) and fol.get("byState") is not None:  # 3 the deals behind each of the three counts
                    by, left, state_of = fol["byState"], len(bad), {}
                    if not isinstance(by, dict) or any(not isinstance(by.get(k), list) for k in Z_FOLLOW) or set(by) - set(Z_FOLLOW):
                        bad.append("%s: rep.followed.byState must hold three lists of deal ids and nothing else: %s" % (at, ", ".join(Z_FOLLOW)))
                    else:
                        for k in Z_FOLLOW:
                            for i in by[k]:
                                if i not in deals:
                                    bad.append("%s: rep.followed.byState.%s holds deal %r, which is not in deals" % (at, k, i))
                                elif i not in dids:
                                    bad.append("%s: rep.followed.byState.%s holds deal %s, which is not in this side's dealIds" % (at, k, i))
                                elif i in state_of:
                                    bad.append("%s: rep.followed.byState lists deal %s twice, under %s and %s. One deal has one state" % (at, i, state_of[i], k))
                                else:
                                    state_of[i] = k
                            if fol.get(k, 0) != len(by[k]) or isinstance(fol.get(k), bool):
                                bad.append("%s: rep.followed.%s is %r but byState.%s lists %s" % (at, k, fol.get(k, 0), k, _count(len(by[k]), "deal")))
                    if server and len(bad) > left:
                        del fol["byState"]  # the page then shows the three counts without their deals
                if len(quotes) > 10:  # 4
                    bad.append("%s: %d quotes. Keep at most 10 and put the full count in quoteTotal" % (at, len(quotes)))
                    if server:
                        x.setdefault("quoteTotal", len(quotes))
                        quotes = quotes[:10]
                kept = []
                for q in quotes:
                    if not isinstance(q, dict):
                        bad.append("%s: a quote is not an object" % at)
                        continue
                    sp, sec = str(q.get("speaker", "")).strip(), q.get("sec")
                    left = len(bad)
                    if not str(q.get("text", "")).strip() or not (sp or server) or q.get("role") not in ("customer", "rep"):
                        bad.append("%s: a quote needs text, speaker and role customer or rep" % at)
                    if q.get("dealId") not in deals:
                        bad.append("%s: quote dealId %r is not in deals" % (at, q.get("dealId")))
                    elif deals[q["dealId"]]["outcome"] != side:
                        bad.append("%s: a quote from deal %s (%s) cannot sit on the %s side" % (at, q["dealId"], deals[q["dealId"]]["outcome"], side))
                    elif q["dealId"] not in dids:
                        soft.append("%s: a quote is from deal %s, which is not in this side's dealIds" % (at, q["dealId"]))
                    if server and len(bad) > left:
                        continue  # a quote with no words, or from a deal this side cannot show, is left out
                    kept.append(q)
                    day = str(q.get("date") or "")
                    if server and not day:
                        pass
                    elif not Z_DAY.fullmatch(day):
                        bad.append("%s: quote date must be YYYY-MM-DD" % at)
                        if server:
                            del q["date"]
                    elif rng.get("from") and rng.get("to") and not (rng["from"] <= day <= rng["to"]):
                        bad.append("%s: quote date %s is outside the range %s to %s" % (at, day, rng["from"], rng["to"]))
                    url = str(q.get("callUrl", ""))
                    if not (url.startswith("https://") or (no_base and re.match(r"/(?!/)", url))):
                        bad.append("%s: quote callUrl must start with https://" % at)
                        if server:
                            q.pop("callUrl", None)
                    if sec is None and not server:
                        err.append("%s: a quote needs sec, the second of the call where it starts, so its link opens there" % at)
                    elif sec is None:
                        bad.append("%s: a quote has no sec (no timestamp), so its link does not open where the quote starts" % at)
                    elif sec is not None and (not isinstance(sec, int) or isinstance(sec, bool)):
                        bad.append("%s: quote sec must be a whole number of seconds" % at)
                        if server:
                            sec = q.pop("sec", None) and None
                    rep = q.get("reply") or {}
                    if rep and isinstance(sec, int) and isinstance(rep.get("sec"), int) and not isinstance(rep.get("sec"), bool) and rep["sec"] <= sec:
                        # A reply comes after its quote in the call. From the server, the reply is dropped and the quote stays.
                        bad.append("%s: reply.sec must be after the quote's sec" % at)
                        if server:
                            del q["reply"]
                            rep = {}
                    for name, role in ((sp, q.get("role")), (str(rep.get("speaker", "")).strip(), "rep")):  # 5
                        if not name:
                            continue
                        if Z_BAD_SPEAKER.search(name):
                            soft.append("%s: speaker %r is not a real name. Use the name in the transcript. When the transcript has no name for this speaker, drop the quote" % (at, name))
                        if roles.setdefault((name, q.get("dealId")), role) != role:
                            soft.append("%s: speaker %s is both customer and rep on one deal. One speaker has one role" % (at, name))
                    for mark in ((q.get("callUrl"), sec) if sec is not None else None, _norm(q.get("text", ""))):  # 6
                        if mark and seen.setdefault(mark, r.get("id")) != r.get("id"):
                            soft.append("%s: this quote is also in row %s. One quote appears in one row" % (at, seen[mark]))
                    texts.append(_norm(q.get("text", "")) + " " + _norm(rep.get("text", "")))
                if server and "quotes" in x:
                    quotes = x["quotes"] = kept
                has = bool(str(x.get("say", "")).strip() or quotes)
                if has and not x.get("learning"):  # 8
                    soft.append("%s: a side with evidence needs at least one learning line" % at)
                lines(x, r.get("id"), at, side)
                if any(q.get("role") == "customer" for q in quotes):  # 9
                    cust_sides += 1
                    if not str((x.get("rep") or {}).get("text", "")).strip() and not any((q.get("reply") or {}).get("text") or q.get("role") == "rep" for q in quotes):
                        no_reply += 1
            lines(r, r.get("id"), where, "")
            if texts and words and r.get("checked") is not True and not any(w in t for w in words for t in texts):
                soft.append("%s: no word of the title is in any quote. Drop the quotes that do not support the row. "
                            "If they do support it in other words, set checked to true on the row" % where)
    for path, v in list(_strings(sections, "sections")) + list(_strings(d.get("deals") or [], "deals")):  # 7
        if Z_PLACEHOLDER.fullmatch(v):
            soft.append("%s holds the placeholder %r: leave it empty" % (path, v.strip()))
    for s in sections:  # 13: a suggestion must be an action for reps, not the quote again
        for r in s.get("rows") or []:
            for holder in [r] + [r.get(k) or {} for k in Z_SIDES]:
                quoted = [set(_norm(q.get("text", "")).split()) for q in holder.get("quotes") or [] if isinstance(q, dict)]
                for g in holder.get("learning") or []:
                    words = set(_norm(g.get("text", "")).split()) if isinstance(g, dict) else set()
                    if len(words) >= 4 and any(words <= q for q in quoted):
                        msg = "%s / %s: learning line %r only repeats its quote. Write what the rep should do" % (s.get("key"), r.get("title"), g.get("id"))
                        (err if strict or d.get("kind") != "battle_card" else soft).append(msg)
    if rows > 500 and not server:
        err.append("%d rows. Zime saves at most 500 rows in one page: merge rows that say the same thing" % rows)
    if not server and cust_sides and no_reply * 2 > cust_sides:  # 9
        checks = json.dumps(d.get("checks") or "").lower()
        if not (d.get("repRepliesChecked") is True and "rep repl" in checks):
            soft.append("%d of %s with customer quotes %s no rep reply: read the rep turn after each quote. "
                        "If the reps said nothing, set repRepliesChecked to true and say so in checks with the words 'rep replies'"
                        % (no_reply, _count(cust_sides, "side"), "has" if cust_sides == 1 else "have"))


def check_build(d, err, warn=None):
    """What stops every build: a row id used twice (Zime refuses it), a side with no customer quote, and rep speech
    given as the customer's. Run after check_model, on the data that goes into the page. With warn, a customer quote
    that is really rep speech is left out and told, and a side left with no customer quote is left out too (the
    remedy the error names), so a draft with a wrongly tagged speaker still builds."""
    seen = set()
    for s in d.get("sections") or []:
        for r in s.get("rows") or []:
            where = "%s / %s" % (s.get("key"), r.get("title") or r.get("id"))
            if r.get("id") in seen:
                err.append("%s: id %s appears twice" % (where, r.get("id")))
            seen.add(r.get("id"))
            for side in Z_SIDES:
                x = r.get(side)
                if not x:
                    continue
                at = "%s, %s side" % (where, side)
                quotes = [q for q in x.get("quotes") or [] if isinstance(q, dict)]
                reps = [q for q in quotes if q.get("role") == "rep"] + [dict(q["reply"], dealId=q.get("dealId")) for q in quotes if q.get("reply")]
                names = {(q.get("dealId"), _norm(q.get("speaker") or "")) for q in reps} - {(q.get("dealId"), "") for q in reps}
                words = {_norm(q.get("text") or "") for q in reps} - {""}
                said = [q for q in quotes if q.get("role") == "customer" and ((q.get("dealId"), _norm(q.get("speaker") or "")) in names or _norm(q.get("text") or "") in words)]
                if said and warn is not None:
                    for q in said:
                        warn.append("%s: rep speech was given as a customer quote (speaker %r): left out" % (at, q.get("speaker")))
                    x["quotes"] = [q for q in x.get("quotes") or [] if not any(q is b for b in said)]
                    quotes = [q for q in quotes if not any(q is b for b in said)]
                    if not any(q.get("role") == "customer" for q in quotes):
                        warn.append("%s: no customer quote is left, so the side is left out" % at)
                        r.pop(side, None)
                        continue
                    said = []
                if not any(q.get("role") == "customer" for q in quotes):
                    err.append("%s: no customer quote. Add what the customer said, or remove the side" % at)
                for q in said:
                    err.append("%s: rep speech is given as a customer quote (speaker %r)" % (at, q.get("speaker")))


def inject(template, title, d, title_token="__TITLE__", data_token="__DATA__"):
    """Return the page: the template with the title and the data put in. Raises ValueError with the reason (checks 11 and 12)."""
    sub, company = d.get("subject") or {}, str(d.get("company") or "").strip()
    name = str(sub.get("name") or "").strip()
    rest = title.replace(name, " ") if name else title  # the title outside the subject name, which is kept as given
    own = rest.replace(company, " ") if company else rest  # and outside the company name: "Acme Private Limited" is a name
    if re.search(r"\bvs\b", rest, re.I):  # 11
        if sub.get("type") != "competitor":
            raise ValueError("title %r: 'vs' is only for a competitor subject" % title)
        if not company or not title.startswith(company + " vs "):
            raise ValueError("title %r must start with the company name from the data: %r vs ..." % (title, company))
    if re.search(r"\bprivate\b", own, re.I):
        raise ValueError("title %r must not say private" % title)
    for token in (title_token, data_token) + Z_MARKERS:  # 12
        if template.count(token) != 1:
            raise ValueError("The template is damaged: it must hold %s once, found %d" % (token, template.count(token)))
    got = sum(len(s.get("rows") or []) for s in d.get("sections") or [])
    if ROWS is not None and got != ROWS:  # the data file was written out by hand and lost or gained rows
        raise ValueError("the data holds %d rows but Zime built %d: write the data file again from the artifact_get answer" % (got, ROWS))
    data = json.dumps(d, ensure_ascii=False).replace("<", "\\u003c")
    safe_title = title.replace("&", "&amp;").replace("<", "&lt;")
    # The data goes in last, so a token inside the data's own text is never replaced.
    return template.replace(title_token, safe_title).replace(data_token, data)


def carry_ids(d, prev):
    """Give a row the id it had in the last build when the title and section match, so approvals and version compare carry over.
    Learning line ids start with their row id, so they are renamed with it. Only ids change: no text or decision is copied."""
    old = {}
    for s in prev.get("sections") or []:
        for r in s.get("rows") or []:
            old[(s.get("key"), _norm(r.get("title", "")))] = r.get("id")
    taken = set()
    for s in d.get("sections") or []:
        for r in s.get("rows") or []:
            new_id, old_id = r.get("id"), old.get((s.get("key"), _norm(r.get("title", ""))))
            if not old_id or old_id in taken or old_id == new_id:
                continue
            taken.add(old_id)
            r["id"] = old_id
            for holder in [r] + [r.get(k) or {} for k in Z_SIDES]:
                for g in holder.get("learning") or []:
                    if isinstance(g, dict) and str(g.get("id", "")).startswith(str(new_id) + ":"):
                        g["id"] = str(old_id) + str(g["id"])[len(str(new_id)):]
    return d


def diff_prev(d, prev):
    """Report which ids of the last build are reused, new and dropped. Nothing is copied: decisions live in Zime."""
    def ids(doc):
        rows, lines = {}, {}
        for s in doc.get("sections") or []:
            for r in s.get("rows") or []:
                rows[r.get("id")] = r.get("title", "")
                for holder in [r] + [r.get(k) or {} for k in Z_SIDES]:
                    for g in holder.get("learning") or []:
                        lines[g.get("id")] = g.get("text", "")
        return rows, lines
    (rows, lines), (old_rows, old_lines) = ids(d), ids(prev)
    out = {
        "rows": {"reused": sorted(set(rows) & set(old_rows)), "new": sorted(set(rows) - set(old_rows)), "dropped": sorted(set(old_rows) - set(rows))},
        "lines": {"reused": sorted(set(lines) & set(old_lines)), "new": sorted(set(lines) - set(old_lines)), "dropped": sorted(set(old_lines) - set(lines)),
                  "reworded": sorted(i for i in set(lines) & set(old_lines) if lines[i] != old_lines[i])},
    }
    r, l = out["rows"], out["lines"]
    out["summary"] = "%s kept, %d new, %d dropped. %s kept (%d reworded), %d new, %d dropped." % (
        _count(len(r["reused"]), "row"), len(r["new"]), len(r["dropped"]), _count(len(l["reused"]), "learning line"), len(l["reworded"]), len(l["new"]), len(l["dropped"]))
    return out


def read_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


ROWS = None  # --rows N: the row count Zime reported for the build


def cli(argv, usage):
    """(data file, out file, prev file or None) from: data.json out.html [--prev prev.json]. Prints usage and exits 2 otherwise."""
    global ROWS
    args, prev = list(argv), None
    if "--rows" in args:
        i = args.index("--rows")
        if i + 1 < len(args) and args[i + 1].isdigit():
            ROWS = int(args[i + 1])
            del args[i:i + 2]
    if "--prev" in args:
        i = args.index("--prev")
        prev = args[i + 1] if i + 1 < len(args) else ""
        del args[i:i + 2]
    if len(args) != 2 or prev == "" or any(a.startswith("--") for a in args):
        print(usage)
        sys.exit(2)
    return args[0], args[1], prev


def stop(err):
    """The one error heading of the three build scripts. Nothing is written."""
    print("Not built. Fix these in the data and run again:")
    for e in dict.fromkeys(err):
        print(" - " + e)
    sys.exit(1)
# SHARED:END check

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