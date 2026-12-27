The program that puts the stored parts together. Write it out with the steps in references/files.md.

```python
#!/usr/bin/env python3
"""Put the packed parts of the skill back together.

    python3 OUT_DIR/assemble.py SKILL OUT_DIR

Writes OUT_DIR/assets/*.html and OUT_DIR/scripts/build_*.py. Each .md part holds its text inside one code fence.
"""
import pathlib
import re
import sys

PAGES = {"page-card.md": "card-template.html", "page-playbook.md": "playbook-template.html", "page-path.md": "lms-template.html"}
SCRIPTS = {"build-card.md": "build_card.py", "build-playbook.md": "build_playbook.py", "build-path.md": "build_path.py"}


def body(path):
    return re.search(r"\n\x60{3}\w+\n(.*)\n\x60{3}\n", path.read_text(encoding="utf-8"), re.S).group(1)


def main(skill, out):
    skill, out = pathlib.Path(skill), pathlib.Path(out)
    shared = "".join(body(p) for p in sorted((skill / "assets").glob("page-shared-*.md")))
    blocks = dict(zip(("css", "header", "js"), shared.split("\n@@NEXT@@\n")))
    blocks["check"] = body(skill / "scripts" / "checks.md")
    for folder, files in (("assets", PAGES), ("scripts", SCRIPTS)):
        (out / folder).mkdir(parents=True, exist_ok=True)
        for part, name in files.items():
            text = body(skill / folder / part)
            for key, block in blocks.items():
                text = text.replace("@@%s@@" % key, block)
            (out / folder / name).write_text(text, encoding="utf-8")
    print("wrote %d files into %s" % (len(PAGES) + len(SCRIPTS), out))


if __name__ == "__main__":
    main(*sys.argv[1:])
```
