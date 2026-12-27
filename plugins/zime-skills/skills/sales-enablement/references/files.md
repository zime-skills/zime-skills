# Writing the page files out

The templates and build scripts are stored as `.md` files, each holding its content inside one code fence, and large ones are split into parts. `scripts/assemble.md` holds the program that puts them together.

First copy the fenced code in `scripts/assemble.md`, unchanged, into `zime-page/assemble.py` in your working folder. Then run one command, with `SKILL` replaced by this skill's full folder path. It writes into `zime-page/`. Keep the data file and the page in that folder too, and write nothing anywhere else.

```
python3 zime-page/assemble.py SKILL zime-page
```

This writes `zime-page/assets/` (three HTML templates) and `zime-page/scripts/` (three build scripts). Save the data file with the file tool as `zime-page/<name>.json`, then run the line of the page:

| Page | Command |
|---|---|
| Battle card | `python3 zime-page/scripts/build_card.py zime-page/card.json zime-page/out.html` |
| Playbook | `python3 zime-page/scripts/build_playbook.py zime-page/playbook.json zime-page/out.html` |
| Learning path | `python3 zime-page/scripts/build_path.py zime-page/data.json zime-page/out.html` |

Every command is a single `python3` call: no `cd`, `mkdir`, `sleep`, shell variables or other helper scripts.

Never retype or shorten a file, and never write the page by hand. The data file comes from the tool result: copy it with code when that result was saved to a file, else write it with the file tool. Do not search Claude's session logs or any folder of Claude's own for it. If code cannot run, see `messages.md`, "Making the page".
