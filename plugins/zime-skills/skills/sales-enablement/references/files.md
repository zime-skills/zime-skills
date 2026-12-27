# Writing the page files out

The templates and build scripts are stored as `.md` files, each holding its content inside one code fence, and large ones are split into parts. `scripts/assemble.py` puts them together.

Run one command, with `SKILL` replaced by this skill's full folder path. Run it from your working folder. It creates `zime-page/` there. Keep the data file and the page in that folder too, and write nothing anywhere else.

```
python3 SKILL/scripts/assemble.py zime-page
```

This writes `zime-page/assets/` (three HTML templates) and `zime-page/scripts/` (three build scripts). Save the data file with the file tool as `zime-page/<name>.json`, then run the line of the page:

| Page | Command |
|---|---|
| Battle card | `python3 zime-page/scripts/build_card.py zime-page/card.json zime-page/out.html` |
| Playbook | `python3 zime-page/scripts/build_playbook.py zime-page/playbook.json zime-page/out.html` |
| Learning path | `python3 zime-page/scripts/build_path.py zime-page/data.json zime-page/out.html` |

Every command is a single `python3` call: no `cd`, `mkdir`, `sleep`, shell variables or helper scripts of your own.

Never retype or shorten a file, and never write the page by hand. The data file comes from the tool result: copy it with code when that result was saved to a file, else write it with the file tool. Do not search Claude's session logs or any folder of Claude's own for it. If code cannot run, see `messages.md`, "Making the page".
