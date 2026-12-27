A stored part of the sales enablement page files. Write it out with the steps in references/files.md.



```python
#!/usr/bin/env python3
"""Build the battle card page from the data of an artifact_get answer.

Usage: python build_card.py card.json out.html [--prev prev.json]

card.json is the "data" object of the artifact_get answer (kind battle_card),
saved as it came. The script checks it, fills the template and writes one
self-contained HTML file. It prints every problem it finds and writes nothing
until there are none. Problems in the wording of the data (speaker names,
repeated quotes, placeholder text, missing rep replies) come from the server
build, so they are printed as warnings and do not stop the page.
--prev prev.json is the data of the version before: the script then reports
which row and suggestion ids are reused, new and dropped. It copies nothing.
"""
import os
import sys

@@check@@


HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "assets", "card-template.html")


def _n(n, word):
    """A count and its noun: 1 deal, 2 deals."""
    return "%d %s%s" % (n, word, "" if n == 1 else "s")


def problems(card, warn):
    """The checks that are the battle card's own. The shared checks follow in main().

    The build stops only when the file is not a built battle card: not an object, the old shape, another
    kind, or no version. The card comes from Zime, so anything else is repaired and said in warn.
    """
    if not isinstance(card, dict):
        return ["The file is not a JSON object. Save the artifact_get answer, or its data object."]
    sections = card.get("sections")
    if isinstance(sections, list) and any("blocks" in s for s in sections):
        return ["This is the old battle_card_get shape (sections with blocks). Save the data of artifact_get."]
    out = []
    if card.get("kind") != "battle_card":
        out.append("kind is %r: this script builds only a battle card." % (card.get("kind"),))
    if not card.get("version"):
        out.append("version is missing: no card has been built for this competitor yet.")
    if out:
        return out
    if not str(card.get("company") or "").strip():
        warn.append("company is missing: the page title has no company name.")
    if not isinstance(card.get("subject"), dict):
        card["subject"] = {"name": str(card.get("subject") or "")}
    if card["subject"].get("type") != "competitor":
        warn.append("subject.type was %r: a battle card is always about a competitor." % (card["subject"].get("type"),))
        card["subject"]["type"] = "competitor"
    rng = card.get("range") or {}
    if not (Z_DAY.fullmatch(str(rng.get("from", ""))) and Z_DAY.fullmatch(str(rng.get("to", "")))):
        warn.append("range has no from and to as YYYY-MM-DD: quote dates are not checked against it.")
    kept = []
    for s in sections if isinstance(sections, list) else []:
        rows = []
        for r in s.get("rows") or []:
            if s.get("layout") and not (r.get("ratings") or r.get("doc") or r.get("text") or r.get("links")):
                warn.append("%s / %s: a public source row has no text, no ratings and no link. It is left out." % (s.get("key"), r.get("title")))
            else:
                rows.append(r)
        if rows:
            s["rows"] = rows
            kept.append(s)
        else:
            warn.append("section %r has no rows. It is left out." % (s.get("key"),))
    if isinstance(sections, list):
        card["sections"] = kept
    return out


def absolute(card):
    """Zime sends the deal and call links as paths. Put links.base in front, as the page does."""
    base = str((card.get("links") or {}).get("base") or "").rstrip("/")
    quotes = [q for s in card.get("sections") or [] for r in s.get("rows") or [] for k in Z_SIDES for q in (r.get(k) or {}).get("quotes") or []]
    for item, key in [(d, "url") for d in card.get("deals") or []] + [(q, "callUrl") for q in quotes]:
        if base and str(item.get(key) or "").startswith("/"):
            item[key] = base + item[key]


def by_state(card):
    """Write rep.followed.byState: which deal is behind each of the three counts.

    Zime sends the counts per side and puts the state on each rep reply it returns (reply.followed). It counts
    a deal once, by its best reply: followed, then partly, then notFollowed. The answer holds only some of the
    quotes, so the deals read from them are written only when they give every count its exact number. Then
    they are the deals Zime counted. Otherwise the side keeps its three counts and no byState.
    """
    rank = dict(zip(Z_FOLLOW, (3, 2, 1)))
    for s in card.get("sections") or []:
        for r in (s.get("rows") or []) if isinstance(s, dict) else []:
            for k in Z_SIDES:
                x = r.get(k) if isinstance(r, dict) else None
                fol = ((x.get("rep") or {}) if isinstance(x, dict) else {}).get("followed")
                if not isinstance(fol, dict) or fol.get("byState") is not None:
                    continue
                best = {}
                for q in x.get("quotes") or []:
                    reply = q.get("reply") if isinstance(q, dict) else None
                    state = reply.get("followed") if isinstance(reply, dict) else None
                    deal = q.get("dealId") if isinstance(q, dict) else None
                    if isinstance(state, str) and state in rank and isinstance(deal, str) and rank[state] > rank.get(best.get(deal), 0):
                        best[deal] = state
                found = {state: [i for i in best if best[i] == state] for state in Z_FOLLOW}
                if all(fol.get(state, 0) == len(found[state]) and not isinstance(fol.get(state), bool) for state in Z_FOLLOW):
                    fol["byState"] = found


def main(argv):
    src, out, prev = cli(argv[1:], __doc__)
    card = read_json(src)
    warn = []
    if isinstance(card, dict) and "sections" not in card and isinstance(card.get("data"), dict):
        card = card["data"]  # the whole tool answer was saved: its data object is the card
    err = problems(card, warn)
    if not err:
        absolute(card)
        by_state(card)
        check_model(card, err, warn, strict=False)
        check_build(card, err, warn)
    page = ""
    if not err:
        company = str(card.get("company") or "").strip()
        title = "%s%s battle card" % (company + " vs " if company else "", card["subject"]["name"])
        with open(TEMPLATE, encoding="utf-8") as f:
            template = f.read()
        try:
            page = inject(template, title, card, title_token="BATTLE_CARD_TITLE", data_token="__CARD__")
        except ValueError as e:
            err.append(str(e))
    for line in warn:
        print("warning: " + line)
    if err:
        stop(err)
    print("Against the version before: " + diff_prev(card, read_json(prev))["summary"] if prev else "First build")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    tabs = len(set(s.get("tabKey") or s.get("key") for s in card["sections"]))
    rows = sum(len(s["rows"]) for s in card["sections"])
    print("Built %s: %s, %s, %s, %s. Title: %s" % (out, _n(tabs, "tab"), _n(len(card["sections"]), "section"), _n(rows, "row"), _n(len(warn), "warning"), title))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

```



&nbsp;