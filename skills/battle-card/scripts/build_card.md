Battle card build script. Before running it, copy everything between the \`\`\`python fence below into a new file `scripts/build_card.py` in your working directory, unchanged.



```python
#!/usr/bin/env python3
"""Build the battle card page from the data of a battle_card_get answer.

Usage: python build_card.py card.json out.html

card.json is the "data" object of the battle_card_get answer, saved as it came.
The script checks it, drops the keys the page does not use, fills the template
and writes one self-contained HTML file. It prints every problem it finds and
writes nothing until there are none.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "assets", "card-template.html")
DROP = ("dashboard_path",)
SIDES = ("won", "lost", "open")


def problems(card):
    out = []
    if not isinstance(card, dict):
        return ["The file is not a JSON object. Save the data object of the battle_card_get answer."]
    if "sections" not in card and isinstance(card.get("data"), dict):
        return ["The file holds the whole tool answer. Save only its data object."]
    if not card.get("version"):
        out.append("version is missing: no card has been built for this competitor yet.")
    if not (card.get("competitor") or {}).get("name"):
        out.append("competitor.name is missing.")
    deals = card.get("closedDeals")
    if not isinstance(deals, dict):
        out.append("closedDeals is missing.")
    else:
        for key in ("total", "won", "lost", "closeFrom", "closeTo"):
            if key not in deals:
                out.append("closedDeals.%s is missing." % key)
    sections = card.get("sections")
    if not isinstance(sections, list):
        return out + ["sections is missing."]
    ids = set()
    for s in sections:
        where = "Section %r" % s.get("title")
        if not s.get("key") or not isinstance(s.get("blocks"), list):
            out.append("%s needs a key and a blocks list." % where)
            continue
        for b in s["blocks"]:
            at = "%s, block %r" % (where, b.get("title"))
            rows = b.get("rows")
            if not isinstance(rows, list) or not rows:
                out.append("%s has no rows." % at)
                continue
            for r in rows:
                if b.get("layout"):
                    if not (r.get("lines") or r.get("ratings")):
                        out.append("%s: public row %r has no lines and no ratings." % (at, r.get("title")))
                    continue
                if "title" not in r and "line" not in r:
                    out.append("%s: a row has no title and no line." % at)
                for side in SIDES:
                    if side in r and "customerDeals" not in r[side]:
                        out.append("%s: row %r, %s side has no customerDeals." % (at, r.get("title"), side))
                for g in r.get("suggestions") or []:
                    if not g.get("id") or not g.get("text"):
                        out.append("%s: a suggestion has no id or no text." % at)
                    elif g["id"] in ids:
                        out.append("%s: suggestion id %s appears twice." % (at, g["id"]))
                    else:
                        ids.add(g["id"])
    return out


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    with open(argv[1], encoding="utf-8") as f:
        card = json.load(f)
    found = problems(card)
    if found:
        print("Not built. Fix these and run again:")
        for line in found:
            print(" - " + line)
        return 1
    for key in DROP:
        card.pop(key, None)
    with open(TEMPLATE, encoding="utf-8") as f:
        page = f.read()
    if page.count("__CARD__") != 1 or page.count("BATTLE_CARD_TITLE") != 1:
        print("The template is damaged: it must hold __CARD__ and BATTLE_CARD_TITLE once each.")
        return 1
    us = (card.get("companyName") or "Our company").strip()
    title = "%s vs %s battle card" % (us, card["competitor"]["name"])
    # A "</" inside the data would close the script tag early.
    data = json.dumps(card, ensure_ascii=False).replace("</", "<" + chr(92) + "/")
    safe_title = title.replace("&", "&amp;").replace("<", "&lt;")
    # The data goes in last, so a token inside the card's own text is never replaced.
    page = page.replace("BATTLE_CARD_TITLE", safe_title).replace("__CARD__", data)
    with open(argv[2], "w", encoding="utf-8") as f:
        f.write(page)
    rows = sum(len(b["rows"]) for s in card["sections"] for b in s["blocks"])
    print("Built %s: %d sections, %d rows. Title: %s" % (argv[2], len(card["sections"]), rows, title))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

```



&nbsp;